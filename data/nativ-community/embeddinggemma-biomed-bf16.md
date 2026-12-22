# nativ-community/embeddinggemma-biomed-bf16

## Resumen

EmbeddingGemma for Biomedicine en BF16 es una conversión comunitaria del modelo de embeddings `google/embeddinggemma-biomed` de Google DeepMind, publicada por nativ-community en formato MLX para ejecutarse localmente en Apple Silicon mediante MLX-VLM. El modelo original es un encoder multimodal especializado en dominio biomédico que genera un vector normalizado de 768 dimensiones por entrada, cubriendo texto, imágenes, audio y vídeo, lo que permite construir índices de recuperación densa sobre literatura científica, figuras y datos clínicos heterogéneos.

La conversión mantiene los 1.376 tensores en BF16 (1,489 GB en disco) y se valida numéricamente frente al checkpoint original en Transformers: las diferencias mínimas de similitud coseno frente a FP32 son superiores a 0,9999 en todas las modalidades. Está pensada para desarrolladores que necesitan un pipeline de búsqueda semántica o extracción de características biomédicas ejecutable en un Mac sin GPU dedicada.

La relevancia actual radica en la combinación de especialización de dominio (biomedicina), multimodalidad real (texto, imagen, audio y vídeo compartiendo espacio vectorial) y un presupuesto de contexto de 8.192 tokens que permite indexar pasajes largos de artículos y protocolos clínicos sin truncamiento agresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma 2 (encoder transformer multimodal, base de Google DeepMind) |
| Parametros totales | 744.371.512 (~740M) |
| Parametros activos | 440M con imagen, 270M solo texto (según model card) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (esta conversión); no se documentan otras en la ficha |
| Idiomas soportados | Multilingüe |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors (MLX, 1.376 tensores en BF16) |
| Dimensión de salida | 768 (vector normalizado) |
| Librería | mlx (mlx-vlm 0.8.6, mlx 0.33.0) |
| Pipeline | feature-extraction / sentence-similarity / image-feature-extraction |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia EmbeddingGemma 2 de Google DeepMind, un encoder transformer multimodal con torres especializadas para texto, imagen, audio y vídeo que proyectan a un espacio vectorial común de 768 dimensiones. El modelo base fue entrenado por Google con adaptación específica al dominio biomédico (corpus científico, literatura clínica y datos afines), aunque la model card de esta conversión no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La conversión de nativ-community no reentrena pesos: convierte directamente los tensores originales a MLX manteniendo BF16 en los 1.376 tensores. La validación reportada (M5 Max, MLX-VLM frente a Transformers 5.22.1 en CPU FP32) muestra similitudes coseno mínimas de 0,999907 (texto), 0,999968 (imagen), 0,999932 (imagen+texto), 0,999977 (dos imágenes), 0,999963 (audio) y 0,999960 (vídeo). El encoder de audio heredado no tiene adaptación biomédica específica.

La model card advierte que la computación en coma flotante debe hacerse en BF16 o float32, ya que float16 puede desbordar. Se recomienda almacenar los vectores de documentos una vez y codificar cada nueva consulta con el mismo modelo y dimensiones; para índices más pequeños puede truncarse a 512 o 256 componentes y renormalizar en float32.

## Capacidades

- Generación de embeddings multimodales: texto, imagen, audio y vídeo en un espacio vectorial compartido de 768 dimensiones.
- Búsqueda semántica y recuperación densa (sentence-similarity) sobre pasajes biomédicos.
- Coincidencia figura-caption y representación conjunta de varias vistas más texto acompañante en un único vector.
- Extracción de características de imagen (image-feature-extraction) y de audio/vídeo.
- Soporte de prompts de tarea y convenciones de entrada de Google (prefijos tipo `task: search result | query:`, `title:`/`text:`).
- Capacidad multilingüe según la model card.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar abstracts y pasajes de artículos con vectores de 768 dimensiones y recuperar los más relevantes ante consultas en lenguaje natural, aprovechando el contexto de 8.192 tokens para pasajes largos.
- Recuperación aumentada (RAG) en asistentes clínicos de investigación: usar el modelo como retriever sobre guías y protocolos, almacenando los vectores una vez y codificando solo las consultas nuevas.
- Coincidencia de figuras con pies de foto: codificar imágenes de artículos y sus captions en el mismo espacio para enlazar figuras con su descripción textual.
- Indexación multimodal de historiales: representar varias vistas de imagen (por ejemplo, distintas modalidades de imagen médica) junto con texto asociado en un único vector para búsqueda cruzada.
- Búsqueda por audio o vídeo en archivos docentes: el encoder heredado permite recuperar clips o grabaciones relacionadas con una consulta textual, aunque sin adaptación biomédica específica en audio.
- Deduplicación y agrupación de documentos científicos: calcular similitud coseno entre vectores para detectar pasajes duplicados o agrupar temáticamente un corpus.
- Filtrado de candidatos en pipelines de revisión sistemática: reducir miles de referencias a un subconjunto relevante antes de la revisión manual.
- Prototipado local en Apple Silicon: ejecutar el pipeline completo en un Mac (M5 Max validado) sin depender de servicios en la nube, útil para datos sensibles de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la validación numérica de la conversión frente al checkpoint original en FP32 (similitud coseno mínima entre 0,999907 y 0,999977 según modalidad), que mide acuerdo numérico, no calidad de recuperación. La model card indica explícitamente que la calidad de retrieval, el rendimiento clínico y el comportamiento a contexto completo requieren evaluación separada.

## Requisitos de hardware

- VRAM/peso en disco: 1,489 GB en BF16 (repo de 1,5 GB); cabe holgadamente en memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple M-series (validado en M5 Max con MLX-VLM 0.8.6 y MLX 0.33.0). No se documenta soporte CUDA en esta conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; en GPU NVIDIA no aplica esta conversión MLX (habría que usar el checkpoint original en Transformers).
- Opciones de despliegue: MLX-VLM (runtime probado), MLX; el checkpoint original `google/embeddinggemma-biomed` puede servirse con Transformers/vLLM/TEI si se necesita stack CUDA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/embeddinggemma-biomed-bf16 (este) | ~740M (440M activos con imagen, 270M texto) | 8.192 tokens | Sí (texto, imagen, audio, vídeo) | Health AI Developer Foundations | MLX, Apple Silicon |
| google/embeddinggemma-biomed | ~740M | 8.192 tokens | Sí | Health AI Developer Foundations | Transformers, cualquier stack |
| EmbeddingGemma estándar (no biomédico) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

El checkpoint original de Google es la alternativa directa y funcionalmente equivalente; esta conversión añade ejecución nativa en MLX con validación numérica. No se dispone de datos comparativos de rendimiento frente a otros modelos de embeddings biomédicos en la información proporcionada.

## Limitaciones y advertencias

- Herramienta de investigación y desarrollo: no usar sus salidas directamente para diagnóstico, tratamiento o gestión de pacientes.
- Riesgo de alucinación en recuperación: como retriever, puede devolver pasajes poco relevantes; la calidad de retrieval y el rendimiento clínico requieren evaluación propia.
- El encoder de audio heredado no tiene adaptación biomédica, por lo que su utilidad en audio clínico es limitada.
- Licencia restrictiva: sujeta a Health AI Developer Foundations Terms of Use, con restricciones vinculantes en la sección 3.2 y una Prohibited Use Policy; revisar antes de uso comercial o redistribución.
- Precisión numérica: usar BF16 o float32; float16 puede desbordar.
- Solo Apple Silicon: esta conversión MLX no está pensada para GPU NVIDIA; para CUDA usar el checkpoint original.
- Contexto máximo de 8.192 tokens por entrada; los documentos más largos deben trocearse.
- Idiomas: etiquetada como multilingüe, pero sin lista explícita de idiomas ni evaluación por idioma en la información disponible.
- Conversión comunitaria con 30 descargas y 0 likes: validación limitada a ejemplos pequeños, no a cargas de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-bf16
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Convenciones de entrada y mejores prácticas: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Uso previsto y limitaciones: https://huggingface.co/google/embeddinggemma-biomed#usage-and-limitations
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de la comunidad: https://huggingface.co/nativ-community
- Runtime Nativ: https://runnativ.ai/
