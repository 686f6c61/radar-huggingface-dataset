# abdullah25012006/bank-fraud-detection-xgboost

## Resumen

`abdullah25012006/bank-fraud-detection-xgboost` es un clasificador binario basado en XGBoost entrenado para detectar transacciones financieras fraudulentas en tiempo real. Lo publica el usuario abdullah25012006 en Hugging Face y se apoya en el dataset PaySim Mobile Money Fraud Detection, con 6,36 millones de registros de transacciones simuladas.

El modelo resuelve un problema clasico de fraude en pagos moviles: dada una transaccion (tipo, importe y saldos de origen y destino), devuelve una probabilidad de fraude y una etiqueta binaria aplicando un umbral de 0,7. Es relevante porque emplea un algoritmo de gradient boosting sobre datos tabulares, un enfoque muy eficiente en coste computacional y en latencia frente a alternativas neuronales, y porque el repositorio incluye los artefactos necesarios para reproducir la inferencia (modelo, codificador de etiquetas, escalador y script de ingenieria de caracteristicas).

A diferencia de los modelos de lenguaje, no es un modelo generativo: es un modelo de clasificacion tabular serializado en `joblib`, con licencia MIT y sin datos declarados de idiomas ni de longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (XGBoost, `xgboost==3.3.0`) |
| Parametros totales | no disponible (modelo de arboles; no aplica el concepto de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo tabular; no aplica) |
| Tipos de cuantizacion | no disponible (no aplica; el modelo se distribuye en `joblib`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `joblib` (`xgboost_model.joblib`, `label_encoder.joblib`, `scaler.joblib`) |
| Tamano del repositorio | 0,0 GB (segun la ficha de Hugging Face) |
| Pipeline | `tabular-classification` |
| Libreria | `xgboost` |
| Metricas declaradas | accuracy, precision, recall, f1, roc_auc |
| Umbral de decision | 0,7 (definido en `config.json`) |

## Arquitectura y entrenamiento

Se trata de un clasificador binario de XGBoost, un algoritmo de gradient boosting sobre arboles de decision. El pipeline incluye un `StandardScaler` de scikit-learn (`scikit-learn==1.7.2`) aplicado sobre 9 caracteristicas numericas y derivadas, y un `LabelEncoder` para la variable categorica `type`, con cinco categorias: `CASH_IN`, `CASH_OUT`, `DEBIT`, `PAYMENT` y `TRANSFER`.

El entrenamiento se realizo sobre el dataset PaySim Mobile Money Fraud Detection, compuesto por 6,36 millones de registros de transacciones. La model card no detalla el numero de arboles, la profundidad maxima, la tasa de aprendizaje ni el numero de rondas de boosting, ni indica si se aplico busqueda de hiperparametros o validacion cruzada. Tampoco se documenta si hubo tecnicas de balanceo de clases, un aspecto critico en deteccion de fraude dado el fuerte desequilibrio entre clases.

El repositorio incluye `inference.py`, un script independiente que encapsula la ingenieria de caracteristicas y la prediccion, y un `config.json` con el umbral de probabilidad ajustado a 0,7. Este umbral desplaza el punto de operacion hacia la precision respecto al clasico 0,5, lo que explica la combinacion de recall muy alto (99,88 %) y precision algo menor (94,77 %).

## Capacidades

- Clasificacion binaria de transacciones financieras: devuelve una probabilidad de fraude y una etiqueta booleana aplicando el umbral configurado.
- Procesamiento de variables tabulares: tipo de transaccion (categorica, codificada con `LabelEncoder`), importe, saldos de origen y destino antes y despues de la operacion, y un indicador `is_merchant`.
- Ingenieria de caracteristicas incluida en el repositorio mediante `inference.py`, que prepara las 9 caracteristicas numericas y derivadas esperadas por el escalador.
- Inferencia en tiempo real con latencia muy baja, propia de un modelo de arboles sobre filas individuales.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas.

## Casos de uso

- Deteccion en linea de fraude en pagos moviles: el modelo evalua cada transaccion en el momento de la autorizacion con las variables de tipo, importe y saldos, y el sistema bloquea o marca la operacion si la probabilidad supera 0,7. Su baja latencia lo hace apto para el flujo de autorizacion.
- Filtrado previo en pipelines de scoring: al ser un modelo ligero, puede colocarse como primera capa de cribado y enviar solo los casos con probabilidad intermedia a revision humana o a un modelo mas costoso.
- Monitorizacion de transferencias de alto importe: las categorias `TRANSFER` y `CASH_OUT` concentran tipicamente el fraude en PaySim; el modelo combina el tipo con el importe y la variacion de saldos para priorizar alertas.
- Analisis retrospectivo de lotes: aplicando `predict_fraud` sobre un fichero historico de transacciones se pueden generar alertas para equipos de investigacion y antifraude.
- Generacion de reglas y umbrales operativos: las probabilidades del modelo permiten calibrar politicas de bloqueo, revision manual y friccion adicional (por ejemplo, verificacion reforzada) segun el apetito de riesgo de la entidad.
- Prototipado academico y pruebas de concepto: el repositorio incluye todos los artefactos para reproducir el pipeline en un entorno local con `pip install -r requirements.txt`, lo que facilita validar el enfoque antes de invertir en un sistema productivo.
- Evaluacion comparativa de tecnicas antifraude: sirve como linea base de gradient boosting frente a modelos neuronales o reglas heuristicas sobre el mismo dataset PaySim.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un split de test no visto de 636.262 muestras con umbral 0,7:

| Metrica | Valor |
|---|---|
| Accuracy | 99,99 % (0,999928) |
| Precision | 94,77 % (0,947735) |
| Recall | 99,88 % (0,998776) |
| F1 Score | 97,26 % (0,972586) |
| ROC-AUC | 99,98 % (0,999752) |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Un modelo XGBoost de este tipo se ejecuta en CPU y no requiere GPU; el consumo de memoria depende del numero y profundidad de los arboles, dato no documentado.
- GPU recomendadas: no aplica. El repositorio usa `joblib` y `xgboost==3.3.0`, con ejecucion estandar en CPU.
- Compatibilidad con GPU de consumo: no aplica; no es un modelo de red neuronal ni requiere VRAM dedicada.
- Opciones de despliegue: carga directa con `joblib` en Python, servicio HTTP propio envolviendo `predict_fraud`, o integracion en un microservicio de scoring. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la naturaleza del algoritmo (arboles sobre 9 caracteristicas) se espera latencia de milisegundos por fila en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia conceptual de la misma categoria (clasificacion tabular de fraude sobre PaySim), cabria comparar con regresion logistica, Random Forest o LightGBM entrenados sobre el mismo dataset, pero no hay datos de rendimiento de esos modelos en la informacion disponible para establecer una comparativa cifrada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bank-fraud-detection-xgboost | no aplica (arboles) | no aplica | F1 97,26 %; ROC-AUC 99,98 % | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con datos simulados de PaySim, por lo que puede no generalizar a distribuciones reales de transacciones, patrones de fraude emergentes ni a entidades con mezclas de tipos de operacion distintas.
- Riesgo de sobreajuste al dataset: las metricas son muy altas (accuracy 99,99 %, ROC-AUC 99,98 %) sobre un split del mismo dataset; en produccion con datos reales el rendimiento suele degradarse de forma notable.
- Desequilibrio de clases: la model card no documenta tecnicas de balanceo ni la prevalencia de fraude en el conjunto de entrenamiento, lo que dificulta interpretar la precision de 94,77 % en terminos de falsos positivos reales.
- Dependencia de la ingenieria de caracteristicas: el modelo espera exactamente las 9 caracteristicas numericas derivadas y el escalado del `StandardScaler` incluido; cualquier cambio en el orden o en la definicion de las variables invalida las predicciones.
- Umbral fijo: el umbral de 0,7 esta fijado en `config.json`; no se documenta su calibracion ni como ajustarlo a distintos costes de falsos positivos y falsos negativos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. No obstante, el uso en produccion financiera exige validacion regulatoria independiente.
- Caveat para produccion: no se documenta versionado del modelo, ni pruebas de robustez frente a datos adversarios, ni monitorizacion de deriva; el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por terceros.
- Idiomas: no aplica, al ser un modelo tabular sin componente textual.

## Enlaces

- Hugging Face: https://huggingface.co/abdullah25012006/bank-fraud-detection-xgboost
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
