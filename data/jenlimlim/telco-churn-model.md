# Jenlimlim/telco-churn-model

## Resumen

`Jenlimlim/telco-churn-model` es un clasificador binario tabular publicado en Hugging Face por el usuario Jenlimlim. No se trata de un modelo de lenguaje ni de una red neuronal: es un artefacto de scikit-learn basado en regresión logística, serializado con `joblib`, cuyo objetivo es predecir la probabilidad de que un cliente de telecomunicaciones cancele su suscripción (churn). El modelo se entrenó sobre el dataset público IBM Telco Customer Churn, con 7.043 filas y 19 variables de entrada tras descartar el identificador de cliente.

La relevancia del artefacto es acotada y muy específica: sirve como referencia reproducible para equipos de retención y marketing que quieran prototipar un sistema de scoring de fuga de clientes sin construir el pipeline desde cero. El autor documenta el preprocesado (one-hot encoding, estandarización de variables numéricas) y los hiperparámetros se ajustaron mediante GridSearchCV, con `class_weight='balanced'` para priorizar la sensibilidad sobre la precisión.

Conviene subrayar que el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, que el tamaño del repo es de 0,0 GB (los artefactos concretos no se detallan) y que la fecha de creación registrada es 2026-12-08. Es, por tanto, un artefacto de perfil bajo, sin validación externa ni benchmarks comparativos publicados, y debe tratarse como una pieza de demostración más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn), clasificacion binaria tabular |
| Parametros totales | no disponible (coeficientes de regresion logistica; numero exacto no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (artefacto joblib de scikit-learn) |
| Idiomas soportados | indonesio (documentacion y etiquetado); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos `model`, `scaler` y `feature_names` serializados) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria implementada en scikit-learn, ajustada mediante busqueda en rejilla de hiperparametros (GridSearchCV). El pipeline incluye limpieza y estandarizacion de las tres variables numericas (`tenure`, `MonthlyCharges`, `TotalCharges`) y one-hot encoding de las variables categoricas (demografia, servicios contratados, contrato, facturacion y metodo de pago). El autor indica que la version de scikit-learn empleada es la 1.6.1, dato critico para la reproducibilidad de la carga del artefacto.

El entrenamiento se realizo sobre el dataset IBM Telco Customer Churn (7.043 filas, 19 features tras eliminar `customerID`), con una particion train/test 80:20. No se documenta el numero de iteraciones del GridSearchCV, ni la rejilla concreta de hiperparametros explorada, ni si hubo validacion cruzada adicional. Tampoco se especifica el tratamiento exacto de valores nulos en `TotalCharges`, un punto habitualmente problematico en este dataset. No hay RLHF, DPO ni tecnicas de alineacion, por la propia naturaleza del modelo.

## Capacidades

- Clasificacion binaria tabular: predice la clase churn (1) o no churn (0) a partir de 19 features preprocesadas.
- Salida de probabilidad calibrada mediante `predict_proba`, util para priorizar intervenciones por umbral.
- Manejo de desbalance de clases mediante `class_weight='balanced'`, orientado a maximizar recall.
- Integracion con pipelines de scikit-learn y pandas para scoring por lotes.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto: el etiquetado `id` se refiere al idioma de la documentacion, no a una capacidad del modelo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Scoring de retencion en operadoras: el modelo puntua cada cliente con una probabilidad de churn y permite segmentar la base para campanas de retencion, aprovechando el recall del 78,34 % para no dejar escapar casos reales.
- Priorizacion de llamadas de retencion: con `predict_proba` se ordena la cartera y se contacta primero a los clientes de mayor riesgo, optimizando el coste por retencion.
- Prototipado rapido de un sistema de churn: al ser un artefacto joblib con pipeline documentado, sirve como baseline reproducible antes de invertir en modelos mas complejos (gradient boosting, redes).
- Analisis de cohortes por contrato: el modelo permite comparar probabilidades medias entre clientes con contrato mensual y anual, informando decisiones de pricing y fidelizacion.
- Educacion y docencia: ejemplo completo de preprocesado, tuning y evaluacion con metricas de clasificacion desbalanceada en cursos de ciencia de datos.
- Pruebas de integracion en CI: al ser ligero y determinista, puede usarse como caso de prueba en pipelines de despliegue de modelos tabulares (validacion de esquema de features, versionado de artefactos).
- Simulacion de escenarios de negocio: variando `MonthlyCharges` o tipo de contrato en el dataframe de entrada se estima el impacto marginal sobre la probabilidad de churn, siempre con cautela por la naturaleza correlacional del modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (particion 80:20):

| Metrica | Valor |
|---|---|
| Accuracy | 74,31 % |
| Precision | 51,05 % |
| Recall | 78,34 % |
| F1-score | 61,81 % |

No se han publicado comparaciones con otros modelos (regresion logistica sin tuning, random forest, XGBoost, LightGBM) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna sirve para inferencia por lotes.
- Memoria RAM: unos pocos cientos de MB para cargar scikit-learn y pandas con el dataframe de entrada.
- Despliegue: script Python con `joblib.load`, servicio FastAPI/Flask, o exportacion a ONNX si se requiere. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no publicados; en la practica, la inferencia sobre miles de filas es del orden de milisegundos a segundos en CPU, pero no hay medicion oficial.
- Dependencias: scikit-learn 1.6.1 y joblib, segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jenlimlim/telco-churn-model | Regresion logistica tabular | no disponible | no aplica | F1 61,81 % en test propio | MIT | Hugging Face, 0 descargas |
| Alternativas de gradient boosting (XGBoost, LightGBM) sobre el mismo dataset | Arboles boosted | no disponible | no aplica | no disponible en esta ficha | depende de la implementacion | ampliamente disponibles |
| Modelos de churn genericos en Hugging Face | variable | no disponible | no aplica | no disponible | variable | variable |

No se dispone de comparaciones publicadas frente a alternativas concretas en la informacion proporcionada. Cualquier comparacion numerica con XGBoost o LightGBM sobre IBM Telco requeriria una evaluacion propia.

## Limitaciones y advertencias

- Poblacion limitada: entrenado solo con datos historicos de IBM Telco; su validez fuera del sector de telecomunicaciones o en otras geografias no esta garantizada.
- Asociacion, no causalidad: coeficientes altos en variables como contrato mensual o fibra optica reflejan correlacion, no mecanismos causales.
- Tasa de falsos positivos elevada: con precision del 51,05 %, aproximadamente la mitad de las alertas de churn son incorrectas; un programa de retencion mal disenado puede gastar presupuesto en clientes fieles.
- Sin validacion externa: 0 descargas y 0 likes; no hay evidencia de uso independiente ni de replicacion de las metricas.
- Dependencia de version: requiere scikit-learn 1.6.1; otras versiones pueden romper la carga del artefacto o alterar las predicciones.
- Preprocesado manual: el usuario debe reproducir el one-hot encoding y el orden exacto de `feature_names`; un desajuste de columnas produce predicciones invalidas sin aviso claro.
- Idioma: la documentacion esta en indonesio; no hay traduccion oficial al castellano ni al ingles.
- Uso comercial: la licencia MIT lo permite, pero el autor no ofrece garantias ni soporte.
- No apto para decisiones automatizadas de alto impacto sin revision humana, dado el riesgo de sesgo y de falsos positivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jenlimlim/telco-churn-model
- Dataset IBM Telco Customer Churn en Kaggle: https://www.kaggle.com/datasets/blastchar/telco-customer-churn
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
