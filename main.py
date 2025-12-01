import streamlit as st
import json
import os

# --------------------------
# إعدادات عامة – الخط + التصميم العام
# --------------------------
st.set_page_config(page_title="Time Organizer", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif !important;
}

.task-card {
    background: linear-gradient(135deg, #FF9A9E, #FAD0C4);
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.18);
    margin-bottom: 22px;
    transition: 0.2s;
    border: 2px solid #ffffff55;
}
.task-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 25px rgba(0,0,0,0.22);
}

.delete-btn {
    background-color: #ff4d4f;
    color: white;
    padding: 8px 14px;
    border-radius: 10px;
    border: none;
    cursor: pointer;
    margin-top: 10px;
}
.delete-btn:hover {
    background-color: #d9363e;
}

.add-btn {
    background-color: #4CAF50;
    color: white;
    padding: 13px;
    border-radius: 12px;
    border: none;
    cursor: pointer;
    font-size: 18px;
    margin-bottom: 20px;
}
.add-btn:hover {
    background-color: #3e9142;
}

.top-img {
    width: 230px;
    border-radius: 18px;
    margin-bottom: 15px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
}
</style>
""", unsafe_allow_html=True)

# --------------------------
# روابط الصور لكل صفحة
# --------------------------
page_images = {
    "morning": "https://i.postimg.cc/HkkxJCQx/1749593640934.jpg",
    "noon": "https://i.postimg.cc/431BWVYM/IMG-20250821-WA0012.jpg",
    "evening": "https://n.uguu.se/EORVyaOW.jpg",
    "night": "https://n.uguu.se/QTvTvOfL.jpg"
}

# --------------------------
# تحميل البيانات
# --------------------------
def load_data():
    if os.path.exists("data.json"):
        with open("data.json", "r", encoding="utf-8") as f:
            return json.load(f)
    return {"morning": [], "noon": [], "evening": [], "night": []}

def save_data():
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(st.session_state.tasks, f, ensure_ascii=False, indent=4)

# --------------------------
# عند تشغيل الموقع
# --------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = load_data()

pages = {
    "🌅 الصبح": "morning",
    "☀️ الظهر": "noon",
    "🌆 المسا": "evening",
    "🌙 الليل": "night"
}

choice = st.sidebar.radio("اختر الفترة:", list(pages.keys()))
page_id = pages[choice]

# --------------------------
# عرض صورة أعلى الصفحة
# --------------------------
st.image(page_images[page_id], use_column_width=False, width=250)

# --------------------------
# عناوين تحفيزية
# --------------------------
motivations = {
    "morning": "ابدأ صباحك بطاقة عالية! يومك يبدأ الآن 💛",
    "noon": "قوتك تكبر… استمر! ☀️",
    "evening": "الهدوء يساعدك على إنجاز المزيد 🌆",
    "night": "اختم يومك بإنجاز جميل 🌙"
}

st.title(choice)
st.markdown(f"### ⭐ {motivations[page_id]}")
st.write("")

# --------------------------
# زر إضافة بطاقة جديدة
# --------------------------
if st.button("➕ إضافة بطاقة جديدة"):
    st.session_state.tasks[page_id].append({
        "task": "",
        "hours": "",
        "note": "",
        "done": False
    })
    save_data()

# --------------------------
# عرض البطاقات
# --------------------------
delete_index = None

for i, card in enumerate(st.session_state.tasks[page_id]):

    st.markdown('<div class="task-card">', unsafe_allow_html=True)

    col1, col2 = st.columns([4, 1])

    with col1:
        task = st.text_input(f"اسم المهمة {i+1}", value=card["task"], key=f"task_{page_id}_{i}")
        hours = st.text_input(f"عدد الساعات {i+1}", value=card["hours"], key=f"hours_{page_id}_{i}")
        note = st.text_area(f"ملاحظة {i+1}", value=card["note"], key=f"note_{page_id}_{i}")

    with col2:
        done = st.checkbox("✓", value=card["done"], key=f"done_{page_id}_{i}")
        if done:
            st.markdown("<span style='color: green; font-size: 20px;'>✔️ منجز</span>", unsafe_allow_html=True)

        if st.button("❌ حذف", key=f"delete_{page_id}_{i}"):
            delete_index = i

    st.session_state.tasks[page_id][i] = {
        "task": task,
        "hours": hours,
        "note": note,
        "done": done
    }

    st.markdown("</div>", unsafe_allow_html=True)

# --------------------------
# الحذف بعد انتهاء الحلقة
# --------------------------
if delete_index is not None:
    st.session_state.tasks[page_id].pop(delete_index)
    save_data()

# حفظ دائم
save_data()
