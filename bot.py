import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from PIL import Image

# --- PAGE SETUP ---
st.set_page_config(page_title="Student AI Companion", layout="wide")

# API Setup (Arcee AI Trinity Integration)
API_URL = "YOUR_ARCEE_AI_TRINITY_ENDPOINT"
HEADERS = {"Authorization": "Bearer YOUR_API_KEY"}

def query_trinity(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.json()

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("📚 Student Hub")
menu = st.sidebar.radio("Features", ["🤖 AI Helper", "📝 AI Test Generator", "📊 AI Analyser"])

# --- 1. AI HELPER (Doubt Solving + Image Support) ---
if menu == "🤖 AI Helper":
    st.header("Trinity AI Helper")
    st.write("Apne doubts poocho ya notes ki photo upload karo!")
    
    uploaded_file = st.file_uploader("Upload Image (Optional)", type=["jpg", "png", "pdf"])
    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Uploaded Document", width=300)

    user_query = st.text_area("Yahan apna sawaal likho:")
    if st.button("Solve Doubt"):
        with st.spinner("Trinity AI soch raha hai..."):
            # Mock AI call (Aapka API logic yahan aayega)
            result = "Trinity AI: Question ka solution yahan aayega..."
            st.success(result)

# --- 2. AI TEST GENERATOR ---
elif menu == "📝 AI Test Generator":
    st.header("Instant Mock Test Generator")
    topic = st.text_input("Topic likho (e.g. Photosynthesis, Trigonometry):")
    level = st.selectbox("Level", ["Easy", "Medium", "Hard"])
    
    if st.button("Generate Test"):
        st.info(f"Trinity AI {topic} par test bana raha hai...")
        # Database logic for randomizing questions
        st.markdown("""
        **Q1:** What is the formula of Force?
        - A) F=ma
        - B) F=mv
        - C) F=m/a
        """)

# --- 3. AI ANALYSER (Progress Tracking) ---
elif menu == "📊 AI Analyser":
    st.header("AI Study Performance Analyser")
    
    # 
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Subject-wise Mastery")
        data = pd.DataFrame({
            'Subject': ['Maths', 'Physics', 'History', 'Biology'],
            'Score': [85, 70, 95, 60]
        })
        fig = px.bar(data, x='Subject', y='Score', color='Score')
        st.plotly_chart(fig)
        
    with col2:
        st.subheader("Daily Study Hours")
        # 
        st.write("Aapki concentration subah 10 baje sabse zyada hoti hai! 🚀")