# cecilcecill/netflix-maturity-rating-classifier

## Resumen

El modelo `cecilcecill/netflix-maturity-rating-classifier` es un clasificador tabular multiklase basado en un Random Forest optimizado mediante Grid Search, publicado en Hugging Face por el usuario cecilcecill. Su objetivo es predecir la calificación de edad (maturity rating) de títulos del catálogo de Netflix en cinco niveles: U, U/A 7+, U/A 13+, U/A 16+ y A (adultos). Se presenta como una herramienta de triaje automatizado para equipos de operaciones y cumplimiento de contenido, no como un sistema generativo.

Técnicamente no es un modelo de lenguaje ni una red neuronal: es un pipeline de scikit-learn (versión 1.6.1) que combina One-Hot Encoding sobre seis variables de metadatos con un Random Forest de 300 árboles y profundidad máxima 10. El repositorio ocupa 0.0 GB y los artefactos se distribuyen en formato joblib, no en safetensors ni GGUF.

Su relevancia es limitada y muy específica: sirve como ejemplo de clasificación ordinal aplicada a metadatos de catálogo, con un rendimiento moderado (accuracy de 0.4707 y F1 macro de 0.4804 en test) y una tolerancia de ±1 nivel del 82,67%. No está pensado para inferencia conversacional ni para integrarse en stacks de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn 1.6.1) con One-Hot Encoding previo |
| Parametros totales | no disponible (300 estimadores, max_depth=10; el número exacto de nodos no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica; artefactos en joblib |
| Idiomas soportados | en, id (según tags del repositorio; el modelo opera sobre metadatos, no sobre texto libre) |
| Licencia | no disponible |
| Formato de pesos | joblib (modelo, feature_names y metadata serializados) |

## Arquitectura y entrenamiento

El modelo es un Random Forest de clasificación multiklase con 300 estimadores, profundidad máxima 10, `min_samples_leaf=1` y `class_weight='balanced'` para compensar el desbalance de clases (la clase U representa el 3,9% y la clase A el 29,0%). La selección de hiperparámetros se realizó mediante Grid Search con validación cruzada. La entrada son 6 features de metadatos (Main Genre, orig_lang, Release Year, n_subgenre, n_audio, has_audio_desc) que tras One-Hot Encoding se expanden a 23 columnas.

El entrenamiento se realizó sobre el dataset público "Netflix Data new.csv" (procedente de Kaggle, `shivamb/netflix-shows`), con 6.403 filas divididas en 5.122 de entrenamiento y 1.281 de test mediante split estratificado 80:20 con `random_state=42`. No hay datos sobre número de tokens (no aplica), composición detallada del dataset más allá del recuento, ni fases de RLHF/DPO. No se documenta ninguna innovación técnica destacable más allá del tuning de hiperparámetros.

## Capacidades

- Clasificación multiklase en 5 niveles ordinales de calificación de edad (U, U/A 7+, U/A 13+, U/A 16+, A).
- Predicción de probabilidades por clase mediante `predict_proba`, útil para umbrales de decisión ajustables.
- Triaje automatizado de nuevos títulos a partir de metadatos de catálogo.
- Detección de posibles inconsistencias de etiquetado en catálogos existentes.
- Funciona exclusivamente con datos tabulares; no procesa texto, imágenes ni audio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al etiquetado de features (en, id); no hay comprensión de texto.

## Casos de uso

- Triaje previo de nuevos títulos: dado un conjunto de metadatos (género, idioma, año, número de subgéneros y pistas de audio), el modelo genera una probabilidad por cada nivel de edad para priorizar la revisión manual de los casos ambiguos.
- Auditoría de catálogo: aplicar el modelo a todo el catálogo existente y marcar discrepancias entre la etiqueta real y la predicha para revisión por parte del equipo de compliance.
- Filtro de seguridad para perfiles infantiles: usar la probabilidad de la clase A como señal de alarma; si supera un umbral configurable, el título se envía a revisión humana antes de exponerse en perfiles Kids.
- Enriquecimiento de pipelines de ingesta: integrar el modelo como paso previo en un ETL que procese metadatos de nuevos títulos y asigne una calificación provisional antes de la revisión editorial.
- Análisis de sesgo de etiquetado: comparar la distribución de predicciones frente a las etiquetas reales por género o idioma para detectar patrones de sobrerrepresentación o infrarepresentación de ciertos ratings.
- Prototipado rápido de clasificadores tabulares: servir como baseline reproducible (scikit-learn + joblib) para equipos que quieran comparar modelos más complejos sobre el mismo dataset.
- Docencia y experimentación: ejemplo didáctico de pipeline completo con One-Hot Encoding, Random Forest, Grid Search y evaluación con métricas macro y ponderadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (1.281 títulos):

| Modelo | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted F1 |
|---|---|---|---|---|---|
| Random Forest (sin tuning) | 0.4496 | 0.4657 | 0.4522 | 0.4573 | 0.4477 |
| Random Forest (final, tuned) | 0.4707 | 0.4768 | 0.5206 | 0.4804 | 0.4580 |

Dato adicional: la accuracy con tolerancia de ±1 nivel de edad es del 82,67%, lo que indica que la mayoría de los errores se producen entre clases adyacentes. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y el modelo joblib es de tamaño reducido (no se especifica el tamaño exacto del artefacto).
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio HTTP con FastAPI o Flask, o integración en pipelines de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un Random Forest de 300 árboles y profundidad 10, la inferencia por muestra debería ser del orden de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, podría compararse con otros clasificadores tabulares de scikit-learn (Gradient Boosting, XGBoost, LightGBM) o con regresores ordinales, pero no se han publicado resultados de estos sobre el mismo dataset en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netflix-maturity-rating-classifier | no disponible | no aplica | Accuracy 0.4707, F1 macro 0.4804 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No utiliza texto de sinopsis ni indicadores explícitos de violencia o lenguaje; solo metadatos estructurales, lo que limita la discriminación entre clases adyacentes (U/A 13+, U/A 16+, A) en géneros como Drama o Comedy.
- El modelo se entrenó con el esquema de calificación de India (U, U/A 7+, U/A 13+, U/A 16+, A) sobre un catálogo dominado por títulos de 2016-2024; no es directamente transferible a otros esquemas (por ejemplo, MPAA o PEGI) sin reentrenamiento.
- Las relaciones aprendidas son correlacionales, no causales; no debe usarse como único criterio para decisiones automáticas de censura o bloqueo sin supervisión humana (human-in-the-loop).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas sistemáticas en clases minoritarias (U, 3,9% del dataset).
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- El rendimiento es moderado (accuracy 0.4707); un uso en producción requeriría umbrales de confianza y revisión humana.
- Sesgos potenciales derivados del dataset de origen (catálogo Netflix India) que pueden no reflejar la distribución global de títulos.

## Enlaces

- Hugging Face: https://huggingface.co/cecilcecill/netflix-maturity-rating-classifier
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/shivamb/netflix-shows
- Documentación de scikit-learn: https://scikit-learn.org/stable/
