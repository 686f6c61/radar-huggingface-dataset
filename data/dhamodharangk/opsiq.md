# DhamodharanGK/OpsIQ

## Resumen

OpsIQ es un repositorio publicado por el usuario DhamodharanGK en Hugging Face que reúne dos modelos predictivos tabulares orientados a la gestión de paradas y extensiones de mantenimiento industrial: un regresor XGBoost para estimar la duración de un bypass en horas y un clasificador LightGBM para predecir la probabilidad de que sea necesaria una extensión (sí/no). El repositorio está etiquetado con `region:us`, no declara pipeline, licencia ni idiomas, y su tamaño es de 0,0 GB en el momento de la consulta.

Los modelos se entrenaron y evaluaron exclusivamente con datos sintéticos: 50.000 registros generados (40.000 de entrenamiento, 10.000 de prueba), sin valores faltantes ni duplicados. El propio autor advierte de forma explícita que las métricas no reflejan el rendimiento real en SATORP y que los modelos deben usarse como apoyo a la decisión, con aprobación humana obligatoria de cada bypass.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un flujo de machine learning tabular aplicado a operaciones industriales, con un paquete Python (`opsiq_predict`) y un esquema de entrada documentado en `model_info.json` y `sample_input_output.json`. No es un modelo generativo ni un modelo de lenguaje, sino un conjunto de artefactos predictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de machine learning tabular: XGBoost (regresión) y LightGBM (clasificación binaria) |
| Parametros totales | No disponible (no se publican hiperparámetros ni número de árboles) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelos tabulares, no secuenciales) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Artefactos serializados consumidos vía `joblib` (según el procedimiento de uso de la model card); no se detalla el formato de los ficheros |

## Arquitectura y entrenamiento

El repositorio agrupa dos modelos supervisados sobre datos tabulares. El Modelo 1 es un regresor XGBoost entrenado para predecir la duración de un bypass en horas. El Modelo 2 es un clasificador LightGBM con umbral de decisión fijado en 0,3 para predecir si es probable una extensión (Yes/No). No se documentan hiperparámetros, número de árboles, profundidad ni proceso de ajuste.

Los datos de entrenamiento consisten en 50.000 registros sintéticos: 40.000 para entrenamiento y 10.000 para prueba, sin valores faltantes ni duplicados. Los valores atípicos detectados por el método IQR se conservaron como trabajos de reparación largos válidos. Las variables de entrada son: Area, Unit, Loop Type, ESD, Reason, Work Notification Raised, Spares Availability, Turnaround Window, SIL, Original Requested Hours y Work Progress %. Los valores permitidos para cada columna están en `model_info.json`. No se menciona uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en modelos tabulares.

## Capacidades

- Regresión de la duración esperada de un bypass en horas a partir de variables operativas de mantenimiento (XGBoost).
- Clasificación binaria de la probabilidad de extensión con umbral configurable a 0,3 (LightGBM), con salida ROC-AUC de 0,987.
- Consumo programático mediante un paquete Python: `from opsiq_predict import predict` y llamada `predict(request)` con un diccionario que contiene todas las columnas de entrada.
- Esquema de entrada validado mediante `model_info.json` (valores permitidos y versiones de librerías) y ejemplo de entrada/salida en `sample_input_output.json`.
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Planificación de ventanas de parada: estimar con el regresor la duración en horas de un bypass a partir de las variables del activo y del alcance solicitado, para dimensionar el calendario de mantenimiento.
- Priorización de solicitudes de extensión: usar el clasificador con umbral 0,3 para marcar qué bypass tienen alta probabilidad de requerir extensión y concentrar en ellos la revisión humana.
- Apoyo a la decisión en sala de control: presentar la predicción de duración y la probabilidad de extensión como dos señales complementarias antes de aprobar un bypass, tal y como exige el propio autor (aprobación humana obligatoria).
- Dimensionamiento de repuestos: combinar la duración prevista y la probabilidad de extensión con la columna Spares Availability para anticipar necesidades logísticas en paradas con ventana ajustada.
- Pruebas de integración de pipelines tabulares: el repositorio incluye `model_info.json` con versiones de librerías y un ejemplo de entrada/salida, lo que permite validar un entorno de inferencia de forma reproducible.
- Prototipado y formación: sirve como plantilla de un flujo completo (entrenamiento, métricas, empaquetado con `joblib` y API `predict`) antes de reentrenar con datos reales aprobados.
- Evaluación de desbalance de clases: el clasificador delimita precisamente el margen frente a la línea base trivial (precisión 0,629 frente a una tasa de acierto del 96,7 % prediciendo siempre "No"), útil como caso de estudio de umbrales en problemas desbalanceados.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| Regresor XGBoost (duración en horas) | MAE | 7,82 horas |
| Regresor XGBoost (duración en horas) | RMSE | 19,87 horas |
| Regresor XGBoost (duración en horas) | R2 | 0,790 |
| Regresor XGBoost (duración en horas) | MAE usando solo las horas solicitadas | 23,33 horas |
| Clasificador LightGBM (extensión, umbral 0,3) | Accuracy | 0,978 |
| Clasificador LightGBM (extensión, umbral 0,3) | Precisión | 0,629 |
| Clasificador LightGBM (extensión, umbral 0,3) | Recall | 0,770 |
| Clasificador LightGBM (extensión, umbral 0,3) | F1-score | 0,692 |
| Clasificador LightGBM (extensión, umbral 0,3) | ROC-AUC | 0,987 |
| Clasificador LightGBM (baseline trivial) | Accuracy prediciendo siempre "No" | 0,967 |

No se han publicado resultados de benchmarks en la informacion disponible. Las cifras anteriores corresponden únicamente a datos sintéticos, según advierte el autor, y no representan el rendimiento real en SATORP.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Al tratarse de modelos tabulares con artefactos gestionados por `joblib`, la inferencia es de tipo CPU y el consumo de memoria depende del tamaño de los árboles, que no se documenta.
- GPU recomendadas: no disponible. XGBoost y LightGBM pueden ejecutarse en CPU sin requisitos de aceleración.
- Cabe en GPU de consumo: no disponible como especificación; en la práctica la inferencia tabular de este tipo es viable en CPU.
- Opciones de despliegue: el único procedimiento documentado es el paquete Python `opsiq_predict` con `pandas` y `joblib`, ejecutando Python desde la carpeta que contiene todos los ficheros. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Aspecto | OpsIQ (XGBoost + LightGBM) | Modelo generativo tabular (no disponible) | Baseline de regresión lineal / árbol simple |
|---|---|---|---|
| Parametros | No documentados | No disponible | No disponible |
| Contexto | No aplica | No aplica | No aplica |
| Rendimiento | MAE 7,82 h; ROC-AUC 0,987 (datos sintéticos) | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Repositorio Hugging Face con 0 descargas y 0 likes | No disponible | No disponible |

No se dispone de información sobre modelos comparables dentro de la documentación proporcionada; la categoría (predicción tabular de mantenimiento industrial) no cuenta con referencias publicadas en esta ficha.

## Limitaciones y advertencias

- Los modelos se entrenaron y evaluaron exclusivamente con datos sintéticos; las métricas no reflejan el rendimiento real en SATORP, tal y como advierte el autor.
- Uso previsto como apoyo a la decisión: el autor exige aprobación humana de cada bypass antes de cualquier aplicación operativa.
- La precisión del clasificador es baja (0,629) y su accuracy (0,978) apenas supera la línea base trivial del 0,967 prediciendo siempre "No"; el umbral de 0,3 induce falsos positivos frecuentes.
- El MAE del regresor (7,82 horas) es una décima parte del error que se obtendría usando solo las horas solicitadas (23,33 horas), pero sigue siendo un error absoluto de casi 8 horas, relevante en ventanas de parada ajustadas.
- No se declara licencia, lo que impide determinar las condiciones de uso comercial o de redistribución.
- No se declaran idiomas, pipeline ni versión de modelo; el repositorio no especifica metadatos habituales de Hugging Face.
- Requiere reentrenamiento y validación con datos reales aprobados antes de cualquier uso operativo, según el propio autor.
- Repositorio sin descargas ni likes: no existe evidencia pública de validación por parte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DhamodharanGK/OpsIQ
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
