# EthicalSecurity-Agency-ceo/embeddinggemma-2

## Resumen
EmbeddingGemma 2 es un modelo de embeddings multimodal de código abierto desarrollado por Google DeepMind. Mapea texto (incluido código), imágenes, vídeo y audio, así como combinaciones de estas modalidades, en un único espacio vectorial de 768 dimensiones. El modelo tiene 740M parámetros totales: un backbone de texto de 270M (130M de transformer más 140M de embedder) que se combina con encoders modulares de visión (170M) y audio (300M), que pueden cargarse de forma selectiva según la modalidad necesaria.

Está diseñado para ejecutarse en hardware de consumo, como portátiles y dispositivos móviles, y ofrece representaciones semánticas de baja latencia para aplicaciones on-device como búsqueda, generación aumentada por recuperación (RAG), clasificación y clustering. Su relevancia actual radica en que unifica cuatro modalidades en un espacio compartido con una ventana de contexto de 8.192 tokens, soporte para más de 100 idiomas y una mejora de aproximadamente el 14% en tareas de código respecto a su predecesor.

Incluye Matryoshka Representation Learning (MRL), que permite truncar los embeddings a 128d, 256d, 512d y 768d con una reducción de hasta 6x en costes de almacenamiento vectorial, además de representaciones dirigidas por tarea mediante prefijos de instrucción de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con GQA/MQA, 24 capas, dimensión 512, hidden 2048, ventana deslizante de 1024 tokens, ratio local:global 5:1, activación Gated FFN con GELU, pooling por media, capa de proyección 512→768 |
| Parametros totales | 740M (744.371.512 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE). Desglose: backbone de texto 130M, embedder 140M, encoder de visión 170M, encoder de audio 300M |
| Longitud de contexto | 8.192 tokens (capaz de procesar minutos de audio o vídeo) |
| Tipos de cuantizacion | No disponible (la información proporcionada no detalla tipos de cuantización) |
| Idiomas soportados | Multilingüe, más de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento
EmbeddingGemma 2 se basa en los avances arquitectónicos de Gemma 4. El backbone de texto emplea un transformer de 24 capas con dimensión de modelo 512, dimensión oculta 2048, 4 cabezas de atención y 2/1 cabezas KV (local/global), con atención GQA/MQA y ventana deslizante de 1024 tokens en un ratio local:global de 5:1. El vocabulario tiene 262.144 tokens. La salida nativa es de 768 dimensiones mediante una capa de proyección 512→768 y pooling por media. Los encoders de visión (170M) y audio (300M) son modulares y selectivamente cargables, lo que permite desplegar solo las modalidades requeridas.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el modelo incorpora MRL para truncado nativo de embeddings y representaciones dirigidas por tarea mediante prefijos de instrucción de texto. El informe técnico está referenciado con el identificador arXiv:2610.37364.

## Capacidades
- Embeddings multimodales nativos: unifica texto (incluido código), imágenes, vídeo y audio, y combinaciones de ellos, en un único espacio vectorial de 768 dimensiones.
- Búsqueda y recuperación semántica: soporte para sentence-similarity, image-feature-extraction, audio-feature-extraction y video-feature-extraction.
- Multilingüismo: comprensión de más de 100 idiomas.
- Tareas de código: mejora de aproximadamente el 14% en tareas de código respecto a EmbeddingGemma 1 (MTEB code v1: 78,68 frente a 68,76).
- MRL: truncado nativo de embeddings a 128d, 256d, 512d y 768d con re-normalización.
- Representaciones dirigidas por tarea: prefijos de instrucción ligeros para optimizar embeddings según la tarea (búsqueda, clasificación, clustering, similitud semántica).
- Carga modular de modalidades: los encoders de visión y audio pueden cargarse selectivamente.
- Contexto extendido: ventana de 8.192 tokens para procesar minutos de audio o vídeo.
- Compatible con sentence-transformers y transformers; endpoints compatible.

## Casos de uso
- Búsqueda multimodal on-device: el modelo permite indexar y recuperar texto, imágenes, audio y vídeo en un mismo espacio de 768 dimensiones, adecuado para apps móviles donde la ventana de 8.192 tokens y el tamaño de 740M parámetros permiten inferencia local de baja latencia.
- RAG multimodal: para pipelines de generación aumentada por recuperación que necesitan recuperar fragmentos de texto, capturas de imagen o clips de audio, el modelo ofrece embeddings comparables entre modalidades en un único espacio vectorial.
- Clasificación y clustering de contenido: con representaciones dirigidas por tarea mediante prefijos de instrucción, se pueden generar embeddings optimizados para clustering de documentos o clasificación semántica sin reentrenamiento.
- Recuperación de documentos visuales: el rendimiento en MMEB v2 VisDoc (67,84 NDCG@5) lo hace adecuado para búsqueda sobre páginas de documentos, capturas o materiales escaneados convertidos a imagen.
- Búsqueda de código: con un MTEB code v1 de 78,68 NDCG@10 y soporte multilingüe, puede emplearse para localizar funciones o fragmentos de código semánticamente similares en repositorios.
- Recuperación de audio: con MSEB Retrieval de 69,54 MRR@10, resulta útil para sistemas de búsqueda por contenido sonoro o indexación de grabaciones.
- Reducción de costes de almacenamiento vectorial: gracias a MRL, los equipos pueden almacenar vectores de 256d con una pérdida mínima de calidad (MTEB multilingual v2: 60,41 frente a 61,36 en 768d), reduciendo costes de infraestructura en bases de datos vectoriales.
- Despliegue modular por modalidad: proyectos que solo necesitan texto pueden cargar el backbone de 270M sin los encoders de visión y audio, reduciendo el footprint en dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Modalidad | Benchmark | Métrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB (multilingual, v2) | Mean(Task), Multiple | 61,36 | 61,15 |
| Texto | MTEB (code, v1) | Mean(Task), NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB (lite) | Mean(TaskType), Multiple | 65,67 | - |
| Imagen | MMEB v2 (Image) | Mean(Task), Hit@1 | 57,28 | - |
| Imagen/documento visual | MMEB v2 (VisDoc) | Mean(Task), NDCG@5 | 67,84 | - |
| Vídeo | MMEB v2 (Video) | Mean(Task), Hit@1 | 50,67 | - |
| Audio | MSEB (Retrieval) | Mean(Task), MRR@10 | 69,54 | - |
| Audio | MAEB (Hugging Face) | Mean(Task), Multiple | 49,87 | - |

Resultados con truncado de vectores (MRL):

| Dimensión de salida | Ratio de compresión | MTEB multilingual v2 | MTEB eng v2 | MTEB code v1 | MIEB (lite) | MMEB v2 Overall | MSEB Retrieval | MAEB |
|---|---|---|---|---|---|---|---|---|
| 768d (completa) | 1:1 | 61,36 | 68,46 | 78,68 | 65,67 | 59,01 | 69,54 | 49,87 |
| 512d | 1:1,5 | 61,17 | 68,41 | 77,24 | 65,34 | 58,38 | 69,18 | 49,76 |
| 256d | 1:3 | 60,41 | 67,78 | 76,18 | 64,16 | 56,24 | 66,76 | 49,13 |
| 128d | 1:6 | 57,89 | 65,68 | 71,41 | 59,97 | 45,65 | 56,71 | 47,28 |

Todos los resultados reportados emplean el checkpoint a precisión completa.

## Requisitos de hardware
- VRAM estimada: el tamaño del repositorio es de 1,5 GB y el modelo tiene 740M parámetros totales. A precisión completa (por ejemplo, bf16/fp16), el peso ronda los 1,5 GB; con el backbone de texto solo (270M) el footprint sería notablemente menor. No se detallan cifras de VRAM específicas en la información disponible.
- GPU recomendadas: no se especifican GPU concretas en la información proporcionada. El modelo está diseñado para ejecutarse en hardware de consumo como portátiles y dispositivos móviles, lo que sugiere que cabe en GPUs consumer modernas (por ejemplo, RTX 4090) y en muchos casos en hardware de gama media.
- Consumer GPU: el diseño explícitamente orientado a portátiles y móviles indica compatibilidad con GPUs de consumo, aunque la información no detalla modelos concretos.
- Opciones de despliegue: librería transformers y sentence-transformers; soporta endpoints compatible. No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no se proporcionan cifras concretas; la model card menciona representaciones de baja latencia para aplicaciones on-device.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | Contexto | Dimensiones de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EmbeddingGemma 2 | 740M totales (270M texto + 170M visión + 300M audio) | Texto, imagen, vídeo, audio | 8.192 tokens | 768d (MRL: 128/256/512) | Apache 2.0 | Hugging Face (transformers, sentence-transformers) |
| EmbeddingGemma 1 | No disponible | Texto (según benchmarks de la comparativa) | No disponible | No disponible | No disponible en la información | No disponible |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa disponible en la información es con EmbeddingGemma 1, cuyo rendimiento en MTEB multilingual v2 (61,15) es ligeramente inferior al de EmbeddingGemma 2 (61,36), y en MTEB code v1 (68,76 frente a 78,68). No se dispone de datos de modelos competidores de terceros en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; al ser un modelo entrenado con datos web multilingües, es razonable esperar sesgos heredados de esos datos, aunque no se documentan explícitamente.
- Riesgo de alucinación: como modelo de embeddings, no genera texto, por lo que el riesgo de alucinación se traslada a los sistemas de recuperación que lo usan; no se documentan métricas de fiabilidad específicas.
- Limitaciones de contexto e idioma: la ventana de contexto es de 8.192 tokens, lo que limita la longitud de las entradas; aunque soporta más de 100 idiomas, no se detalla el nivel de rendimiento por idioma ni qué idiomas están peor cubiertos.
- Truncado a 128d: la model card indica explícitamente que 128d es más adecuado para cargas de solo texto, con caídas notables en modalidades como MMEB v2 Overall (45,65 frente a 59,01 en 768d) y MSEB Retrieval (56,71 frente a 69,54).
- Licencia: Apache 2.0, que permite uso comercial; la model card enlaza a la página de licencia de Gemma 4, por lo que conviene verificar los términos exactos en ese enlace.
- Caveats para producción: los benchmarks reportados usan el checkpoint a precisión completa; no se documentan resultados tras cuantización, por lo que el rendimiento en despliegues cuantizados no está verificado en la información disponible.
- El repositorio es una réplica de terceros (EthicalSecurity-Agency-ceo/embeddinggemma-2) con 0 descargas y 0 likes; el modelo original de Google DeepMind se referencia en google/embeddinggemma-2, por lo que para producción conviene usar el repositorio oficial.

## Enlaces
- Repositorio en Hugging Face (réplica): https://huggingface.co/EthicalSecurity-Agency-ceo/embeddinggemma-2
- Repositorio oficial en Hugging Face: https://huggingface.co/google/embeddinggemma-2
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentación: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe técnico: https://arxiv.org/abs/2610.37364
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind: https://deepmind.google/models/gemma/
