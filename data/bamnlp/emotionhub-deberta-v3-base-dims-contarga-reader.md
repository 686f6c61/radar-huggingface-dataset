# bamnlp/emotionhub-deberta-v3-base-dims-contarga-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-dims-contarga-reader` es un clasificador de texto multi-etiqueta especializado en el análisis de emociones y dimensiones de valoración (appraisal) cognitiva, desarrollado por el grupo bamnlp y publicado en Hugging Face. Se construye sobre el modelo base `microsoft/deberta-v3-base`, un transformer encoder de 184 millones de parámetros, y se ajusta específicamente para predecir simultáneamente ocho categorías emocionales y quince dimensiones de appraisal del esquema contarga-15.

El modelo resuelve un problema concreto dentro del análisis de emociones: no se limita a clasificar emociones básicas, sino que descompone la respuesta emocional en dimensiones cognitivas como la súbita aparición del estímulo, la familiaridad, la valencia (agradabilidad/desagradabilidad), la importancia consecuencial, la capacidad de gestión de consecuencias, la urgencia de respuesta o el esfuerzo cognitivo. Esto permite un análisis emocional de granularidad fina orientado a investigación.

Es relevante por su enfoque metodológico: emplea pequeñas capas de salida (heads) sobre el estado oculto del primer token, entrenadas sobre un único corpus (ContArgA), y publica los umbrales de decisión en un fichero `card.json`. Su licencia CC BY 4.0 permite uso comercial con atribución, aunque su entrenamiento sobre un corpus único y su validación limitada (Pearson r de 0,242) lo sitúan como una herramienta de investigación más que como un componente de producción robusto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length 256 en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, heads.pt (capas de salida en PyTorch), card.json (configuración y umbrales) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con atención desacoplada y embeddings relativos, de 184 millones de parámetros. Sobre el estado oculto del primer token de la última capa se aplican capas de salida independientes (una por tarea), cada una compuesta por dropout, una capa lineal del tamaño del estado oculto (768), activación tanh, otro dropout y una capa lineal final del número de dimensiones de la tarea. Las predicciones se obtienen aplicando sigmoide sobre los logits.

El ajuste se realizó sobre el corpus ContArgA (Greschner, Weber y Klinger, 2026, LREC), con semilla 13, y está entrenado sobre un único corpus. Las categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) se deciden aplicando umbrales publicados en `card.json` sobre la salida sigmoide. Las quince dimensiones de appraisal del esquema contarga-15 se mapean desde su escala original de 1 a 5 al rango 0..1. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de ocho categorías emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust.
- Predicción de quince dimensiones de appraisal cognitivo: suddenness, suppression, familiarity, pleasantness, unpleasantness, consequencial_importance, positive_consequentiality, negative_consequentiality, consequence_manageability, internal_check, external_check, response_urgency, cognitive_effort, argument_internal_check, argument_external_check.
- Salidas continuas en el rango 0..1 para todas las dimensiones, con umbrales de decisión configurables para las categorías emocionales.
- Procesamiento de texto en inglés.
- Integración con el ecosistema transformers y con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en psicología afectiva: el modelo permite anotar corpus de texto con dimensiones de appraisal cognitivo (urgencia de respuesta, esfuerzo cognitivo, familiaridad) para estudiar cómo se articulan los procesos evaluativos en el discurso, algo que un clasificador de emociones básicas no captura.
- Análisis de narrativas y sueños: tal como muestra el ejemplo de la model card, puede procesar relatos breves (por ejemplo, sueños) para extraer tanto la emoción dominante como la valoración de súbita aparición o agradabilidad del estímulo.
- Moderación de contenido sensible: la detección de shame_guilt, fear o disgust junto con dimensiones como response_urgency puede ayudar a priorizar revisiones humanas en foros o comunidades, aunque con cautela por su validación limitada.
- Análisis de opiniones y reseñas: la combinación de pleasantness y positive_consequentiality permite enriquecer el análisis de sentimiento tradicional con matices sobre la percepción de consecuencias de un producto o servicio.
- Estudio de argumentación: las dimensiones argument_internal_check y argument_external_check están diseñadas para evaluar la coherencia interna y externa de argumentos, útil en investigación sobre discurso persuasivo.
- Etiquetado asistido de datasets: el modelo puede pre-anotar corpus emocionales en inglés para su posterior revisión humana, reduciendo el coste de anotación manual en proyectos de investigación.
- Extracción de features para modelos downstream: las salidas continuas 0..1 pueden alimentar clasificadores o modelos de regresión en pipelines de análisis de comportamiento.

## Benchmarks y rendimiento

La model card reporta una única métrica de validación: para el esquema contarga-15, una puntuación de 0,242 (Pearson r para dimensiones valoradas, macro-F1 para las de sí/no). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor |
|---|---|
| Validacion contarga-15 (Pearson r / macro-F1) | 0,242 |
| Benchmarks estandar (MMLU, etc.) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,8 GB en fp32 (184 M de parámetros), y alrededor de 0,4 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPU de consumo como GTX 1650, RTX 3050, RTX 4090, así como en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y también puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: transformers (biblioteca nativa), text-embeddings-inference, endpoints compatibles; no se documenta soporte para vLLM, llama.cpp u Ollama (formatos no generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 184 M de parámetros, se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-contarga-reader | 184 M | no disponible | Emociones + appraisal (multi-etiqueta) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base (no ajustado a emociones) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | MIT | Hugging Face |
| SamLowe/roberta-base-go_emotions | ~125 M | 512 tokens | Clasificación multi-etiqueta de 28 emociones | MIT | Hugging Face |

La diferencia principal frente a los clasificadores de emociones convencionales es la incorporación de dimensiones de appraisal cognitivo, ausentes en los modelos comparados. A cambio, su validación es notablemente inferior (0,242) y su entrenamiento se limita a un único corpus, mientras que alternativas como go_emotions se entrenan sobre datasets más amplios y reportan métricas superiores.

## Limitaciones y advertencias

- Validación limitada: la puntuación de 0,242 en contarga-15 es baja y sugiere un rendimiento modesto, especialmente en las dimensiones de appraisal.
- Entrenado sobre un único corpus (ContArgA), lo que reduce la generalización a dominios distintos del de entrenamiento.
- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas o mal calibradas en textos fuera de distribución.
- Sesgos conocidos: no se documentan análisis de sesgos demográficos o culturales; al derivar de deberta-v3-base, puede heredar sesgos de su corpus de preentrenamiento.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- La integración requiere cargar manualmente `heads.pt` y `card.json`, además del modelo transformers; no es un pipeline de un solo paso.
- No debe usarse como único criterio en decisiones sensibles (salud mental, moderación crítica) sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus de entrenamiento: Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC (no se dispone de URL directa en la información proporcionada).
- Sitio del proyecto: emotionanalysis.de (mencionado en la model card).
