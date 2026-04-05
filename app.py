import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

st.set_page_config(
    page_title="Retail Customer Intelligence Hub",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    df = pd.read_csv("Mall_Customers.csv")

    rename_map = {}
    if "Genre" in df.columns:
        rename_map["Genre"] = "Gender"
    if "customerID" in df.columns:
        rename_map["customerID"] = "CustomerID"
    if "Annual Income" in df.columns:
        rename_map["Annual Income"] = "Annual Income (k$)"
    if "Spending Score" in df.columns:
        rename_map["Spending Score"] = "Spending Score (1-100)"

    df = df.rename(columns=rename_map)
    return df

data = load_data()

required_cols = ["CustomerID", "Age", "Annual Income (k$)", "Spending Score (1-100)"]
missing_cols = [col for col in required_cols if col not in data.columns]

if missing_cols:
    st.error(f"Dataset is missing required columns: {missing_cols}")
    st.stop()

has_gender = "Gender" in data.columns


X = data[["Annual Income (k$)", "Spending Score (1-100)"]]

kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
data["Cluster"] = kmeans.fit_predict(X)

cluster_labels = {}
cluster_desc = {}
cluster_action = {}

for i, center in enumerate(kmeans.cluster_centers_):
    income, score = center[0], center[1]

    if income > 70 and score > 60:
        cluster_labels[i] = "Premium Customers"
        cluster_desc[i] = "These customers have high income and high spending behavior. They are the most valuable customer group for the business."
        cluster_action[i] = "Provide VIP rewards, exclusive launches, premium collections, and personalized customer engagement."

    elif income > 70 and score <= 60:
        cluster_labels[i] = "Careful Customers"
        cluster_desc[i] = "These customers have strong purchasing capacity but they spend carefully. They need more convincing and premium engagement."
        cluster_action[i] = "Use personalized communication, trust-based promotions, premium awareness campaigns, and loyalty building strategies."

    elif income <= 40 and score <= 40:
        cluster_labels[i] = "Budget Customers"
        cluster_desc[i] = "These customers have lower income and lower spending activity. They are more price-sensitive."
        cluster_action[i] = "Offer discounts, affordable bundles, value packs, cashback campaigns, and seasonal price offers."

    elif score > 60:
        cluster_labels[i] = "High Potential Customers"
        cluster_desc[i] = "These customers show strong spending interest and can become loyal long-term customers."
        cluster_action[i] = "Use retention campaigns, smart recommendations, app notifications, and attractive membership offers."

    else:
        cluster_labels[i] = "Standard Customers"
        cluster_desc[i] = "These customers show balanced income and moderate spending patterns. They represent the stable middle customer base."
        cluster_action[i] = "Keep them engaged through regular promotions, festive campaigns, combo offers, and loyalty touchpoints."

data["Segment"] = data["Cluster"].map(cluster_labels)

st.markdown("""
<style>
/* Main app background */
.stApp {
    background: linear-gradient(135deg, #061224 0%, #081a33 45%, #0a2242 100%);
    color: #ffffff;
}

/* Main container */
.block-container {
    padding-top: 1.2rem;
    padding-bottom: 2rem;
    max-width: 1320px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #040d1c 0%, #081427 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1rem;
}

/* Brand card */
.brand-card {
    padding: 20px;
    border-radius: 22px;
    background: linear-gradient(135deg, rgba(29, 78, 216, 0.35), rgba(59, 130, 246, 0.22));
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 10px 30px rgba(0,0,0,0.28);
    margin-bottom: 18px;
}

.brand-title {
    font-size: 1.35rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 8px;
}

.brand-text {
    color: #dbeafe;
    font-size: 0.98rem;
    line-height: 1.6;
}

/* Hero */
.hero {
    padding: 28px;
    border-radius: 24px;
    background: linear-gradient(135deg, rgba(0, 102, 255, 0.35), rgba(0, 170, 255, 0.18), rgba(37, 99, 235, 0.24));
    border: 1px solid rgba(96,165,250,0.18);
    box-shadow: 0 12px 35px rgba(0,0,0,0.30);
    margin-bottom: 22px;
}

.hero-title {
    font-size: 2.25rem;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 8px;
}

.hero-sub {
    font-size: 1rem;
    color: #dbeafe;
    line-height: 1.7;
}

/* Cards */
.metric-card {
    background: linear-gradient(135deg, rgba(10, 35, 66, 0.95), rgba(8, 57, 110, 0.95));
    border: 1px solid rgba(96,165,250,0.12);
    box-shadow: 0 8px 22px rgba(0,0,0,0.24);
    border-radius: 20px;
    padding: 20px;
}

.metric-label {
    color: #bfdbfe;
    font-size: 0.92rem;
    margin-bottom: 8px;
}

.metric-value {
    color: #ffffff;
    font-size: 1.9rem;
    font-weight: 700;
}

.glass-card {
    background: linear-gradient(135deg, rgba(8, 39, 77, 0.96), rgba(0, 74, 173, 0.92));
    border: 1px solid rgba(96,165,250,0.12);
    box-shadow: 0 8px 22px rgba(0,0,0,0.24);
    border-radius: 22px;
    padding: 20px;
    margin-bottom: 16px;
    color: #ffffff;
}

.result-card {
    background: linear-gradient(135deg, rgba(0, 120, 255, 0.35), rgba(0, 191, 255, 0.22));
    border: 1px solid rgba(125,211,252,0.18);
    border-radius: 22px;
    padding: 22px;
    margin-top: 18px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.24);
}

/* Headings */
.section-title {
    font-size: 1.12rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 10px;
}

.muted {
    color: #dbeafe;
    font-size: 0.95rem;
    line-height: 1.6;
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 14px;
    height: 3em;
    border: none;
    font-weight: 600;
    background: linear-gradient(135deg, #2563eb, #00aaff);
    color: white;
}

/* Inputs */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    border-radius: 14px !important;
    background-color: rgba(255,255,255,0.02) !important;
}

/* Metric widget */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, rgba(10, 35, 66, 0.95), rgba(8, 57, 110, 0.95));
    border: 1px solid rgba(96,165,250,0.12);
    padding: 16px;
    border-radius: 18px;
}

/* Labels and text */
label, .stSelectbox label, .stSlider label {
    color: #ffffff !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 16px;
    overflow: hidden;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div class="brand-card">
        <div class="brand-title">Retail Customer Intelligence Hub</div>
            </div>
    """, unsafe_allow_html=True)

    st.markdown("### Navigation")
    page = st.selectbox(
        "Choose Dashboard Section",
        [
            "Executive Overview",
            "Customer Profiling",
            "Segment Intelligence",
            "Strategy Insights"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("### System Status")
    st.success("Dataset Connected")
    st.success("K-Means Model Active")
    st.info("5 Segments Generated")

    st.markdown("---")
    st.markdown("### Active Dataset")
    st.caption(f"Total records: {len(data)}")

def page_header(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <div class="hero-title">{title}</div>
        <div class="hero-sub">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

if page == "Executive Overview":
    page_header(
        "Executive Overview",
        "This dashboard groups customers based on annual income and spending behavior using K-Means clustering, helping businesses understand customer patterns and design better marketing strategies."
    )

    a, b, c, d = st.columns(4)

    with a:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Customers</div>
            <div class="metric-value">{len(data)}</div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Average Age</div>
            <div class="metric-value">{data['Age'].mean():.1f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Average Income</div>
            <div class="metric-value">{data['Annual Income (k$)'].mean():.1f}k$</div>
        </div>
        """, unsafe_allow_html=True)

    with d:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Average Spending Score</div>
            <div class="metric-value">{data['Spending Score (1-100)'].mean():.1f}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.15, 1])

    with left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Customer Segment Distribution</div>', unsafe_allow_html=True)

        segment_counts = data["Segment"].value_counts()

        fig1, ax1 = plt.subplots(figsize=(8, 4.5))
        ax1.bar(segment_counts.index, segment_counts.values)
        ax1.set_xlabel("Customer Segments")
        ax1.set_ylabel("Number of Customers")
        plt.xticks(rotation=20)
        st.pyplot(fig1, use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Dataset Preview</div>', unsafe_allow_html=True)
        preview_cols = ["CustomerID", "Age", "Annual Income (k$)", "Spending Score (1-100)", "Segment"]
        if has_gender:
            preview_cols.insert(1, "Gender")
        st.dataframe(data[preview_cols].head(10), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Income vs Spending Pattern</div>', unsafe_allow_html=True)

    fig2, ax2 = plt.subplots(figsize=(10, 5.5))
    for seg in data["Segment"].unique():
        subset = data[data["Segment"] == seg]
        ax2.scatter(
            subset["Annual Income (k$)"],
            subset["Spending Score (1-100)"],
            label=seg,
            alpha=0.7
        )

    ax2.scatter(
        kmeans.cluster_centers_[:, 0],
        kmeans.cluster_centers_[:, 1],
        marker="X",
        s=260,
        label="Cluster Centers"
    )
    ax2.set_xlabel("Annual Income (k$)")
    ax2.set_ylabel("Spending Score (1-100)")
    ax2.legend()
    st.pyplot(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "Customer Profiling":
    page_header(
        "Customer Profiling",
        "Enter customer details to analyze where a customer fits within existing retail behavior groups and what business strategy best suits that segment."
    )

    box1, box2 = st.columns([1, 1])

    with box1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Customer Input</div>', unsafe_allow_html=True)

        customer_name = st.text_input("Customer Name", placeholder="Enter customer name")
        age = st.slider("Age", 18, 70, 30)

        if has_gender:
            gender = st.selectbox("Gender", ["Male", "Female"])
        else:
            gender = "Not Available"

        income = st.slider("Annual Income (k$)", 10, 150, 60)
        score = st.slider("Spending Score (1-100)", 1, 100, 50)

        st.caption("This prediction is based on K-Means clustering using annual income and spending score.")
        analyze_btn = st.button("Generate Customer Profile")
        st.markdown('</div>', unsafe_allow_html=True)

    with box2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">About this Analysis</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="muted">
        The system compares the entered customer profile with existing shopping behavior patterns
        in the mall dataset and places the customer into the most suitable segment.
        This helps businesses understand how that customer should be approached through
        offers, promotions, or premium strategies.
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if analyze_btn:
        predicted_cluster = int(kmeans.predict([[income, score]])[0])
        segment = cluster_labels[predicted_cluster]
        description = cluster_desc[predicted_cluster]
        action = cluster_action[predicted_cluster]

        st.markdown(f"""
        <div class="result-card">
            <h2 style="color:white; margin-bottom:10px;">Segment Identified: {segment}</h2>
            <p style="color:#eaf4ff;"><strong>Customer Name:</strong> {customer_name if customer_name else "Not Provided"}</p>
            <p style="color:#eaf4ff;"><strong>Age:</strong> {age}</p>
            <p style="color:#eaf4ff;"><strong>Gender:</strong> {gender}</p>
            <p style="color:#eaf4ff;"><strong>Annual Income:</strong> {income}k$</p>
            <p style="color:#eaf4ff;"><strong>Spending Score:</strong> {score}</p>
            <p style="color:#eaf4ff;"><strong>Segment Meaning:</strong> {description}</p>
            <p style="color:#eaf4ff;"><strong>Recommended Business Action:</strong> {action}</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Customer Position on Segment Map</div>', unsafe_allow_html=True)

        fig3, ax3 = plt.subplots(figsize=(10, 5.5))
        for seg in data["Segment"].unique():
            subset = data[data["Segment"] == seg]
            ax3.scatter(
                subset["Annual Income (k$)"],
                subset["Spending Score (1-100)"],
                label=seg,
                alpha=0.45
            )

        ax3.scatter([income], [score], marker="D", s=180, label="Selected Customer")
        ax3.scatter(
            kmeans.cluster_centers_[:, 0],
            kmeans.cluster_centers_[:, 1],
            marker="X",
            s=260,
            label="Cluster Centers"
        )
        ax3.set_xlabel("Annual Income (k$)")
        ax3.set_ylabel("Spending Score (1-100)")
        ax3.legend()
        st.pyplot(fig3, use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

elif page == "Segment Intelligence":
    page_header(
        "Segment Intelligence",
        "Explore each customer group in detail, inspect records, and understand the behavior of each cluster from a business perspective."
    )

    selected_segment = st.selectbox("Select Customer Segment", sorted(data["Segment"].unique()))
    filtered = data[data["Segment"] == selected_segment]
    sample_cluster = filtered["Cluster"].iloc[0]

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Customers in Segment", len(filtered))
    with m2:
        st.metric("Average Income", f"{filtered['Annual Income (k$)'].mean():.1f}k$")
    with m3:
        st.metric("Average Spending Score", f"{filtered['Spending Score (1-100)'].mean():.1f}")

    x, y = st.columns(2)
    with x:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Segment Description</div>', unsafe_allow_html=True)
        st.write(cluster_desc[sample_cluster])
        st.markdown('</div>', unsafe_allow_html=True)

    with y:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Business Approach</div>', unsafe_allow_html=True)
        st.write(cluster_action[sample_cluster])
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Segment Customer Records</div>', unsafe_allow_html=True)

    table_cols = ["CustomerID", "Age", "Annual Income (k$)", "Spending Score (1-100)", "Segment"]
    if has_gender:
        table_cols.insert(1, "Gender")

    st.dataframe(filtered[table_cols], use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "Strategy Insights":
    page_header(
        "Strategy Insights",
        "Transform the segmentation output into practical business actions for retention, targeted marketing, customer engagement, and revenue growth."
    )

    for seg in sorted(data["Segment"].unique()):
        seg_data = data[data["Segment"] == seg]
        cluster_id = seg_data["Cluster"].iloc[0]

        st.markdown(f"""
        <div class="glass-card">
            <h3 style="color:white; margin-bottom:8px;">{seg}</h3>
            <p style="color:#eaf4ff;"><strong>Total Customers:</strong> {len(seg_data)}</p>
            <p style="color:#eaf4ff;"><strong>Average Income:</strong> {seg_data['Annual Income (k$)'].mean():.1f}k$</p>
            <p style="color:#eaf4ff;"><strong>Average Spending Score:</strong> {seg_data['Spending Score (1-100)'].mean():.1f}</p>
            <p style="color:#eaf4ff;"><strong>Segment Meaning:</strong> {cluster_desc[cluster_id]}</p>
            <p style="color:#eaf4ff;"><strong>Recommended Strategy:</strong> {cluster_action[cluster_id]}</p>
        </div>
        """, unsafe_allow_html=True)
