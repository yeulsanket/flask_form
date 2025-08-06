from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/", methods = ["GET","POST"])
def hello_world():
    if request.method =="POST":
        print(request.form)
        name = request.form["email"]
        password =request.form["password"]
        
    return render_template("index.html")


app.run(debug = True)