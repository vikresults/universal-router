import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from geopy.geocoders import ArcGIS
import urllib.parse

# 1. THE "UBER" THEME & MOBILE OVERRIDES
st.set_page_config(page_title="Universal Router", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
    <style>
    /* Dark Mode / Modern Aesthetic */
    .stApp { background-color: #000000; color: #FFFFFF; }
    .stButton > button { 
        width: 100%; border-radius: 25px; height: 50px; 
        background-color: #276EF1; color: white; border: none; font-weight: bold;
    }
    /* Hide Streamlit elements for a clean app feel */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# 2. GLOBAL SETTINGS (The Master Switches)
if 'phase' not in st.session_state:
    st.session_state.phase = "PLANNING" # Stages: PLANNING, DRIVING, REPORTING

# 3. GLOBAL SEARCH ENGINE
def get_coordinates(address, region="World"):
    try:
        res = ArcGIS().geocode(f"{address}, {region}")
        return res
    except:
        return None

# 4. TOP NAVIGATION (Phase Selector)
st.title("🌐 Universal Router")
current_phase = st.radio("Select Mode", ["Set Up Route", "Start Driving", "Daily Report"], horizontal=True)

# --- PHASE 1: PLANNING ---
if current_phase == "Set Up Route":
    st.subheader("Where are you heading today?")
    region = st.text_input("🌍 Set Your Country/Region", "USA")
    
    with st.expander("📍 Set Origin & Destination", expanded=True):
        start = st.text_input("Start Location", placeholder="e.g. 123 Main St or London Eye")
        end = st.text_input("Final Destination", placeholder="Where do you finish?")
        if st.button("Lock In Route"):
            st.session_state.start_node = start
            st.session_state.end_node = end
            st.success("Route Anchored!")

# --- PHASE 2: DRIVING (The Uber Experience) ---
elif current_phase == "Start Driving":
    col1, col2 = st.columns([1, 2])
    with col1:
        st.write("### Next Stop")
        # Imagine your Delivery Cards from Step 15 go here!
        st.info("Navigation cards will appear here.")
    with col2:
        # Full screen map
        m = folium.Map(location=[20, 0], zoom_start=2) # Starts with a global view
        st_folium(m, width="100%", height=500)

# --- PHASE 3: REPORTING ---
else:
    st.subheader("📊 Delivery Summary")
    st.write("Export your data for the office.")
