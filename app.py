import streamlit as st
import random
import time

# (추가) 0. 웹 브라우저 탭 설정 (제목 및 아이콘 설정)
st.set_page_config(
    page_title="저녁 메뉴 추천기", 
    page_icon="🍔", 
    layout="centered"
)

# 1. 화면 제목 쓰기
st.title("🎲 오늘의 저녁 메뉴 뽑기 🍔")
st.write("결정 장애가 오셨나요? 아래 버튼을 눌러보세요!")

# 2. 메뉴 후보 리스트 (메뉴를 조금 더 추가해 보았습니다)
menu_list = ["삼겹살", "초밥", "국밥", "치킨", "마라탕", "파스타", "피자", "떡볶이", "햄버거"]

# 3. 버튼 만들기
# (개선) use_container_width=True를 추가하여 버튼을 가로로 길게, 누르기 편하게 만들었습니다.
if st.button("저녁 메뉴 추천받기! 👆", use_container_width=True):
    
    # 로딩 빙글빙글 도는 효과 (1초 대기)
    with st.spinner("맛있는 메뉴를 고르는 중... 🤔"):
        time.sleep(1) 
        chosen_menu = random.choice(menu_list)
        
    # 짜잔! 결과 보여주기
    st.success(f"오늘의 추천 메뉴는 **{chosen_menu}** 입니다! 🎉")
    
    # 화면에 축하 풍선 날리기 효과 🎈
    st.balloons()
