# alphaedge-ai/mmBERT-small-bos-32768

## Resumen

`alphaedge-ai/mmBERT-small-bos-32768` es una versión recortada (trimmed) del codificador multilingüe `jhu-clsp/mmBERT-small`, especializada en bosnio mediante reducción de vocabulario. El proceso de trimming elimina los tokens poco frecuentes en el idioma objetivo y reduce el vocabulario de 256.000 a 32.768 tokens, lo que se traduce en una disminución del 87,20 % en el tamaño del vocabulario y del 61,01 % en el número total de parámetros (de 140.493.696 a 54.772.608).

El modelo conserva la arquitectura ModernBERT del original y se distribuye como modelo de extracción de características y fill-mask, con pesos en safetensors y licencia MIT. Su interés radica en que permite desplegar un codificador multilingüe moderno en entornos con memoria limitada para tareas en bosnio, a costa de perder cobertura en otros idiomas.

La reducción se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del bosnio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica relación `quantized` respecto al base) |
| Idiomas soportados | bs (bosnio) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del `jhu-clsp/mmBERT-small`: un encoder transformer con mejoras modernas (atención con rotary embeddings, capas normalizadas y eficiencia computacional) orientado a representaciones de texto. No se ha reentrenado desde cero; es un derivado del modelo base con el vocabulario reducido.

El trimming se aplica sobre el vocabulario y la matriz de embeddings: se seleccionan los 32.768 tokens más relevantes para el bosnio a partir de 200.000 textos de `lbourdois/fineweb-2-trimming`, y se recortan las filas correspondientes de la capa de embeddings y de la cabeza de salida. El resultado conserva el comportamiento del modelo original en bosnio con una huella de memoria mucho menor. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Extracción de características (embeddings) para texto en bosnio.
- Rellenado de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream: clasificación, similitud semántica, recuperación de información y NER.
- Soporte multilingüe limitado: el vocabulario recortado está optimizado para bosnio, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de capacidades generativas, de razonamiento multi-paso, tool calling ni agentes, al ser un encoder.
- No se mencionan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Clasificación de textos en bosnio: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística o MLP) en tareas como moderación de contenido o categorización de noticias, aprovechando su reducido tamaño para despliegue en CPU.
- Búsqueda semántica y recuperación: generar embeddings de documentos y consultas en bosnio para un motor de búsqueda vectorial, con una huella de memoria un 61 % menor que el modelo original.
- Rellenado de máscaras para corrección o autocompletado: emplear la cabeza fill-mask para sugerir tokens en textos bosnios, útil en herramientas de edición o asistencia de escritura.
- Extracción de entidades nombradas (NER): afinar el encoder con una cabeza de token classification para detectar personas, organizaciones y lugares en corpus bosnios.
- Análisis de sentimiento en reseñas: ajustar el modelo con un conjunto etiquetado en bosnio para monitorizar opiniones en plataformas locales.
- Agrupamiento y deduplicación de documentos: calcular embeddings de grandes colecciones de textos bosnios y agrupar por similitud, con menor coste de memoria que el modelo base.
- Sistemas de recomendación de contenido: representar ítems textuales (titulares, descripciones) en bosnio para calcular similitud entre usuarios e ítems.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,22 GB para los 54,8 M de parámetros; en fp16/bf16 alrededor de 0,11 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; para lotes grandes se puede usar cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: `transformers` (según la model card), y por compatibilidad con safetensors, también ONNX Runtime o TorchScript tras conversión; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bos-32768 | 54.772.608 | 32.768 | bs | MIT | no disponible |
| jhu-clsp/mmBERT-small (base) | 140.493.696 | 256.000 | multilingüe | no disponible en la información | no disponible |
| Otros encoders bosnios (p. ej. BERTić) | no disponible | no disponible | bs/hr/sr | no disponible | no disponible |

El modelo recortado reduce parámetros y vocabulario respecto al base, manteniendo la licencia MIT, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en bosnio; el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un encoder, no genera texto libre ni soporta razonamiento multi-paso, tool calling o agentes.
- No se han publicado benchmarks que validen la equivalencia de rendimiento con el modelo original en bosnio.
- Riesgo de sesgos heredados del corpus de entrenamiento original de mmBERT y del conjunto de minería `lbourdois/fineweb-2-trimming`.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `jhu-clsp/mmBERT-small` y del dataset utilizado.
- La longitud de contexto no está documentada en la información disponible; debe verificarse antes de usarlo con secuencias largas.
- El pipeline declarado es `fill-mask`, pero la model card muestra uso con `AutoModel` para extracción de características; verificar la cabeza adecuada según la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bos-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
