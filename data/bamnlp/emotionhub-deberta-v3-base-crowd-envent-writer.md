# bamnlp/emotionhub-deberta-v3-base-crowd-envent-writer

## Resumen

El modelo `emotionhub-deberta-v3-base-crowd-envent-writer` es un clasificador de emociones multilabel en inglés desarrollado por BamNLP (Universidad de Bamberg), dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning de `microsoft/deberta-v3-base` sobre el corpus crowd-enVent (variante writer), un conjunto de anotaciones humanas de emociones en texto con modelado dimensional basado en teorías de appraisal. El modelo resuelve una tarea de clasificación de emociones con nueve etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none), devolviendo una probabilidad independiente por emoción mediante una sigmoide sobre los logits.

Con 184 millones de parámetros, pesos en float16 y un tamaño de repositorio de 0,7 GB, es un modelo compacto pensado para inferencia eficiente en CPU o GPU de consumo. La relevancia actual radica en su enfoque multilabel con umbrales calibrados por etiqueta, lo que permite detectar emociones coexistentes en un mismo texto, algo que los clasificadores softmax tradicionales no capturan. La validación reporta un macro-F1 de 0,682.

La licencia CC BY 4.0 facilita su uso comercial con atribución, y su integración con transformers y text-embeddings-inference lo hace desplegable en pipelines estándar. No obstante, su alcance está limitado al inglés y a un dominio de anotación específico (corpus crowd-enVent), lo que condiciona su generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), clasificación de secuencias |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | Pesos en float16; cuantizaciones adicionales (GGUF, INT8) no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multilabel (9 etiquetas) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales calibrados | anger 0.50, disgust 0.85, fear 0.25, joy 0.10, sadness 0.85, surprise 0.45, shame_guilt 0.25, trust 0.10, none 0.50 |
| Modelo base | microsoft/deberta-v3-base |
| Tamaño del repositorio | 0,7 GB |
| Descargas | 7 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de DeBERTa-v3-base, un transformer encoder con atención disentangled y embeddings de posición relativos. Sobre la representación del token especial de clasificación se aplica una cabeza lineal que produce nueve logits, uno por emoción, y la activación es sigmoide (no softmax), lo que convierte la tarea en multilabel: cada emoción se predice de forma independiente si su probabilidad supera un umbral ajustado específicamente por etiqueta.

El entrenamiento se realizó sobre el corpus crowd-enVent (variante writer), descrito en Troiano, Oberländer y Klinger (2023), "Dimensional Modeling of Emotions in Text with Appraisal Theories", publicado en Computational Linguistics 49(1). La model card indica una semilla fija (seed 13) y pesos guardados en float16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en clasificación). La innovación destacable es el uso de umbrales calibrados por emoción en lugar de un umbral global, lo que compensa el desbalance de clases del corpus.

## Capacidades

- Clasificación de emociones multilabel: devuelve una probabilidad independiente para cada una de las nueve etiquetas.
- Detección de emociones coexistentes: al usar sigmoide por etiqueta, puede predecir varias emociones simultáneamente en un mismo texto.
- Umbrales ajustados por etiqueta para mejorar la precisión en clases minoritarias.
- Fallback al argmax: si ninguna emoción supera su umbral, se devuelve la más probable.
- Procesamiento por lotes con tokenizer y truncamiento configurable (el ejemplo usa max_length=256).
- Integración con `text-embeddings-inference` y endpoints compatibles.
- Capacidad monolingüe: solo inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- No dispone de visión, audio ni modo thinking.

## Casos de uso

- Análisis de sentimiento emocional en reseñas de productos: el modelo clasifica cada reseña en una o varias emociones (por ejemplo, joy y trust simultáneamente), lo que permite segmentar la opinión del cliente más allá de la polaridad positiva/negativa.
- Moderación de comunidades y foros: detección de anger o disgust en comentarios para priorizar revisión humana, usando los umbrales calibrados para reducir falsos positivos en clases sensibles.
- Monitorización de atención al cliente: análisis por lotes de transcripciones o correos en inglés para identificar picos de sadness o shame_guilt y activar protocolos de escalado.
- Investigación en psicología computacional: el modelo está entrenado sobre un corpus con anotación dimensional y appraisal, por lo que sirve como baseline reproducible para estudios de emoción en texto.
- Análisis de redes sociales y encuestas abiertas: clasificación masiva de respuestas de texto libre en inglés para agregar distribuciones emocionales por segmento demográfico.
- Enriquecimiento de datasets para entrenamiento de otros modelos: etiquetado automático de emociones como característica auxiliar en pipelines de NLP (por ejemplo, features para un clasificador de churn o de riesgo).
- Detección de contenido potencialmente dañino: la emoción fear o anger puede usarse como señal complementaria en sistemas de triaje de contenido.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Validación macro-F1 (crowd-enVent writer) | 0,682 | Único dato reportado en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4–0,8 GB en float16 (184 M de parámetros × 2 bytes), más overhead de activaciones según el tamaño de lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles de Hugging Face; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU para lotes moderados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-crowd-envent-writer | 184 M | No disponible | Clasificación multilabel de emociones (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base-crowd-envent-reader (variante del mismo proyecto) | No disponible en la información | No disponible | Clasificación multilabel de emociones (en) | No disponible | Hugging Face (referencia del proyecto) |
| microsoft/deberta-v3-base | 184 M | 512 tokens (arquitectura base) | Modelo base sin fine-tuning para clasificación | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros clasificadores de emoción en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre un corpus anotado por una comunidad concreta (crowd-enVent), puede heredar sesgos culturales y de anotación de esa población.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir falsos positivos o negativos en emociones sutiles o irónicas.
- Limitación de idioma: solo inglés; su uso en otros idiomas no está validado.
- Limitación de dominio: el corpus de entrenamiento es específico (textos con anotación dimensional y appraisal), por lo que la generalización a otros dominios (por ejemplo, lenguaje técnico o jerga) puede degradarse.
- Umbrales fijos: los umbrales calibrados están pensados para el corpus de validación; en producción conviene reajustarlos según la distribución objetivo.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar los papers de los corpus de entrenamiento según indica la model card.
- Caveat de producción: el modelo trunca a 256 tokens en el ejemplo, por lo que textos largos pierden información; verificar la longitud máxima soportada antes de desplegar.
- Popularidad baja (7 descargas, 0 likes): no hay validación comunitaria extensa ni reportes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-crowd-envent-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper de referencia: Troiano, Oberländer, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1).
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
