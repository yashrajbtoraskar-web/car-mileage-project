from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        hp = float(request.form["hp"])
        wt = float(request.form["wt"])
        disp = float(request.form["disp"])

        # Dummy prediction (baad me model add karenge)
        result = round((hp + wt + disp) / 100, 2)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)