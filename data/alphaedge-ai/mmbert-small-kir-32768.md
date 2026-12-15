# alphaedge-ai/mmBERT-small-kir-32768

## Resumen

mmBERT-small-kir-32768 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-small, adaptada específicamente al idioma kirguís (ky) mediante reducción del vocabulario. Lo publica el usuario alphaedge-ai sobre la base del mmBERT-small original desarrollado por JHU CLSP (Johns Hopkins University), y aplica la técnica de trimming documentada por Hugging Face para eliminar los tokens poco relevantes para el kirguís, pasando de 256.000 a 32.768 tokens de vocabulario.

El resultado es un modelo un 61,01 % más pequeño en parámetros (54,77 millones frente a 140,49 millones) y con una huella de memoria mucho menor, manteniendo una arquitectura ModernBERT de tipo encoder para tareas de extracción de características y fill-mask. Es relevante porque demuestra cómo adaptar encoders multilingües grandes a idiomas de bajos recursos como el kirguís sin reentrenar desde cero, reduciendo costes de despliegue en producción.

La reducción de vocabulario del 87,20 % implica que el modelo rinde peor en otros idiomas distintos del kirguís, ya que los tokens eliminados no están disponibles. La licencia es MIT y el formato de pesos es safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 54.772.608 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors; el modelo base se etiqueta como quantized respecto al original) |
| Idiomas soportados | kirguís (ky) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer moderno diseñado para tareas de comprensión y extracción de características, con atención de tipo RoPE y capas modernas. No se ha reentrenado: la adaptación consiste en un recorte del vocabulario (trimming) para el kirguís, que elimina los tokens poco frecuentes en ese idioma.

El proceso de minería de tokens se realizó sobre 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming. El vocabulario resultante tiene 32.768 tokens frente a los 256.000 del original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO, ya que es un encoder y no un modelo generativo.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto en kirguís para tareas de embeddings y búsqueda semántica.
- Fill-mask: predice tokens enmascarados, útil para tareas de comprensión del lenguaje.
- Comprensión de texto en kirguís: clasificación, NER y otras tareas encoder típicas.
- No soporta generación de texto autoregresiva ni tool calling (es un encoder, no un modelo causal).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el vocabulario recortado está optimizado para kirguís y degrada el rendimiento en otros idiomas.

## Casos de uso

- Búsqueda semántica en kirguís: usar los embeddings del encoder para indexar documentos y consultas en kirguís y recuperar resultados por similitud vectorial, aprovechando la reducción de memoria del modelo recortado.
- Clasificación de textos en kirguís: fine-tuning de la cabeza de clasificación sobre el encoder para moderación de contenido, detección de spam o categorización de noticias.
- Reconocimiento de entidades nombradas (NER) en kirguís: añadir una capa de etiquetado sobre las representaciones del encoder para extraer personas, lugares y organizaciones en corpus kirguís.
- Relleno de huecos (fill-mask) para corrección o autocompletado: usar la tarea fill-mask para sugerir tokens faltantes en textos kirguís, útil en herramientas de edición o asistencia de escritura.
- Despliegue en entornos con recursos limitados: al tener solo 54,77 millones de parámetros y un repositorio de 0,2 GB, cabe en CPU y GPUs consumer para inferencia de embeddings a gran escala.
- Sistemas de recuperación aumentada (RAG) en kirguís: emplear el modelo como encoder de recuperación en pipelines RAG donde el corpus esté en kirguís, reduciendo el coste de almacenamiento de embeddings frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 54,77 millones de parámetros y un repositorio de 0,2 GB; en fp32 ocupa aproximadamente 220 MB de pesos, y en fp16/bf16 alrededor de 110 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU para inferencia de embeddings por lotes.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta en la información disponible; para serving de embeddings se puede usar TGI o un servidor de inferencia estándar de transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-kir-32768 | 54,77 M | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,49 M | 256.000 | no disponible | no disponible | Hugging Face |
| mmBERT (base completa) | no disponible | no disponible | no disponible | no disponible | Hugging Face / paper |

El modelo recortado es un 61,01 % más pequeño que su base y está especializado en kirguís, mientras que el original es multilingüe con un vocabulario mucho mayor. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del kirguís: los tokens eliminados del vocabulario no están disponibles, por lo que el modelo no debe usarse como encoder multilingüe general.
- Riesgo de alucinación: al ser un encoder de fill-mask, las predicciones de tokens enmascarados pueden ser incorrectas, especialmente en dominios especializados.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los sesgos del corpus fineweb-2 y del modelo base.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small.
- Caveat para producción: el trimming puede afectar a la tokenización de textos con caracteres o préstamos no presentes en el vocabulario recortado; se recomienda validar en el dominio objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-kir-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
