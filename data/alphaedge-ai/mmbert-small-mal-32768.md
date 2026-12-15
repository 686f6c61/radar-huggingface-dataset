# alphaedge-ai/mmBERT-small-mal-32768

## Resumen

mmBERT-small-mal-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en malayalam y publicada por alphaedge-ai. El recorte se ha realizado mediante reducción del vocabulario: se pasa de 256.000 tokens a 32.768 tokens, lo que reduce el tamaño del modelo un 61,01% (de 140.493.696 a 54.772.608 parámetros) y el espacio de embeddings asociado. El resultado es un modelo de extracción de características y fill-mask mucho más ligero, pensado para despliegues en entornos con memoria limitada y para tareas en malayalam.

La relevancia de esta ficha radica en que ilustra una técnica de compresión práctica (trimming de vocabulario) aplicada a un encoder moderno basado en ModernBERT. El modelo conserva la arquitectura del original, pero sacrifica cobertura léxica de otros idiomas a cambio de eficiencia. Es adecuado para pipelines de embeddings, clasificación y búsqueda semántica en malayalam, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayalam (ml) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder multilingüe basado en ModernBERT descrito en el paper arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). La arquitectura es un transformer encoder bidireccional orientado a extracción de características y fill-mask, no a generación autoregresiva.

El proceso de trimming consistió en reducir el vocabulario de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en malayalam. Para ello se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. El modelo resultante mantiene la relación de cuantización respecto al base (base_model_relation: quantized) y está pensado para comportarse de forma similar al original en malayalam, con una huella de memoria mucho menor. No se detallan en la información disponible datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), más allá de la referencia al paper de mmBERT.

## Capacidades

- Extracción de características (embeddings) para texto en malayalam.
- Relleno de máscaras (fill-mask) mediante la cabeza correspondiente.
- Codificación bidireccional de contexto, adecuada para clasificación y búsqueda semántica.
- Soporte multilingüe limitado: el recorte de vocabulario reduce el rendimiento en idiomas distintos del malayalam.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso.
- No se documenta soporte de tool calling, agentes ni modos de pensamiento.

## Casos de uso

- Búsqueda semántica en malayalam: generar embeddings de documentos y consultas para un motor de recuperación vectorial, aprovechando el menor tamaño del modelo para indexar grandes volúmenes con menos memoria.
- Clasificación de textos en malayalam: añadir una cabeza de clasificación sobre las representaciones del encoder para moderación de contenido, análisis de sentimiento o categorización de noticias.
- Relleno de máscaras para corrección o autocompletado: usar la tarea fill-mask para sugerir tokens faltantes en textos malayalam, útil en herramientas de edición.
- Deduplicación y agrupamiento de documentos: calcular similitud coseno entre embeddings para agrupar contenidos duplicados o relacionados en un corpus malayalam.
- Sistemas de recomendación basados en contenido: representar artículos o productos en malayalam y calcular afinidades entre ellos con un coste de inferencia reducido.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,2 GB en el repositorio y 54,7 millones de parámetros, puede ejecutarse en CPU o en GPUs consumer para tareas de embedding en producción.
- Preprocesamiento para pipelines RAG: generar embeddings de fragmentos de documentos en malayalam antes de pasarlos a un modelo generativo, reduciendo la carga del componente de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" en malayalam, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,7 millones de parámetros en safetensors (aproximadamente 0,2 GB en el repositorio), la inferencia en FP32 ronda los 0,22 GB de pesos; en FP16/BF16, alrededor de 0,11 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta en la información disponible. No se mencionan vLLM ni TGI para este tipo de encoder.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mal-32768 | 54.772.608 | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (original) | 140.493.696 | 256.000 | no disponible | no disponible en la información | Hugging Face |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente a su modelo base: el recorte reduce parámetros un 61,01% y vocabulario un 87,20%, a cambio de perder cobertura en idiomas distintos del malayalam. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en malayalam, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un encoder, no genera texto ni mantiene conversaciones; no debe usarse como modelo de chat o razonamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones fill-mask incorrectas en contextos ambiguos.
- No se documenta la longitud máxima de contexto soportada en la información disponible.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene muy pocas descargas (31) y ningún like, lo que sugiere poca validación comunitaria; conviene evaluarlo en el caso de uso concreto antes de producción.
- La fecha de creación (2026-02-12) y actualización (2026-12-15) indican un modelo reciente; puede faltar documentación y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mal-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
