# argot-labs/artha-embed-indianfs-v1-gguf

## Resumen

Artha Embed — IndianFS v1 (GGUF) es la version cuantizada en formato GGUF del modelo de embeddings `artha-embed-indianfs-v1` de Argot Labs, disenada especificamente para recuperacion de informacion en el dominio de servicios financieros indios. El modelo original es un transformer encoder de 271 millones de parametros que produce embeddings normalizados de 768 dimensiones mediante mean pooling, y esta version GGUF permite su ejecucion en CPU sin necesidad de Python ni GPU en el camino de inferencia.

El modelo resuelve un problema concreto: la mayoria de despliegues de servicios financieros en India operan en infraestructura on-premise, sobre CPU y sin stack de Python. Esta build de llama.cpp ofrece un binario portable con carga por mmap y un servidor HTTP compatible con la API de embeddings de OpenAI, eliminando la dependencia de APIs hosted y manteniendo los documentos dentro de la maquina donde se construye el indice.

La relevancia actual radica en que compite directamente con embeddings frontera hosted como `gemini-embedding-2` de Google, igualando su rendimiento global (recall@10 de .6966 frente a .695) con un cuarto del ancho vectorial (768 dimensiones frente a 3072) y sin coste por token. Soporta ingles e hindi, y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, mean pooling) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (configurado en el servidor con `-c 512`) |
| Tipos de cuantizacion | Q8_0 (8.68 bits/peso) y f16 |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Dimensiones del embedding | 768 |
| Pooling | Mean pooling (almacenado en el GGUF) |
| Tamano de archivo | Q8_0: 310 MB; f16: 558 MB |
| Libreria | llama.cpp (probado con build 12855) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder de 271 millones de parametros afinado para generar embeddings de recuperacion en el dominio financiero indio. La model card no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La arquitectura produce representaciones de 768 dimensiones mediante mean pooling sobre las salidas del encoder, con normalizacion de la salida.

Una innovacion destacable es el diseno del prompt asimetrico: las consultas deben llevar el prefijo `task: search result | query: `, mientras que los documentos no llevan prompt (fueron entrenados y puntuados como `Page title — Section | text`). La model card cuantifica el impacto de este diseno: sin el prompt de consulta, el recall@10 cae de .698 a .630 sobre 1.490 preguntas en fp32, y anadir un prompt de documento (`title: none | text: `) lo baja a .679. La build GGUF aplica unicamente cuantizacion de pesos a 8 bits, sin cuantizacion de activaciones, preservando un coseno de 0.99964 respecto al modelo fp32 y una perdida de solo 0.14 puntos de recall@10.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda (feature-extraction).
- Recuperacion aumentada por generacion (RAG) sobre corpus financieros en ingles e hindi.
- Busqueda asimetrica consulta-documento con prompt de consulta dedicado.
- Inferencia en CPU pura mediante llama.cpp, sin Python en el camino de servicio.
- Servidor HTTP compatible con el endpoint `/v1/embeddings` (formato OpenAI).
- Carga por mmap para reducir el consumo de memoria en el arranque.
- Indexacion por lotes de documentos con throughput medido de 8.8 docs/s en Q8_0.
- No soporta tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en banca minorista: indexar FAQs, condiciones de productos y circulares regulatorias en ingles e hindi, y servir consultas de clientes con el prompt `task: search result | query: ` para recuperar el fragmento correcto con recall@10 de .6966.
- RAG sobre documentacion financiera on-premise: desplegar `llama-server --embeddings` en la infraestructura del banco para que ningun documento salga de la maquina, algo critico en un sector regulado.
- Atencion al cliente automatizada: alimentar un pipeline de recuperacion que, dada una pregunta sobre comisiones de tarjetas de credito, devuelva los chunks relevantes de 35.110 fragmentos indexados con 108 MB de payload vectorial a 768 dimensiones.
- Construccion de indices en entornos sin GPU: usar el binario portable con mmap sobre servidores CPU on-premise, con un pico de RSS de 1.16 GB, para indexar corpus a 8.8 docs/s.
- Cumplimiento normativo y auditoria documental: recuperar clausulas y secciones especificas de politicas financieras indias mediante busqueda por similitud coseno sobre embeddings normalizados.
- Despliegue en edge o contenedores ligeros: el archivo Q8_0 de 310 MB cabe en imagenes Docker pequenas y permite busqueda local sin clave de API ni factura por token.
- Evaluacion comparativa frente a APIs hosted: usar la build f16 como referencia sin perdida (coseno 1.000000) para validar si merece la pena pagar por `gemini-embedding-2` en un corpus concreto.

## Benchmarks y rendimiento

Resultados sobre 1.490 preguntas y 35.110 chunks, misma ordenacion de indice para todas las filas. La fila de este modelo corresponde a fp32; Q8_0 pierde 0.14 puntos de recall@10.

| Proveedor | Modelo | Dims | Indice / 35k | r@1 | r@3 | r@5 | r@10 | r@30 |
|---|---|---|---|---|---|---|---|---|
| Google | `embeddinggemma2` | 768 | 108 MB | .243 | .403 | .493 | .583 | .697 |
| OpenAI | `text-embedding-3-small` | 1536 | 216 MB | .298 | .427 | .486 | .566 | .692 |
| Google | `gemini-embedding-2` (ancho nativo) | 3072 | 431 MB | .370 | .548 | .617 | .695 | .805 |
| Google | `gemini-embedding-2` (truncado MRL) | 768 | 108 MB | .363 | .536 | .617 | .691 | .802 |
| Argot Labs | `artha-embed-indianfs-v1-gguf` | 768 | 108 MB | .3765 | .5537 | .6208 | .6966 | .7980 |

Metricas de rendimiento en inferencia (Apple M1 Pro, solo CPU, 4 vCPUs en contenedor Docker, batch 1, proceso caliente):

| Metrica | Q8_0 |
|---|---|
| Tamano de archivo | 310 MB (8.68 bpw) |
| Latencia de embedding de consulta, p50 / p90 | 149.8 ms / 187.0 ms |
| Construccion de indice | 8.8 docs/s |
| Pico de RSS | 1.16 GB |
| Coseno frente a fp32 | 0.99964 |
| Solapamiento top-10 | 98.6 % |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU. El pico de RSS medido es de 1.16 GB en Q8_0.
- GPU recomendadas: no aplica para esta build; el objetivo es CPU y despliegue en edge.
- Cabe en cualquier consumer GPU si se usa el runtime adecuado, pero la build GGUF esta optimizada para CPU.
- Opciones de despliegue: `llama-server` de llama.cpp (probado con build 12855) con `--embeddings --pooling mean -c 512 -b 512 -ub 512 --port 8080`; descarga con `hf download` de `huggingface_hub`.
- Latencia: 149.8 ms p50 y 187.0 ms p90 por embedding de consulta en M1 Pro con 4 vCPUs; la model card advierte que esta latencia es alta para un modelo de 271 M porque la ruta esta optimizada para throughput de documentos por lotes, no para latencia de consulta individual.
- Throughput de indexacion: 8.8 docs/s en Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Dims | Contexto | r@10 | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| `artha-embed-indianfs-v1-gguf` | 271 M | 768 | 512 | .6966 | Apache 2.0 | Local, CPU, GGUF |
| `gemini-embedding-2` (Google) | no disponible | 3072 (nativo) / 768 (MRL) | no disponible | .695 / .691 | propietaria | API hosted |
| `text-embedding-3-small` (OpenAI) | no disponible | 1536 | no disponible | .566 | propietaria | API hosted |
| `embeddinggemma2` (Google) | no disponible | 768 | no disponible | .583 | no disponible | API hosted |

El modelo iguala a `gemini-embedding-2` en recall@10 (.6966 frente a .695) con un cuarto del ancho vectorial y sin coste por token, aunque queda por detras en recall@30 (.7980 frente a .805). Supera claramente a `text-embedding-3-small` y `embeddinggemma2` en todas las metricas de recall reportadas.

## Limitaciones y advertencias

- Dominio restringido: afinado para servicios financieros indios; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior.
- Solo dos idiomas: ingles e hindi. No hay soporte declarado para otras lenguas.
- Contexto limitado a 512 tokens; documentos mas largos deben trocearse.
- Sensible al prompt: omitir el prefijo de consulta `task: search result | query: ` reduce el recall@10 de .698 a .630; anadir prompt de documento lo baja a .679.
- Cambio de configuracion: el prompt de documento estuvo activo hasta el 2026-12-04; los indices construidos con `encode_document()` antes de esa fecha deben reindexarse.
- La tokenizacion debe coincidir con la del tokenizer de Hugging Face; una diferencia silenciosa produce una caida de 5 puntos de recall que parece un fallo de cuantizacion.
- Latencia de consulta alta para su tamano (149.8 ms p50 en CPU): no apta para codificadores de consulta criticos en latencia sin un runtime CPU dedicado.
- Riesgo de alucinacion: no aplica directamente, ya que el modelo no genera texto, pero los embeddings pueden recuperar fragmentos irrelevantes si el corpus no esta bien troceado.
- Sesgos: la model card no documenta sesgos conocidos; el sesgo dependera del corpus financiero indio usado en el afinado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1-gguf
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Argot Labs: https://argot-labs.github.io/
- Blog sobre como se construyo: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Blog sobre inferencia en 2 CPUs y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- Repositorio argot-inference: https://github.com/argot-labs/argot-inference
