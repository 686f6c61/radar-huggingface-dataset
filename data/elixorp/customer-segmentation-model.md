# Elixorp/customer-segmentation-model

## Resumen

El modelo `customer-segmentation-model`, publicado por Elixorp en Hugging Face, es un clasificador tabular basado en Random Forest implementado con scikit-learn. Su objetivo declarado es predecir la categoria de producto preferida de un cliente de retail (`preferred_category`) a partir de ocho variables demograficas y de comportamiento de compra, con el fin de orientar acciones de marketing. Se trata, por tanto, de un modelo predictivo supervisado de clasificacion multietiqueta (cinco clases: Clothing, Electronics, Groceries, Home & Garden y Sports), no de un modelo generativo ni de un modelo de lenguaje.

El modelo se entrena sobre el "Customer Segmentation Dataset" publicado en Kaggle, que contiene 1.000 filas. El repositorio ocupa 0,0 GB y se distribuye en formato joblib, lo que implica dependencia estricta de la version de scikit-learn utilizada en el entrenamiento (1.6.1). La model card declara el indonesio (`id`) como idioma, aunque al tratarse de un clasificador tabular esta etiqueta tiene relevancia limitada: probablemente se refiere al idioma de la documentacion.

La relevancia practica del modelo es muy limitada. Las metricas reportadas por el propio autor (accuracy 0,2000, F1 macro 0,1929, recall macro 0,1954) son practicamente identicas al rendimiento esperado de un clasificador aleatorio en un problema de cinco clases balanceadas (0,20). El autor reconoce explicitamente que el modelo "no es apto para decisiones automaticas sin intervencion humana". Se incluye en esta ficha por rigor descriptivo, pero no se recomienda su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn) |
| Parametros totales | no disponible (no aplica; modelo de arboles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular, 8 features de entrada) |
| Tipos de cuantizacion | no disponible (no aplica; serializacion joblib) |
| Idiomas soportados | `id` (indonesio, segun metadatos; relevante solo para documentacion) |
| Licencia | no disponible |
| Formato de pesos | joblib (compatible con scikit-learn 1.6.1) |

## Arquitectura y entrenamiento

La arquitectura es un Random Forest Classifier de scikit-learn, un ensamblado de arboles de decision entrenado mediante bagging. El pipeline incluye un escalador (`scaler.joblib`) aplicado a las variables numericas y una codificacion one-hot para la variable categorica `gender` (columnas `gender_Male` y `gender_Other`). Las ocho features de entrada son: `age`, `income`, `spending_score`, `membership_years`, `purchase_frequency`, `last_purchase_amount`, `gender_Male` y `gender_Other`. El artefacto se distribuye junto con `feature_names.joblib` y `metadata.joblib`, que describen las columnas numericas y categoricas.

El entrenamiento se realizo sobre el Customer Segmentation Dataset de Kaggle, con 1.000 filas y cinco clases objetivo. No se documenta el numero de estimadores, la profundidad maxima, el criterio de division, el tamano del split de entrenamiento/prueba ni si se aplico validacion cruzada. Tampoco se indica si hubo ajuste de hiperparametros, balanceo de clases o seleccion de caracteristicas. No se menciona ninguna innovacion tecnica (no hay RLHF, DPO, decodificacion especulativa ni mecanismos de atencion, al no ser un modelo neuronal).

## Capacidades

- Clasificacion multietiqueta tabular: asigna una de cinco categorias de producto (`Clothing`, `Electronics`, `Groceries`, `Home & Garden`, `Sports`) a un registro de cliente.
- Procesamiento de variables numericas y categoricas mediante escalado y one-hot encoding, integrado en un pipeline reproducible.
- Inferencia por lotes o por fila a traves de la API de scikit-learn (`model.predict`, `model.predict_proba`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues reales (es un clasificador tabular).
- No dispone de modo thinking, vision ni audio.
- No genera texto: su salida es una etiqueta de clase (y opcionalmente probabilidades).

## Casos de uso

- Segmentacion basica de clientes en un CRM de retail: el modelo puede asignar una categoria preferida a cada cliente para agrupar audiencias, aunque la precision cercana al azar limita su utilidad real; se usaria solo como heuristica complementaria.
- Prototipado de pipelines de ML tabular: sirve como ejemplo reproducible de entrenamiento, serializacion con joblib y carga de artefactos (modelo, scaler, feature names, metadata) para equipos que quieran montar un flujo similar con scikit-learn 1.6.1.
- Docencia y demostracion de metricas de evaluacion: al mostrar metricas cercanas al baseline, es util para ilustrar el concepto de clasificador sin poder predictivo y la importancia de comparar contra una linea base aleatoria.
- Pruebas de integracion de artefactos joblib: valida que un entorno con scikit-learn 1.6.1 puede cargar y ejecutar el modelo, util para verificar pipelines de despliegue.
- Analisis exploratorio de datos de retail: las probabilidades por clase (si se usan con `predict_proba`) pueden servir como senal debil para explorar correlaciones entre demografia y categoria preferida, siempre con supervision humana.
- Filtro previo en campanas de marketing: podria emplearse para pre-seleccionar candidatos a una promocion, pero dado el bajo F1 macro (0,1929) debe combinarse con reglas de negocio y revision manual.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos sobre el conjunto de prueba del autor:

| Metrica | Valor | Baseline aleatorio (5 clases) |
|---|---|---|
| Accuracy | 0,2000 | 0,20 |
| F1 macro | 0,1929 | ~0,20 |
| Recall macro | 0,1954 | ~0,20 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El propio autor interpreta el rendimiento como "ligeramente por encima del baseline aleatorio de 5 clases (0,20)" y senala que el modelo "aun no muestra una capacidad predictiva alta".

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El tamano del repositorio es de 0,0 GB, por lo que la huella en memoria es minima (del orden de kilobytes a pocos megabytes).
- GPU recomendadas: no aplica; scikit-learn no aprovecha GPU para Random Forest en su implementacion estandar.
- Cabe en cualquier equipo consumer: cualquier CPU moderna con Python 3.x y scikit-learn 1.6.1 es suficiente.
- Opciones de despliegue: script Python con `joblib.load`, API REST con FastAPI o Flask, o integracion en un job por lotes. No aplica vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; para un Random Forest sobre 8 features y 1.000 filas de entrenamiento, la latencia por prediccion seria del orden de microsegundos a milisegundos en CPU, aunque no se ha medido ni documentado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia conceptual, cualquier clasificador tabular supervisado (Regresion Logistica, Gradient Boosting, XGBoost, LightGBM) sobre el mismo dataset seria una alternativa directa, pero no se han publicado comparaciones de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| customer-segmentation-model (Elixorp) | no aplica | no aplica | Accuracy 0,2000 | no disponible | Hugging Face |
| Alternativas tabulares (LogReg, XGBoost, LightGBM) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento practicamente indistinguible del azar: accuracy 0,2000 frente a un baseline de 0,20 en cinco clases. El modelo no tiene poder predictivo util.
- El autor reconoce que las features disponibles "no son suficientemente fuertes" para predecir la categoria preferida y que el modelo "no es apto para decisiones automaticas sin intervencion humana".
- Riesgo alto de predicciones erroneas y, por extension, de decisiones de marketing mal dirigidas si se usa sin supervision.
- Solo valido para poblaciones de clientes y periodos similares a los del entrenamiento; no se documenta la fecha de recogida de los datos.
- Las relaciones aprendidas son asociativas, no causales; no deben interpretarse como relaciones causales entre demografia y preferencia de producto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene contactar con el autor antes de cualquier uso en produccion.
- Dependencia estricta de scikit-learn 1.6.1: cargar el artefacto con otra version puede fallar o producir resultados inconsistentes.
- Dataset de solo 1.000 filas y cinco clases, lo que limita la generalizacion y aumenta el riesgo de sobreajuste (aunque las metricas de test ya sugieren ausencia de senal).
- No se documenta el split de entrenamiento/prueba ni si hubo fuga de datos, por lo que la validez de las metricas reportadas no es verificable de forma independiente.
- Etiqueta de idioma `id` (indonesio) que puede inducir a confusion: el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elixorp/customer-segmentation-model
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/fahmidachowdhury/customer-segmentation-data-for-marketing-analysis
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
