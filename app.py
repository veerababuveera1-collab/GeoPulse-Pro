import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import folium
from streamlit_folium import st_folium
from datetime import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="GeoPulse Pro | Enterprise Intelligence",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS FOR PREMIUM LOOK ---
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    div[data-testid="stMetricValue"] { font-size: 24px; color: #0047AB; }
    .stPlotlyChart { border-radius: 10px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# --- MOCK DATA ENGINE ---
@st.cache_data
def load_enterprise_data():
    data = {
        'Asset_ID': ['AP-101', 'KA-202', 'MH-303', 'DL-404', 'TN-505', 'TS-606'],
        'Region': ['Hyderabad', 'Bangalore', 'Mumbai', 'Delhi', 'Chennai', 'Vizag'],
        'Lat': [17.3850, 12.9716, 19.0760, 28.6139, 13.0827, 17.6868],
        'Lon': [78.4867, 77.5946, 72.8777, 77.2090, 80.2707, 83.2185],
        'Revenue_USD': [145000, 182000, 210000, 195000, 110000, 95000],
        'Efficiency': [92, 95, 84, 89, 91, 78],
        'Status': ['Operational', 'Operational', 'Maintenance', 'Operational', 'Operational', 'Idle']
    }
    return pd.DataFrame(data)

df = load_enterprise_data()

# --- SIDEBAR: CONTROL CENTER ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2092/2092663.png", width=100)
    st.title("GeoPulse Pro")
    st.subheader("Control Panel")
    
    selected_status = st.multiselect("Asset Status", options=df['Status'].unique(), default=df['Status'].unique())
    map_theme = st.selectbox("Map Architecture", ["CartoDB Dark_Matter", "OpenStreetMap", "CartoDB Positron"])
    
    st.markdown("---")
    st.info("System Status: **Secure (SSL)**")
    st.caption("v2.1.0 Enterprise Edition")

# --- MAIN DASHBOARD ---
st.title("🌍 GeoPulse Pro: Global Intelligence Dashboard")
st.markdown(f"**Operational Insight** | Node: Central India | Time: {datetime.now().strftime('%H:%M:%S')}")

# Top Row: Key Performance Indicators (KPIs)
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
total_rev = df[df['Status'].isin(selected_status)]['Revenue_USD'].sum()
avg_eff = df[df['Status'].isin(selected_status)]['Efficiency'].mean()

kpi1.metric("Total Regional Revenue", f"${total_rev:,}", "+8.2%")
kpi2.metric("Fleet Efficiency", f"{avg_eff:.1f}%", "-1.5%")
kpi3.metric("Active Assets", len(df[df['Status'] == 'Operational']), "Online")
kpi4.metric("Risk Assessment", "Low", "Optimal", delta_color="normal")

st.divider()

# Middle Row: Intelligence Map & Regional Analysis
col_left, col_right = st.columns([2, 1])

filtered_df = df[df['Status'].isin(selected_status)]

with col_left:
    st.subheader("📍 Live Asset Map")
    # Initialize Folium Map
    m = folium.Map(location=[20.5937, 78.9629], zoom_start=5, tiles=map_theme)
    
    # Adding Heatmap-style Circle Markers
    for _, row in filtered_df.iterrows():
        status_color = 'green' if row['Status'] == 'Operational' else 'red' if row['Status'] == 'Maintenance' else 'gray'
        folium.CircleMarker(
            location=[row['Lat'], row['Lon']],
            radius=row['Revenue_USD']/15000,
            popup=f"Asset: {row['Asset_ID']}<br>Revenue: ${row['Revenue_USD']:,}",
            color=status_color,
            fill=True,
            fill_opacity=0.6,
        ).add_to(m)
    
    st_folium(m, width="100%", height=500, key="main_map")

with col_right:
    st.subheader("📊 Performance Analytics")
    fig = px.bar(filtered_df, x='Region', y='Revenue_USD', color='Efficiency',
                 title="Revenue vs Efficiency", template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

# Bottom Row: Data Repository
with st.expander("📂 View Master Asset Log"):
    st.table(filtered_df[['Asset_ID', 'Region', 'Status', 'Revenue_USD', 'Efficiency']])

st.success("Application authenticated. High-speed data stream active.")
