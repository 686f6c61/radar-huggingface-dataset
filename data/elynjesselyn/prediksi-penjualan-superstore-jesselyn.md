# elynjesselyn/prediksi-penjualan-superstore-jesselyn

## Resumen

`elynjesselyn/prediksi-penjualan-superstore-jesselyn` es un modelo de regresion tabular publicado en Hugging Face por el usuario elynjesselyn (Jesselyn, matricula 2025121062) como proyecto de la asignatura Business Data Science. No es un modelo de lenguaje ni una red neuronal profunda: es un pipeline de scikit-learn serializado con joblib que estima el valor de la columna `Sales` a partir de ocho caracteristicas de transacciones del conocido dataset Sample Superstore.

El modelo resuelve un problema acotado de prediccion de ventas por transaccion: recibe modo de envio, segmento de cliente, codigo postal, region, categoria, subcategoria, cantidad y descuento, y devuelve una estimacion numerica de las ventas. El pipeline incluye de forma implicita imputacion, escalado y codificacion de variables categoricas, de modo que el usuario solo tiene que proporcionar un DataFrame con las columnas correctas.

Su relevancia es limitada y fundamentalmente didactica: el rendimiento publicado es bajo (R2 de 0,2743 sobre el conjunto de prueba), el repositorio ocupa 0,0 GB y no tiene descargas ni likes. Resulta util como ejemplo reproducible de flujo de trabajo de regresion tabular con scikit-learn, no como componente para produccion. La licencia MIT permite reutilizacion sin restricciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn (imputacion, escalado y encoding + estimador de regresion; el estimador concreto no se detalla) |
| Parametros totales | no disponible (modelo tabular; el numero de parametros no aplica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto; entrada de 8 caracteristicas tabulares) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | no disponible (no procesa texto libre; las categorias del dataset estan en ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_pipeline.joblib`) |

Otras especificaciones declaradas:

| Parametro | Valor |
|---|---|
| Tarea | Regresion tabular (pipeline: `tabular-regression`) |
| Variable objetivo | `Sales` |
| Caracteristicas de entrada | `Ship Mode`, `Segment`, `Postal Code`, `Region`, `Category`, `Sub-Category`, `Quantity`, `Discount` |
| Dataset de entrenamiento | Sample Superstore (Kaggle / mirror en GitHub) |
| Versiones de librerias | scikit-learn 1.6.1, pandas 2.2.3, numpy 2.4.6 |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que se trata de un pipeline de scikit-learn que realiza imputacion, escalado y encoding de forma automatica antes de la prediccion. No se especifica que estimador final se emplea (regresion lineal, arbol, random forest, gradient boosting, etc.), ni sus hiperparametros, ni el procedimiento de busqueda o validacion. Tampoco se detalla el numero de filas de entrenamiento, la particion train/test ni si hubo validacion cruzada.

El entrenamiento se realizo sobre el dataset Sample Superstore, un conjunto publico de transacciones de venta al por menor ampliamente usado en tutoriales de analitica. No se menciona ningun proceso de ajuste fino, RLHF, DPO ni tecnica de optimizacion avanzada, algo esperable en un modelo tabular clasico. La unica innovacion tecnica reseñable es el encapsulado del preprocesamiento dentro del propio pipeline, lo que garantiza que las transformaciones aplicadas en inferencia coincidan con las de entrenamiento.

## Capacidades

- Prediccion de ventas (`Sales`) por transaccion a partir de ocho caracteristicas tabulares.
- Preprocesamiento integrado: imputacion de valores ausentes, escalado de numericas y encoding de categoricas dentro del pipeline.
- Inferencia por lotes mediante `model.predict(dataframe)` con pandas.
- Serializacion y carga sencilla con joblib, sin dependencias de GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: las categorias de entrada estan fijadas al vocabulario del dataset (en ingles).

## Casos de uso

- Estimacion rapida de ventas en un cuadro de mando interno: cargar el pipeline con joblib y aplicar `predict` sobre un DataFrame de transacciones para obtener una cifra orientativa de ventas por operacion, util como referencia de orden de magnitud.
- Prototipado docente de regresion tabular: sirve como ejemplo completo de pipeline con imputacion, escalado y encoding para clases de ciencia de datos, replicable en un portatil sin GPU.
- Baseline en proyectos de prevision de ventas: dado su R2 de 0,2743, puede usarse como punto de partida minimo contra el que comparar modelos mas elaborados (gradient boosting, XGBoost, LightGBM).
- Simulacion de escenarios de descuento: variando la columna `Discount` y `Quantity` en la entrada se puede observar como responde la prediccion, siempre con caracter exploratorio y no causal.
- Enriquecimiento de datasets historicos: aplicar el modelo a registros antiguos para generar una columna de ventas estimada y detectar transacciones con desviaciones grandes frente a la prediccion.
- Pruebas de integracion de pipelines scikit-learn en CI/CD: al ser un artefacto joblib pequeno con versiones de librerias fijadas, es util para validar flujos de empaquetado y despliegue de modelos tabulares.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de prueba:

| Metrica | Valor |
|---|---|
| MAE | 201,8378 |
| MSE | 182150,9619 |
| RMSE | 426,7915 |
| R2 | 0,2743 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y las dependencias son scikit-learn, pandas y numpy.
- Opciones de despliegue: carga directa con `joblib.load` en Python; integracion en APIs con FastAPI o Flask; ejecucion en notebooks o scripts por lotes. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; al ser un pipeline tabular de scikit-learn, la inferencia es del orden de microsegundos a milisegundos por fila en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de categoria, cualquier regresion tabular entrenada sobre el mismo dataset (regresion lineal, random forest o gradient boosting) seria un punto de comparacion natural, pero no se aportan datos de rendimiento de esas alternativas.

| Modelo | Parametros | Contexto | R2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prediksi-penjualan-superstore-jesselyn | no aplica | no aplica | 0,2743 | MIT | Hugging Face |
| Alternativas de regresion tabular sobre Sample Superstore | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento predictivo bajo: un R2 de 0,2743 indica que el modelo explica solo en torno al 27 % de la varianza de `Sales`; el RMSE de 426,79 es elevado en relacion con la escala tipica de ventas del dataset.
- El modelo solo refleja los patrones del dataset y periodo disponibles; cambios en precios, promociones, tendencias y comportamiento del consumidor invalidan las predicciones.
- Los valores extremos aumentan el error de prediccion de forma notable.
- Las predicciones son estimaciones, no certezas ni relaciones causales; no deben usarse para decisiones comerciales criticas sin validacion adicional.
- Requiere reentrenamiento y evaluacion periodicos.
- Dependencia estricta del esquema de entrada: las ocho columnas deben coincidir en nombre y tipo con las del entrenamiento; cualquier cambio de vocabulario en las categoricas puede degradar o romper la inferencia.
- No se documenta el estimador final ni los hiperparametros, lo que dificulta la auditoria y la reproducibilidad completa.
- No hay informacion sobre sesgos del dataset de origen (Sample Superstore es un conjunto sintetico o de muestra con sesgos desconocidos).
- La licencia MIT permite uso comercial sin restricciones, pero el bajo rendimiento desaconseja su uso en produccion sin mejoras sustanciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elynjesselyn/prediksi-penjualan-superstore-jesselyn
- Dataset en Kaggle: https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
- Mirror del CSV en GitHub: https://raw.githubusercontent.com/Preshita14/Superstore-dataset/main/SampleSuperstore.csv
