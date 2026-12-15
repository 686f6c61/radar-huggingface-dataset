# alphaedge-ai/mmBERT-base-gle-32768

## Resumen

mmBERT-base-gle-32768 es una versión podada (trimmed) de jhu-clsp/mmBERT-base, un encoder multilingüe moderno desarrollado por el Johns Hopkins University Computational Semantics Lab (jhu-clsp). El modelo ha sido optimizado específicamente para irlandés (código de idioma `ga`) mediante reducción del vocabulario: pasa de 256.000 tokens a 32.768 tokens, lo que reduce el tamaño del modelo un 55,86% (de 306.939.648 a 135.497.472 parámetros).

La poda se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar qué tokens del vocabulario son relevantes para el irlandés. El resultado es un encoder de extracción de características y fill-mask con una huella de memoria mucho menor, adecuado para despliegues con recursos limitados en tareas de comprensión del irlandés.

Es relevante porque demuestra una técnica práctica de compresión de vocabulario para idiomas de bajos recursos: mantiene el rendimiento esperado del modelo original en el idioma objetivo mientras reduce drásticamente el coste de almacenamiento e inferencia. El repositorio ocupa 0,5 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | irlandés (ga) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT descrito en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT es una arquitectura de encoder transformer con mejoras de eficiencia respecto a BERT clásico, orientada a tareas de comprensión y extracción de características.

El proceso de trimming no reentrena el modelo desde cero: reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens (una reducción del 87,20%) y elimina las filas correspondientes de la matriz de embeddings, lo que rebaja el total de parámetros un 55,86%. La selección de tokens se basó en el análisis de 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales para texto en irlandés.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Comprensión del lenguaje natural en irlandés: clasificación, similitud semántica y recuperación.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el vocabulario podado elimina tokens poco frecuentes en irlandés, por lo que el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Clasificación de textos en irlandés: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o una cabeza fine-tuned) para tareas como detección de spam, categorización de documentos o análisis de sentimiento en corpus en ga.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en irlandés para un sistema de búsqueda vectorial, aprovechando la reducción de memoria del modelo podado para indexar a escala.
- Relleno de máscaras para corrección o autocompletado: usar la cabeza fill-mask para sugerir tokens faltantes en textos irlandeses, útil en herramientas de edición o normalización de corpus.
- Análisis de corpus lingüísticos: extraer representaciones contextuales de textos en irlandés para estudios de lingüística computacional o anotación automática, con un coste de memoria sensiblemente menor que el modelo original.
- Sistemas de moderación de contenido en ga: clasificar comentarios o publicaciones mediante fine-tuning del encoder, desplegable en infraestructura modesta gracias a sus 135 millones de parámetros.
- Componente base para tareas downstream con recursos limitados: servir como encoder congelado o fine-tuned en pipelines de NLP para irlandés en entornos con GPU de gama media o incluso CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M de parámetros); en fp16/bf16 alrededor de 0,27 GB. El repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o incluso GPUs de gama de entrada. Para despliegues en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (biblioteca nativa), y potencialmente ONNX o TensorRT para optimización; no hay confirmación de soporte específico en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-gle-32768 | 135,5 M | no disponible | ga | MIT | Versión podada para irlandés |
| jhu-clsp/mmBERT-base | 306,9 M | no disponible | multilingüe | no disponible en la informacion | Modelo original, vocabulario de 256.000 tokens |
| Modelos BERT-base multilingües (p. ej. bert-base-multilingual-cased) | ~178 M | 512 tokens | multilingüe | Apache 2.0 | Referencia clásica de encoder multilingüe; contexto menor |

La comparativa se limita al modelo base del que deriva y a encoders multilingües de referencia; no se dispone de datos de benchmarks para comparar el rendimiento efectivo.

## Limitaciones y advertencias

- El vocabulario podado puede degradar el rendimiento en idiomas distintos del irlandés, ya que se eliminaron tokens no frecuentes en ga.
- Es un encoder, no un modelo generativo: no sirve para generación de texto libre ni chat.
- No se han publicado benchmarks que confirmen que el rendimiento en irlandés se mantiene respecto al modelo original; la model card indica que "debería" comportarse de forma similar, sin garantía cuantificada.
- Riesgo de sesgos heredados del corpus de preentrenamiento original de mmBERT y del dataset de minería fineweb-2-trimming.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las obligaciones de atribución.
- El modelo tiene muy poca tracción en el Hub (29 descargas, 0 likes) y fue creado en febrero de 2026, por lo que su validación en producción es escasa.
- Longitud de contexto no documentada en la información disponible; no asumir valores de ModernBERT sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-gle-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
