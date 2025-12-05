import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import base64
from io import BytesIO
from dash import Dash, html
import dash_bootstrap_components as dbc

df = pd.read_csv("pesquisa_satisfacao.csv")

texto = " ".join(df["reclamacao"].dropna().astype(str))

wc = WordCloud(
    width=1000,
    height=500,
    background_color="#1e1e1e",
    colormap="viridis"
).generate(texto)

buffer = BytesIO()
plt.figure(figsize=(12, 6))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.savefig(buffer, format="png", bbox_inches='tight', pad_inches=0)
buffer.seek(0)
img_base64 = base64.b64encode(buffer.read()).decode("utf-8")

app = Dash(__name__, external_stylesheets=[dbc.themes.DARKLY])

custom_css = {
    "backgroundColor": "#121212",
    "padding": "20px",
    "minHeight": "100vh",
}

card_style = {
    "background": "linear-gradient(145deg, #1c1c1c, #111)",
    "borderRadius": "15px",
    "padding": "20px",
    "boxShadow": "0 8px 20px rgba(0,0,0,0.4)",
}

title_style = {
    "textAlign": "center",
    "marginBottom": "30px",
    "fontWeight": "bold",
    "fontSize": "42px",
    "color": "#E4E4E4",
    "textShadow": "0 0 12px rgba(0, 150, 255, 0.6)",
}

section_title_style = {
    "fontSize": "22px",
    "fontWeight": "bold",
    "color": "#00BFFF",
    "marginBottom": "10px",
}

app.layout = dbc.Container([

   
    html.H1("Dashboard — Pesquisa de Satisfação do Refeitório", style=title_style),

    dbc.Row([

        
        dbc.Col([
            dbc.Card([
                html.H3("Nuvem de Palavras das Reclamações", style=section_title_style),
                html.Img(
                    src="data:image/png;base64," + img_base64,
                    style={
                        "width": "100%",
                        "borderRadius": "15px",
                        "boxShadow": "0 0 25px rgba(0,255,255,0.2)",
                        "marginTop": "15px"
                    }
                )
            ], style=card_style)
        ], md=8),

        
        dbc.Col([
            dbc.Card([
                html.H3("Resumo Geral", style=section_title_style),
                html.P(f"● Total de registros: {len(df)}", style={"fontSize": "18px"}),
                html.P(f"● Nota média: {df['nota'].mean():.1f}", style={"fontSize": "18px"}),
                html.P(f"● Turnos incluídos: {', '.join(df['turno'].unique())}", style={"fontSize": "18px"}),
                html.P(f"● Cargos únicos: {len(df['cargo'].unique())}", style={"fontSize": "18px"}),
            ], style=card_style, className="mb-4"),

            dbc.Card([
                html.H3("Prévia dos Dados", style=section_title_style),
                html.Pre(
                    df.head().to_string(),
                    style={
                        "backgroundColor": "#1b1b1b",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "color": "#ccc",
                        "fontSize": "14px"
                    }
                )
            ], style=card_style)
        ], md=4)

    ], className="mt-4")

], fluid=True, style=custom_css)


if __name__ == "__main__":
    app.run(debug=True)
