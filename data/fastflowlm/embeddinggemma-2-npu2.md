# FastFlowLM/EmbeddingGemma-2-NPU2

## Resumen

EmbeddingGemma-2-NPU2 es una conversión cuantizada de `google/embeddinggemma-2`, el modelo de embeddings multimodal de Google DeepMind, empaquetada por FastFlowLM para ejecutarse en la NPU de los procesadores AMD Ryzen AI (arquitectura XDNA 2). El modelo original es un encoder bidireccional de 740 millones de parámetros que proyecta texto (incluido código), imágenes y audio, solos o intercalados en una misma entrada, a un único espacio vectorial de 768 dimensiones destinado a búsqueda, generación aumentada por recuperación (RAG), clasificación y clustering.

La relevancia de este paquete es de despliegue: permite ejecutar un modelo de embeddings multimodal de calidad de producción íntegramente en la NPU de un portátil o mini-PC con Ryzen AI, sin GPU dedicada, y servirlo a través de una API compatible con OpenAI (`/v1/embeddings`). Los pesos se distribuyen en el formato propietario `q4nx` de FastFlowLM con cuantización BFP16, y no son cargables por otros runtimes.

El paquete ocupa 1,4 GB en el repositorio e incluye el backbone de texto, el encoder de visión (170M) y el encoder de audio (300M), todos ejecutables en NPU. Requiere FastFlowLM v1.0.17 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional Gemma de 24 capas (hidden 512, ventana deslizante de 1024 con una capa global cada 6, embeddings por capa) + encoder de visión Gemma 4 (170M) + encoder de audio (300M); mean pooling y proyección 512 -> 768 |
| Parametros totales | 740M (backbone de texto) + 170M (visión) + 300M (audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens de entrada; ventana deslizante de 1024 tokens con capa global cada 6 |
| Tipos de cuantizacion | BFP16 (block floating point: 8 valores comparten exponente, mantisas de 8 bits) para las matrices del backbone de texto; BF16 para tabla de embeddings, normas, escalares de capa y encoders de visión y audio |
| Idiomas soportados | Multilingüe (evaluado con FLORES); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM); ficheros `model.q4nx` (422,4 MB), `vision_weight.q4nx` (335,5 MB) y `audio_weight.q4nx` (611,3 MB) |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional tipo Gemma de 24 capas con dimensión oculta de 512, atención con ventana deslizante de 1024 tokens y una capa de atención global cada 6 capas, además de embeddings por capa. Sobre la salida aplica mean pooling y una proyección de 512 a 768 dimensiones. A este backbone de texto se le añaden dos encoders multimodales: uno de visión de 170M de parámetros (Gemma 4) y otro de audio de 300M. El resultado es un vector L2-normalizado de 768 dimensiones por entrada, con soporte de dimensiones truncadas de 512, 256 y 128 mediante Matryoshka representation learning.

La cuantización elegida es BFP16 en lugar de Q4_K tras una comparación en CPU contra el modelo original: BFP16 mantiene una similitud coseno media de 0,99991 (Q4_K: 0,99464) y los 10 vecinos más cercanos en recuperación dentro de 0,4-1,9 puntos (Q4_K: hasta 12 puntos por debajo en recuperación científica). El paquete también expone prompts de tarea (`query`, `document` con título opcional, `clustering`, `classification`, `code_retrieval`, `sentence_similarity`, `question_answering`, `fact_checking` o `none`). No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto en un espacio de 768 dimensiones, con soporte de truncado Matryoshka a 512, 256 y 128 dimensiones.
- Embeddings de código para búsqueda y recuperación en repositorios.
- Embeddings de imagen (PNG, JPEG, WebP) mediante el encoder de visión Gemma 4.
- Embeddings de audio de hasta 30 segundos por clip (un token por cada 40 ms).
- Entradas multimodales intercaladas: texto + imagen + audio en una misma petición.
- Prompts de tarea específicos para consulta, documento, clustering, clasificación, recuperación de código, similitud de frases, respuesta a preguntas y verificación de hechos.
- Servido mediante API compatible con OpenAI (`/v1/embeddings`) a través de `flm serve`.
- Ejecución en NPU AMD Ryzen AI (XDNA 2), liberando la GPU y la CPU del sistema.
- No soporta vídeo.

## Casos de uso

- Búsqueda semántica y RAG en local: el modelo indexa documentos de hasta 8.192 tokens y sirve consultas con 40 ms de latencia en NPU, permitiendo montar un pipeline de recuperación completo en un portátil Ryzen AI sin GPU dedicada.
- Búsqueda de código en repositorios internos: con el prompt `code_retrieval` y embeddings de 768 dimensiones, se puede construir un índice vectorial de funciones y ficheros que responda a consultas en lenguaje natural; la evaluación del paquete reporta un 99,2% de solapamiento top-10 con el modelo original.
- Recuperación de imágenes por descripción textual: indexar fotografías con el encoder de visión (una imagen de 12 MP consume unos 270 tokens) y consultar con texto para búsqueda en catálogos, archivos fotográficos o galerías de producto.
- Búsqueda en archivos de audio y transcripciones: indexar clips de hasta 30 segundos o sus transcripciones y recuperar por similitud semántica, útil en gestión de reuniones, podcasts o atención al cliente grabada.
- Clasificación y clustering de documentos multilingües: usar los prompts `classification` y `clustering` para agrupar tickets, reseñas o noticias en un espacio vectorial común, con soporte multilingüe validado en FLORES.
- Verificación de hechos y respuesta a preguntas sobre corpus científicos: el prompt `fact_checking` y la recuperación sobre abstracts (evaluada con SciFact) permiten montar un asistente de comprobación de afirmaciones sobre una base documental local.
- Deduplicación y similitud de frases en pipelines de datos: generar embeddings de 256 o 128 dimensiones (Matryoshka) para reducir el coste de almacenamiento en índices vectoriales masivos manteniendo la calidad de recuperación.

## Benchmarks y rendimiento

Fidelidad frente al modelo original (transformers, FP32) sobre 1.139 elementos de texto, imagen, audio y mixtos:

| Conjunto de entrada | Elementos | Coseno medio | Coseno mínimo |
|---|---:|---:|---:|
| Texto corto (consultas) | 80 | 0,99966 | 0,99922 |
| Texto medio (abstracts SciFact) | 240 | 0,99967 | 0,99879 |
| Texto cerca de la ventana deslizante de 1024 | 40 | 0,99971 | 0,99946 |
| Texto largo (hasta 8K tokens) | 12 | 0,99978 | 0,99974 |
| Texto en bordes de padding | 23 | 0,99968 | 0,99956 |
| Texto, pies de foto | 100 | 0,99982 | 0,99970 |
| Texto, transcripciones de voz | 78 | 0,99957 | 0,99891 |
| Texto multilingüe (FLORES) | 200 | 0,99967 | 0,99890 |
| Código | 100 | 0,99977 | 0,99964 |
| Prompts de tarea | 24 | 0,99948 | 0,99859 |
| Dimensiones truncadas (512/256/128) | 18 | 0,99975 | 0,99958 |
| Imagen | 110 | 0,99952 | 0,99892 |
| Audio (voz) | 78 | 0,99918 | 0,99310 |
| Mixto texto + imagen + audio | 36 | 0,99930 | 0,99550 |
| **Total** | **1.139** | **0,99962** | **0,99310** |

Recuperación con embeddings de NPU (solapamiento top-10 con el modelo original; recall@10 del 100% en ambos):

| Pool de recuperación | Consultas | Documentos | Solapamiento top-10 |
|---|---:|---:|---:|
| Búsqueda de código | 50 | 50 | 99,2% |
| Pie de foto -> imagen (Flickr) | 100 | 100 | 97,2% |
| Multilingüe (FLORES) | 20 | 180 | 100,0% |
| Afirmaciones científicas (SciFact) | 80 | 256 | 96,8% |
| Transcripción -> voz | 78 | 78 | 95,1% |

Latencia y throughput en un AMD Ryzen AI 9 HX 370 (Strix Point), 64 GB DRAM, Ubuntu 24.04 (XRT), FLM v1.0.17, modo de energía NPU por defecto, petición `POST /v1/embeddings` con una entrada por petición (mediana de 5 tras warm-up, tiempo de pared del cliente incluyendo HTTP y JSON):

| Entrada | Tokens | Latencia (ms) | Tokens/s |
|---|---:|---:|---:|
| Consulta (texto corto) | 15 | 40,4 | 371 |
| Documento, 512 tokens | 508 | 49,6 | 10.236 |
| Documento, 1K tokens | 1.018 | 63,0 | 16.156 |
| Documento, 2K tokens | 2.048 | 90,0 | 22.750 |
| Documento, 4K tokens | 4.068 | 175,2 | 23.222 |
| Documento, 8K tokens | 8.108 | 408,8 | 19.836 |
| Imagen (JPEG de 12 MP) | 270 | 285,6 | 945 |
| Audio, 5 s | 268 | 86,1 | 3.114 |
| Audio, 30 s | 754 | 129,3 | 5.830 |
| Texto + imagen + audio | 510 | 199,8 | 2.553 |

El tiempo de imagen incluye el envío y decodificación de una foto Base64 de 6,6 MB; imágenes más pequeñas son más rápidas.

## Requisitos de hardware

- Hardware objetivo: NPU AMD Ryzen AI (XDNA 2), como la integrada en el Ryzen AI 9 HX 370 (Strix Point). No es un modelo para GPU NVIDIA ni para ejecución en CPU con este formato.
- Tamaño de pesos en disco: 1,4 GB totales (422,4 MB backbone de texto + 335,5 MB visión + 611,3 MB audio + tokenizer de 32,2 MB).
- Memoria: el paquete de referencia se probó con 64 GB de DRAM del sistema; no se especifica un mínimo de RAM.
- No cabe en GPU consumer ni en GPU de datacenter con este formato: `q4nx` solo lo carga FastFlowLM sobre NPU.
- Despliegue: FastFlowLM v1.0.17 o superior, con `flm serve embed-gemma2:740m` y peticiones a `POST /v1/embeddings` con `"model": "embed-gemma2:740m"`.
- Latencia: 40 ms para consultas cortas, 63 ms para documentos de 1K tokens, 409 ms para 8K tokens y 286 ms para una imagen de 12 MP (medidos en Ryzen AI 9 HX 370 con Ubuntu 24.04 y XRT).
- Throughput: hasta 23.222 tokens/s en documentos de 4K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2-NPU2 (este paquete) | 740M texto + 170M visión + 300M audio | 8.192 tokens | Texto, imagen, audio | Apache 2.0 | Solo NPU AMD Ryzen AI (formato `q4nx`, FLM >= v1.0.17) |
| google/embeddinggemma-2 (base) | 740M texto + 170M visión + 300M audio | 8.192 tokens | Texto, imagen, audio | Apache 2.0 | Pesos originales, ejecutable con transformers en GPU/CPU |
| Modelos de embeddings de texto de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de embeddings en la información proporcionada. La comparación relevante es entre este paquete y su modelo base: la fidelidad medida es de 0,99962 de similitud coseno media frente al original en FP32, con un 95-100% de solapamiento top-10 en recuperación.

## Limitaciones y advertencias

- El formato `q4nx` es propietario de FastFlowLM: los ficheros no son cargables por transformers, vLLM, llama.cpp, Ollama ni TGI. La portabilidad está limitada al ecosistema FLM sobre NPU AMD Ryzen AI.
- No soporta vídeo como entrada; el audio está limitado a clips de hasta 30 segundos.
- La lista completa de idiomas soportados no está disponible; la evaluación multilingüe se limita a FLORES.
- La cuantización BFP16 introduce una pérdida mínima pero medible: la similitud coseno mínima observada es 0,99310 en audio, y el solapamiento top-10 baja hasta el 95,1% en recuperación transcripción -> voz.
- El modelo es un encoder de embeddings, no un generador: no produce texto, no hace tool calling ni razonamiento multi-paso.
- No se han publicado datos sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles; deben evaluarse antes de usarlo en producción con datos de usuarios.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base de Google DeepMind y conviene revisar los términos del repositorio original.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- Las latencias publicadas corresponden a un único hardware (Ryzen AI 9 HX 370) y a una configuración concreta (Ubuntu 24.04, XRT, modo de energía NPU por defecto); en otros equipos Ryzen AI pueden variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/EmbeddingGemma-2-NPU2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía del modelo: https://fastflowlm.com/docs/models/embeddinggemma2/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/embed-gemma2_results/
