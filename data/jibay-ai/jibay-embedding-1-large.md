# Jibay-Ai/jibay-embedding-1-large

## Resumen

Jibay Embedding 1 Large es un modelo de embeddings de texto de tipo encoder Transformer, desarrollado por Jibay AI, disenado para generar representaciones semanticas densas de 320 dimensiones a partir de texto. Con 15,1 millones de parametros, es el mayor de la familia Jibay Embedding 1, que se completa con las variantes Mini y Medium.

El modelo emplea una arquitectura Transformer bidireccional propia con RoPE para codificacion posicional, RMSNorm, SwiGLU en el bloque feed-forward y pooling de media enmascarada seguido de normalizacion L2. Su vocabulario Byte-Level BPE de 16.384 tokens y su ventana maxima de 512 tokens lo orientan a tareas de similitud semantica, busqueda semantica y recuperacion de informacion en ingles y persa (farsi).

Su relevancia radica en ser una alternativa ligera y de licencia Apache 2.0 para pipelines de RAG, clustering y clasificacion donde el coste computacional y el tamano del modelo son restrictivos. El repo ocupa aproximadamente 0,1 GB y se integra con la libreria transformers mediante codigo personalizado (`trust_remote_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional propio (custom architecture) |
| Parametros totales | 15.102.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (en) y persa/farsi (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) |
| Dimension del embedding | 320 |
| Capas | 6 |
| Cabezas de atencion | 5 (dimension por cabeza: 64) |
| Tamano oculto | 320 |
| Tamano intermedio (FFN) | 1.280 |
| Vocabulario | 16.384 (Byte-Level BPE) |
| Pooling | Masked Mean Pooling + normalizacion L2 |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer encoder bidireccional disenada a medida por Jibay AI. Consta de 6 bloques Transformer con atencion multi-cabeza bidireccional (5 cabezas, dimension de cabeza 64), codificacion posicional rotatoria (RoPE), normalizacion RMSNorm y red feed-forward SwiGLU con tamano intermedio de 1.280. La generacion del embedding se realiza mediante masked mean pooling (media ponderada por la mascara de atencion) y una normalizacion L2 final que produce vectores unitarios de 320 dimensiones, aptos para similitud por producto escalar o coseno.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF, DPO o entrenamiento contrastivo supervisado. La model card no documenta objetivos de entrenamiento especificos ni innovaciones tecnicas adicionales mas alla de las elecciones arquitectonicas mencionadas (RoPE, RMSNorm, SwiGLU, pooling enmascarado). Tampoco se detalla si el modelo fue entrenado desde cero o inicializado a partir de otro checkpoint.

## Capacidades

- Generacion de embeddings densos de texto de 320 dimensiones, normalizados L2.
- Similitud semantica entre frases y textos (sentence similarity, text similarity).
- Busqueda semantica y recuperacion de informacion (semantic search, information retrieval, document retrieval).
- Clustering semantico de documentos o frases.
- Clasificacion de texto mediante representaciones vectoriales.
- Deteccion de textos duplicados o casi duplicados.
- Sistemas de recomendacion basados en similitud de contenido.
- Recuperacion aumentada por generacion (RAG): indexado y recuperacion de fragmentos.
- Soporte multilingue limitado a ingles y persa.
- No dispone de tool calling, function calling, agentes, modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Busqueda semantica en corpus en ingles y persa: el modelo genera embeddings normalizados de 320 dimensiones que pueden indexarse en un motor vectorial (FAISS, Qdrant, Milvus) para recuperar documentos por significado y no solo por coincidencia lexica.
- Pipeline de RAG: se usa para vectorizar fragmentos de documentos de hasta 512 tokens y consultas del usuario, permitiendo recuperar los pasajes mas relevantes antes de pasarlos a un LLM generador. Su tamano reducido (15,1 M de parametros) facilita desplegarlo en CPU junto al modelo generador.
- Deduplicacion de contenidos: calculo de similitud coseno entre embeddings para detectar articulos, tickets o registros duplicados en bases de datos. Umbrales de similitud permiten filtrar automaticamente.
- Clasificacion de texto por proximidad a prototipos: se generan embeddings de ejemplos etiquetados por clase y se clasifica cada nuevo documento por el vecino o centroide mas cercano, sin necesidad de reentrenar un clasificador completo.
- Clustering de opiniones o tickets de soporte: agrupacion no supervisada de mensajes por tematica usando K-means o HDBSCAN sobre los embeddings, util para analisis de voz del cliente o triaje de incidencias.
- Recomendacion de contenido: representacion de articulos, productos o publicaciones como vectores para sugerir elementos similares a partir del historial de un usuario o del contenido que esta leyendo.
- Filtrado de datos de entrenamiento: deteccion de casi duplicados en datasets antes de entrenar otros modelos, reduciendo redundancia y riesgo de sobreajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision FP32 (15,1 M de parametros), aproximadamente 30-60 MB en FP16/BF16, mas el overhead de activaciones para lotes de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutarlo con holgura.
- Cabe en GPU consumer y tambien en CPU: el modelo es lo bastante pequeno para inferencia en CPU con latencias bajas para lotes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado por el autor). Al ser una arquitectura personalizada, no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin conversiones o adaptaciones adicionales; la model card solo documenta el uso via transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jibay Embedding 1 Large | 15,1 M | 320 | 512 | en, fa | Apache 2.0 | Hugging Face (transformers, custom code) |
| Jibay Embedding 1 Medium | 8,4 M | 256 | 512 | en, fa | Apache 2.0 | Hugging Face (familia Jibay) |
| Jibay Embedding 1 Mini | no disponible | 256 | 512 | en, fa | Apache 2.0 | Hugging Face (familia Jibay) |
| Alternativas de embeddings ligeros (p. ej. all-MiniLM-L6-v2) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no puede completarse con datos verificados en la informacion proporcionada; dentro de la propia familia, Large duplica aproximadamente los parametros de Medium (15,1 M frente a 8,4 M) y amplia la dimension del embedding de 256 a 320, con 6 capas frente a 4.

## Limitaciones y advertencias

- Ventana de contexto limitada a 512 tokens: textos mas largos deben truncarse o dividirse en fragmentos, lo que puede perder contexto relevante en documentos extensos.
- Cobertura linguistica restringida a ingles y persa: el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Arquitectura personalizada con `trust_remote_code=True`: la carga del modelo ejecuta codigo del repositorio del autor, lo que implica un riesgo de seguridad y una dependencia de que la implementacion sea compatible con versiones futuras de transformers.
- No se han publicado benchmarks: no hay evidencia cuantitativa de calidad frente a alternativas establecidas, por lo que conviene validar el modelo en el dominio concreto antes de adoptarlo en produccion.
- Riesgo de alucinacion no aplicable en sentido estricto (es un modelo de embeddings, no generativo), pero si existe riesgo de representaciones pobres o sesgadas si el entrenamiento tuvo sesgos no documentados.
- No se documenta el corpus de entrenamiento ni el proceso de ajuste, lo que dificulta evaluar sesgos y comportamiento fuera de distribucion.
- Uso comercial permitido bajo licencia Apache 2.0, con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo tiene muy poca traccion publica (51 descargas y 1 like en el momento de la consulta), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jibay-Ai/jibay-embedding-1-large
- Jibay Embedding 1 Mini (enlace incluido en la model card): https://huggingface.co/JibayAi/jibay-emmbedding-1-mini
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
