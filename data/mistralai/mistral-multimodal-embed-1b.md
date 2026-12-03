# mistralai/Mistral-Multimodal-Embed-1B

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imágenes, vídeos y texto multilingüe a un mismo espacio de embeddings de 1.024 dimensiones. Con 1.241.620.225 parámetros reales según los pesos en safetensors, resuelve el problema de unificar la búsqueda y clasificación entre modalidades con un único modelo: texto-imagen, texto-vídeo, imagen-texto, vídeo-texto y consultas cruzadas con imagen o vídeo como entrada.

El modelo se publica con licencia Apache 2.0 y un paquete autocontenido en Hugging Face que incluye pesos, tokenizador, procesador de imagen y el código de inferencia personalizado (tag `custom_code`). Es relevante porque ofrece, con 1,24B de parámetros, un rendimiento de recuperación superior al de codificadores de hasta 4B en el protocolo zero-shot del autor, y porque mantiene la precisión entre 224 y 1036 píxeles procesando cada imagen a su resolución y relación de aspecto nativas.

La torre de texto emplea un tokenizador multilingüe de 131.000 entradas sin límite fijo de contexto, y la torre de vídeo añade solo un codificador espacio-temporal de 4 capas sobre el transformer de visión por fotograma (16 fotogramas por clip en entrenamiento y evaluación). Esto permite indexar colecciones grandes de imagen y vídeo en una única NVIDIA H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) con transformer de visión, codificador espacio-temporal de vídeo de 4 capas y torre de texto transformer |
| Parametros totales | 1.241.620.225 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite fijo de contexto en la torre de texto; tokenizador multilingüe de 131.000 entradas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe (evaluado en XM3600 con 36 idiomas); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 2,5 GB) |
| Dimension de embedding | 1.024 |
| Resolucion de imagen | Resolución y relación de aspecto nativas; precisión estable de 224 a 1036 px |
| Video | 16 fotogramas por clip en entrenamiento y evaluación |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Clipstral es un codificador dual contrastivo: una torre de visión procesa cada imagen a su tamaño y relación de aspecto nativos, y una torre de texto independiente la proyecta al mismo espacio de 1.024 dimensiones. Para vídeo, un codificador espacio-temporal ligero de 4 capas atiende conjuntamente a los tokens de parche de todos los fotogramas del clip (16 fotogramas), en lugar de añadir una torre de vídeo completa. El resultado es un coste adicional mínimo sobre el transformer de visión por fotograma, lo que explica que el modelo completo quepa en una sola H100 para indexación.

El entrenamiento es contrastivo (tag `mistral_contrastive`), orientado a alinear pares texto-visual en el espacio compartido. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables de forma estándar a un modelo de embeddings). La innovación técnica destacable es el procesamiento a resolución nativa con robustez de 224 a 1036 px y la atención conjunta sobre fotogramas para vídeo, que sitúan al modelo como el mejor recuperador de imagen y vídeo entre los modelos de hasta 4B en el protocolo del autor.

## Capacidades

- Generación de embeddings conjuntos de texto, imagen y vídeo en un espacio compartido de 1.024 dimensiones.
- Recuperación texto-imagen y texto-vídeo, y en sentido inverso (imagen-texto, vídeo-texto).
- Búsqueda visual usando una imagen o un vídeo como consulta.
- Clasificación zero-shot de imágenes y de vídeos.
- Procesamiento de texto multilingüe (evaluado en 36 idiomas) con tokenizador de 131.000 entradas.
- Manejo de descripciones largas (long captions) en recuperación, con rendimiento destacado en DOCCI, ActivityNet Captions, PVD y DiDeMo.
- Procesamiento de imágenes a resolución y relación de aspecto nativas, con precisión estable entre 224 y 1036 px.
- Curaduría de datos: deduplicación y filtrado de pares texto-visual mal emparejados.
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso de agentes; su función es la extracción de features y el cálculo de similitudes.

## Casos de uso

- Buscador multimodal de catálogo: indexar las imágenes de un catálogo de producto con Clipstral y permitir búsquedas en lenguaje natural en varios idiomas, aprovechando que el texto y la imagen comparten espacio y que el modelo mantiene precisión a distintas resoluciones de las fotos de origen.
- Búsqueda dentro de archivos de vídeo: indexar clips de 16 fotogramas y recuperar fragmentos por descripción textual o por un vídeo de consulta, útil en mediatecas y plataformas de contenido.
- Deduplicación de datasets de entrenamiento: calcular embeddings de imágenes y filtrar duplicados o pares texto-imagen mal emparejados antes de entrenar otros modelos, usando la capacidad de curaduría documentada por el autor.
- Moderación y filtrado de contenido visual: clasificación zero-shot de imágenes y vídeos en categorías definidas por texto, sin reentrenamiento, para pipelines de revisión.
- Búsqueda visual en comercio electrónico: consulta con una foto del producto para encontrar artículos similares, con soporte de consultas en varios idiomas para catálogos internacionales.
- Organización de fototecas y archivos personales o corporativos: etiquetado y búsqueda semántica de imágenes y vídeos mediante descripciones en lenguaje natural, con indexación en una sola GPU H100 para volúmenes grandes.
- Recuperación aumentada multimodal (RAG sobre imágenes y vídeo): usar los embeddings como base de recuperación para asistentes que necesitan localizar el fotograma o la imagen relevante antes de responder.

## Benchmarks y rendimiento

Protocolo zero-shot del autor: 37 benchmarks (6 de recuperación de imagen, 18 de clasificación de imagen, 5 de recuperación de vídeo, 8 de clasificación de vídeo), evaluados a 224, 336, 672 y 1036 px con tres transformaciones de entrada y conservando la mejor puntuación por dataset. Recuperación medida como R@1 promediado en ambas direcciones; clasificación como top-1.

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| **Clipstral** | 1,24B | **80,2** | 79,2 | **64,0** | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | **81,6** | 60,9 | 55,1 |
| MetaCLIP 2-H | 1,86B | 74,0 | 76,2 | 46,0 | 48,1 |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | 49,7 |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | 49,3 |
| SigLIP2-g | 1,87B | 73,4 | 78,4 | 47,4 | 50,0 |
| TIPSv2-L | 0,49B | 60,1 | 67,4 | 43,6 | 39,2 |
| TIPSv2-g | 1,53B | 62,3 | 69,7 | 47,4 | 41,2 |
| VideoPrism-LvT-L | 0,58B | – | – | 58,5 | 51,5 |
| EmbeddingGemma 2 | 0,44B | 75,8 | 69,0 | 61,0 | 49,9 |
| C-RADIOv4-So400m | 1,15B | 75,1 | 76,1 | 46,4 | 46,8 |
| C-RADIOv4-H | 1,37B | 75,6 | 77,3 | 47,5 | 47,6 |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 69,5 | 61,9 | **57,8** |
| Qwen3-VL-Embedding-8B (referencia) | 8,14B | 82,7 | 72,9 | 66,2 | 61,7 |

En negrita el mejor resultado y subrayado el segundo mejor entre modelos de hasta 4B. Qwen3-VL-Embedding y EmbeddingGemma 2 usan instrucciones ajustadas por tarea.

Evaluaciones focalizadas:

- Descripciones largas (DOCCI, ActivityNet Captions, PVD y DiDeMo): Clipstral obtiene el mejor R@1 medio entre modelos de hasta 4B (71,2 frente a 69,8 de Qwen3-VL-Embedding-2B y 69,7 de EmbeddingGemma 2).
- Recuperación multilingüe (XM3600, 36 idiomas): 59,7 R@1 en todos los idiomas, el mejor entre modelos de hasta 4B, y 59,7 en los 35 idiomas no ingleses frente a 57,8 en inglés.
- Robustez a resolución: el rendimiento se mantiene estable de 224 a 1036 px según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,24B parámetros en fp16 los pesos ocupan aproximadamente 2,5 GB, y el repo completo pesa 2,5 GB.
- GPU recomendadas: el autor indica que colecciones grandes de imagen y vídeo pueden indexarse en una única NVIDIA H100.
- GPU de consumo: no se especifica compatibilidad con GPU de consumo en la información disponible; por tamaño de pesos (unos 2,5 GB en fp16) sería viable en GPUs consumer con VRAM suficiente, pero no hay confirmación del autor.
- Opciones de despliegue: transformers con código personalizado incluido en el repo; compatible con endpoints (`endpoints_compatible`); integración con sentence-transformers según los tags. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el paper incluye mediciones de throughput, pero los valores no están en la información proporcionada (no disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Recuperacion video | Licencia | Notas |
|---|---:|---:|---:|---|---|
| Clipstral | 1,24B | 80,2 | 64,0 | Apache 2.0 | Mejor recuperador hasta 4B; clasificación segunda |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 61,9 | No disponible | Usa instrucciones ajustadas por tarea; mejor clasificación de vídeo (57,8) |
| SigLIP2-g | 1,87B | 73,4 | 47,4 | No disponible | Referencia de clasificación de imagen (78,4); recuperación de vídeo limitada |
| PE-Core-G | 2,42B | 71,0 | 60,9 | No disponible | Mejor clasificación de imagen (81,6); recuperación inferior |
| EmbeddingGemma 2 | 0,44B | 75,8 | 61,0 | No disponible | Compacto; competitivo en recuperación, débil en clasificación de imagen (69,0) |

Clipstral combina el mejor rendimiento de recuperación de imagen y vídeo de su rango con una licencia Apache 2.0 permisiva, frente a alternativas cuyo régimen de licencia no se detalla en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo embeddings. No soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de sesgo: los datos de entrenamiento no se detallan en la información proporcionada, por lo que no puede evaluarse la composición del dataset ni los sesgos asociados.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de falsos positivos en recuperación y clasificación zero-shot.
- La cobertura exacta de idiomas no está publicada; la evaluación multilingüe se limita a XM3600 (36 idiomas).
- El rendimiento de clasificación de imagen queda por detrás de modelos más grandes (PE-Core-G, 81,6 frente a 79,2) y de clasificación de vídeo por detrás de Qwen3-VL-Embedding-2B.
- El modelo requiere código personalizado (`custom_code`) para la inferencia, lo que puede complicar el despliegue en entornos que no permitan ejecutar código del repo.
- No se han publicado datos sobre cuantización ni sobre latencia en GPU de consumo, lo que limita la planificación de despliegues en hardware modesto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del código personalizado y de los pesos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- Repositorio GitHub: https://github.com/mistralai/mistral-multimodal-embed
- Sitio de Mistral AI: https://mistral.ai/
- Wikipedia (Mistral AI): https://en.wikipedia.org/wiki/Mistral_AI
