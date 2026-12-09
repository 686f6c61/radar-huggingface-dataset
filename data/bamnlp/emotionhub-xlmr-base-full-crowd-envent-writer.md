# bamnlp/emotionhub-xlmr-base-full-crowd-envent-writer

## Resumen

EmotionHub XLM-R Base (crowd-enVent, variante writer) es un clasificador de emociones multietiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg, dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo multilingüe FacebookAI/xlm-roberta-base sobre el corpus crowd-enVent en su variante writer, y resuelve la tarea de asignar una o varias emociones a un texto en inglés, devolviendo una probabilidad independiente por etiqueta.

El modelo emplea una cabeza de clasificación con activación sigmoide (en lugar de softmax) sobre 12 etiquetas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, boredom, pride y relief. Cada etiqueta tiene un umbral ajustado de forma independiente, de modo que la decisión final no es "la clase más probable" sino "todas las emociones cuya probabilidad supera su umbral", con una salvaguarda que devuelve al menos la más probable si ninguna lo alcanza.

Es relevante para investigadores y desarrolladores que necesitan análisis emocional fino en textos en inglés con un modelo compacto (278 millones de parámetros, alrededor de 0,6 GB en float16) que cabe en cualquier GPU consumer y puede desplegarse con transformers o con text-embeddings-inference. Su licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.052.876 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de XLM-RoBERTa base); los ejemplos de uso truncan a 256 |
| Tipos de cuantizacion | pesos publicados en float16; cuantización adicional (int8, GGUF) no disponible en el repo |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas y 278 millones de parámetros, al que se añade una cabeza de clasificación con 12 salidas. La inferencia aplica una sigmoide sobre los logits para obtener una probabilidad por emoción y compara cada una con su umbral específico: anger 0.60, disgust 0.85, fear 0.35, joy 0.35, sadness 0.55, surprise 0.65, shame_guilt 0.60, trust 0.40, none 0.50, boredom 0.50, pride 0.40, relief 0.60.

El fine-tuning se realizó sobre el corpus crowd-enVent (variante writer), descrito en Troiano, Oberländer y Klinger (2023), "Dimensional Modeling of Emotions in Text with Appraisal Theories", Computational Linguistics 49(1). El entrenamiento usó semilla 13 y el conjunto de etiquetas combina las etiquetas compartidas del ecosistema emotionanalysis.de con las etiquetas propias del corpus que no tienen equivalente en el conjunto común. No se documentan en la información disponible detalles sobre volumen de tokens, composición exacta del dataset ni uso de RLHF o DPO (no aplicable habitualmente en clasificación).

## Capacidades

- Clasificación multietiqueta de emociones en inglés: devuelve una probabilidad independiente para cada una de las 12 etiquetas.
- Decisión basada en umbrales ajustados por etiqueta, lo que permite detectar emociones coexistentes (por ejemplo, joy y trust a la vez).
- Etiqueta "none" para textos sin carga emocional clara.
- Etiquetas adicionales propias del corpus (boredom, pride, relief) además del conjunto compartido de emotionanalysis.de.
- Procesamiento por lotes con truncamiento configurable (los ejemplos usan max_length 256).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades de visión, audio ni modo thinking.
- Multilingüe limitado: aunque el modelo base es multilingüe, esta versión solo está entrenada y validada para inglés.

## Casos de uso

- Análisis de sentimiento fino en reseñas de productos: el modelo distingue entre emociones como anger, disgust o disappointment-adjacent (sadness) en lugar de un simple positivo/negativo, útil para priorizar quejas graves en un panel de atención al cliente.
- Moderación de comunidades y foros: detectar mensajes con alta probabilidad de anger o disgust para revisión humana, aprovechando los umbrales conservadores (disgust 0.85) que reducen falsos positivos.
- Monitorización de reputación de marca en redes sociales: procesar lotes de menciones en inglés y agregar la distribución de emociones (trust, joy, fear) por periodo temporal.
- Investigación en psicología computacional: el corpus de origen (crowd-enVent) está vinculado a teorías de appraisal, por lo que el modelo sirve para estudios que relacionan emoción y dimensión valorativa en texto.
- Enriquecimiento de datasets para entrenamiento de otros modelos: etiquetar automáticamente grandes volúmenes de texto en inglés con emociones multietiqueta antes de una revisión manual.
- Análisis de feedback de empleados o encuestas abiertas: detectar señales de boredom, shame_guilt o pride en comentarios internos, emociones que los clasificadores binarios de sentimiento no capturan.
- Filtrado previo en pipelines de atención al cliente: enrutar tickets con fear o sadness elevados a agentes especializados, dado que el modelo es lo bastante pequeño para ejecutarse en CPU o GPU modesta con baja latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.593 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de clasificación y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en float16; aproximadamente 1,2 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, T4, A100 o H100, aunque estas últimas están sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (el repo está marcado como endpoints_compatible), y servidores de inferencia estándar de Hugging Face. No se documenta soporte GGUF/llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (278 millones de parámetros) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-crowd-envent-writer | 278 M | 512 | Clasificación multietiqueta de emociones (12 etiquetas) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (sin cabeza de emoción) | MIT | Hugging Face |
| Otras variantes emotionhub de BamNLP | no disponible | no disponible | Clasificación de emociones sobre otros corpus | no disponible | Hugging Face |

No se dispone de datos de rendimiento de modelos alternativos comparables en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo inglés: aunque el modelo base es multilingüe, esta versión no está validada para otros idiomas y su uso fuera del inglés puede degradar gravemente los resultados.
- Macro-F1 de validación de 0.593: es un rendimiento moderado; no debe usarse como única fuente de decisión en aplicaciones sensibles sin revisión humana.
- Riesgo de falsos negativos y positivos derivado de umbrales ajustados sobre un corpus concreto; los umbrales pueden no transferirse bien a dominios distintos del de entrenamiento.
- Sesgos potenciales heredados del corpus crowd-enVent (anotaciones de multitud, posible sobrerrepresentación de ciertos registros) y del modelo base XLM-RoBERTa.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling; cualquier expectativa de ese tipo es un error de uso.
- Licencia CC BY 4.0: permite uso comercial con atribución; además, la model card pide citar los papers de los corpus de entrenamiento, lo que conviene respetar en publicaciones.
- El rendimiento en textos largos está limitado por el truncamiento (512 tokens máximo, 256 en los ejemplos); textos más largos pierden información.
- No se documentan procesos de mitigación de sesgos ni evaluaciones de robustez fuera del conjunto de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-crowd-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset crowd-enVent (writer): https://www.emotionanalysis.de/datasets/#crowd-envent@writer
- Paper de referencia: Troiano, Oberländer, Klinger (2023), "Dimensional Modeling of Emotions in Text with Appraisal Theories", Computational Linguistics 49(1), https://doi.org/10.1162/coli_a_00461
