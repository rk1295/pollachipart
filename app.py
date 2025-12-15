import streamlit as st
import pandas as pd

# -----------------------------------
# PAGE CONFIG (MOBILE FRIENDLY)
# -----------------------------------
st.set_page_config(
    page_title="2002 Voter Search",
    layout="wide"
)

# Mobile CSS
st.markdown("""
<style>
.block-container {
    padding-top: 0.8rem;
    padding-left: 0.4rem;
    padding-right: 0.4rem;
}
input {
    font-size: 1.15rem !important;
}
button {
    width: 100%;
    font-size: 1.15rem !important;
    padding: 0.6rem !important;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# TITLE
# -----------------------------------
st.title("🗳️ 2002 வாக்காளர் தேடல்")
st.caption("Old AC No & Old Part No மூலம் தேடுங்கள்")

# -----------------------------------
# LOAD DATA
# -----------------------------------
@st.cache_data(show_spinner=True)
def load_data():
    df = pd.read_excel("old_data.xlsx")

    df["2002 AC No"] = df["2002 AC No"].astype(str).str.strip()
    df["2002 Part No"] = df["2002 Part No"].astype(str).str.strip()
    df["FM_NAME_V2"] = df["FM_NAME_V2"].astype(str).str.strip()

    return df

df = load_data()

# -----------------------------------
# INPUTS (STACKED – MOBILE)
# -----------------------------------
st.markdown("### 📝 விவரங்களை உள்ளிடவும்")

old_ac = st.text_input("📌 பழைய சட்டமன்ற எண் (2002 AC No)", placeholder="உதா: 123")
old_part = st.text_input("📌 பழைய பகுதி எண் (2002 Part No)", placeholder="உதா: 45")

# -----------------------------------
# SEARCH
# -----------------------------------
if st.button("🔍 தேடு (Search)"):

    results = df.copy()

    if old_ac.strip():
        results = results[results["2002 AC No"] == old_ac.strip()]

    if old_part.strip():
        results = results[results["2002 Part No"] == old_part.strip()]

    if results.empty:
        st.error("❌ பதிவுகள் கிடைக்கவில்லை")
        st.stop()

    # SORT BY FM NAME (ALPHABETICAL)
    results = results.sort_values("FM_NAME_V2")

    st.success(f"✔ {len(results)} பதிவு(கள்) கிடைத்தன")

    # SELECT & RENAME COLUMNS (SHORT LABELS)
    output = results[[
        "2002 Sl No",
        "FM_NAME_V2",
        "sex",
        "age",
        "RLN_TYPE",
        "RLN_FM_NM_V2",
        "IDCARD_NO"
    ]].rename(columns={
        "2002 Sl No": "SL No",
        "FM_NAME_V2": "Name",
        "sex": "Sex",
        "age": "Age",
        "RLN_TYPE": "Rel",
        "RLN_FM_NM_V2": "Relation Name",
        "IDCARD_NO": "ID Card No"
    })

    # DISPLAY
    st.dataframe(
        output,
        use_container_width=True,
        hide_index=True
    )
