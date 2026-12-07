# aeptia/auto-sales-predictor

## Resumen

`aeptia/auto-sales-predictor` es un clasificador binario tabular publicado en Hugging Face por el usuario aeptia bajo el pipeline `tabular-classification`. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto de scikit-learn que empaqueta una regresión logística entrenada para predecir si un pedido de venta de automóviles se envía correctamente (`Target_Shipped = 1`) o si corre riesgo de cancelación o incidencia (`Target_Shipped = 0`). El modelo está orientado a equipos de gestión comercial y operaciones de retail automovilístico.

El artefacto se distribuye en formato `joblib` (junto con un `scaler` y metadatos de features) y se apoya en la versión `scikit-learn==1.6.1`. El conjunto de datos de origen es el dataset público "Auto Sales Data" de Kaggle (`ddosad/auto-sales-data`), reducido a 2.500 transacciones tras el proceso de limpieza. Las entradas son cinco variables numéricas (`QUANTITYORDERED`, `PRICEEACH`, `SALES`, `MSRP`, `ORDERLINENUMBER`) que se escalan y se pasan al clasificador.

Su relevancia es acotada y muy específica: sirve como ejemplo reproducible de pipeline de clasificación tabular aplicado a un problema de negocio concreto. No aporta capacidades generativas, no procesa texto libre y no debe confundirse con un modelo de IA generativa. La model card está redactada en indonesio y el repositorio presenta un tamaño de 0.0 GB, lo que sugiere que los artefactos binarios podrían no estar efectivamente alojados o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn `LogisticRegression`) sobre features tabulares escaladas |
| Parametros totales | no disponible (depende del numero de coeficientes; con 5 features numericas y one-hot encoding de categoricas, del orden de decenas de coeficientes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica; artefacto `joblib` con precision nativa de coma flotante de scikit-learn |
| Idiomas soportados | no disponible (no procesa lenguaje natural; las etiquetas del dataset estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | `joblib` (serializacion de scikit-learn), acompanado de `scaler.joblib`, `feature_names.joblib` y `metadata.joblib` |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria implementada con scikit-learn 1.6.1. El pipeline declarado incluye escalado de las variables numericas y one-hot encoding de las variables categoricas (aunque la model card solo enumera explicitamente las cinco features numericas: `QUANTITYORDERED`, `PRICEEACH`, `SALES`, `MSRP` y `ORDERLINENUMBER`). El target es binario: `Target_Shipped` con valor 1 para pedidos enviados y 0 para pedidos con incidencia o cancelacion.

El entrenamiento se realizo sobre 2.500 filas del dataset "Auto Sales Data" de Kaggle tras limpieza, con una division train/test fija desde la fase de preprocesamiento. La model card menciona que se llevo a cabo ajuste de hiperparametros, pero no detalla la rejilla de busqueda, la estrategia de validacion cruzada ni el criterio de seleccion. No se documenta balanceo de clases, calibracion de probabilidades ni analisis de importancia de variables. Tampoco se especifica si hubo seleccion de features o regularizacion (L1/L2) y con que fuerza.

## Capacidades

- Clasificacion binaria tabular: predice el estado de envio de un pedido (`Target_Shipped`) a partir de cinco variables numericas de la transaccion.
- Inferencia por lotes: al ser un estimador de scikit-learn, admite `predict` y `predict_proba` sobre DataFrames de pandas.
- Preprocesamiento empaquetado: incluye un `scaler` serializado y la lista de nombres de features, lo que facilita la reproducibilidad del pipeline.
- Integracion con el ecosistema Python de ciencia de datos (pandas, numpy, scikit-learn).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues en el sentido de NLP; el modelo no procesa lenguaje natural.

## Casos de uso

- Priorizacion de pedidos en riesgo: usar `predict_proba` para ordenar pedidos por probabilidad de incidencia y que el equipo de operaciones intervenga primero en los de mayor riesgo.
- Alerta temprana en el ERP: integrar el modelo como microservicio que consuma registros de pedidos recien creados y marque en el sistema aquellos con `Target_Shipped = 0` previsto.
- Analisis de sensibilidad comercial: variar `PRICEEACH`, `MSRP` o `QUANTITYORDERED` en el pipeline para observar como cambia la probabilidad de envio exitoso y orientar decisiones de pricing.
- Segmentacion de cartera de pedidos: agrupar transacciones por probabilidad predicha para asignar recursos de atencion al cliente segun el nivel de riesgo.
- Prototipo educativo o demo de MLOps: el artefacto sirve como ejemplo minimo de publicacion de un modelo scikit-learn en Hugging Face Hub con `joblib` y metadatos.
- Validacion de reglas de negocio: comparar las predicciones del modelo con las reglas heuristicas actuales de la empresa para detectar discrepancias y posibles fugas de informacion en los datos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test (segun la model card):

| Metrica | Valor (test) |
|---|---|
| Accuracy | 0.8580 |
| Precision | 0.858 |
| Recall | 1.0 |
| F1-Score | 0.9236 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El recall de 1.0 junto con una precision de 0.858 sugiere un desbalance de clases marcado hacia la clase positiva (`Target_Shipped = 1`), de modo que el modelo practicamente no falla en identificar envios exitosos pero podria estar clasificando como positivos algunos casos negativos. No se aporta matriz de confusion, AUC-ROC ni validacion cruzada.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un estimador lineal que se ejecuta en CPU.
- GPU: innecesaria. Cualquier CPU moderna es suficiente para inferencia en tiempo real sobre lotes pequenos.
- Memoria RAM: del orden de decenas de MB incluyendo el interprete de Python y pandas.
- Consumer hardware: si, cabe en cualquier portatil o incluso en un contenedor ligero.
- Despliegue: FastAPI, Flask, BentoML, MLflow o cualquier servidor Python que cargue el `joblib`. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, una regresion logistica con cinco features responde en microsegundos por fila en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Features | Licencia | Disponibilidad |
|---|---|---|---|---|
| aeptia/auto-sales-predictor | Regresion logistica (scikit-learn) | 5 numericas | no disponible | Hugging Face (repo de 0.0 GB) |
| Alternativas genericas de clasificacion tabular (p. ej. XGBoost, LightGBM, RandomForest de scikit-learn) | Modelos de arboles | Configurables | Segun libreria (MIT/Apache en la mayoria) | PyPI, Hugging Face, repos propios |
| Modelos de clasificacion tabular preentrenados (p. ej. TabPFN, familia de modelos tabulares de Hugging Face) | Transformers tabulares | Depende del modelo | Varía por modelo | Hugging Face |

No se dispone de comparativas numericas publicadas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entrena sobre solo 2.500 filas, lo que limita su capacidad de generalizacion a otras distribuciones de datos.
- Recall de 1.0 y precision de 0.858 apuntan a un posible desbalance de clases no tratado; conviene revisar la matriz de confusion antes de usarlo en produccion.
- La model card no documenta sesgos, ni analisis de subgrupos, ni evaluacion por region o tipo de producto.
- Riesgo de sobreajuste y de fuga de informacion: la variable `SALES` es funcion directa de `QUANTITYORDERED` y `PRICEEACH`, lo que puede inflar artificialmente las metricas.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de integrarlo en un producto.
- El codigo de ejemplo de la model card referencia el repositorio `dimasanditya/auto-sales-prediction` y el fichero `model_churn.joblib`, lo que no coincide con el ID `aeptia/auto-sales-predictor` ni con el nombre esperado del artefacto; el snippet no es directamente ejecutable tal cual.
- El repositorio reporta 0.0 GB, por lo que los artefactos podrian no estar subidos o ser inaccesibles.
- No apto para tareas de NLP, generacion, razonamiento o vision.
- La model card esta en indonesio y no hay documentacion en castellano ni en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aeptia/auto-sales-predictor
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/ddosad/auto-sales-data
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Repositorio referenciado en el snippet de la model card: https://huggingface.co/dimasanditya/auto-sales-prediction
