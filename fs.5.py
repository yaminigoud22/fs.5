import streamlit as st
import sqlite3

# ----------------------------
# Database Connection
# ----------------------------
conn = sqlite3.connect("team.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS team_members(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    available INTEGER DEFAULT 0
)
""")

conn.commit()

# ----------------------------
# Insert Default Members
# ----------------------------
members = [
    "Alice",
    "Bob",
    "Charlie",
    "David",
    "Emma",
    "Sophia"
]

for member in members:
    cursor.execute(
        "INSERT OR IGNORE INTO team_members(name, available) VALUES(?,0)",
        (member,)
    )

conn.commit()

# ----------------------------
# Functions
# ----------------------------
def get_members():
    cursor.execute("SELECT * FROM team_members")
    return cursor.fetchall()


def update_status(member_id, status):
    cursor.execute(
        "UPDATE team_members SET available=? WHERE id=?",
        (int(status), member_id)
    )
    conn.commit()


# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(
    page_title="Team Availability Tracker",
    page_icon="👥",
    layout="centered"
)

st.title("👥 Team Availability Tracker")

st.write("Toggle each team member's availability.")

st.divider()

members = get_members()

available_count = 0

for member_id, name, available in members:

    col1, col2 = st.columns([3,1])

    with col1:
        st.subheader(name)

    with col2:
        status = st.toggle(
            "Available",
            value=bool(available),
            key=member_id
        )

        if status != bool(available):
            update_status(member_id, status)
            st.rerun()

    if status:
        st.success("🟢 Available")
        available_count += 1
    else:
        st.error("🔴 Not Available")

    st.divider()

# ----------------------------
# Dashboard Summary
# ----------------------------
st.subheader("📊 Team Summary")

total = len(members)
unavailable = total - available_count

col1, col2, col3 = st.columns(3)

col1.metric("👥 Total Members", total)
col2.metric("🟢 Available", available_count)
col3.metric("🔴 Unavailable", unavailable)
