# alphaedge-ai/mmBERT-base-ell-16384

## Resumen

mmBERT-base-ell-16384 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para griego (el). Mediante la reducción del vocabulario de 256.000 a 16.384 tokens, el modelo pasa de 306.939.648 a 122.914.560 parámetros, lo que supone una reducción del 59,96% en tamaño y del 93,60% en vocabulario. El resultado es un encoder de extracción de características y fill-mask con una huella de memoria mucho menor.

La relevancia de este modelo radica en que permite desplegar un encoder multilingüe moderno (arquitectura ModernBERT) en entornos con recursos limitados cuando solo se necesita procesar texto en griego. Al eliminar los tokens no utilizados en ese idioma, se reduce el tamaño del embedding y de la cabeza de salida, manteniendo el resto de la arquitectura del modelo original. El modelo se publica bajo licencia MIT y está disponible en formato safetensors para la librería transformers.

El modelo se entrenó/podó usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar qué tokens del vocabulario original son relevantes en griego. No es un modelo generativo: su pipeline es fill-mask y feature-extraction, por lo que su uso principal es la representación de texto y tareas de comprensión, no la generación libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 122.914.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 sugiere 16.384 tokens, pero no se confirma en la información) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | griego (el) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer moderno multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La modificación aplicada es el trimming de vocabulario: se reduce el vocabulario de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el número de parámetros del modelo en un 59,96% (de 306.939.648 a 122.914.560).

El proceso de selección de tokens se realizó mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, identificando los tokens relevantes para el griego. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO (en un encoder de este tipo no es habitual). La innovación técnica destacable es precisamente el método de trimming descrito en el blog de Hugging Face "Introduction to Trimming", que permite especializar un modelo multilingüe a un idioma concreto reduciendo drásticamente su huella de memoria.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto en griego para tareas downstream como clasificación, NER o similitud semántica.
- Fill-mask: predice tokens enmascarados en una secuencia, útil para tareas de comprensión y evaluación de conocimiento léxico.
- Comprensión de texto en griego: el modelo está especializado en este idioma tras el trimming.
- No soporta generación de texto libre (no es un modelo causal).
- No se dispone de información sobre soporte de tool calling, function calling ni capacidades de agente.
- No se dispone de información sobre capacidades multimodales (visión, audio).
- Capacidades multilingües: limitadas al griego; el propio autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no comunes en el idioma seleccionado.

## Casos de uso

- Clasificación de texto en griego: usar las representaciones del encoder como entrada para un clasificador (por ejemplo, análisis de sentimiento o detección de spam) en un pipeline de transformers. La reducción de tamaño facilita el despliegue en servidores modestos.
- Búsqueda semántica y recuperación de información en griego: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, aprovechando la ventana de contexto (sugerida de 16.384 tokens por el nombre del modelo) para documentos largos.
- Reconocimiento de entidades nombradas (NER) en griego: afinar el modelo con una cabeza de token classification para extraer entidades de textos administrativos o periodísticos.
- Rellenado de huecos (fill-mask) para evaluación o asistencia léxica: usar el pipeline fill-mask para predecir palabras enmascaradas en ejercicios o corrección de texto.
- Sistemas de moderación de contenido en griego: clasificar comentarios o publicaciones mediante embeddings del encoder en un entorno con recursos limitados.
- Procesamiento de documentos largos en griego: si se confirma el contexto de 16.384 tokens, el modelo puede codificar documentos extensos en una sola pasada para tareas de resumen extractivo o respuesta a preguntas extractiva.
- Integración en pipelines de CI/CD para validación de texto en griego: usar el modelo como componente de verificación de calidad o detección de anomalías en contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 122,9 millones de parámetros en fp32, el peso ronda los 0,5 GB (tamaño del repo 0,5 GB); en fp16/bf16 bajaría a aproximadamente 0,25 GB, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería indicada en la model card), y potencialmente ONNX o cuantización estándar; no se dispone de información específica sobre vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ell-16384 | 122.914.560 | 16.384 | no disponible (sugerido 16.384) | MIT | Hugging Face |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | 256.000 | no disponible | no disponible en la información | Hugging Face |
| Otros encoders multilingües (p. ej. XLM-R, mBERT) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo directo es el mmBERT-base original, del que este es una versión podada para griego: reduce parámetros en un 59,96% y vocabulario en un 93,60%, a costa de perder cobertura multilingüe. No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas como XLM-R o mBERT.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información específica; al derivar de un modelo multilingüe podado, puede heredar sesgos del corpus original de entrenamiento.
- Riesgo de alucinación: al ser un encoder de comprensión (no generativo), el riesgo de alucinación en generación libre no aplica; sí puede producir predicciones erróneas en fill-mask o clasificación.
- Limitaciones de contexto o idioma: el modelo está especializado en griego; el autor advierte explícitamente que puede no funcionar bien en otros idiomas porque se eliminaron tokens no comunes en el idioma seleccionado. La longitud de contexto no se confirma en la documentación, aunque el nombre sugiere 16.384 tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: el proceso de trimming se basó en 200.000 textos, por lo que puede haber tokens relevantes para dominios específicos (técnico, jurídico) que se hayan eliminado; conviene validar el rendimiento en el dominio de aplicación antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ell-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
