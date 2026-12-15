# MirandaAI/limitwise-model

## Resumen

LimitWise v2 es un modelo de clasificación tabular desarrollado por MirandaAI en el marco de un practicum de gobernanza de IA (Track 1, cohort 1), con un caso de uso ficticio ambientado en "Corvana Bank". El modelo está construido con la librería `scikit-learn` y se distribuye a través de Hugging Face con el pipeline `tabular-classification`, orientado a la clasificación de datos estructurados en tablas.

El repositorio tiene un tamaño de 0,0 GB y no contiene pesos del modelo en el propio espacio de Hugging Face: la model card indica que el fichero firmado del modelo y su hash SHA-256 residen en el repositorio del programa `drdavidprivacy/limitwise-model`, y que el modelo en ejecución está desplegado en el Space `drdavidprivacy/limitwise`. La documentación formal (la model card firmada por el Chief AI Officer) es un PDF incluido en el repositorio.

El proyecto tiene una finalidad explícitamente educativa: la organización, el sistema y las personas son ficticias, aunque los datos son públicos. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un clasificador tabular clásico, por lo que su relevancia debe evaluarse en el contexto de gobernanza de IA y documentación de modelos, no como alternativa a LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular basado en scikit-learn (algoritmo concreto no disponible) |
| Parametros totales | No disponible (modelo de machine learning clásico, no neuronal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada tabular) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible en el repositorio (se referencia un fichero firmado con SHA-256 en `drdavidprivacy/limitwise-model`) |

## Arquitectura y entrenamiento

El modelo se enmarca en la librería `scikit-learn` y en la tarea `tabular-classification`, lo que indica un pipeline de aprendizaje automático clásico sobre datos estructurados (posiblemente árboles de decisión, bosques aleatorios, gradient boosting o regresión logística, aunque el algoritmo específico no se detalla en la información disponible). No hay indicios de arquitectura transformer, MoE ni SSM.

Los datos de entrenamiento se documentan en el dataset `MirandaAI/LimitWise-Data`. No se proporcionan en la información disponible el número de filas, columnas, variables objetivo, particiones de entrenamiento/validación/test ni técnicas de regularización o validación cruzada. Tampoco se indica si hubo ajuste de hiperparámetros, calibración de probabilidades o técnicas de explicabilidad (SHAP, LIME). El contexto del proyecto (gobernanza de IA, model card firmada) sugiere que el énfasis está en la documentación y trazabilidad del modelo más que en innovaciones algorítmicas.

## Capacidades

- Clasificación de datos tabulares (predicción de una variable categórica a partir de features estructuradas).
- Integración con el ecosistema scikit-learn (pipelines, `predict`, `predict_proba`, serialización con joblib/pickle).
- Documentación de gobernanza: model card firmada en PDF y hash SHA-256 del fichero del modelo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No soporta tool calling, function calling ni agentes multi-paso.
- No dispone de modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Evaluación de riesgo crediticio en banca (caso ficticio Corvana Bank): el modelo clasificaría solicitudes o clientes en categorías de riesgo a partir de variables tabulares, integrándose en un flujo de decisión con revisión humana.
- Scoring de elegibilidad en productos financieros: clasificación binaria o multiclase de solicitudes según criterios regulatorios, con trazabilidad documentada mediante la model card firmada.
- Auditoría y gobernanza de IA: el repositorio sirve como ejemplo reproducible de documentación de modelo (model card, hash SHA-256, dataset asociado) para programas de cumplimiento.
- Docencia y formación en gobernanza de IA: uso del modelo y su documentación como material de practicum para enseñar trazabilidad, versionado y firmas de aprobación.
- Clasificación de clientes o transacciones en entornos de pruebas: al ser un modelo educativo con datos públicos, es adecuado para prototipos y sandboxes, no para producción real.
- Detección de patrones en datasets tabulares públicos: útil como baseline en experimentos de clasificación tabular comparando con otros clasificadores de scikit-learn.
- Integración en pipelines de datos: al seguir la API de scikit-learn, puede insertarse en flujos de preprocessing y evaluación con `Pipeline` y `ColumnTransformer`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un clasificador scikit-learn se ejecuta en CPU y su huella de memoria depende del tamaño del dataset y del algoritmo concreto (no disponible).
- GPU recomendadas: no aplica; no se requiere GPU para inferencia.
- Cabe en cualquier equipo consumer: sí, siempre que el algoritmo subyacente y el dataset quepan en RAM (tamaño no disponible).
- Opciones de despliegue: serialización con joblib/pickle y servicio vía FastAPI, Flask o el Space de Hugging Face `drdavidprivacy/limitwise`. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del algoritmo y del volumen de datos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LimitWise v2 (MirandaAI) | Clasificador tabular scikit-learn | No disponible | No aplica | CC-BY-4.0 | Repo HF + Space del programa |
| Clasificadores baseline de scikit-learn (RandomForest, GradientBoosting, LogisticRegression) | Clasificadores tabulares | No aplica | No aplica | BSD-3-Clause (scikit-learn) | Librería estándar |
| XGBoost / LightGBM | Gradient boosting tabular | No aplica | No aplica | Apache 2.0 / MIT | Librerías estándar |
| Modelos AutoML tabulares (p. ej. AutoGluon) | Ensemble tabular | No aplica | No aplica | Apache 2.0 | Librerías estándar |

No se dispone de métricas de rendimiento de LimitWise v2 que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Proyecto educativo: la organización, el sistema y las personas son ficticios; no debe usarse en producción real ni como base para decisiones financieras.
- Los pesos del modelo no están en el repositorio de Hugging Face de MirandaAI; residen en `drdavidprivacy/limitwise-model`, lo que introduce una dependencia externa y un riesgo de disponibilidad.
- El algoritmo concreto y las métricas de evaluación no están documentados en la información disponible, lo que impide evaluar su rendimiento y sus sesgos.
- No se especifican sesgos conocidos ni análisis de fairness, algo especialmente relevante en un contexto de gobernanza de IA y scoring financiero.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de sobreconfianza en las predicciones si no se documenta la calibración de probabilidades.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el carácter educativo y ficticio del proyecto desaconseja su uso en entornos reales.
- No hay soporte multilingüe ni de texto libre; la entrada debe ser tabular y respetar el esquema del dataset `MirandaAI/LimitWise-Data`.
- El tamaño del repositorio es 0,0 GB, lo que confirma que no incluye artefactos de modelo; cualquier despliegue requiere descargar el fichero firmado desde el repositorio del programa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MirandaAI/limitwise-model
- Dataset: https://huggingface.co/datasets/MirandaAI/LimitWise-Data
- Repositorio del modelo firmado: https://huggingface.co/drdavidprivacy/limitwise-model
- Space de demostración: https://huggingface.co/spaces/drdavidprivacy/limitwise
- Model card firmada (PDF en el repositorio): Model-Card.pdf
