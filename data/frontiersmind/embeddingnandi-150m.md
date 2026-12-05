# FrontiersMind/EmbeddingNandi-150M

## Resumen

EmbeddingNandi-150M es un modelo de embeddings de frases desarrollado por FrontiersMind, construido sobre el encoder bidireccional NandiBERT-150M. Su funcion es convertir texto en vectores densos de 768 dimensiones para busqueda semantica, generacion aumentada por recuperacion (RAG), clustering, deduplicacion y puntuacion de similitud. Su principal valor diferencial es la cobertura multilingue: maneja ingles, 13 lenguas indicas en escritura nativa, texto indico romanizado (como hinglish) y arabe, indonesio y malayo, todo en un unico modelo.

El modelo emplea una ventana de contexto de 16.384 tokens, lo que permite embeber documentos largos en una sola pasada sin troceado. La salida es un vector de 768 dimensiones obtenido mediante mean pooling sobre todos los tokens (incluido el prompt de tarea) seguido de normalizacion L2, y se compara con similitud coseno. Incorpora Matryoshka Representation Learning, de modo que los vectores pueden truncarse a 512, 256 o 128 dimensiones segun el compromiso entre coste y precision.

Con 146 millones de parametros y licencia Apache-2.0, es relevante ahora porque ofrece un rendimiento competitivo en MTEB(Indic, v1) y MTEB(Code, v1) frente a modelos de tamano similar, con un coste de despliegue bajo y compatibilidad directa con Sentence Transformers y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (NandiBERT), 28 capas, hidden 768, GQA (6 cabezas de consulta, 2 de clave-valor), QK-norm, SwiGLU |
| Parametros totales | 146.081.536 (146M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se publica en float) |
| Idiomas soportados | en, hi, mr, pa, ta, te, kn, ml, bn, gu, as, or, ur, ne, ar, id, ms (ademas de texto indico romanizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

EmbeddingNandi-150M es un encoder transformer bidireccional derivado de NandiBERT-150M. La arquitectura consta de 28 capas con tamano oculto de 768, atencion con grouped-query attention (6 cabezas de consulta y 2 de clave-valor), QK-norm y activacion SwiGLU. El vocabulario multilingue de 100.000 tokens se almacena como embedding factorizado de rango 192, lo que reduce el coste de memoria asociado a un vocabulario tan amplio. La salida de embedding es de 768 dimensiones, con mean pooling sobre todos los tokens y normalizacion L2.

El modelo se entrena con Matryoshka Representation Learning, que permite truncar los vectores a 512, 256 o 128 dimensiones sin reentrenar. Utiliza prompts de tarea cortos en el formato de EmbeddingGemma (por ejemplo, `task: search result | query: `) para orientar el embedding hacia busqueda, busqueda de codigo, clasificacion, clustering o similitud. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de embeddings de frases y documentos con salida de 768 dimensiones, truncable a 512, 256 y 128 dimensiones mediante Matryoshka.
- Similitud semantica y puntuacion de pares de textos mediante similitud coseno.
- Recuperacion de informacion (retrieval) para RAG y busqueda semantica.
- Busqueda de codigo, con soporte de prompts de tarea especificos.
- Clasificacion de textos y clustering de documentos a partir de sus vectores.
- Deduplicacion de contenidos y deteccion de near-duplicates.
- Capacidades multilingues: ingles, 13 lenguas indicas en escritura nativa, texto indico romanizado, arabe, indonesio y malayo.
- Manejo de documentos largos de hasta 16.384 tokens en una sola pasada.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica multilingue: el modelo indexa documentos en ingles, hindi, tamil o arabe y permite consultas cruzadas entre idiomas, gracias a que un unico espacio vectorial cubre todas las lenguas soportadas.
- RAG sobre documentacion larga: con 16.384 tokens de contexto, se pueden embeber manuales o articulos completos sin troceado, reduciendo la perdida de contexto en la recuperacion.
- Atencion al cliente automatizada: recuperacion de respuestas frecuentes y articulos de ayuda en varios idiomas indicos, incluyendo consultas en hinglish, a partir de una base vectorial comun.
- Deduplicacion de catalogos y datasets: el clustering y la similitud coseno permiten identificar registros duplicados o casi duplicados en corpus multilingues de gran volumen.
- Busqueda de codigo en repositorios: con MTEB(Code, v1) de 75,80, es adecuado para indexar fragmentos de codigo y recuperarlos por descripcion en lenguaje natural.
- Clasificacion y moderacion de contenido: los embeddings sirven como caracteristicas de entrada para clasificadores ligeros de tickets, resenas o mensajes en varios idiomas.
- Sistemas de recomendacion basados en contenido: similitud entre descripciones de productos o articulos para sugerir elementos relacionados.

## Benchmarks y rendimiento

Resultados en MTEB(eng, v2) (41 tareas), MTEB(Code, v1) (12 tareas) y MTEB(Indic, v1) (20 tareas), para modelos de hasta unos 270M de parametros. Evaluado con la libreria MTEB 2.26.19, a 16.384 tokens y computo float32.

| Modelo | MTEB(eng, v2) | MTEB(Code, v1) | MTEB(Indic, v1) | Media (tres) |
|---|---|---|---|---|
| EmbeddingNandi-150M (146M) | 65,85 | 75,80 | 74,33 | 71,99 |
| UltraBERT-Embed-150M (151M) | 67,24 | 73,30 | 42,16 | 60,90 |
| granite-embedding-english-r2 (149M) | 62,84 | 57,22 | 32,85 | 50,97 |
| granite-embedding-125m-english (125M) | 62,10 | 53,30 | 34,46 | 49,95 |
| bekko-embedding-v1-a25m (123M) | 62,25 | 60,27 | 65,43 | 62,65 |
| multilingual-e5-small (118M) | 59,69 | 53,53 | 62,15 | 58,46 |
| harrier-oss-v1-270m (268M) | 67,19 | 62,98 | 69,81 | 66,66 |

Desglose de MTEB(Indic, v1) por tipo de tarea para EmbeddingNandi-150M: media 74,33; bitext mining 84,36; clasificacion 72,19; clustering 54,32; clasificacion de pares 82,57; reranking 86,07; retrieval 87,40; STS 53,95.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,6 GB solo para pesos (146M parametros); en float16 o bfloat16, unos 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, asi como en CPU para cargas moderadas.
- GPU recomendadas para servicio de alta concurrencia: A100, H100 o L4/L40S, con batching para aprovechar el throughput.
- Opciones de despliegue: Sentence Transformers, Hugging Face transformers, y servidores de embeddings compatibles con la API de endpoints (el modelo declara endpoints_compatible). Para cuantizacion y CPU, puede convertirse a GGUF, aunque la model card no publica variantes cuantizadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(eng, v2) | MTEB(Indic, v1) | Licencia |
|---|---|---|---|---|---|
| EmbeddingNandi-150M | 146M | 16K | 65,85 | 74,33 | Apache-2.0 |
| multilingual-e5-small | 118M | 512 | 59,69 | 62,15 | MIT |
| harrier-oss-v1-270m | 268M | no disponible | 67,19 | 69,81 | no disponible |
| UltraBERT-Embed-150M | 151M | 32K (evaluado a 32.768 tokens) | 67,24 | 42,16 | no disponible |

EmbeddingNandi-150M destaca en cobertura indico y codigo frente a alternativas de tamano comparable, con un contexto de 16K que supera ampliamente al de multilingual-e5-small.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni admite tool calling, agentes o razonamiento multi-paso.
- El rendimiento en STS dentro de MTEB(Indic, v1) es notablemente inferior (53,95) al de otras tareas como retrieval (87,40); la similitud de frases cortas puede ser menos fiable.
- Los prompts de tarea deben seguir el formato de EmbeddingGemma; un uso incorrecto del prompt puede degradar la calidad del embedding.
- No se detallan en la model card los sesgos conocidos, la composicion del dataset de entrenamiento ni las tasas de alucinacion o error; deben evaluarse en el dominio concreto antes de produccion.
- La cobertura linguistica se limita a los idiomas declarados; otros idiomas no estan garantizados.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene verificar las condiciones de los datos de entrenamiento del modelo base NandiBERT-150M.
- No se publican variantes cuantizadas ni datos de latencia/throughput, lo que obliga a medir el rendimiento en el entorno de despliegue propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrontiersMind/EmbeddingNandi-150M
- Modelo base NandiBERT-150M: https://huggingface.co/FrontiersMind/NandiBERT-150M
- EmbeddingNandi-450M: https://huggingface.co/FrontiersMind/EmbeddingNandi-450M
- Organizacion en Hugging Face: https://huggingface.co/FrontiersMind
- GitHub: https://github.com/FrontiersMindAI/
- Blog de lanzamiento: https://www.frontiersmind.ai/blog/embeddingnandi/
- Sitio web: https://www.frontiersmind.ai/
- Libreria MTEB: https://github.com/embeddings-benchmark/mteb
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
