# Mey1313/credit-card-default-predict

## Resumen

El "Credit Card Default Predictor" es un modelo de clasificación binaria tabular desarrollado por el usuario Mey1313 y publicado en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un clasificador Random Forest serializado con joblib que predice si un cliente de tarjeta de crédito incurrirá en impago (*default*) el mes siguiente, a partir de datos demográficos e historial financiero. El modelo se entrena sobre el conocido dataset "Default of Credit Card Clients" del UCI Machine Learning Repository (30.000 filas y 25 columnas, clientes de Taiwán).

El modelo resuelve un problema clásico de scoring crediticio: dada una instantánea de variables demográficas (sexo, educación, estado civil, edad), estados de pago mensuales (`PAY_0` a `PAY_6`), importes de facturación (`BILL_AMT1` a `BILL_AMT6`) e importes de pagos previos (`PAY_AMT1` a `PAY_AMT6`), devuelve una etiqueta binaria (0 = no impago, 1 = impago). Es relevante como referencia reproducible de un pipeline de machine learning tabular con ajuste de hiperparámetros y tratamiento de desbalance de clases, más que por su rendimiento absoluto.

El repositorio es de tamano practicamente nulo (0.0 GB reportados) y no cuenta con descargas ni interacciones. La model card esta redactada en indonesio y declara el idioma `id`, aunque el dataset subyacente es de clientes taiwaneses. No se especifica licencia, lo que condiciona su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn), ajustado con RandomizedSearchCV y validación cruzada 5-fold |
| Parametros totales | no disponible (número de árboles y profundidad no declarados) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (no es un modelo neuronal; serialización joblib) |
| Idiomas soportados | `id` (declarado en la model card); los datos de entrenamiento son de Taiwán |
| Licencia | no disponible |
| Formato de pesos | joblib (`.joblib`), requiere scikit-learn 1.6.1 |

## Arquitectura y entrenamiento

La arquitectura es un ensamblado de tipo Random Forest sobre 23 variables de entrada (las 25 columnas del dataset menos el identificador y la variable objetivo). El autor indica que los hiperparámetros se seleccionaron mediante `RandomizedSearchCV` con validación cruzada de 5 pliegues, y que se aplicó `class_weight='balanced'` para mitigar el desbalance entre clases (aproximadamente 22% de impagos en el dataset original). El pipeline incluye un `scaler` serializado aparte, lo que sugiere escalado de las variables numéricas antes de la predicción.

El entrenamiento se realiza sobre el dataset público "Default of Credit Card Clients" (UCI/Kaggle), con 30.000 registros y 25 columnas. No se documenta el número exacto de árboles, la profundidad máxima, el criterio de impureza ni la partición train/test empleada, más allá de que existen métricas reportadas sobre un conjunto de test. No hay evidencia de técnicas de calibración de probabilidades, validación temporal ni análisis de deriva (*drift*).

## Capacidades

- Clasificación binaria tabular: predice impago (1) o no impago (0) a partir de 23 variables financieras y demográficas.
- Manejo de desbalance de clases mediante pesos balanceados, orientado a reducir falsos negativos.
- Pipeline reproducible: incluye modelo, escalador y lista de nombres de features como artefactos joblib separados.
- Integración con Python vía `joblib.load` y `scikit-learn`, apto para entornos de ciencia de datos convencionales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- No tiene capacidades multilingües en sentido estricto: es un modelo numérico, el campo `id` es meramente declarativo.

## Casos de uso

- Scoring crediticio en entidades financieras: el modelo puede puntuar solicitudes o carteras existentes usando el historial de pagos y facturación de los últimos seis meses, devolviendo una probabilidad de impago para priorizar revisiones manuales.
- Sistemas de alerta temprana en cobranza: integrado en un job batch mensual, permite identificar clientes con alta probabilidad de impago y activar campañas preventivas antes del cierre de facturación.
- Segmentación de riesgo para campañas de retención: combinando la predicción con reglas de negocio, se pueden agrupar clientes por probabilidad y diseñar acciones diferenciadas (renegociación, límites, etc.).
- Prototipado y benchmarking de pipelines tabulares: sirve como línea base reproducible (Random Forest con `RandomizedSearchCV`) frente a la que comparar modelos más complejos como XGBoost, LightGBM o redes tabulares.
- Docencia y formación en machine learning aplicado a finanzas: el repositorio incluye modelo, scaler y features, lo que facilita reproducir el flujo completo de preprocesado, entrenamiento y evaluación.
- Análisis exploratorio de factores de riesgo: la importancia de variables del Random Forest (si se expone) puede orientar hipótesis sobre qué variables (`PAY_X`, `BILL_AMT_X`) pesan más en la probabilidad de impago.
- Validación de hipótesis en investigación académica: útil como referencia rápida sobre el dataset UCI de impago de tarjetas para comparar métricas publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 78,43% |
| Precision (clase 1) | 51,11% |
| Recall (clase 1) | 57,50% |
| F1-score (clase 1) | 54,11% |
| Falsos positivos | 730 |
| Falsos negativos | 564 |

No se aportan resultados comparativos con otros modelos (XGBoost, regresión logística, etc.) ni matrices de confusión completas. No se han publicado benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo tabular serializado con joblib que se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna es suficiente para inferencia en lote sobre decenas de miles de filas.
- Memoria RAM: unos pocos cientos de MB en función del número de árboles del bosque (no declarado).
- Cabe en cualquier equipo de consumo, incluidos portátiles básicos y entornos serverless.
- Opciones de despliegue: scripts Python con `scikit-learn` y `joblib`; también es posible exportarlo a ONNX o a un formato servible con FastAPI, Flask o BentoML, aunque no se documenta.
- Latencia y throughput: no disponibles; en la práctica, un Random Forest sobre 23 features suele resolver inferencias individuales en el orden de milisegundos, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mey1313/credit-card-default-predict | Random Forest (tabular) | no disponible | no aplica | no disponible | Hugging Face |
| XGBoost / LightGBM (referencias habituales sobre el mismo dataset) | Gradient boosting (tabular) | no aplica | no aplica | Apache 2.0 / MIT | Bibliotecas open source |
| Regresión logística (línea base clásica) | Modelo lineal (tabular) | no aplica | no aplica | según implementación | Bibliotecas open source |

No se dispone de métricas comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos potenciales: el dataset incluye variables sensibles como `SEX`, `EDUCATION`, `MARRIAGE` y `AGE`; su uso en producción puede derivar en discriminación si no se audita y se aplican controles de equidad.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede producir predicciones erróneas con alta confianza; no se documenta calibración de probabilidades.
- Dependencia fuerte de `PAY_X`: el propio autor advierte que el modelo es muy sensible a los patrones históricos de retraso en pagos y no captura cambios macroeconómicos repentinos.
- Restricción de versión: el modelo se serializó con scikit-learn 1.6.1; cargarlo con otra versión puede provocar errores de incompatibilidad.
- Licencia no declarada: no se puede asumir uso comercial libre; es necesario contactar con el autor.
- Cobertura limitada: entrenado con datos de Taiwán (2005), por lo que la generalización a otras geografías o periodos no está validada.
- Repositorio con 0 descargas y sin mantenimiento aparente; sin issues ni documentación adicional.
- No se especifica la partición train/test ni el procedimiento exacto de evaluación, lo que dificulta la reproducibilidad estricta de las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/Mey1313/credit-card-default-predict
- Dataset original en Kaggle: https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset
- Repositorio UCI Machine Learning: https://archive.ics.uci.edu/ml/datasets/default+of+credit+card+clients
