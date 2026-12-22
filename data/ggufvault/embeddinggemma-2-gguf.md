# ggufvault/embeddinggemma-2-GGUF

## Resumen

embeddinggemma-2-GGUF es la version cuantizada en formato GGUF del modelo de embeddings google/embeddinggemma-2, publicada por el usuario ggufvault. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) disenado para generar representaciones vectoriales densas de textos, imagenes, audio y video, lo que lo hace adecuado para pipelines de recuperacion aumentada por generacion (RAG), busqueda semantica y sistemas de recomendacion.

El modelo base pertenece a la familia EmbeddingGemma de Google y emplea la arquitectura EmbeddingGemma2Model (embedding_gemma2), con 744 millones de parametros segun la model card del repositorio cuantizado (271 millones segun los metadatos de pesos completos del Hub). La cuantizacion la realiza ggufvault con llama.cpp, ofreciendo cinco variantes de precision (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) optimizadas para similitud coseno en RAG.

Su relevancia actual radica en que permite desplegar localmente un modelo de embeddings multimodal y multilingue en hardware de consumo, con tamanos de archivo que van de 0,25 GB a 0,43 GB, compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (embedding_gemma2) |
| Parametros totales | 744M (segun model card); 271.002.648 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers para el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura EmbeddingGemma2Model, disenada especificamente para tareas de embedding y extraccion de caracteristicas, no para generacion autoregresiva de texto. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se ha realizado con llama.cpp mediante cuantizacion directa de precision (F16, Q8_0 y Q6_K) y cuantizacion K (Q5_K_M, Q4_K_M), con ajuste especifico para preservar la similitud coseno en RAG. El repositorio incluye una plantilla de chat de tipo Gemma (heredada de google/embeddinggemma-2) con tokens especiales `<|image|>`, `<|video|>` y `<|audio|>` para entrada multimodal, y token de fin de turno `<end_of_turn>`.

## Capacidades

- Generacion de embeddings densos para textos, imagenes, audio y video (multimodal-embedding).
- Extraccion de caracteristicas (feature-extraction) para tareas de similitud semantica.
- Soporte multilingue.
- Compatible con sentence-transformers y con el pipeline de feature-extraction de transformers.
- Plantilla de chat tipo Gemma con marcadores de modalidad para imagen, video y audio.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No es un modelo generativo: no produce texto libre, solo representaciones vectoriales.

## Casos de uso

- RAG sobre documentacion corporativa: el modelo genera embeddings de fragmentos de texto y consultas para recuperar los pasajes mas relevantes antes de pasarlos a un LLM. Su cuantizacion Q4_K_M (0,25 GB) permite ejecutarlo en CPU o en GPU de gama baja.
- Busqueda semantica multilingue: al soportar multiples idiomas, permite indexar documentos en varios idiomas y recuperar resultados independientemente del idioma de la consulta.
- Clasificacion y clustering de textos: los vectores generados sirven como entrada para clasificadores o algoritmos de clustering (k-means, HDBSCAN) en tareas de moderacion, etiquetado o analisis de opiniones.
- Recuperacion multimodal: gracias a los marcadores `<|image|>`, `<|video|>` y `<|audio|>`, puede indexar y recuperar contenido audiovisual junto con texto en un mismo espacio vectorial.
- Deduplicacion de contenido: comparar embeddings de articulos, tickets o mensajes para detectar duplicados o near-duplicates en bases de datos grandes.
- Sistemas de recomendacion: calcular similitud entre items y perfiles de usuario a partir de sus representaciones vectoriales.
- Motor de busqueda local en aplicaciones de escritorio: al ejecutarse con llama.cpp u Ollama, se integra en herramientas como Open WebUI o LM Studio sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card: F16 ~1,0 GB; Q8_0 ~0,9 GB; Q6_K ~0,9 GB; Q5_K_M ~0,9 GB; Q4_K_M ~0,8 GB.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU, dado el reducido tamano del modelo.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling mean`), Ollama, LM Studio, Jan, Open WebUI.
- El repositorio indica `-ngl 99` para descargar todas las capas en GPU en llama-server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-2-GGUF (este) | 744M (card) / 271M (Hub) | no disponible | Si (texto, imagen, audio, video) | Apache 2.0 | GGUF en HF |
| google/embeddinggemma-2 | no disponible | no disponible | Si (segun tags del repo) | Apache 2.0 | HF (modelo base) |
| Otros modelos de embeddings de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como BGE, E5 o Nomic Embed.

## Limitaciones y advertencias

- El modelo es de extraccion de caracteristicas, no generativo: no debe usarse para tareas de generacion de texto.
- Existe una discrepancia en el numero de parametros entre la model card (744M) y los metadatos del Hub (271M); conviene verificar el modelo base google/embeddinggemma-2 para confirmar la cifra real.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de pipelines con documentos largos.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real frente a otros modelos de embeddings no esta verificado.
- La cuantizacion Q4_K_M, aunque recomendada por el autor, puede degradar ligeramente la calidad de los embeddings frente a F16 en tareas sensibles a la similitud coseno.
- El repositorio es una cuantizacion de terceros (ggufvault), no una publicacion oficial de Google; conviene contrastar con el modelo base antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones del modelo base google/embeddinggemma-2 por si impone restricciones adicionales.
- Riesgo de sesgos y alucinaciones en las representaciones: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/resolve/main/embeddinggemma-2-Q4_K_M.gguf
