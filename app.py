from flask import Flask,render_template,request,session,redirect,url_for
app=Flask(__name__)
app.secret_key="siddu@481"

@app.route('/')
def home_page():
    return render_template('home.html')
accounts={
    1234:1234,
    1235:1235,
    1236:1236
}
amounts={
    1234:1000,
    1235:2000,
    1236:4000
}


@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        username=int(request.form['username']) #get form data into app
        password=int(request.form['password']) #get form data
        session['username']=username  #storing username in session component
        #data validation
        if username in accounts:
            if accounts[username]==password:
                return render_template("dashboard.html")
            else:
                return render_template("login.html",msg="Incorrect Credentials")
        else:
            return render_template("login.html",msg="Account not Found")

    return render_template('/login.html')

@app.route('/dashboard')
def dashboard():
    return render_template("/dashboard.html")

@app.route('/balance')
def balance():
    if 'username' not in session:
        return redirect(url_for('login'))
    account=session['username'] #get account no from session
    return render_template('balance.html',amount=amounts[account])

@app.route('/withdraw',methods=['GET','POST'])
def withdraw():
    if 'username' not in session:
        return redirect(url_for('login'))
    if request.method=='POST':
        account=session['username']
        withdraw_amount=int(request.form['amount'])
        curr_amount=amounts[account]
        if curr_amount>=withdraw_amount:
            amounts[account]-=withdraw_amount
            return render_template("withdraw.html",\
                                msg=f"Flash MSG:{withdraw_amount} successful and current balance is {curr_amount-withdraw_amount} "  )
        else:
            return render_template("withdraw.html",\
                                   msg=f"Flash MSG:Insufficient Funds")

    return render_template("withdraw.html")

@app.route('/deposit',methods=['GET','POST'])
def deposit():
    if 'username' not in session:
        return redirect(url_for('login'))
    if request.method=='POST':
        account=session['username']
        deposit_amount=int(request.form['amount'])
    
        amounts[account]+=deposit_amount
        return render_template("deposit.html",\
                                msg=f"Flash MSG:{deposit_amount} successful and current balance is {amounts[account]} "  )
        

    return render_template("deposit.html")



@app.route('/transfer', methods=['GET', 'POST'])
def transfer():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        account = session['username']
        receiveraccount = int(request.form['receiveraccount'])
        transfer_amount = int(request.form['amount'])
        curr_amount=amounts[account]

        if receiveraccount in amounts:
            if curr_amount>=transfer_amount:
                amounts[account]-=transfer_amount
                amounts[receiveraccount]+=transfer_amount
                return render_template("transfer.html",\
                                       msg=f"Flash MSG: {transfer_amount} trensfer successful and current balance is {curr_amount-transfer_amount}")
            else:
                return render_template("transfer.html",\
                                       msg=f"Flash MSG: Insufficient funds")
        else:
            return render_template('transfer.html',\
                                   msg=f"Flash Msg: Receiver account not found")
    return render_template("/transfer.html")
    

@app.route('/ministatement')
def ministatement():
    return "under development"


@app.route('/logout')
def logout():
    session.pop('username')
    return render_template('login.html')


#main
if __name__=='__main__':
    app.run(debug=True,port=5003)
