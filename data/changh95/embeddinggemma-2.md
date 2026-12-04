# changh95/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de extracción de características (embeddings) desarrollado originalmente por Google DeepMind, publicado en el repositorio `google/embeddinggemma-2`. Este repositorio concreto, `changh95/embeddinggemma-2`, es un port de terceros empaquetado por changh95 para ejecutarse sobre hardware Tenstorrent p150 mediante el stack `tt-model-manager`, sin modificar los pesos originales. El modelo proyecta texto (más de 100 idiomas y código), imágenes, vídeo y audio, así como mezclas intercaladas de estas modalidades, en un único espacio de embeddings de 768 dimensiones.

La arquitectura combina un encoder bidireccional Gemma-4 de 24 capas (hidden size 512, embeddings por capa, 270 M de parámetros incluyendo la tabla de tokens) con una torre de visión de 16 capas y una torre de audio conformer de 12 capas. Los vectores resultantes se pueden truncar a 512, 256 o 128 dimensiones mediante Matryoshka y renormalizar, lo que permite ajustar el coste de almacenamiento y búsqueda sin reentrenar.

Su relevancia radica en dos aspectos: por un lado, unifica la búsqueda semántica multimodal en un solo modelo compacto; por otro, este port demuestra la viabilidad de ejecutar dicho modelo sobre aceleradores Tenstorrent p150 con operaciones tt-nn nativas, atención block-diagonal sin padding y un servidor HTTP que expone una API compatible con OpenAI para embeddings de texto y una API nativa para el resto de modalidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional Gemma-4 (24 capas, hidden size 512, embeddings por capa) + torre de visión de 16 capas + torre de audio conformer de 12 capas |
| Parametros totales | 270 M (incluyendo la tabla de tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el port usa los pesos sin modificar; no se documentan cuantizaciones) |
| Idiomas soportados | Más de 100 idiomas y código (según la model card original) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos descargados del repo original `google/embeddinggemma-2`, commit `f9972ac22e696a105c482202646979e33e4b5a1e`) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional basado en Gemma-4 con 24 capas, hidden size de 512 y embeddings por capa, sumando 270 M de parámetros con la tabla de tokens. A este tronco de texto se le añaden dos torres específicas de modalidad: una torre de visión de 16 capas que procesa imágenes entre 70 y 1120 tokens y vídeo a un fotograma por segundo, y una torre de audio conformer de 12 capas que genera 25 tokens por segundo. Las salidas de tokens se agregan mediante mean-pooling y se normalizan con L2, replicando el comportamiento de `SentenceTransformer.encode`.

El modelo se entrena con prefijos de tarea para texto (por ejemplo, `task: search result | query: ...` para consultas y `title: none | text: ...` para documentos), y las modalidades de imagen, vídeo y audio se envían sin prefijo. En este port, todas las etapas se ejecutan en el dispositivo mediante operaciones tt-nn con una traza por bucket de forma; las secuencias de un lote se empaquetan de extremo a extremo sin padding con atención block-diagonal. La tokenización, el redimensionado de imágenes, el front-end log-mel, la búsqueda en la tabla de tokens y la normalización final se ejecutan en la CPU host y son bit-exactas respecto a los procesadores oficiales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de embeddings de texto en más de 100 idiomas y código, con 768 dimensiones truncables a 512, 256 o 128 mediante Matryoshka y renormalización.
- Embeddings de imagen (70 a 1120 tokens por imagen) y de vídeo a un fotograma por segundo.
- Embeddings de audio mediante torre conformer (25 tokens por segundo).
- Embeddings de mezclas intercaladas de texto, imagen, audio y vídeo, con placeholders `<|image|>`, `<|audio|>` y `<|video|>` en el texto.
- Prefijos de tarea para texto: `SearchQuery`, `Document`, `Classification`, `Clustering`, `SentenceSimilarity`, `QuestionAnswering`, `FactChecking`, `CodeRetrieval`, entre otros (el endpoint `GET /info` lista los 20 prompts de tarea).
- Salida a nivel de frase (`sentence`) o a nivel de token (`tokens`).
- Servidor HTTP con API compatible con OpenAI para embeddings de texto (`POST /v1/embeddings`) y API nativa multimodal (`POST /embed`, `POST /similarity`).
- Fusión de peticiones concurrentes en lanzamientos compartidos en el dispositivo.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica multimodal: indexar documentos, imágenes, audio y vídeo en un único espacio de 768 dimensiones y consultar con texto o con otra modalidad, usando el prefijo `SearchQuery` para consultas y `Document` para documentos.
- RAG (retrieval-augmented generation): generar embeddings de fragmentos de documentación y de la pregunta del usuario para recuperar los pasajes más relevantes antes de pasarlos a un modelo generativo.
- Clasificación de contenido: usar los embeddings con el prefijo `Classification` como entrada a un clasificador ligero (regresión logística, k-NN) para etiquetar textos, imágenes o audio sin entrenar un modelo desde cero.
- Clustering y deduplicación: agrupar documentos, imágenes o fragmentos de audio similares mediante el prefijo `Clustering` y métricas de distancia sobre los vectores normalizados.
- Detección de similitud y paráfrasis: comparar pares de frases con el prefijo `SentenceSimilarity` para tareas de deduplicación, control de calidad de traducciones o moderación.
- Recuperación de código: indexar un repositorio de código con el prefijo `CodeRetrieval` y permitir búsquedas semánticas entre fragmentos de código y descripciones en lenguaje natural.
- Verificación de hechos: usar el prefijo `FactChecking` para recuperar evidencia textual que respalde o refute una afirmación.
- Búsqueda de vídeo y audio: indexar fotogramas (un fps) o segmentos de audio (25 tokens por segundo) y recuperarlos mediante consultas de texto o de otra modalidad.
- Despliegue en entornos con acelerador Tenstorrent: servir embeddings en una p150 con una API compatible con OpenAI, adecuado para pipelines que ya consumen dicha interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo del port: Tenstorrent p150 (mesh `P150`). No se documenta soporte para GPU convencionales en este repositorio.
- Espacio en disco: aproximadamente 1,6 GB libres para los pesos (descargados una vez en la caché de Hugging Face), más la imagen del contenedor Docker.
- Primer arranque: compila alrededor de 2.200 kernels de dispositivo, con unos 18 minutos medidos en un host de 8 núcleos ocupado; los kernels se cachean y los arranques posteriores están listos en aproximadamente 1 minuto.
- Despliegue: `tt serve changh95/embeddinggemma-2` (requiere Tenstorrent CLI, Docker y hardware p150) o `tt-model serve changh95/embeddinggemma-2` sin tt-cli. El servidor escucha en el puerto 20000 o en el siguiente libre.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este port.
- VRAM, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 (este port) | 270 M | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Tenstorrent p150 |
| google/embeddinggemma-2 (original) | 270 M | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face (transformers, sentence-transformers) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de otros modelos de embeddings comparables, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Este repositorio es un port de terceros no afiliado ni respaldado por Google; para detalles de entrenamiento, evaluación y la Política de Usos Prohibidos de Gemma debe consultarse la model card original.
- El servidor expone la API propia del modelo, no una API de chat compatible con OpenAI; solo `POST /v1/embeddings` es compatible con OpenAI para texto.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El despliegue está limitado al hardware Tenstorrent p150; no se documenta funcionamiento en GPU convencionales dentro de este repositorio.
- El primer arranque requiere compilar unos 2.200 kernels (aproximadamente 18 minutos en un host ocupado de 8 núcleos), lo que afecta al tiempo de puesta en marcha.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de cargas con documentos largos.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de licencia para uso comercial más allá de la licencia Apache 2.0 y la Política de Usos Prohibidos de Gemma referenciada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Repositorio del port: https://huggingface.co/changh95/embeddinggemma-2
- Modelo original: https://huggingface.co/google/embeddinggemma-2
- Transformers (implementación `embedding_gemma2`): https://github.com/huggingface/transformers
- Sentence-transformers: https://github.com/UKPLab/sentence-transformers
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
