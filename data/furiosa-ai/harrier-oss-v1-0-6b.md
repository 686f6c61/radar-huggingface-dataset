# furiosa-ai/harrier-oss-v1-0.6b

## Resumen

Harrier OSS v1 0.6B es un modelo de embeddings de texto multilingue desarrollado por Microsoft, empaquetado por FuriosaAI junto con un Furiosa Executable Bundle (FXB) para su ejecucion en aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM. Se trata de un modelo denso de arquitectura Qwen3 (decoder-only) con 596.049.920 parametros, entrenado con la receta de embeddings multilingue e instruction-aware propia de Harrier, no con la receta de Qwen3-Embedding.

El modelo produce vectores de 1.024 dimensiones mediante last-token pooling y normalizacion L2, y esta disenado para tareas de retrieval, clustering, similitud semantica, clasificacion, bitext mining y reranking. Su relevancia actual radica en que combina un tamano contenido (0,6B) con soporte para mas de 100 idiomas y una licencia MIT permisiva, lo que facilita su despliegue en infraestructura propia para pipelines RAG y busqueda semantica.

Este repositorio concreto anade al modelo base `microsoft/harrier-oss-v1-0.6b` los artefactos necesarios para ejecutarlo en hardware RNGD, aunque el mismo modelo puede ejecutarse tambien con Sentence Transformers y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 densa (decoder-only), clase `Qwen3Model` |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | sin cuantizacion; ejecucion en BF16 nativo |
| Idiomas soportados | multilingue (mas de 100 idiomas, incluyendo es, en, de, fr, it, pt, zh, ja, ar, hi, entre otros) |
| Licencia | MIT |
| Formato de pesos | safetensors (mas Furiosa Executable Bundle, FXB) |
| Dimension de embedding | 1.024 |
| Pooling | last-token pooling con normalizacion L2 |
| Pipeline | feature-extraction |
| Libreria | furiosa-llm (tambien compatible con transformers y sentence-transformers) |
| Hardware soportado | FuriosaAI RNGD (tensor-parallel de 8 PEs, una tarjeta RNGD) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa decoder-only basada en Qwen3 (`Qwen3Model`), con 596 millones de parametros. A diferencia de los modelos Qwen3-Embedding, Harrier OSS v1 se entrena con una receta de embeddings multilingue e instruction-aware propia de Microsoft, orientada a representaciones de texto para recuperacion y similitud semantica. La salida se obtiene mediante last-token pooling seguido de normalizacion L2, de modo que el producto escalar entre vectores equivale a la similitud coseno.

El modelo es instruction-aware: las consultas deben ir precedidas de una descripcion de tarea en formato `Instruct: ...\nQuery: ...`, mientras que los documentos no llevan instruccion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del esquema de pooling y normalizacion.

## Capacidades

- Generacion de embeddings de texto de 1.024 dimensiones normalizados L2.
- Recuperacion de informacion (retrieval) y busqueda semantica.
- Clustering de documentos y agrupacion por similitud semantica.
- Calculo de similitud semantica entre textos.
- Clasificacion de texto basada en representaciones.
- Bitext mining (alineacion de textos entre idiomas).
- Reranking de resultados de busqueda.
- Soporte multilingue en mas de 100 idiomas.
- Modo instruction-aware mediante prefijos `Instruct: ...\nQuery: ...`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en aplicaciones RAG: el modelo indexa fragmentos de documentos como vectores de 1.024 dimensiones y permite recuperar los pasajes mas relevantes para una consulta, usando el prefijo de instruccion para mejorar la precision del retrieval.
- Atencion al cliente con base de conocimiento: se indexan articulos y FAQ multilingues y se recuperan las respuestas mas cercanas a la consulta del usuario, aprovechando el soporte de mas de 100 idiomas para atender consultas en distintos idiomas contra una unica base.
- Deduplicacion y clustering de contenido: agrupacion de noticias, tickets o resenas por similitud semantica para detectar duplicados o temas recurrentes en grandes volumenes de texto.
- Clasificacion de documentos: uso de los embeddings como entrada para clasificadores ligeros (por ejemplo, regresion logistica) en tareas de etiquetado de correos, tickets o articulos.
- Bitext mining para corpus paralelos: alineacion de frases entre idiomas para construir o ampliar datasets de traduccion, gracias a su entrenamiento multilingue.
- Reranking en pipelines de busqueda: reordenacion de los resultados de un buscador lexico mediante similitud coseno entre la consulta y los candidatos.
- Moderacion o filtrado semantico: deteccion de contenido proximo a patrones conocidos comparando embeddings contra un conjunto de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `mteb`, lo que indica evaluacion en el benchmark MTEB, pero no se proporcionan cifras concretas en la model card ni en los metadatos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: al ejecutarse en BF16 con 596 millones de parametros, el peso del modelo ocupa aproximadamente 1,2 GB; el repo completo ocupa 1,9 GB (incluye el FXB). La memoria adicional depende de la longitud de las secuencias procesadas.
- GPU recomendadas: el repositorio esta orientado a FuriosaAI RNGD, donde el modelo se ejecuta con tensor-parallel de 8 PEs en una sola tarjeta RNGD.
- Compatibilidad con GPU consumer: no se documenta en la informacion disponible; al ser un modelo de 0,6B en BF16, es previsible que quepa en GPUs consumer, pero no hay datos oficiales en la ficha.
- Opciones de despliegue: Furiosa-LLM (servidor OpenAI-compatible con `furiosa-llm serve` y API Python `LLM`), Sentence Transformers y Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Notas |
|---|---|---|---|---|---|
| furiosa-ai/harrier-oss-v1-0.6b | 596M | no disponible | 1.024 | MIT | Empaquetado FXB para RNGD; base microsoft/harrier-oss-v1-0.6b |
| microsoft/harrier-oss-v1-0.6b | 596M | no disponible | 1.024 | MIT | Modelo base upstream, sin FXB |
| Qwen3-Embedding 0.6B | ~600M | no disponible | no disponible | no disponible | Misma arquitectura Qwen3, receta de entrenamiento distinta |

La comparativa con Qwen3-Embedding se incluye por compartir arquitectura base, pero no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede generar texto, razonar ni ejecutar herramientas.
- Riesgo de alucinacion no aplica en sentido generativo, pero la calidad del retrieval depende de la calidad de los embeddings y del uso correcto del prefijo de instruccion.
- El prefijo `Instruct: ...\nQuery: ...` debe aplicarse solo a las consultas y no a los documentos; un uso incorrecto degrada la calidad de la recuperacion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de chunking en produccion.
- La licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base upstream.
- El repositorio esta optimizado para FuriosaAI RNGD; el despliegue en otras plataformas requiere usar el modelo base upstream con Sentence Transformers o Transformers.
- No se han publicado cifras de benchmarks, por lo que no es posible validar el rendimiento frente a alternativas sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/harrier-oss-v1-0.6b
- Modelo base upstream: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Furiosa-LLM Server (API OpenAI-compatible): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- FuriosaAI: https://furiosa.ai
- Licencia MIT: https://opensource.org/license/mit
