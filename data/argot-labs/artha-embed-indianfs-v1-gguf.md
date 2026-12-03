# argot-labs/artha-embed-indianfs-v1-gguf

## Resumen

Artha Embed — IndianFS v1 (GGUF) es la versión cuantizada en formato GGUF del modelo de embeddings `artha-embed-indianfs-v1`, desarrollado por Argot Labs. Se trata de un modelo de extracción de características (feature-extraction) especializado en recuperación de información (retrieval) para el dominio de los servicios financieros indios, empaquetado para su uso con llama.cpp y orientado a inferencia en CPU y despliegue en el borde. Con 271 millones de parámetros y una dimensión de embedding de 768, resuelve el problema de construir índices vectoriales para sistemas RAG en entornos sin GPU ni stack de Python.

El modelo parte de un fine-tune de dominio sobre una arquitectura transformer tipo encoder, y esta build concreta ofrece los pesos en dos cuantizaciones: Q8_0 (310 MB, 8,68 bits por peso) como opción recomendada de producción y f16 (558 MB) como referencia sin pérdida. Su relevancia actual radica en que iguala en recall@10 a modelos frontera de embeddings servidos por API —como `gemini-embedding-2`— ocupando una cuarta parte del índice vectorial y sin coste por token ni salida de documentos fuera de la máquina.

La licencia Apache 2.0 y el soporte de inglés e hindi lo sitúan como una pieza práctica para pipelines de recuperación documental en banca y finanzas dentro del mercado indio, donde el despliegue on-premise sobre CPU es la norma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, pooling por media) |
| Parametros totales | 271.002.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (configuracion de llama-server: `-c 512 -b 512 -ub 512`) |
| Tipos de cuantizacion | Q8_0 (8,68 bits/peso) y f16 |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Dimension de embedding | 768 |
| Tamano de ficheros | Q8_0: 310 MB; f16: 558 MB |
| Tamano del repo | 0,9 GB |
| Modelo base | argot-labs/artha-embed-indianfs-v1 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 271 millones de parámetros que produce embeddings normalizados mediante mean pooling. La build GGUF conserva el mismo comportamiento de pooling que el modelo base y genera vectores normalizados idénticos en la práctica: la cuantización Q8_0 mantiene una similitud coseno de 0,99964 respecto al modelo de referencia y una superposición de vecinos top-10 del 98,6 %. El fichero f16 es lossless, con coseno de 1,000000 y top-10 idéntico.

El entrenamiento parte de un fine-tune de dominio sobre datos de servicios financieros indios, según indica el nombre y la orientación del modelo. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovación técnica destacable de esta build no está en la arquitectura sino en el empaquetado: un binario portable con carga por mmap, sin Python en la ruta de serving, y con el mejor throughput de construcción de índice de las rutas CPU medidas (8,8 documentos por segundo).

Un detalle crítico documentado por el autor es que la tokenización correcta importa más que la cuantización: alimentar al servidor con token ids producidos por el tokenizer de Hugging Face, o asegurar que el manejo de BOS/EOS coincide, evita una caída silenciosa de 5 puntos de recall que aparenta ser un fallo de cuantización.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda vectorial.
- Extracción de características (feature-extraction) con salida normalizada de 768 dimensiones.
- Recuperación aumentada por generación (RAG): indexación de chunks documentales y consulta por similitud.
- Soporte bilingüe inglés-hindi para consultas y documentos.
- Especialización en vocabulario y semántica de servicios financieros indios (tarjetas de crédito, comisiones, productos bancarios).
- Inferencia en CPU sin GPU, sin clave de API y sin coste por token.
- Integración con `llama-server --embeddings` y endpoint compatible con `/v1/embeddings`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo exclusivamente de embeddings, no generativo.
- No soporta visión ni audio.

## Casos de uso

- **Búsqueda documental en banca on-premise**: el modelo permite construir un índice vectorial de productos financieros, condiciones contractuales y FAQ sobre hardware CPU propiedad del banco, sin que ningún documento salga de la máquina donde se construye el índice. Es adecuado porque su fine-tune cubre el vocabulario financiero indio y su licencia Apache 2.0 permite uso comercial sin restricciones.

- **Atención al cliente con RAG bilingüe**: integrado en un pipeline de recuperación, permite responder consultas en inglés o hindi recuperando los pasajes relevantes de una base de conocimiento. Con 35.110 chunks indexados alcanza un recall@10 de 0,6966, suficiente para alimentar un generador con los pasajes correctos en la primera decena de resultados sin reranker.

- **Construcción de índices a gran escala en CPU**: con 8,8 documentos por segundo en un Apple M1 Pro y un pico de RSS de 1,16 GB, es viable indexar corpus de decenas de miles de chunks en servidores sin GPU. El coste de almacenamiento es de 108 MB por cada 35.110 chunks a 768 dimensiones, una cuarta parte de lo que ocuparía un índice de 3072 dimensiones.

- **Despliegue en el borde (edge)**: el fichero Q8_0 de 310 MB y la carga por mmap permiten ejecutar el modelo en dispositivos con recursos limitados, sin stack de Python, lo que simplifica el empaquetado y reduce la superficie de ataque en despliegues financieros regulados.

- **Sistemas de cumplimiento y auditoría documental**: la recuperación semántica sobre normativa y documentación regulatoria financiera permite localizar cláusulas y requisitos por significado en lugar de por coincidencia exacta de términos, con la ventaja de que el procesamiento es local y auditable.

- **Prototipado y evaluación de pipelines RAG sin coste por token**: al no facturar por token ni requerir clave de API, permite iterar sobre estrategias de chunking, tamaño de índice y umbrales de similitud sin coste variable, y comparar después contra APIs frontera solo cuando el pipeline esté maduro.

## Benchmarks y rendimiento

Resultados sobre 1.490 preguntas y 35.110 chunks, con el mismo orden de índice para todas las filas. La primera tabla corresponde a la build GGUF Q8_0; la segunda, al modelo en fp32 frente a la referencia frontera.

| Proveedor | Modelo | Dims | Indice / 35k | r@1 | r@3 | r@5 | r@10 | r@30 |
|---|---|---|---|---|---|---|---|---|
| Google | `embeddinggemma2` | 768 | 108 MB | 0,243 | 0,403 | 0,493 | 0,583 | 0,697 |
| OpenAI | `text-embedding-3-small` | 1536 | 216 MB | 0,297 | 0,427 | 0,486 | 0,566 | 0,691 |
| Google | `gemini-embedding-2` (ancho nativo) | 3072 | 431 MB | 0,371 | 0,548 | 0,617 | 0,695 | 0,805 |
| Google | `gemini-embedding-2` (truncado MRL) | 768 | 108 MB | 0,363 | 0,536 | 0,617 | 0,691 | 0,802 |
| Argot Labs | `artha-embed-indianfs-v1-gguf` (Q8_0) | 768 | 108 MB | 0,3765 | 0,5537 | 0,6208 | 0,6966 | 0,7980 |

| Modelo | r@1 | r@5 | r@10 | r@30 | Dims | Indice / 35k |
|---|---|---|---|---|---|---|
| `gemini-embedding-2`, ancho nativo | 0,371 | 0,617 | 0,695 | 0,805 | 3072 | 431 MB |
| `gemini-embedding-2`, truncado a 768 | 0,363 | 0,617 | 0,691 | 0,802 | 768 | 108 MB |
| Artha Embed IndianFS v1, fp32 | 0,377 | 0,618 | 0,699 | 0,796 | 768 | 108 MB |

Metricas de rendimiento de la build Q8_0 en Apple M1 Pro, solo CPU, llama.cpp server, batch 1, 1.490 consultas, proceso caliente:

| Metrica | Q8_0 |
|---|---|
| Tamano de fichero | 310 MB (8,68 bpw) |
| Embedding de consulta, p50 / p90 | 149,8 ms / 187,0 ms |
| Construccion de indice | 8,8 docs/s |
| Pico de RSS | 1,16 GB |

La latencia de consulta es alta para un modelo de 271 M porque esta ruta está optimizada para throughput de documentos en lote, no para latencia de consulta individual. Para un encoder de consultas crítico en latencia, el autor recomienda un runtime CPU dedicado.

## Requisitos de hardware

- **VRAM**: no requiere GPU. El pico de RSS en CPU es de 1,16 GB con Q8_0.
- **GPU recomendadas**: no aplica; el modelo está diseñado para CPU.
- **GPU consumer**: no necesita ninguna; puede ejecutarse íntegramente en CPU.
- **CPU de referencia medida**: Apple M1 Pro, solo CPU, proceso caliente.
- **Despliegue**: llama.cpp con `llama-server --embeddings --pooling mean -c 512 -b 512 -ub 512`. Es obligatorio `--pooling mean`; el pooling por defecto devuelve vectores incorrectos sin lanzar error.
- **Latencia**: 149,8 ms p50 y 187,0 ms p90 por embedding de consulta en la configuración medida.
- **Throughput**: 8,8 documentos por segundo en construcción de índice.
- **Almacenamiento del índice**: 108 MB por cada 35.110 chunks a 768 dimensiones.

## Comparativa con modelos similares

| Modelo | Parametros | Dims | Contexto | r@10 | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Artha Embed IndianFS v1 (GGUF Q8_0) | 271 M | 768 | 512 | 0,6966 | Apache 2.0 | Local, CPU, llama.cpp |
| `gemini-embedding-2` | no disponible | 3072 (nativo) | no disponible | 0,695 | propietaria | API alojada |
| `text-embedding-3-small` | no disponible | 1536 | no disponible | 0,566 | propietaria | API alojada |
| `embeddinggemma2` | no disponible | 768 | no disponible | 0,583 | no disponible | API alojada |

Frente a `gemini-embedding-2`, el modelo iguala el r@10 (0,6966 frente a 0,695 en ancho nativo) con una cuarta parte del índice y sin coste por token, aunque pierde en r@30 (0,7980 frente a 0,805), es decir, la referencia frontera es mejor localizando el pasaje en un pool amplio mientras este modelo es mejor situándolo en el top-10 sin reranker. Frente a `text-embedding-3-small` y `embeddinggemma2`, la ventaja en r@10 es de 13 y 11 puntos respectivamente, con menor dimensión que el modelo de OpenAI.

## Limitaciones y advertencias

- **Riesgo de alucinación**: no aplica en sentido generativo, pero un embedding puede recuperar pasajes semánticamente próximos pero factualmente irrelevantes; el sistema RAG debe validar la respuesta final.
- **Sesgos de dominio**: el fine-tune está orientado a servicios financieros indios; el rendimiento fuera de ese dominio no está documentado y puede degradarse.
- **Cobertura de idiomas limitada**: solo inglés e hindi; consultas o documentos en otras lenguas no están soportados de forma fiable.
- **Contexto corto**: 512 tokens por entrada; documentos más largos requieren chunking previo.
- **Latencia de consulta elevada**: 149,8 ms p50 no es adecuado para aplicaciones con requisitos estrictos de latencia por consulta; es una ruta optimizada para throughput de indexación.
- **Configuración frágil de pooling**: usar el pooling por defecto de llama-server devuelve vectores incorrectos sin error; es obligatorio `--pooling mean`.
- **Riesgo de tokenización silenciosa**: una diferencia de tokenización respecto al tokenizer de Hugging Face provoca una caída de 5 puntos de recall que aparenta ser un fallo de cuantización.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento antes de un despliegue regulado.
- **Cuantizaciones limitadas**: solo Q8_0 y f16; no hay opciones de menor precisión para entornos con restricciones extremas de memoria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/argot-labs/artha-embed-indianfs-v1-gguf
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- llama.cpp: https://github.com/ggml-org/llama.cpp
