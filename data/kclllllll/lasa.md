# kclllllll/LaSA

## Resumen

LaSA (LLM-Anchored Semantic Alignment) es un modelo de recuperación vídeo-texto bidireccional que combina una torre de texto basada en Qwen3-Embedding-0.6B con una torre de vídeo basada en ViCLIP ViT-L/14. El modelo está publicado por el usuario kclllllll en Hugging Face y se distribuye en un único checkpoint de PyTorch (`weights/LaSA.pth`, unos 3,4 GiB en fp32). Su objetivo es alinear representaciones semánticas de vídeo y texto anclando el lado textual en un modelo de lenguaje, de modo que las consultas libres (incluidas formulaciones complejas en lenguaje natural) recuperen vídeos relevantes con una precisión superior a la de los encoders de texto pequeños tradicionales.

El entrenamiento combina objetivos contrastivos consulta-vídeo y caption-vídeo con un objetivo de consistencia KL destilado de un profesor ViCLIP congelado. El resultado es un modelo orientado a tareas de *video-text retrieval* (recuperación vídeo→texto y texto→vídeo), no a generación. La relevancia actual radica en que demuestra que anclar la torre de texto en un LLM de 0,6B parámetros mejora la alineación semántica sin necesidad de reentrenar el encoder de vídeo, y en que publica anotaciones propias para evaluación reproducible.

El acceso está restringido a uso de investigación (`research-use-only`), sujeto además a las licencias de Qwen3-Embedding-0.6B, ViCLIP y los datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder (torre de texto Qwen3-Embedding-0.6B + torre de vídeo ViCLIP ViT-L/14) |
| Parametros totales | No disponible de forma desglosada; checkpoint de ~3,4 GiB en fp32 (~0,85B parámetros aproximados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; checkpoint publicado en fp32 |
| Idiomas soportados | No disponible |
| Licencia | research-use-only (sujeta a Qwen3-Embedding-0.6B, ViCLIP y datasets de origen) |
| Formato de pesos | PyTorch (`weights/LaSA.pth`) |

## Arquitectura y entrenamiento

LaSA es un modelo de doble torre para recuperación cross-modal. La torre de texto parte de Qwen3-Embedding-0.6B, un encoder de texto basado en Qwen3; la torre de vídeo parte de ViCLIP ViT-L/14, un ViT de visión con capacidades de alineación vídeo-texto. La hipótesis de diseño es que usar un LLM pequeño como torre de texto proporciona representaciones más expresivas para consultas en lenguaje natural complejo que un encoder de texto convencional, manteniendo fija (o parcialmente fija) la torre de vídeo.

El entrenamiento combina tres señales: un objetivo contrastivo consulta-vídeo, un objetivo contrastivo caption-vídeo y un objetivo de consistencia KL que destila el comportamiento de un profesor ViCLIP congelado sobre las representaciones. El autor publica además anotaciones autocontruidas en el dataset `kclllllll/LaSA-annotations`. No se detallan en la información disponible el número de tokens o vídeos usados, la composición exacta del dataset ni si hubo fases de RLHF o DPO (en un modelo de recuperación no serían esperables, pero no se confirma).

## Capacidades

- Recuperación texto→vídeo: dada una descripción o consulta en lenguaje natural, devuelve el vídeo más relevante de un corpus.
- Recuperación vídeo→texto: dado un vídeo, devuelve la descripción o caption más afín.
- Alineación semántica en lenguaje natural: aprovecha el anclaje LLM para interpretar consultas formuladas de forma compleja, no solo palabras clave.
- Evaluación con anotaciones propias: el autor publica el conjunto `LaSA-annotations` para reproducir experimentos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general fuera de recuperación vídeo-texto, tool calling, agentes, ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en archivos audiovisuales: indexar las representaciones de vídeo con la torre ViCLIP una sola vez y responder consultas en lenguaje natural con la torre de texto LLM; el modelo es adecuado porque las consultas complejas se benefician del anclaje en un encoder lingüístico de 0,6B.
- Moderación y catalogación de contenido: localizar automáticamente vídeos que coincidan con descripciones de riesgo o categorías definidas textualmente, sin entrenar un clasificador por categoría.
- Recomendación y recuperación en plataformas de vídeo corto: emparejar descripciones de usuarios o metadatos con el corpus de clips mediante búsqueda en el espacio de embeddings compartido.
- Generación de metadatos para datasets de vídeo: recuperar el texto más afín a cada clip para etiquetar o preanotar grandes colecciones antes de una revisión humana.
- Sistemas de preguntas sobre archivos de vídeo: dentro de un pipeline RAG audiovisual, recuperar primero los clips relevantes y pasar el contexto a otro LLM para responder.
- Análisis de investigación en recuperación cross-modal: usar el checkpoint y las anotaciones publicadas para reproducir benchmarks (por ejemplo MSR-VTT) y comparar variantes de entrenamiento.
- Accesibilidad: localizar segmentos de vídeo descritos mediante consultas de texto para generar índices navegables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp32 ocupa ~3,4 GiB; en GPU la inferencia en fp32 necesitaría en torno a 4–6 GiB considerando activaciones, algo menos en fp16 (no confirmado por el autor).
- GPU recomendadas: no disponibles; por tamaño cabe en GPU de consumo con 8 GB o más.
- Cabe en GPU de consumo: previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, aunque el autor no documenta requisitos.
- Opciones de despliegue: PyTorch directo mediante el repositorio de código del autor (`scripts/eval_msrvtt.sh`); no consta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaSA | Dual-encoder Qwen3-Embedding-0.6B + ViCLIP ViT-L/14 | No disponible | No disponible | research-use-only | Pesos en HF, autor kclllllll |
| CLIP (ViT-L/14) | Dual-encoder texto-imagen | No disponible | No disponible | MIT (según versión) | Ampliamente disponible |
| ViCLIP ViT-L/14 | Encoder vídeo-texto | No disponible | No disponible | No disponible | Disponible como dependencia de LaSA |
| Qwen3-Embedding-0.6B | Encoder de texto | No disponible | No disponible | No disponible | Disponible en HF |

No se han proporcionado datos para comparar el rendimiento de LaSA con alternativas de recuperación vídeo-texto.

## Limitaciones y advertencias

- Licencia estrictamente de investigación (`research-use-only`): no se permite uso comercial sin permiso; además hereda restricciones de Qwen3-Embedding-0.6B, ViCLIP y los datasets de origen.
- Riesgo de alucinación reducido frente a modelos generativos, pero el modelo puede devolver resultados irrelevantes si la consulta queda fuera de la distribución de entrenamiento.
- No hay documentación sobre idiomas soportados ni sobre el comportamiento multilingüe; se desconoce si las representaciones de texto están alineadas originalmente en inglés.
- No se documentan datos de entrenamiento ni benchmarks; cualquier afirmación de calidad en producción requeriría una validación propia.
- Modelo recién publicado (creado en diciembre de 2026) con 0 descargas y 0 likes, sin evidencia de uso en producción.
- Al ser un dual-encoder, no soporta generación ni razonamiento; su uso se limita a tareas de recuperación y embeddings.

## Enlaces

- [Hugging Face — kclllllll/LaSA](https://huggingface.co/kclllllll/LaSA)
- [Repositorio de código](https://github.com/kclllllll/LaSA)
- [Dataset de anotaciones — kclllllll/LaSA-annotations](https://huggingface.co/datasets/kclllllll/LaSA-annotations)
