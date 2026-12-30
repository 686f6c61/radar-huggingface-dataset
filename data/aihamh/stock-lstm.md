# aihamh/stock-lstm

## Resumen

Stock LSTM es un modelo de series temporales publicado por el usuario aihamh en Hugging Face, disenado para predecir el retorno del dia siguiente (cierre a cierre) de acciones de grandes empresas estadounidenses. Se trata de una red neuronal recurrente pequena (209.537 parametros) entrenada con datos diarios de 26 companias del Dow Jones Industrial Average entre 2000 y 2009, con validacion en 2010-2012 y un unico test fijo en 2013-2018. El modelo recibe 20 dias de cotizacion (open, high, low, close y volumen) para producir un unico valor escalar: el retorno esperado del dia siguiente.

La relevancia de este modelo no reside en su rendimiento, sino en su enfoque metodologico: el autor documenta de forma transparente que el modelo no supera a un naive baseline promedio, que acierta la direccion el 50,8% de las veces (frente al 52,6% de predecir siempre "sube") y que cualquier ganancia de trading desaparece o se vuelve negativa al introducir costes de transaccion del 0,05%. Se publica explicitamente como ejemplo honesto de evaluacion, no como herramienta operativa. Su tamano minimo lo hace ejecutable en cualquier portatil y sirve como referencia didactica sobre como disenar y reportar un experimento de forecasting financiero sin inflar resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (2 capas de 128 unidades, capa lineal de 64, capa lineal de 1, dropout 0.2) |
| Parametros totales | 209.537 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20 dias de trading en entrada; minimo 40 dias en la practica para el escalado del volumen |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo numerico, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es una LSTM apilada de dos capas con 128 unidades ocultas cada una, seguida de una capa completamente conectada de 64 neuronas, dropout de 0,2 y una proyeccion lineal final a un unico escalar. Las entradas por paso temporal son cuatro features OHLC normalizadas contra el cierre anterior, mas el logaritmo del volumen normalizado contra su media movil de los 20 dias previos. La salida es un unico valor que representa el retorno esperado de cierre a cierre del dia siguiente y puede ser negativo.

El entrenamiento empleo el optimizador Adam con tasa de aprendizaje 0,001, funcion de perdida MSE, tamanos de batch de 512 y semilla 1. La parada temprana se activo tras 10 rondas sin mejora en la perdida de validacion, conservandose la ronda 4 de 14. Los datos provienen de precios diarios de cierre de Quandl WIKI (via copia en Kaggle) para 26 de las 30 empresas del Dow Jones a 1 de enero de 2000 (faltan Kodak, la antigua General Motors, la antigua AT&T y J.P. Morgan pre-fusion). El escalador se ajusto exclusivamente con la media y el rango de los anos de entrenamiento. No se empleo RLHF, DPO ni tecnicas modernas de alineacion; es un modelo supervisado clasico de regresion de series temporales.

## Capacidades

- Prediccion de retorno diario de cierre a cierre para una accion concreta a partir de 20 dias historicos de OHLCV.
- Salida escalar continua que puede ser positiva o negativa (no devuelve clasificacion de direccion, aunque el usuario pueda truncarla a signo).
- Rechazo explicito de datos mal formados o insuficientes (si faltan dias o el historico es demasiado corto, lanza error en lugar de inventar una prediccion).
- Validacion de entrada: requiere precios ajustados por splits y dividendos, sin dias faltantes.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues. Es un regresor numerico monodimensional.
- No dispone de modo de pensamiento (thinking mode) ni de etiquetas think generadas en la salida.

## Casos de uso

- Investigacion academica sobre forecasting financiero: util como referencia reproducible de linea base LSTM en articulos y trabajos de fin de master, gracias a que incluye codigo de entrenamiento, evaluacion y test unico.
- Ensenanza de series temporales con deep learning: el repositorio incluye `lstm_model.py`, `train.py`, `evaluate.py` y `tests/`, lo que permite ilustrar pipeline completo de preprocesado, escalado dependiente del tiempo y evitacion de fugas de datos.
- Auditoria metodologica de experimentos: el autor publica resultado principal y cuatro semillas adicionales en `results.json`, sirviendo como caso de estudio sobre variabilidad entre semillas y costes de transaccion.
- Simulacion de estrategias long-short en backtesting: el modelo puede integrarse en un script que compre las acciones con prediccion positiva y venda en corto las negativas para replicar el analisis del autor con fines didacticos.
- Benchmarking de baselines triviales en pipelines de investigacion: comparar cualquier nuevo modelo de prediccion contra este LSTM obliga a batir tambien los baselines naive (retorno medio de entrenamiento y "sin cambio"), documentados con cifras concretas.
- Prototipado de APIs de inferencia en local: al ser un modelo de 209.537 parametros y unas dependencias minimas (numpy, torch, safetensors, huggingface_hub), se puede levantar un microservicio de demostracion en CPU sin GPU.

## Benchmarks y rendimiento

El autor reporta un unico test sobre 26 empresas entre febrero de 2013 y el 27 de marzo de 2018: 32.920 predicciones sobre 1.276 dias.

| Modelo / baseline | Error cuadratico medio | Mejor que el modelo? |
|---|---|---|
| Modelo LSTM | 0,00016399 | - |
| Retorno medio de los anos de entrenamiento | 0,00016394 | No, el modelo es ligeramente peor |
| Sin cambio (0%) | 0,00016416 | No significativo (31% de probabilidad por azar) |
| Igual que el movimiento anterior | 0,00032457 | Si, pero con un baseline muy debil |

Precision direccional: 50,8% del modelo frente a 52,6% de predecir siempre "sube".

Estrategia long-short diaria (comprar predicciones >0, vender en corto el resto) frente a alternativas:

| Coste por operacion | Modelo (anual) | Igual que movimiento anterior (anual) | Comprar y mantener todo (anual) |
|---|---|---|---|
| 0% | +4,2% | −0,9% | +13,0% |
| 0,05% | −4,0% | −13,8% | +13,0% |
| 0,10% | −12,1% | −26,6% | +13,0% |

Adicionalmente se entrenaron cuatro semillas adicionales: ninguna logra un error inferior al promedio de entrenamiento. Con costes del 0,05%, tres semillas obtienen Sharpe entre 0,6 y 0,8 y una 1,02, frente a 1,06 de mantener las acciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), pues no son aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en FP32 por el tamano de 209.537 parametros (aproximadamente 0,8 MB de pesos), mas el overhead del runtime de PyTorch.
- GPU recomendadas: ninguna en particular; el modelo corre sin problema en CPU. Cualquier GPU consumer (GTX 1050 en adelante, RTX 2060, RTX 4090) es mas que suficiente y, en la practica, no aporta ventaja medible frente a CPU.
- Cabe en cualquier GPU consumer y en portatiles sin GPU dedicada.
- Opciones de despliegue: PyTorch nativo cargando `model.safetensors` mediante `LSTMPredictor.load()` del propio repositorio. No se han publicado conversiones a ONNX, TorchScript, GGUF, Ollama, vLLM ni TGI; la inferencia se hace directamente desde Python.
- Latencia y throughput estimados: no disponibles como cifras oficiales. Dado el tamano, se espera una inferencia por debajo de pocos milisegundos en CPU para una secuencia de 20 pasos.
- Dependencias de ejecucion: numpy, torch, safetensors y huggingface_hub segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (ventana) | Rendimiento en test publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aihamh/stock-lstm | 209.537 | 20 dias de trading | MSE 0,00016399; peor que retorno medio | MIT | Hugging Face |
| LSTM clasico de series temporales (implementaciones genericas) | Variable (10^4 a 10^6) | Configurable | Depende del dataset y la tarea | Diversas | Multiples repos en Github y Hub |
| Modelos de prediccion de series temporales basados en Transformer (p. ej. TimeGPT, Chronos) | 10^7 a 10^9 | Cientos a miles de pasos | Orientados a zero-shot, no directamente comparables en este dataset | Diversas (algunas propietarias) | Principalmente APIs o repos especificos |
| Naive persistence (sin cambio) | 0 | 1 paso | MSE 0,00016416 en este mismo dataset | No aplica | Trivial |

No se han encontrado otros modelos directamente comparables en la informacion proporcionada para el mismo dataset (Quandl WIKI, Dow Jones 2000-2018) ni para la misma tarea exacta de prediccion diaria de retornos cierre a cierre.

## Limitaciones y advertencias

- Empresas faltantes en el dataset: faltan Kodak, la antigua General Motors, la antigua AT&T y J.P. Morgan pre-fusion; dos de ellas quebraron, por lo que los datos subyacentes son optimistas respecto al indice real de 2000.
- Historicos cortos y antiguos: solo 26 empresas estadounidenses, hasta 2018. El modelo no ha sido evaluado en otros mercados, otras empresas ni en anos posteriores.
- Test de trading simplificado: las operaciones se ejecutan al mismo cierre utilizado como input, y no se incluye el coste de toma de prestadas acciones para posiciones cortas. Los resultados reales en produccion serian peores que los reportados.
- El modelo es ligeramente inferior a un baseline trivial (retorno medio de entrenamiento) en error cuadratico medio en el test.
- Precision direccional del 50,8% inferior a la tasa base del 52,6% (predecir siempre "sube").
- Variabilidad entre semillas muy alta: los Sharpe de las cinco semillas con costes del 0,05% van de 0,6 a 1,02, lo que indica que el resultado de trading depende criticamente de la inicializacion.
- Sesgo hacia el periodo y mercado de entrenamiento; probablemente sobreajustado a la volatilidad de los anos 2000-2009.
- No proporciona intervalos de confianza ni calibracion de la incertidumbre de la prediccion.
- La licencia MIT permite uso comercial del codigo y los pesos, pero los precios fuente (Quandl WIKI) estan en situacion incierta: el campo de licencia de la copia en Kaggle dice "Unknown" y los datos no se actualizan desde 2018.
- Advertencia explicita del autor: "This model is published as an honest example, not as a tool. This is not financial advice."

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aihamh/stock-lstm
- Dataset original citado (Quandl WIKI prices via Kaggle): https://www.kaggle.com/datasets/marketneutral/quandl-wiki-prices-us-equites
- Paper, blog, repositorio GitHub o demo: no disponibles en la informacion proporcionada
