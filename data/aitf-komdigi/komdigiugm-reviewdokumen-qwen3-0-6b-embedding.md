# aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-0.6B-Embedding

## Resumen

KomdigiUGM-ReviewDokumen-Qwen3-0.6B-Embedding es un repositorio publicado por `aitf-komdigi` que, pese a su nombre y a estar etiquetado como `sentence-transformers` con pipeline `sentence-similarity`, no contiene pesos de modelo: aloja codigo y configuracion de un sistema de recuperacion (retrieval) para el revisor automatico de documentos TOR (Terminos de Referencia) del programa AITF Komdigi x UGM Batch 2 2026. El modelo de embeddings subyacente es `Qwen/Qwen3-Embedding-0.6B`, de 0.6B parametros y 1024 dimensiones, consumido a traves de un endpoint vLLM compatible con OpenAI o de forma local.

El sistema resuelve el problema de enlazar fragmentos de un TOR con documentos de referencia (PKPN, PN, Renstra, directivas presidenciales, etc.) para alimentar a un modelo evaluador de 8B (`aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-8B-SFT-gabungan`). La relevancia actual reside en que documenta un pipeline RAG completo y reproducible para un dominio administrativo concreto (revision de documentos de planificacion en indonesio), con chunking por secciones, filtrado por categoria documental, busqueda densa exacta en Qdrant y evaluacion con metricas P@5 y R@5.

El idioma soportado declarado es unicamente indonesio (`id`), la licencia no esta disponible y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (modelo base `Qwen/Qwen3-Embedding-0.6B`); el repositorio contiene codigo de retrieval, no pesos |
| Parametros totales | 0.6B (modelo base de embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens maximos por fragmento, truncado por la derecha con el tokenizer del modelo (el prefijo de instruccion se mantiene intacto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) |
| Licencia | no disponible |
| Formato de pesos | no aplica: el repositorio no contiene pesos; el modelo base se sirve via endpoint vLLM compatible con OpenAI o se carga localmente con `sentence-transformers` |

## Arquitectura y entrenamiento

El componente de embeddings es `Qwen/Qwen3-Embedding-0.6B`, un modelo denso de 0.6B parametros que produce vectores de 1024 dimensiones normalizados. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni si el repositorio aplica un fine-tuning propio: la model card indica explicitamente que el contenido del repo es codigo y no pesos, y que se emplea el modelo base tal cual. Tampoco se describe ninguna innovacion tecnica de arquitectura mas alla del uso de prefijos de instruccion para consultas.

El pipeline de retrieval tiene cinco etapas documentadas. Primero, chunking de TOR por secciones con maximo 900 tokens y solapamiento de 100, preservando tablas `[table]...[/table]` y anadiendo el titulo de seccion al inicio de cada fragmento. Segundo, seleccion de secciones mediante palabras clave por checklist (por ejemplo, II.A.1 se asocia a "gambaran umum, latar belakang"). Tercero, busqueda en Qdrant con filtrado por categoria documental y busqueda densa exacta (fuerza bruta), porque HNSW omitia vecinos mas cercanos; se ofrecen tambien modos `hybrid` (denso 0.75 + BM25 0.25 con normalizacion min-max) y `bm25`. Cuarto, una ruta especifica de referencias para II.A.1 que empareja de forma exacta documentos numerados citados en el TOR y ordena por similitud densa. Quinto, agregacion de top-k entre fragmentos y construccion de la peticion al LLM evaluador.

La consulta usa el prefijo `Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery:` y los pasajes se indexan sin prefijo. El endpoint vLLM produce vectores practicamente identicos al modelo local (coseno 0.9999 en pruebas de noviembre de 2026), lo que permite reutilizar la coleccion Qdrant `doc_acuan_qwen3` sin reingesta.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones normalizados para similitud coseno.
- Recuperacion densa, BM25 y hibrida sobre Qdrant con filtrado por categoria de documento y descarte de documentos inactivos.
- Chunking estructurado de documentos TOR por secciones, con preservacion de tablas y alias de titulos duplicados.
- Seleccion de secciones por palabras clave configurable por checklist de screening.
- Ruta de referencias para documentos numerados (PN/Asta Cita, Perpres, Inpres, Keppres, Kepmen) con emparejamiento exacto y ordenacion densa.
- Construccion automatica de peticiones para un LLM evaluador (`aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-8B-SFT-gabungan`) con evidencia TOR y documentos de referencia.
- Perfiles predefinidos de Screening 1 y Screening 2 con parametros de top-k, final-k y umbrales de puntuacion.
- Soporte de configuracion por variables de entorno y fichero de configuracion alternativo.
- Capacidad multilingue limitada al indonesio declarado.

## Casos de uso

- Revision automatizada de Terminos de Referencia en administracion publica: el pipeline trocea un TOR por secciones, recupera los documentos de referencia de la categoria correspondiente y genera la peticion que evalua el modelo de 8B, reduciendo el trabajo manual de screening en los puntos II.A.1, II.B.1, II.B.2 y categorias RO K1 a K4.
- Construccion de un indice RAG de normativa y documentos de planificacion: la coleccion Qdrant `doc_acuan_qwen3` con payload estructurado (`chunk_text`, `title`, `headings`, `page_numbers`, `pasal`, `category`) sirve como base reutilizable para cualquier consulta sobre documentos de acuan.
- Screening de conformidad documental en flujos de contratacion publica: el filtrado por categoria (`pkpn`, `pn`, `renstra`, `direktif_presiden`) y el descarte de documentos inactivos permiten limitar la evidencia a normativa vigente y pertinente.
- Asistencia a la redaccion de TOR: la recuperacion de fragmentos de referencia relevantes por seccion puede alimentar herramientas que sugieran contenido o detecten omisiones en un borrador.
- Auditoria y trazabilidad de decisiones: cada peticion generada incluye evidencia TOR y documentos de referencia con numeros de pagina y pasal, lo que facilita revisar por que un TOR paso o fallo un screening.
- Integracion en pipelines de CI/CD documental: el CLI (`run_retrieval.py`) permite ejecutar chunking, generacion de peticiones y comprobacion de endpoint de forma programatica, apto para validaciones automaticas de repositorios de documentos.
- Evaluacion de sistemas de recuperacion en dominio administrativo indonesio: los perfiles y las metricas documentadas (P@5 0.80 y R@5 0.71 en Screening 1 sobre 11 TOR; comparativa denso frente a hibrido en Screening 2 sobre 12 TOR) sirven como referencia para experimentos de ablation.
- Despliegue de un servicio de embeddings propio: al poder ejecutarse en local con `sentence-transformers` o contra un endpoint vLLM compatible con OpenAI, encaja en entornos con requisitos de soberania de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo de embeddings. El repositorio si documenta metricas de recuperacion de sus propios perfiles:

| Perfil | Modo | top_k / final_k | Restricciones | Metrica documentada |
|---|---|---|---|---|
| Screening 1 | dense | 5 / 5 | maximo 3 por titulo de documento | P@5 0.80, R@5 0.71 (ablacion sobre 11 TOR) |
| Screening 2 | dense | 5 / 5 | min_score 0.45, un candidato por seccion | dense aproximadamente igual a hybrid (ablacion sobre 12 TOR) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 0.6B parametros, por lo que en la practica es ligero, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible. El despliegue documentado es mediante endpoint vLLM o ejecucion local con `sentence-transformers` y `torch`.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano del modelo base (0.6B) es razonable, pero no se confirma en la documentacion.
- Opciones de despliegue: endpoint vLLM compatible con OpenAI (`/v1/embeddings`, modelo `qwen3-embedding`) o carga local con `sentence-transformers` y `torch` cuando `EMBEDDING_API_URL` se deja vacio. La recuperacion requiere un servidor Qdrant accesible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. El unico modelo relacionado mencionado es el evaluador `aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-8B-SFT-gabungan`, que no es un modelo de embeddings sino el consumidor de las peticiones generadas por este sistema.

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiUGM-ReviewDokumen-Qwen3-0.6B-Embedding | Sistema de retrieval (codigo) sobre Qwen3-Embedding-0.6B | 0.6B (base) | 1024 tokens por fragmento | no disponible | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | Modelo de embeddings base | 0.6B | no disponible | no disponible | Hugging Face |
| KomdigiUGM-ReviewDokumen-Qwen3-8B-SFT-gabungan | Modelo evaluador LLM | 8B | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: quien lo consuma debe obtener `Qwen/Qwen3-Embedding-0.6B` por separado y configurar el endpoint o la carga local.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial; es un caveat critico antes de produccion.
- El idioma declarado es unicamente indonesio; el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- La longitud maxima de fragmento es de 1024 tokens con truncado por la derecha; textos mas largos pierden informacion si no se trocean previamente.
- El chunking de TOR asume un formato de entrada especifico (filas de extractor con `section_title` y `context`); documentos fuera de ese esquema pueden requerir adaptacion.
- La busqueda densa exacta (fuerza bruta) en Qdrant garantiza exhaustividad a costa de latencia en colecciones grandes; el modo HNSW se descarto por perdida de vecinos.
- La ablacion de Screening 2 indica que denso y hibrido rinden de forma similar, por lo que la ganancia de la busqueda hibrida en este dominio es limitada.
- El umbral `min_score` de 0.45 en Screening 2 y la restriccion de un candidato por seccion pueden descartar evidencia relevante en casos limite.
- Riesgo de alucinacion: no aplica directamente al componente de embeddings, pero si al modelo evaluador que consume sus resultados; la calidad de la evidencia recuperada condiciona la salida del LLM.
- El endpoint de embeddings referenciado (`emp4tblznugs.aitalent.web.id`) es un servicio externo; su disponibilidad y politicas de datos no estan detalladas.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-0.6B-Embedding
- Modelo base de embeddings: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo evaluador asociado: https://huggingface.co/aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-8B-SFT-gabungan
- Repositorio de codigo del revisor: https://github.com/AITF-Komdigi-x-UGM-Batch-2-2026/tor-rab-ai-reviewer
- Repositorio original del que se copia el contenido: https://huggingface.co/Quantoqi/AITF-retrieve-model
- Endpoint de embeddings: https://emp4tblznugs.aitalent.web.id/v1/embeddings
- Documentacion Swagger del endpoint: https://emp4tblznugs.aitalent.web.id/docs
