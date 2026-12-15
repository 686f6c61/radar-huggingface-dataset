# alphaedge-ai/mmBERT-small-lit-16384

## Resumen

mmBERT-small-lit-16384 es una versión reducida mediante trimming del modelo jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma lituano. El trimming consiste en recortar el vocabulario original de 256.000 tokens hasta 16.384 tokens, eliminando todos aquellos tokens poco frecuentes en lituano, lo que reduce el tamaño del modelo en un 65,49% (de 140.493.696 a 48.481.152 parámetros) y el vocabulario en un 93,60%.

El modelo conserva la arquitectura ModernBERT del modelo base y está pensado para tareas de extracción de características y fill-mask en lituano, con una huella de memoria mucho menor que el original. Es relevante para despliegues en entornos con recursos limitados donde se necesite un encoder multilingüe especializado en una sola lengua, aunque su rendimiento fuera del lituano se degrada notablemente al haberse eliminado los tokens de otros idiomas.

El repositorio ocupa 0,2 GB, está bajo licencia MIT y se distribuye en formato safetensors compatible con transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 48.481.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer moderno presentado en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). No se ha entrenado desde cero: es el resultado de aplicar la técnica de trimming al vocabulario del modelo original, reduciéndolo de 256.000 a 16.384 tokens mediante el análisis de 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en lituano.

La reducción del vocabulario implica también reducir la matriz de embeddings, lo que explica la disminución del 65,49% en parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si hubo etapas de RLHF o DPO. La innovación técnica destacable es precisamente el método de trimming, documentado en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Extracción de características (feature-extraction) para representaciones vectoriales de texto en lituano.
- Rellenado de máscaras (fill-mask) para predicción de tokens enmascarados.
- Procesamiento de texto en lituano con un vocabulario optimizado para ese idioma.
- Encoder utilizable como base para tareas downstream (clasificación, NER, similitud semántica) mediante fine-tuning.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso, al ser un encoder.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de textos en lituano: el modelo puede usarse como encoder para fine-tuning en tareas de clasificación (sentimiento, tópicos, spam) con un coste de memoria muy inferior al modelo original.
- Búsqueda semántica y recuperación de información en lituano: genera embeddings de documentos y consultas para sistemas de retrieval, aprovechando su vocabulario especializado.
- Sistemas de preguntas y respuestas extractivas: al ser un encoder, puede fine-tunearse para localizar respuestas en pasajes en lituano.
- Reconocimiento de entidades nombradas (NER): extracción de entidades en textos lituanos con un modelo ligero desplegable en CPU.
- Filtrado y moderación de contenido en lituano: clasificación rápida de textos en pipelines de producción con requisitos de latencia bajos.
- Análisis de reseñas y feedback de usuarios lituanos: extracción de representaciones para agrupar opiniones o detectar temas.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB y 48 millones de parámetros, es viable en CPU y en GPUs de gama baja para tareas de inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en precisión completa (fp32) para 48 millones de parámetros; menos de 0,2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente ONNX o llama.cpp no aplica al ser encoder; se puede servir con TGI o mediante frameworks de embeddings.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lit-16384 | 48,5 M | 16.384 | lituano | MIT |
| jhu-clsp/mmBERT-small | 140,5 M | 256.000 | multilingüe | no disponible en la información |
| Modelos encoder lituanos especializados | no disponible | no disponible | lituano | no disponible |

El modelo trimmed reduce un 65,49% los parámetros respecto a su base manteniendo el enfoque en lituano, a costa de perder cobertura multilingüe.

## Limitaciones y advertencias

- El modelo puede rendir mal en idiomas distintos del lituano, ya que se eliminaron los tokens poco frecuentes en esa lengua.
- Al ser un encoder, no genera texto ni soporta conversaciones; no debe usarse para tareas generativas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones erróneas en fill-mask o clasificación fuera de dominio.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small.
- No hay benchmarks publicados que confirmen el rendimiento tras el trimming; se recomienda evaluar en el caso de uso concreto antes de producción.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lit-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
