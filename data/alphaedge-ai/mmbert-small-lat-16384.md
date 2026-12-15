# alphaedge-ai/mmBERT-small-lat-16384

## Resumen

mmBERT-small-lat-16384 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, especializada en latín mediante reducción del vocabulario. El modelo conserva la arquitectura ModernBERT del original pero recorta el vocabulario de 256.000 a 16.384 tokens, lo que reduce el número de parámetros un 65,49% (de 140.493.696 a 48.481.152) y el tamaño del repositorio a 0,2 GB. Lo publica alphaedge-ai bajo licencia MIT.

El problema que resuelve es el coste de memoria y almacenamiento de un codificador multilingüe masivo cuando solo se necesita un idioma concreto: al eliminar los tokens poco frecuentes en latín, el modelo resultante ocupa una fracción del espacio y mantiene un rendimiento esperado similar al original en esa lengua. Es relevante para despliegues en entornos con recursos limitados (CPU, GPUs de gama baja, edge) que trabajan con corpus en latín, como proyectos de humanidades digitales o procesamiento de textos clásicos.

El modelo se distribuye en formato safetensors para la librería transformers y su pipeline declarado es fill-mask, aunque su uso principal es la extracción de características (feature-extraction) con un encoder tipo ModernBERT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 48.481.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base se describe como quantized en los metadatos) |
| Idiomas soportados | latín (la) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La modificación aplicada es un trimming de vocabulario: se minaron 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en latín y se conservaron únicamente 16.384 entradas del vocabulario original de 256.000, lo que supone una reducción del 93,60% en el tamaño del vocabulario.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si hubo etapas de ajuste fino, RLHF o DPO. La innovación técnica destacable es precisamente el método de trimming descrito en el blog de Hugging Face "Introduction to Trimming", que permite adaptar encoders multilingües a un idioma concreto sin reentrenar desde cero.

## Capacidades

- Extracción de características (embeddings contextuales) para textos en latín.
- Relleno de máscaras (fill-mask), pipeline declarado en la model card.
- Codificación de secuencias para tareas posteriores de clasificación, NER, similitud semántica o recuperación.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe restringida: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del latín puede degradarse.
- No se declara modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Procesamiento de corpus de latín clásico en humanidades digitales: el modelo genera embeddings para búsqueda semántica y agrupación de textos latinos con un consumo de memoria muy inferior al del encoder multilingüe completo.
- Clasificación de documentos históricos en latín: se puede usar como backbone congelado y añadir una cabeza de clasificación para tareas como detección de género textual o datación aproximada.
- Relleno de máscaras para asistencia filológica: la pipeline fill-mask permite sugerir palabras ausentes en inscripciones o manuscritos dañados.
- Reconocimiento de entidades nombradas en textos latinos: los embeddings sirven de entrada a un clasificador token a token para nombres propios, topónimos o cargos.
- Despliegue en entornos con recursos limitados: con 48,5 millones de parámetros y 0,2 GB de repositorio, cabe en CPU y en GPUs de gama baja para servicios de inferencia ligeros.
- Indexación y recuperación documental en repositorios latinos: los vectores generados alimentan índices vectoriales para búsqueda por similitud sobre colecciones extensas.
- Filtrado y deduplicación de datasets en latín: el modelo puede calcular similitudes entre pasajes para limpiar corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB de pesos (48,5 millones de parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU. No se requieren A100 ni H100.
- Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (librería declarada), y en principio exportable a ONNX o a formatos compatibles con llama.cpp/Ollama si se convierte, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lat-16384 | 48.481.152 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (original) | 140.493.696 | 256.000 | no disponible | no disponible en la información | Hugging Face |
| Encoders monolingües ligeros para latín (p. ej. variantes de LaBSE o LatinBERT) | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

La comparación directa más relevante es con el modelo base jhu-clsp/mmBERT-small: el trimmed reduce parámetros un 65,49% y vocabulario un 93,60%, a costa de perder cobertura multilingüe. No se dispone de datos de benchmarks para comparar el rendimiento en latín frente al original.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en latín; el modelo puede degradarse en otros idiomas o en textos latinos con vocabulario muy específico.
- Riesgo de alucinación en la tarea fill-mask: las predicciones de tokens enmascarados pueden ser plausibles pero incorrectas, especialmente en contextos ambiguos.
- No se han publicado métricas de evaluación, por lo que no hay garantía cuantitativa de que el rendimiento en latín iguale al del modelo original.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, que no se detalla en la información proporcionada.
- La longitud de contexto no está documentada; no debe asumirse un valor concreto sin consultar la configuración del modelo base.
- El modelo está pensado para extracción de características y fill-mask, no para generación de texto libre ni para tareas de razonamiento conversacional.
- El pipeline declarado es fill-mask, pero la etiqueta principal en los metadatos es feature-extraction; conviene validar el comportamiento esperado en cada caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lat-16384
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería lbourdois/fineweb-2-trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
