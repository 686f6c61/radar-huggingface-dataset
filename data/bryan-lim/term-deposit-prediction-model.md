# Bryan-Lim/term-deposit-prediction-model

## Resumen

`Bryan-Lim/term-deposit-prediction-model` no es un modelo de lenguaje: es un clasificador tabular binario empaquetado con joblib que predice la probabilidad de que un cliente bancario contrate un depósito a plazo (term deposit) tras una llamada de telemarketing. Lo desarrolla Bryan Lim como trabajo de la asignatura Business Data Science del programa de Manajemen, y se apoya en el dataset público Banking Dataset Classification de Kaggle (32.942 filas tras deduplicar, 15 features de entrada que se expanden a 48 tras one-hot encoding).

El artefacto resuelve un problema clásico de marketing financiero: priorizar qué clientes merecen una llamada saliente para maximizar la captación de pasivo con el menor coste operativo posible. Se entrenó con scikit-learn 1.6.1 y se distribuye como tres ficheros joblib (modelo, scaler y lista de nombres de features), lo que exige reproducir exactamente el mismo pipeline de preprocesado para obtener predicciones válidas.

Es relevante ahora únicamente como ejemplo docente de clasificación desbalanceada con `class_weight='balanced'`, no como componente de producción: el repositorio pesa 0,0 GB, tiene 0 descargas y la etiqueta de idioma declarada (`id`) se refiere al indonesio de la documentación, no a capacidades multilingües del modelo. No hay pipeline declarado en Hugging Face ni arquitectura de red neuronal publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular de scikit-learn (tipo concreto no especificado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 15 features crudas / 48 tras one-hot) |
| Tipos de cuantizacion | no disponible (artefacto joblib; no se documentan conversiones) |
| Idiomas soportados | no aplica (modelo tabular); documentación en indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

La model card no especifica el algoritmo exacto (regresión logística, random forest, gradient boosting u otro). Lo que sí se documenta es el pipeline: 15 features de entrada (cinco numéricas —`age`, `duration`, `campaign`, `pdays`, `previous`— y diez categóricas —`job`, `marital`, `education`, `default`, `housing`, `loan`, `contact`, `month`, `day_of_week`, `poutcome`—), one-hot encoding hasta 48 columnas y escalado con un `scaler.joblib` separado. El conjunto de entrenamiento parte de 32.942 filas tras eliminar duplicados del dataset de Kaggle.

El entrenamiento usa `class_weight='balanced'` para compensar el fuerte desbalance entre clases (la clase positiva, contratación del depósito, es minoritaria). No se documentan número de épocas, partición train/test exacta, búsqueda de hiperparámetros ni técnicas de regularización. Tampoco hay RLHF, DPO ni nada equivalente: es un ajuste supervisado clásico sobre datos tabulares.

## Capacidades

- Clasificación binaria tabular: devuelve probabilidad de contratación (clase 1, "yes") frente a rechazo (clase 0, "no").
- Procesamiento de features mixtas: numéricas continuas y categóricas nominales mediante one-hot encoding.
- Ponderación de clases para priorizar recall en la clase minoritaria.
- Integración con Python vía `joblib` y descarga desde Hugging Face Hub con `hf_hub_download`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Priorización de listas de telemarketing: ordenar la cartera de clientes por probabilidad predicha y llamar primero a los del decil superior, reduciendo el número de llamadas necesarias para alcanzar el mismo volumen de contrataciones.
- Segmentación de campañas de captación de pasivo: usar la probabilidad como criterio de inclusión/exclusión en campañas de depósito a plazo, con umbral ajustable según el coste por llamada y el valor medio del producto.
- Análisis de sensibilidad de features: con `feature_names.joblib` se pueden inspeccionar importancias o coeficientes para entender qué perfiles (edad, historial de campañas previas, `poutcome`) concentran mayor propensión.
- Docencia y reproducción de pipelines: sirve como ejemplo completo de clasificación desbalanceada con scikit-learn, incluyendo scaler y lista de columnas versionados junto al modelo.
- Prototipado rápido de scoring bancario: al ser un artefacto pequeño (repo de 0,0 GB) y con licencia MIT, se puede cargar en un notebook o en un servicio ligero para validar hipótesis antes de invertir en un modelo propio.
- Auditoría de sesgo por subgrupos: calcular recall y precision desagregados por `job`, `education` o `marital` para detectar si la política de llamadas penaliza sistemáticamente a algún colectivo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un held-out test set:

| Metrica | Clase 0 (No) | Clase 1 (Yes) | Macro avg |
|---|---|---|---|
| Precision | 0,97 | 0,42 | 0,70 |
| Recall | 0,86 | 0,81 | 0,83 |
| F1-Score | 0,91 | 0,55 | 0,73 |
| Accuracy | — | — | 0,85 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo tabular en CPU, sin uso de GPU.
- GPU recomendadas: ninguna; el artefacto se ejecuta en CPU convencional.
- Cabe en cualquier equipo: el repositorio ocupa 0,0 GB y los tres ficheros joblib se cargan en memoria RAM sin problema.
- Opciones de despliegue: script Python con `joblib` + `scikit-learn` 1.6.1 (versión declarada por el autor), o un servicio ligero (FastAPI, Flask) que cargue los artefactos al arrancar.
- Latencia y throughput: no disponibles en la información proporcionada; al ser inferencia tabular en CPU, la latencia por fila será del orden de microsegundos a milisegundos, pero no hay medición publicada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores tabulares para el mismo dataset (por ejemplo, variantes de gradient boosting sobre el mismo Banking Dataset), ni cifras de referencia externas.

## Limitaciones y advertencias

- Validez poblacional restringida: el modelo solo es aplicable a segmentos de clientes y condiciones macroeconómicas similares a las del dataset original de Kaggle.
- Asociación, no causalidad: relaciones como "llamadas más largas implican mayor interés" son correlacionales; no deben usarse para diseñar políticas sin un análisis causal.
- Fuga de información en `duration`: la duración de la llamada solo se conoce al terminar, por lo que el modelo no sirve para scoring en tiempo real antes de marcar.
- Recall imperfecto: alrededor del 18,87 % de falsos negativos en la clase positiva; el equipo de marketing debe asumir clientes potenciales no detectados.
- Precision baja en la clase positiva (0,42): más de la mitad de las predicciones positivas no se materializan, lo que encarece la campaña si se usa un umbral agresivo.
- Sesgos no auditados: no se documenta análisis de equidad por género, edad o nivel educativo, pese a que `age`, `marital` y `education` son features de entrada.
- Riesgo de alucinación: no aplica (no genera texto), pero sí riesgo de sobreajuste al dataset original y de degradación si la distribución de clientes cambia.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el uso en producción bancaria exigiría validación regulatoria propia.
- Dependencia de versión: el autor declara scikit-learn 1.6.1; cargar los joblib con otras versiones puede romper la deserialización.
- Sin pipeline declarado en Hugging Face: la integración debe hacerse manualmente descargando los tres ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bryan-Lim/term-deposit-prediction-model
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/rashmiranu/banking-dataset-classification
- Repositorio de scikit-learn: https://github.com/scikit-learn/scikit-learn
- Documentación de joblib: https://joblib.readthedocs.io/
- Documentación de Hugging Face Hub (Python): https://huggingface.co/docs/huggingface_hub
