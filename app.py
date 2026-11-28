import os
import streamlit as st
import streamlit.components.v1 as components

# 1. 모바일 & 웹 전체화면 설정
st.set_page_config(
    page_title="네이버 지도 안심 보행 내비게이션",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. 스트림릿 기본 상단 바, 풋터 및 여백 완전 제거
st.markdown("""
<style>
    #MainMenu {visibility: hidden !important;}
    header {visibility: hidden !important;}
    footer {visibility: hidden !important;}
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        z-index: 999999 !important;
    }
</style>
""", unsafe_allow_html=True)

# 3. 네이버 지도 로드 (static 정식 URL 우선, 없을 시 직접 렌더링)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
static_html = os.path.join(CURRENT_DIR, "static", "naver_cctv_map.html")
root_html = os.path.join(CURRENT_DIR, "naver_cctv_map.html")

if os.path.exists(static_html):
    components.iframe("/app/static/naver_cctv_map.html", height=1000, scrolling=False)
elif os.path.exists(root_html):
    with open(root_html, "r", encoding="utf-8") as f:
        html_code = f.read()
    components.html(html_code, height=1000, scrolling=False)
else:
    st.error("⚠️ naver_cctv_map.html 파일이 없습니다. GitHub 저장소에 파일을 함께 업로드해 주세요!")
