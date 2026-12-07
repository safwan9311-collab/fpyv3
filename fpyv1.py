
# ---------------- FPY BAR CHART ----------------
trend = process_data.copy()

if interval == "Daily":
    trend["Period"] = trend["Production Date"]
    trend = trend.groupby("Period", as_index=False).agg(
        Input=("INQty", "sum"), Output=("OutQty", "sum")
    )
    trend["Period Label"] = trend["Period"].dt.strftime("%d-%b")

elif interval == "Weekly":
    trend["Period"] = trend["Production Date"].dt.to_period("W").dt.start_time
    trend = trend.groupby("Period", as_index=False).agg(
        Input=("INQty", "sum"), Output=("OutQty", "sum")
    )
    trend["Period Label"] = trend["Period"].dt.strftime("W%V")

else:
    trend["Period"] = trend["Production Date"].dt.to_period("M").dt.start_time
    trend = trend.groupby("Period", as_index=False).agg(
        Input=("INQty", "sum"), Output=("OutQty", "sum")
    )
    trend["Period Label"] = trend["Period"].dt.strftime("%b")

trend["FPY"] = np.where(
    trend["Input"] > 0,
    trend["Output"] / trend["Input"] * 100, 0
)

st.subheader(f"{process} FPY Trend")

fig_fpy = go.Figure()

# Blue bar
fig_fpy.add_trace(go.Bar(
    x=trend["Period Label"],
    y=trend["FPY"],
    name="FPY",
    marker=dict(
        color="#4472C4",
        line=dict(color="#244A86", width=0.8)
    ),
    text=[f"{v:.2f}%" for v in trend["FPY"]],
    textposition="outside",
    textfont=dict(
        size=12,
        color="#202020",
        family="Arial"
    ),
    cliponaxis=False,
    hovertemplate="<b>%{x}</b><br>FPY: %{y:.2f}%<extra></extra>"
))

# Orange target line
fig_fpy.add_hline(
    y=target_fpy,
    line=dict(
        color="#FF8C00",
        width=3
    ),
    annotation_text=f"TARGET: {target_fpy:.2f}%",
    annotation_position="top left",
    annotation_font=dict(
        size=13,
        color="#E87500"
    )
)

fig_fpy.update_layout(
    height=480,
    template="plotly_white",
    font=dict(
        family="Arial",
        size=12,
        color="#222222"
    ),
    yaxis=dict(
        title="FPY (%)",
        range=[90, 102],
        ticksuffix="%",
        dtick=2,
        tickfont=dict(size=12, color="#333333"),
        title_font=dict(size=14, color="#222222"),
        showgrid=True,
        gridcolor="#D5D5D5",
        gridwidth=1,
        zeroline=False
    ),
    xaxis=dict(
        title="Production Period",
        tickfont=dict(size=12, color="#333333"),
        title_font=dict(size=14, color="#222222"),
        showgrid=False,
        automargin=True
    ),
    showlegend=False,
    margin=dict(t=80, b=65, l=65, r=35),
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    bargap=0.20
)

st.plotly_chart(
    fig_fpy,
    use_container_width=True,
    config={
        "displaylogo": False,
        "toImageButtonOptions": {
            "format": "png",
            "filename": "DQ_FPY_Trend",
            "scale": 2
        }
    }
)
