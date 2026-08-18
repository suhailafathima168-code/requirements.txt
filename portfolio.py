import streamlit as st
from streamlit_option_menu import option_menu
st.set_page_config( layout="wide")
with st.sidebar:
    data = option_menu(
        menu_title="My Portfolio",
        options=["My Details", "My Skills"]
    )
if data == "My Details":
    
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.title("Hi, I'm Suhaila Fathima")

        st.markdown("""
        <style>
        [data-testid="stImage"] img {
            border-radius: 50%;
            width: 220px;
            display: block;
            margin-left: auto;
            margin-right: auto;
        }
        </style>
        """, unsafe_allow_html=True)

        st.image("myphoto.jpg")

        st.markdown(
            "<h3 style='text-align:center;'>B.Tech Artificial Intelligence and Data Science</h3>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<p style='text-align:center;'>Mohamed Sathak Engineering College</p>",
            unsafe_allow_html=True
        )

        st.markdown("---")

    st.write("---")

    st.subheader("👩‍🎓 Personal Details")

    st.write("**Name:** Suhaila Fathima.A")
    st.write("**College:** Mohamed Sathak Engineering College")
    st.write("**Department:** B.Tech Artificial Intelligence and Data Science")
    st.write("**Batch:** 2024 - 2028")
    st.write("**Year & Semester:** III-Year, 5-Semester")
    st.write("**Date of Birth:** 28 / 06 / 2006")

    st.write("---")

    st.subheader("📞 Contact Details")

    st.write("**Email:** fathimasuhaila35@gmail.com")
    st.write("**Phone:** 89404 58139")
    st.write("**Address:** Ramanathapuram-623504")

       

elif data == "My Skills":
    st.title("🛠 Technical Skills")

    st.markdown("""
    <style>
    .skill-box {
        
        border: 1px solid #333;
        border-radius: 12px;
        padding: 20px;
        height: 220px;
        margin-bottom: 20px;
    }
    .skill-box h4 {
        margin-top: 0;
    }
    .skill-box ul {
        padding-left: 18px;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="skill-box">
        <h4>💻 Programming</h4>
        <ul>
        <li>Python</li>
        <li>SQL</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="skill-box">
        <h4>📊 Data Analysis & Visualization</h4>
        <ul>
        <li>Microsoft Excel</li>
        <li>Power BI</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="skill-box">
        <h4>🤖 Algorithms</h4>
        <ul>
        <li>Linear Regression</li>
        <li>Logistic Regression</li>
        <li>Decision Tree</li>
        <li>Random Forest</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="skill-box">
        <h4>🔧 Tools & Platforms</h4>
        <ul>
        <li>GitHub</li>
        <li>Orange Tool</li>
        <li>Streamlit</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)