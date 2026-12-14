# alphaedge-ai/multilingual-e5-small-sun-32768

## Resumen

multilingual-e5-small-sun-32768 es un modelo de embeddings de frases derivado de intfloat/multilingual-e5-small mediante la técnica de trimming de vocabulario, especializado en el idioma sundanés (código ISO `su`). Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a 32.768, lo que se traduce en una disminución del 86,89% en el tamaño del vocabulario y del 70,91% en el número total de parámetros (de 117.653.760 a 34.222.464). El objetivo es ofrecer un modelo de similitud semántica mucho más ligero y con menor huella de memoria para aplicaciones en sundanés.

La arquitectura subyacente es BERT (la del modelo base multilingual-e5-small), empaquetada para su uso con la librería sentence-transformers. Al conservar únicamente los tokens relevantes para el sundanés, el modelo mantiene un comportamiento esperado similar al original en esa lengua, pero pierde capacidad para el resto de idiomas que cubría el modelo multilingüe original. Es relevante para despliegues con recursos limitados que solo necesitan embeddings en sundanés, ya que el repositorio ocupa apenas 0,1 GB.

El modelo se entrenó (en la fase de minería de vocabulario) sobre 102.316 textos del dataset lbourdois/fineweb-2-trimming y se distribuye bajo licencia MIT, lo que facilita su uso comercial. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base de multilingual-e5-small) |
| Parámetros totales | 34.222.464 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | sundanés (`su`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT heredado de intfloat/multilingual-e5-small. La innovación principal no está en la arquitectura sino en el proceso de trimming: se minaron 102.316 textos en sundanés del dataset lbourdois/fineweb-2-trimming para identificar los tokens realmente utilizados en esa lengua, y se recortó el vocabulario de 250.037 a 32.768 tokens. Esto reduce los parámetros de la matriz de embeddings y, con ello, el tamaño total del modelo en un 70,91%.

No se dispone de información sobre el número de tokens de entrenamiento adicional, la composición del dataset de preentrenamiento original ni si hubo fases de RLHF o DPO; el modelo base E5 se describe en el paper arXiv:2402.05672 (Multilingual E5 Text Embeddings: A Technical Report). El proceso de trimming se documenta en el blog de Hugging Face "Introduction to Trimming" (2026). No se mencionan innovaciones como decodificación especulativa o attention linear, ya que se trata de un modelo de embeddings, no generativo.

## Capacidades

- Generación de embeddings de frases para tareas de similitud semántica y recuperación.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), tal como se muestra en la model card.
- Búsqueda semántica y ranking de documentos mediante similitud entre embeddings.
- Soporte nativo en sentence-transformers y compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidad multilingüe limitada: solo sundanés; el resto de idiomas del modelo original se degradan o pierden.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en sundanés: indexar documentos y consultas en sundanés y recuperar los fragmentos más relevantes mediante similitud de embeddings, aprovechando la reducción de memoria para desplegar en servidores modestos.
- Motor de recomendación de contenidos: calcular similitud entre artículos, noticias o productos en sundanés para sugerir elementos relacionados, con un coste de almacenamiento de vectores muy inferior al del modelo original.
- Clasificación y agrupamiento de textos: usar los embeddings como características para clustering o clasificación de documentos en sundanés en pipelines de NLP.
- Deduplicación de corpus: detectar documentos casi duplicados en sundanés comparando embeddings, útil en la curación de datasets.
- Atención al cliente basada en FAQ: emparejar preguntas de usuarios en sundanés con respuestas predefinidas mediante similitud semántica, con latencia baja gracias al reducido tamaño del modelo.
- Despliegue en edge o entornos con poca VRAM: al ocupar 0,1 GB el repositorio, puede ejecutarse en CPU o GPUs de gama baja para tareas de embeddings en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 34,2 M de parámetros y pesos en safetensors, la inferencia en fp32 ronda los 0,14 GB de memoria, y menos aún en fp16 o int8.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama de entrada (GTX 1650, T4) cubren de sobra la carga.
- Cabe en GPU consumer y también en CPU; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un encoder BERT de embeddings).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-sun-32768 | 34,2 M | 32.768 | su | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117,7 M | 250.037 | multilingüe | MIT | no disponible |
| Otros modelos de embeddings en sundanés | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base: el trimmed reduce parámetros un 70,91% y vocabulario un 86,89%, a costa de perder cobertura multilingüe y conservar solo el sundanés.

## Limitaciones y advertencias

- Solo rinde bien en sundanés; para otros idiomas el rendimiento se degrada porque se eliminaron tokens no usados en esa lengua.
- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma explícita ni soporta tool calling.
- Riesgo de sesgos heredados del corpus fineweb-2 y del modelo base; no se documentan evaluaciones de sesgo.
- Posible pérdida de calidad frente al modelo original en dominios con vocabulario poco frecuente en el corpus de minería (102.316 textos).
- No se han publicado benchmarks que validen la calidad de los embeddings en sundanés.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del dataset y del modelo base.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-sun-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
