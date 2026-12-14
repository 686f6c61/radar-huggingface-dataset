# Arcticc08/prediksi-deposito-bank

## Resumen

`Arcticc08/prediksi-deposito-bank` es un clasificador tabular binario basado en Random Forest, desarrollado por Sylwina Arctic Tanamas para la asignatura Business Data Science (MN1135) del programa de Management. El modelo predice si un cliente bancario contratará un depósito a plazo tras ser contactado en una campaña de telemarketing, y está pensado como herramienta de apoyo para equipos de marketing que necesitan priorizar qué clientes requieren seguimiento.

Técnicamente no es un modelo de lenguaje ni una red neuronal: es un pipeline de scikit-learn compuesto por un `RandomForestClassifier` (100 árboles, `class_weight='balanced'`, `min_samples_leaf=5`) más un `StandardScaler` y un One-Hot Encoding con `drop='first'`, serializado con joblib. Se entrenó sobre el dataset público Bank Marketing de UCI (45.211 filas, 16 variables de entrada) y alcanza un ROC AUC de 0,9294 y un F1 de 0,6071 para la clase positiva en el conjunto de test.

Su relevancia es limitada pero concreta: es un ejemplo reproducible y bien documentado de clasificación tabular desbalanceada, con métricas honestas, código de inferencia y una app Gradio incluida. Resulta útil como referencia docente o como línea base (baseline) para problemas de propensión en banca, no como componente de producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), pipeline con StandardScaler y One-Hot Encoding |
| Parametros totales | No disponible (100 árboles; no se reporta número de nodos ni parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, 16 variables de entrada) |
| Tipos de cuantizacion | No aplica; serialización en joblib |
| Idiomas soportados | No disponible (dataset original en inglés, nombres de columna en inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | joblib (`model_rf_deposito.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |
| Tarea | Clasificación binaria tabular (`tabular-classification`) |
| Hiperparámetros | `n_estimators=100`, `max_depth=None`, `min_samples_leaf=5`, `class_weight='balanced'` |
| Ajuste de hiperparámetros | GridSearchCV, 5 folds, scoring F1 |
| Versión requerida | scikit-learn 1.6.1 |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de 100 árboles sin límite de profundidad y con `min_samples_leaf=5`, ajustado mediante `GridSearchCV` con validación cruzada de 5 folds y F1 como métrica de selección. El pipeline de preprocesamiento estandariza las variables numéricas con `StandardScaler` y codifica las categóricas con One-Hot Encoding (`drop='first'`), lo que produce 42 columnas finales a partir de las 16 variables originales.

El entrenamiento se realizó sobre el dataset Bank Marketing (`bank-full.csv`, UCI Machine Learning Repository): 45.211 filas, 16 features y una variable objetivo binaria `y` con aproximadamente un 11,7 % de positivos. La partición fue 80/20 estratificada por la clase objetivo con `random_state=42` (36.168 filas de entrenamiento y 9.043 de test). No se menciona uso de datos externos, aumentación ni técnicas de remuestreo más allá del ponderado de clases.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de que un cliente contrate un depósito a plazo (`predict_proba`).
- Manejo explícito de desbalance de clases mediante `class_weight='balanced'`.
- Preprocesamiento integrado: estandarización de numéricas y One-Hot Encoding de categóricas con nombres de columna consistentes (`feature_names.joblib`).
- Inferencia por fila individual mediante la función `siapkan_baris` documentada en la model card.
- Aplicación Gradio incluida (`app.py`) para pruebas interactivas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo generativo.
- No hay capacidad multilingüe: las variables categóricas están en inglés y corresponden a categorías del dataset original.

## Casos de uso

- Priorización de seguimiento telefónico: una vez registrada la duración de la llamada (`duration`), el modelo estima la probabilidad de contratación y permite ordenar la cola de reintentos del equipo comercial. Es su uso principal declarado por el autor.
- Análisis exploratorio de campañas de marketing: sirve como baseline para comparar modelos más complejos (XGBoost, LightGBM) sobre el mismo dataset y medir la mejora en F1 y ROC AUC.
- Docencia y formación en ciencia de datos: ejemplo completo de pipeline con preprocesamiento, GridSearchCV, métricas apropiadas para clases desbalanceadas y despliegue con Gradio.
- Segmentación de clientes para experimentos A/B: asignar presupuesto de campaña según la probabilidad predicha, con la cautela de que la precisión es baja (~49 %).
- Prototipado rápido de scoring de propensión: gracias a la serialización en joblib y a la app Gradio, se puede montar una demo funcional en minutos para validar con stakeholders.
- Auditoría de sesgo y calidad de datos: el modelo permite estudiar qué variables (edad, saldo, tipo de contacto, resultado de campañas previas) correlacionan con la contratación en el dataset de UCI.
- Integración en un pipeline de scikit-learn más amplio: al ser un estimador estándar, se puede envolver en `Pipeline` y reentrenar con nuevos datos si se dispone de ellos.

## Benchmarks y rendimiento

Métricas reportadas por el autor sobre el conjunto de test (9.043 filas):

| Metrica | Valor |
|---|---|
| F1-score (clase yes) | 0.6071 |
| Recall (clase yes) | 0.7958 |
| Precision (clase yes) | 0.4907 |
| Accuracy | 0.8795 |
| ROC AUC | 0.9294 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es CPU-only y ocupa pocos megabytes (repo de 0,0 GB).
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo: portátil, contenedor pequeño o función serverless.
- Despliegue: Python con scikit-learn 1.6.1, pandas, numpy, joblib y huggingface_hub; app Gradio incluida (`python app.py`).
- Latencia y throughput: no disponibles en la información proporcionada; para un Random Forest de 100 árboles sobre 42 features se espera del orden de milisegundos por inferencia en CPU, pero no hay medición publicada.
- Alternativas de servicio: FastAPI, Flask, BentoML o cualquier framework que cargue el joblib; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Arcticc08/prediksi-deposito-bank | Random Forest (sklearn) | No disponible (100 árboles) | No aplica | F1 0.6071, ROC AUC 0.9294 | CC-BY-4.0 | Hugging Face |
| Regresión logística sobre Bank Marketing | Modelo lineal | No disponible | No aplica | No disponible en esta ficha | No disponible | No disponible |
| XGBoost/LightGBM sobre Bank Marketing | Gradient boosting | No disponible | No aplica | No disponible en esta ficha | No disponible | No disponible |

No se dispone de comparativas publicadas en la información proporcionada; los modelos alternativos de la tabla son referencias genéricas de la misma categoría (clasificación tabular sobre Bank Marketing) y no se han verificado sus métricas.

## Limitaciones y advertencias

- Fuga de información temporal: la variable `duration` (duración de la llamada) es la más influyente y solo se conoce después de contactar al cliente. El modelo no sirve para seleccionar clientes antes del primer contacto, solo para priorizar seguimientos.
- Precisión baja (~49 %): aproximadamente la mitad de los clientes marcados como "yes" no contratan. El recall (~80 %) deja sin detectar en torno al 20 % de los positivos reales.
- Threshold por defecto de 0,5: no se ha optimizado para el coste de falsos positivos o falsos negativos del negocio.
- Generalización limitada: los datos provienen de una única entidad bancaria en Portugal entre 2008 y 2010; no hay garantía de validez para otros bancos, países o periodos.
- Correlación, no causalidad: las relaciones aprendidas no deben interpretarse como relaciones causales.
- Dependencia de versión: el joblib solo es compatible con scikit-learn 1.6.1; versiones distintas pueden fallar al cargar.
- Sin soporte multilingüe ni de texto libre: las variables categóricas están fijadas al vocabulario del dataset original.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no hay restricciones adicionales declaradas, pero conviene revisar la atribución requerida al autor y a la fuente del dataset (UCI).
- Sesgos potenciales: el dataset puede reflejar sesgos históricos de la entidad y del periodo; no se ha realizado auditoría de equidad.

## Enlaces

- Hugging Face: https://huggingface.co/Arcticc08/prediksi-deposito-bank
- Dataset Bank Marketing (UCI): https://archive.ics.uci.edu/dataset/222/bank+marketing
