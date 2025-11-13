from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

# Данные о событиях клуба
EVENTS = {
    "techno-night": {
        "title": "Techno Night",
        "desc": "Жёсткий техно-сет от лучших диджеев Insomnia.",
    },
    "rnb-party": {
        "title": "RNB Party",
        "desc": "RNB атмосфера, хиты 2000-х и свежие треки.",
    },
    "ladies-night": {
        "title": "Ladies Night",
        "desc": "Вход для девушек бесплатный до 01:00. Подарки столикам!",
    },
}


@app.route("/")
def home_redirect():
    return redirect(url_for("events_page"))


@app.route("/events")
def events_page():
    return render_template("home.html", events=EVENTS)


@app.route("/event/<event_id>")
def event(event_id):
    return render_template("event.html", event=EVENTS[event_id])


@app.route("/gallery")
def gallery():
    return render_template("gallery.html")


@app.route("/booking")
def booking():
    return render_template("booking.html")


if __name__ == "__main__":
    app.run(debug=True)
