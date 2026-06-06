import streamlit as st
import pandas as pd
import joblib
import time
import random
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="SoftShield · Fraud Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── NEUMORPHIC CSS ──────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;500;600;700;800&family=DM+Sans:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');

:root {
  --bg:        #e8edf2;
  --bg-dark:   #dde3ea;
  --bg-light:  #f4f7fb;
  --shadow-d:  #b8c2cc;
  --shadow-l:  #ffffff;
  --txt:       #4a5568;
  --txt-dim:   #8fa0b0;
  --txt-deep:  #2d3748;
  --accent:    #7c9fce;
  --accent-2:  #a8c5e8;
  --accent-3:  #5d85b8;
  --success:   #74b49b;
  --danger:    #e07b7b;
  --warn:      #e8b86d;
  --inset:     inset 4px 4px 9px #b8c2cc, inset -4px -4px 9px #ffffff;
  --raised:    6px 6px 14px #b8c2cc, -6px -6px 14px #ffffff;
  --raised-sm: 4px 4px 10px #b8c2cc, -4px -4px 10px #ffffff;
  --pressed:   inset 3px 3px 7px #b8c2cc, inset -3px -3px 7px #ffffff;
}

html, body, .stApp, [class*="st-"] {
  font-family: 'DM Sans', sans-serif !important;
  background-color: var(--bg) !important;
  color: var(--txt) !important;
}

.stApp { background: var(--bg) !important; }
.block-container { padding: 2rem 2.5rem !important; max-width: 100% !important; }
#MainMenu, footer, header { visibility: hidden !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
  background: var(--bg) !important;
  border-right: none !important;
  box-shadow: 8px 0 20px #b8c2cc55 !important;
}
[data-testid="stSidebar"] * { color: var(--txt) !important; }

[data-testid="stSidebar"] label {
  color: var(--txt-dim) !important;
  font-family: 'DM Sans', sans-serif !important;
  font-size: 0.7rem !important;
  font-weight: 600 !important;
  letter-spacing: 1.5px !important;
  text-transform: uppercase !important;
}

/* Sidebar number inputs */
[data-testid="stSidebar"] input[type="number"] {
  background: var(--bg) !important;
  border: none !important;
  border-radius: 12px !important;
  color: var(--txt-deep) !important;
  font-family: 'DM Mono', monospace !important;
  font-size: 0.9rem !important;
  box-shadow: var(--inset) !important;
  padding: 0.5rem 0.8rem !important;
}
[data-testid="stSidebar"] input[type="number"]:focus {
  box-shadow: var(--pressed) !important;
  outline: none !important;
}

/* Selectbox */
div[data-baseweb="select"] > div {
  background: var(--bg) !important;
  border: none !important;
  border-radius: 12px !important;
  box-shadow: var(--inset) !important;
  color: var(--txt-deep) !important;
  font-family: 'DM Sans', sans-serif !important;
}

/* ── Headings ── */
h1 {
  font-family: 'Nunito', sans-serif !important;
  font-size: 1.9rem !important;
  font-weight: 800 !important;
  color: var(--txt-deep) !important;
  letter-spacing: -0.5px !important;
}
h2, h3 {
  font-family: 'Nunito', sans-serif !important;
  font-weight: 700 !important;
  color: var(--txt-deep) !important;
}

/* ── Metric cards ── */
[data-testid="stMetric"] {
  background: var(--bg) !important;
  border: none !important;
  border-radius: 20px !important;
  padding: 1.2rem 1.4rem !important;
  box-shadow: var(--raised) !important;
}
[data-testid="stMetricLabel"] {
  color: var(--txt-dim) !important;
  font-size: 0.68rem !important;
  font-weight: 600 !important;
  letter-spacing: 1.5px !important;
  text-transform: uppercase !important;
}
[data-testid="stMetricValue"] {
  color: var(--txt-deep) !important;
  font-family: 'Nunito', sans-serif !important;
  font-size: 1.5rem !important;
  font-weight: 800 !important;
}

/* ── Analyze button ── */
.stButton > button {
  background: var(--bg) !important;
  color: var(--accent-3) !important;
  border: none !important;
  font-family: 'Nunito', sans-serif !important;
  font-size: 0.9rem !important;
  font-weight: 700 !important;
  letter-spacing: 1px !important;
  padding: 0.85rem 2.2rem !important;
  border-radius: 16px !important;
  box-shadow: var(--raised) !important;
  transition: all 0.15s ease !important;
  cursor: pointer !important;
}
.stButton > button:hover {
  box-shadow: 8px 8px 18px #b8c2cc, -8px -8px 18px #ffffff !important;
  color: var(--accent) !important;
}
.stButton > button:active {
  box-shadow: var(--pressed) !important;
  transform: scale(0.98) !important;
}

/* ── Progress bar ── */
[data-testid="stProgressBar"] > div {
  background: var(--bg) !important;
  border-radius: 20px !important;
  box-shadow: var(--inset) !important;
  height: 10px !important;
}
[data-testid="stProgressBar"] > div > div {
  border-radius: 20px !important;
  background: linear-gradient(90deg, var(--accent-2), var(--accent-3)) !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
  background: var(--bg) !important;
  border: none !important;
  border-radius: 20px !important;
  box-shadow: var(--raised-sm) !important;
  padding: 0.2rem !important;
}
[data-testid="stExpander"] summary {
  color: var(--txt) !important;
  font-family: 'DM Sans', sans-serif !important;
  font-size: 0.82rem !important;
  font-weight: 600 !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
  background: var(--bg) !important;
  border: none !important;
  border-radius: 16px !important;
  box-shadow: var(--inset) !important;
}

/* ── Divider ── */
hr { border-color: #cdd5de !important; }

/* ── Spinner ── */
[data-testid="stSpinner"] { color: var(--accent) !important; }

/* ── Alerts ── */
div[data-baseweb="notification"] {
  background: var(--bg) !important;
  border-radius: 16px !important;
  box-shadow: var(--raised-sm) !important;
  border: none !important;
}

/* ── Smooth appear ── */
@keyframes soft-in {
  from { opacity: 0; transform: translateY(12px); }
  to   { opacity: 1; transform: translateY(0); }
}
.soft-appear { animation: soft-in 0.45s ease forwards; }

@keyframes breathe {
  0%, 100% { box-shadow: 6px 6px 14px #b8c2cc, -6px -6px 14px #ffffff; }
  50%       { box-shadow: 9px 9px 20px #b0bac5, -9px -9px 20px #ffffff; }
}
</style>
""", unsafe_allow_html=True)


# ─── Load Model ──────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    return joblib.load("fraud_detection_pipeline.pkl")

try:
    model = load_model()
    model_loaded = True
except Exception:
    model_loaded = False


# ─── HEADER ──────────────────────────────────────────────────────────────────
now_str = datetime.now().strftime("%B %d, %Y  ·  %H:%M")
status_col  = "#74b49b" if model_loaded else "#e07b7b"
status_txt  = "System Online" if model_loaded else "Model Offline"
status_dot_shadow = "0 0 0 3px #74b49b33" if model_loaded else "0 0 0 3px #e07b7b33"

st.markdown(f"""
<div style="display:flex; align-items:center; justify-content:space-between;
            margin-bottom:2rem; padding-bottom:1.5rem;
            border-bottom: 1px solid #d4dce6;">

  <!-- LEFT -->
  <div style="display:flex; align-items:center; gap:1.4rem;">
    <div style="width:60px; height:60px; border-radius:18px;
                background:var(--bg); box-shadow:var(--raised);
                display:flex; align-items:center; justify-content:center;
                flex-shrink:0;">
      <svg width="32" height="32" viewBox="0 0 32 32">
        <path d="M16 2 L28 7 L28 18 C28 24 22 29 16 30 C10 29 4 24 4 18 L4 7 Z"
              fill="none" stroke="#7c9fce" stroke-width="1.8" stroke-linejoin="round"/>
        <path d="M11 16 L14.5 19.5 L21 13"
              stroke="#7c9fce" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      </svg>
    </div>
    <div>
      <div style="font-family:'Nunito',sans-serif; font-size:1.65rem; font-weight:800;
                  color:#2d3748; letter-spacing:-0.3px; line-height:1.1;">
        SoftShield
      </div>
      <div style="color:#8fa0b0; font-size:0.72rem; font-weight:500;
                  letter-spacing:1.5px; text-transform:uppercase; margin-top:2px;">
        Fraud Detection · AI Engine
      </div>
    </div>
  </div>

  <!-- RIGHT -->
  <div style="display:flex; align-items:center; gap:1rem;">
    <div style="text-align:right;">
      <div style="font-size:0.72rem; color:#8fa0b0; font-weight:500;">{now_str}</div>
    </div>
    <div style="background:var(--bg); border-radius:14px; padding:0.55rem 1.1rem;
                box-shadow:var(--raised-sm);
                display:flex; align-items:center; gap:8px;">
      <div style="width:9px; height:9px; border-radius:50%;
                  background:{status_col}; box-shadow:{status_dot_shadow};"></div>
      <span style="color:{status_col}; font-size:0.75rem; font-weight:700;
                   letter-spacing:0.5px;">{status_txt}</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# ─── SIDEBAR ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:0.5rem 0 1.4rem;">
      <div style="font-family:'Nunito',sans-serif; font-weight:800; font-size:1rem;
                  color:#2d3748; letter-spacing:-0.2px; margin-bottom:0.3rem;">
        Transaction Details
      </div>
      <div style="color:#8fa0b0; font-size:0.72rem; font-weight:500; line-height:1.5;">
        Fill in the transaction parameters to run the fraud analysis.
      </div>
    </div>
    """, unsafe_allow_html=True)

    transaction_type = st.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT"])
    st.markdown("<div style='height:0.4rem'></div>", unsafe_allow_html=True)
    amount           = st.number_input("Amount (₹)", min_value=0.0, value=1000.0, step=100.0, format="%.2f")

    st.markdown("""
    <div style="font-family:'DM Sans',sans-serif; font-size:0.68rem; font-weight:600;
                color:#8fa0b0; letter-spacing:1.5px; text-transform:uppercase;
                padding:1rem 0 0.5rem; margin-top:0.2rem;">
      Sender Account
    </div>""", unsafe_allow_html=True)

    oldbalanceOrg  = st.number_input("Old Balance",  min_value=0.0, value=10000.0, step=500.0, format="%.2f", key="ob_o")
    newbalanceOrig = st.number_input("New Balance",  min_value=0.0, value=9000.0,  step=500.0, format="%.2f", key="nb_o")

    st.markdown("""
    <div style="font-family:'DM Sans',sans-serif; font-size:0.68rem; font-weight:600;
                color:#8fa0b0; letter-spacing:1.5px; text-transform:uppercase;
                padding:1rem 0 0.5rem;">
      Receiver Account
    </div>""", unsafe_allow_html=True)

    oldbalanceDest = st.number_input("Old Balance",  min_value=0.0, value=1000.0, step=500.0, format="%.2f", key="ob_d")
    newbalanceDest = st.number_input("New Balance",  min_value=0.0, value=2000.0, step=500.0, format="%.2f", key="nb_d")

    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    # ── Signal pills ──
    debit_match = abs((oldbalanceOrg - newbalanceOrig) - amount) < 1.0
    fund_delta  = newbalanceDest - oldbalanceDest
    ratio_v     = min((amount / oldbalanceOrg * 100) if oldbalanceOrg > 0 else 100.0, 100.0)

    def pill(label, value, ok):
        c  = "#74b49b" if ok else "#e07b7b"
        bg = "#f0f7f4" if ok else "#fdf2f2"
        return f"""<div style="background:{bg}; border-radius:12px; padding:0.6rem 0.9rem;
                   margin-bottom:0.5rem; box-shadow:var(--inset);">
          <div style="font-size:0.63rem; color:#8fa0b0; font-weight:600;
                      letter-spacing:1.2px; text-transform:uppercase; margin-bottom:2px;">{label}</div>
          <div style="color:{c}; font-family:'Nunito',sans-serif; font-size:0.95rem;
                      font-weight:800;">{value}</div>
        </div>"""

    st.markdown(
        pill("Debit Match", "Verified ✓" if debit_match else "Mismatch ✗", debit_match) +
        pill("Fund Delta",  f"₹{fund_delta:,.0f}", fund_delta >= 0) +
        pill("Risk Ratio",  f"{ratio_v:.1f}%", ratio_v < 50),
        unsafe_allow_html=True
    )


# ─── METRIC ROW ──────────────────────────────────────────────────────────────
ratio_display = min((amount / oldbalanceOrg * 100) if oldbalanceOrg > 0 else 100.0, 100.0)
c1, c2, c3, c4 = st.columns(4)
with c1: st.metric("Transaction Amount", f"₹{amount:,.0f}")
with c2: st.metric("Sender Balance",     f"₹{oldbalanceOrg:,.0f}")
with c3: st.metric("Receiver Balance",   f"₹{oldbalanceDest:,.0f}")
with c4: st.metric("Amount / Bal Ratio", f"{ratio_display:.1f}%")

st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)


# ─── FLOW CARD ───────────────────────────────────────────────────────────────
st.markdown("""
<div style="font-family:'DM Sans',sans-serif; font-size:0.7rem; font-weight:600;
            color:#8fa0b0; letter-spacing:1.5px; text-transform:uppercase;
            margin-bottom:0.7rem;">
  Transaction Flow
</div>""", unsafe_allow_html=True)

flow_container = st.container()
with flow_container:
    flow = go.Figure()

    for xi, label, sub, col in [
        (0.1, "SENDER",         f"₹{oldbalanceOrg:,.0f}",  "#7c9fce"),
        (0.5, transaction_type, f"₹{amount:,.0f}",          "#a8c5e8"),
        (0.9, "RECEIVER",       f"₹{oldbalanceDest:,.0f}",  "#74b49b"),
    ]:
        flow.add_trace(go.Scatter(
            x=[xi], y=[0.5], mode="markers+text",
            marker=dict(size=60, color="#e8edf2", symbol="circle",
                        line=dict(color=col, width=2)),
            text=[f"<b>{label}</b><br><span style='font-size:9px;color:{col}'>{sub}</span>"],
            textposition="top center",
            textfont=dict(family="Nunito", size=11, color=col),
            hoverinfo="skip",
        ))

    for x1, x2 in [(0.16, 0.43), (0.57, 0.84)]:
        flow.add_annotation(
            x=x2, y=0.5, ax=x1, ay=0.5,
            xref="x", yref="y", axref="x", ayref="y",
            showarrow=True, arrowhead=2, arrowsize=1.3,
            arrowwidth=2, arrowcolor="#b8c2cc"
        )

    flow.update_layout(
        paper_bgcolor="rgba(232,237,242,0)", plot_bgcolor="rgba(232,237,242,0)",
        xaxis=dict(visible=False, range=[0,1]),
        yaxis=dict(visible=False, range=[0.15, 0.9]),
        height=140, margin=dict(l=10,r=10,t=24,b=0), showlegend=False,
    )
    st.plotly_chart(flow, use_container_width=True, config={"displayModeBar": False})

st.markdown("<hr/>", unsafe_allow_html=True)


# ─── ANALYZE BUTTON ───────────────────────────────────────────────────────────
bc, ic = st.columns([2, 5])
with bc:
    analyze = st.button("🛡  Analyze Transaction", use_container_width=True)
with ic:
    st.markdown("""
    <div style="color:#8fa0b0; font-size:0.78rem; font-weight:500;
                line-height:2; padding-top:0.5rem;">
      · Machine learning pipeline with 6 behavioral features<br>
      · Pattern matched against historical fraud signatures<br>
      · Result delivered in under 100ms
    </div>""", unsafe_allow_html=True)


# ─── RESULT ───────────────────────────────────────────────────────────────────
if analyze:
    if not model_loaded:
        st.error("Model file not found. Place fraud_detection_pipeline.pkl in the same directory.")
        st.stop()

    prog = st.progress(0)
    ph   = st.empty()
    for pct, msg in [(20,"Vectorizing features…"),(50,"Running inference…"),(80,"Computing risk score…"),(100,"Done")]:
        prog.progress(pct)
        ph.markdown(f"<div style='color:#8fa0b0;font-size:0.78rem;font-weight:500;'>{msg}</div>",
                    unsafe_allow_html=True)
        time.sleep(0.2)
    prog.empty(); ph.empty()

    input_data = pd.DataFrame([{
        "type": transaction_type, "amount": amount,
        "oldbalanceOrg": oldbalanceOrg, "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest, "newbalanceDest": newbalanceDest,
    }])

    prediction = model.predict(input_data)[0]
    try:
        proba    = model.predict_proba(input_data)[0][1]
        risk_pct = int(proba * 100)
    except Exception:
        risk_pct = 90 if prediction == 1 else 12

    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    # ── VERDICT CARD ──────────────────────────────────────────────────────
    if prediction == 1:
        vc, vbg, icon  = "#e07b7b", "#fdf2f2", "⚠"
        vtitle = "High Risk Transaction"
        vsub   = "This transaction matches known fraud patterns. Review recommended."
        inset_shadow = "inset 5px 5px 12px #d4b8b8, inset -5px -5px 12px #ffffff"
    else:
        vc, vbg, icon  = "#74b49b", "#f0f7f4", "✓"
        vtitle = "Transaction Cleared"
        vsub   = "No suspicious patterns detected. Transaction appears legitimate."
        inset_shadow = "inset 5px 5px 12px #b8cec6, inset -5px -5px 12px #ffffff"

    st.markdown(f"""
    <div class="soft-appear" style="background:{vbg}; border-radius:24px; padding:2rem 2.5rem;
                box-shadow:{inset_shadow}; margin-bottom:1.8rem;
                display:flex; align-items:center; gap:1.5rem;">
      <!-- icon bubble -->
      <div style="width:68px; height:68px; flex-shrink:0; border-radius:20px;
                  background:var(--bg); display:flex; align-items:center;
                  justify-content:center; box-shadow:6px 6px 14px #b8c2cc,-6px -6px 14px #ffffff;
                  font-size:1.8rem;">
        {icon}
      </div>
      <div>
        <div style="font-family:'Nunito',sans-serif; font-size:1.5rem; font-weight:800;
                    color:{vc}; margin-bottom:0.3rem;">{vtitle}</div>
        <div style="color:#8fa0b0; font-size:0.82rem; font-weight:500; line-height:1.5;">
          {vsub}
        </div>
      </div>
      <div style="margin-left:auto; text-align:center; flex-shrink:0;">
        <div style="font-family:'Nunito',sans-serif; font-size:2.8rem; font-weight:800;
                    color:{vc}; line-height:1;">{risk_pct}%</div>
        <div style="color:#8fa0b0; font-size:0.65rem; font-weight:600;
                    letter-spacing:1.5px; text-transform:uppercase;">Risk Score</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── GAUGE + BAR ───────────────────────────────────────────────────────
    left, right = st.columns([1, 2])

    with left:
        gc = "#e07b7b" if prediction == 1 else "#74b49b"
        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_pct,
            title={"text":"Risk Level","font":{"family":"Nunito","size":13,"color":"#8fa0b0"}},
            number={"suffix":"%","font":{"family":"Nunito","size":36,"color":gc}},
            gauge={
                "axis":{"range":[0,100],"tickcolor":"#d4dce6",
                        "tickfont":{"family":"DM Sans","size":10,"color":"#8fa0b0"}},
                "bar":{"color":gc,"thickness":0.2},
                "bgcolor":"#e8edf2","borderwidth":0,
                "steps":[
                    {"range":[0, 30],"color":"#f0f7f4"},
                    {"range":[30,65],"color":"#fdf8ee"},
                    {"range":[65,100],"color":"#fdf2f2"},
                ],
                "threshold":{"line":{"color":gc,"width":3},"thickness":0.75,"value":risk_pct}
            }
        ))
        gauge.update_layout(
            paper_bgcolor="rgba(232,237,242,0.0)", font_color="#4a5568",
            height=260, margin=dict(l=20,r=20,t=40,b=10)
        )
        st.plotly_chart(gauge, use_container_width=True, config={"displayModeBar":False})

    with right:
        feats = {
            "TX Amount":       amount,
            "Sender Old Bal":  oldbalanceOrg,
            "Sender New Bal":  newbalanceOrig,
            "Recv Old Bal":    oldbalanceDest,
            "Recv New Bal":    newbalanceDest,
            "Debit Delta":     abs(oldbalanceOrg - newbalanceOrig),
        }
        mx    = max(feats.values()) or 1
        norm  = {k: v/mx*100 for k,v in feats.items()}
        bcols = ["#e07b7b" if v>80 else "#e8b86d" if v>50 else "#7c9fce" for v in norm.values()]

        bar = go.Figure(go.Bar(
            x=list(norm.values()), y=list(norm.keys()),
            orientation="h",
            marker=dict(color=bcols, line=dict(width=0), opacity=0.85),
            text=[f"₹{v:,.0f}" for v in feats.values()],
            textposition="inside",
            textfont=dict(family="DM Mono", size=10, color="#ffffff"),
        ))
        bar.update_layout(
            paper_bgcolor="rgba(232,237,242,0)", plot_bgcolor="rgba(232,237,242,0)",
            xaxis=dict(showgrid=False, zeroline=False, visible=False, range=[0,118]),
            yaxis=dict(showgrid=False, zeroline=False,
                       tickfont=dict(family="DM Sans",size=11,color="#8fa0b0")),
            height=260, margin=dict(l=0,r=10,t=10,b=10), showlegend=False,
        )
        st.plotly_chart(bar, use_container_width=True, config={"displayModeBar":False})

    # ── SIGNAL CARDS ─────────────────────────────────────────────────────
    st.markdown("""
    <div style="font-family:'DM Sans',sans-serif; font-size:0.7rem; font-weight:600;
                color:#8fa0b0; letter-spacing:1.5px; text-transform:uppercase;
                margin:0.8rem 0 0.7rem;">
      Anomaly Signals
    </div>""", unsafe_allow_html=True)

    def sig_card(icon, label, value, flag, note):
        col = "#e07b7b" if flag else "#74b49b"
        bg  = "#fdf2f2" if flag else "#f0f7f4"
        shadow = "inset 4px 4px 9px #d4b8b8, inset -4px -4px 9px #ffffff" if flag \
            else "inset 4px 4px 9px #b8cec6, inset -4px -4px 9px #ffffff"
        badge_bg  = "#fce8e8" if flag else "#e0f2ec"
        badge_txt = "Anomaly" if flag else "Normal"
        return f"""
        <div style="background:{bg}; border-radius:20px; padding:1.1rem 1.2rem;
                    box-shadow:{shadow};">
          <div style="font-size:1.4rem; margin-bottom:0.5rem;">{icon}</div>
          <div style="color:#8fa0b0; font-size:0.63rem; font-weight:600;
                      letter-spacing:1.2px; text-transform:uppercase; margin-bottom:4px;">{label}</div>
          <div style="color:{col}; font-family:'Nunito',sans-serif;
                      font-size:1.1rem; font-weight:800; margin-bottom:6px;">{value}</div>
          <span style="background:{badge_bg}; color:{col}; font-size:0.62rem;
                       font-weight:700; letter-spacing:1px; padding:3px 10px;
                       border-radius:20px; text-transform:uppercase;">{badge_txt}</span>
          <div style="color:#8fa0b0; font-size:0.68rem; margin-top:6px;">{note}</div>
        </div>"""

    sig1 = abs((oldbalanceOrg - newbalanceOrig) - amount) > 1
    sig2 = newbalanceDest == 0 and amount > 0
    sig3 = transaction_type == "CASH_OUT" and amount > oldbalanceOrg * 0.8
    sig4 = amount > 50000

    s1, s2, s3, s4 = st.columns(4)
    with s1: st.markdown(sig_card("⚖️","Balance Check",  "Fail" if sig1 else "Pass", sig1, "Debit doesn't match amount"),  unsafe_allow_html=True)
    with s2: st.markdown(sig_card("🔵","Zero Dest Bal",  "Yes"  if sig2 else "No",   sig2, "Receiver balance wiped"),       unsafe_allow_html=True)
    with s3: st.markdown(sig_card("📤","High Cash-Out",  "Yes"  if sig3 else "No",   sig3, "Over 80% of sender balance"),    unsafe_allow_html=True)
    with s4: st.markdown(sig_card("💰","Large Amount",   "Yes"  if sig4 else "No",   sig4, "Transaction exceeds ₹50,000"),   unsafe_allow_html=True)

    # ── RAW DATA ──────────────────────────────────────────────────────────
    with st.expander("  View Raw Transaction Data"):
        st.dataframe(input_data.style.set_properties(**{
            "background-color": "#e8edf2",
            "color": "#4a5568",
            "font-family": "DM Mono, monospace",
            "font-size": "13px",
        }), use_container_width=True)

    # ── FOOTER ────────────────────────────────────────────────────────────
    st.markdown(f"""
    <div style="font-family:'DM Sans',sans-serif; color:#b0bec8; font-size:0.68rem;
                font-weight:500; text-align:right; padding-top:1rem;
                border-top:1px solid #d4dce6; margin-top:1.2rem; letter-spacing:0.5px;">
      Transaction ID: TXN-{random.randint(100000,999999)}  ·
      {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  ·  SoftShield AI Engine
    </div>""", unsafe_allow_html=True)