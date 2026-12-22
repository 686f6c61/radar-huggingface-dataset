# hexsyro/churn-boosting-model

## Resumen

Churn Boosting Showdown es un paquete de tres modelos de clasificacion tabular (XGBoost, LightGBM y CatBoost) entrenados sobre el mismo split del dataset Telco Customer Churn para predecir la baja de clientes (churn) en telecomunicaciones. Lo publica el usuario hexsyro en Hugging Face como repositorio de artefactos `.joblib`, acompanado de un proyecto en GitHub con el codigo de preprocesamiento y entrenamiento.

No es un modelo de lenguaje ni una red neuronal profunda: son tres implementaciones de gradient boosting sobre datos tabulares, con 7.043 clientes y una tasa de churn del 26,5 %. Su relevancia es practica y comparativa: permite reproducir y contrastar el rendimiento de las tres bibliotecas de boosting mas usadas sobre un problema de clasificacion binaria desbalanceada, con metricas publicadas (ROC-AUC entre 0,8376 y 0,8477).

El autor declara explicitamente que el uso previsto es el aprendizaje y la comparacion de bibliotecas de boosting, y que los modelos no estan validados para decisiones reales de retencion de clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (tres modelos: XGBoost, LightGBM, CatBoost) |
| Parametros totales | No disponible (numero de arboles y profundidad no publicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (etiqueta `en`; los datos son tabulares, no texto libre) |
| Licencia | Unknown (desconocida) |
| Formato de pesos | `.joblib` (tres ficheros: `xgboost_model.joblib`, `lightgbm_model.joblib`, `catboost_model.joblib`) |

## Arquitectura y entrenamiento

Los tres modelos son ensembles de gradient boosting sobre arboles de decision, cada uno con un esquema distinto de tratamiento de variables categoricas: XGBoost con one-hot encoding, LightGBM con categorias codificadas manualmente y CatBoost con columnas categoricas nativas. No se dispone de informacion sobre hiperparametros, numero de arboles, profundidad maxima, tasa de aprendizaje ni funcion de perdida empleada.

El entrenamiento se realizo sobre el dataset Telco Customer Churn (7.043 clientes, aproximadamente un 26,5 % con churn), con un split estratificado en entrenamiento, validacion y test. Las decisiones de ajuste de hiperparametros se tomaron sobre el conjunto de validacion y el conjunto de test (1.409 filas) se evaluo una unica vez. No se menciona uso de tecnicas de remuestreo, ponderacion de clases ni calibracion de probabilidades.

## Capacidades

- Clasificacion binaria tabular: prediccion de probabilidad de churn a partir de atributos de cliente.
- Tres implementaciones intercambiables con el mismo objetivo y el mismo split, utiles para comparar bibliotecas.
- Tratamiento de variables categoricas con tres estrategias distintas (one-hot, codificacion manual, categorias nativas de CatBoost).
- Extraccion de nombres de caracteristicas mediante el atributo `feature_names_` (visible en el ejemplo de uso con CatBoost).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Comparativa educativa de bibliotecas de boosting: cargar los tres ficheros `.joblib` y evaluarlos sobre el mismo conjunto de test para ilustrar diferencias de precision, recall y ROC-AUC entre XGBoost, LightGBM y CatBoost.
- Prototipado de un pipeline de churn en telecomunicaciones: usar los modelos como linea base antes de construir un sistema propio con datos de una operadora concreta.
- Analisis de desbalance de clases: estudiar el comportamiento de los tres modelos con una tasa de churn del 26,5 % y un umbral de decision de 0,5, donde el recall se situa en torno al 50 %.
- Docencia y formacion en machine learning tabular: emplear el repositorio y el codigo de GitHub como ejemplo reproducible de split estratificado, ajuste en validacion y evaluacion unica en test.
- Evaluacion de estrategias de codificacion categorica: contrastar el impacto del one-hot encoding frente a la codificacion manual y las categorias nativas de CatBoost sobre el mismo problema.
- Referencia para pruebas de integracion de `joblib` y `huggingface_hub`: validar la descarga de artefactos desde el Hub y la carga de modelos serializados en un entorno de desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (1.409 filas):

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| XGBoost | 0,7991 | 0,6631 | 0,4947 | 0,5666 | 0,8474 |
| LightGBM | 0,8006 | 0,6545 | 0,5267 | 0,5837 | 0,8376 |
| CatBoost | 0,8062 | 0,6747 | 0,5214 | 0,5882 | 0,8477 |

CatBoost obtiene la mejor accuracy, precision, F1 y ROC-AUC; LightGBM logra el mejor recall (0,5267). Las diferencias entre modelos son pequenas y, segun el propio autor, no deben sobreinterpretarse dado el tamano reducido del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los modelos son tabulares y se ejecutan en CPU, sin necesidad de GPU.
- GPU recomendadas: no aplica; el entrenamiento y la inferencia de gradient boosting sobre 7.043 filas no requieren aceleracion por GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB segun Hugging Face y los ficheros `.joblib` son de tamano reducido.
- Opciones de despliegue: carga directa con `joblib.load` en Python; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ROC-AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Churn Boosting Showdown (XGBoost) | No disponible | No aplica | 0,8474 | Unknown | Hugging Face (`hexsyro/churn-boosting-model`) |
| Churn Boosting Showdown (LightGBM) | No disponible | No aplica | 0,8376 | Unknown | Hugging Face (`hexsyro/churn-boosting-model`) |
| Churn Boosting Showdown (CatBoost) | No disponible | No aplica | 0,8477 | Unknown | Hugging Face (`hexsyro/churn-boosting-model`) |

No se dispone de informacion sobre modelos comparables externos en la documentacion proporcionada.

## Limitaciones y advertencias

- Con el umbral de 0,5, los modelos detectan aproximadamente la mitad de los clientes con churn (recall entre 0,4947 y 0,5267).
- El conjunto de test tiene solo 1.409 filas, por lo que las diferencias entre los tres modelos no son concluyentes.
- Los resultados proceden de un unico dataset (Telco Customer Churn) y no se ha evaluado la equidad entre grupos de clientes.
- La licencia figura como "unknown", lo que impide confirmar si se permite el uso comercial.
- El autor indica que los modelos no estan validados para decisiones reales de retencion.
- Los ficheros `.joblib` pueden ejecutar codigo al cargarse; solo deben cargarse ficheros de fuentes de confianza.
- Las entradas deben prepararse con el codigo de preprocesamiento del proyecto de GitHub; no se documenta el esquema exacto de caracteristicas en la model card.
- No se han publicado hiperparametros ni detalles de entrenamiento que permitan reproducir exactamente los modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hexsyro/churn-boosting-model
- Codigo en GitHub: https://github.com/hexsyro/churn-boosting-showdown
- Dataset Telco Customer Churn: https://www.kaggle.com/datasets/blastchar/telco-customer-churn/data
