# argot-labs/artha-embed-indianfs-v1-gguf

## Resumen

Artha Embed — IndianFS v1 (GGUF) es la version cuantizada para llama.cpp del modelo de embeddings `artha-embed-indianfs-v1`, desarrollado por Argot Labs y especializado en recuperacion de informacion (retrieval) para el dominio de servicios financieros de la India. El modelo resuelve el problema de construir indices vectoriales y pipelines RAG sobre documentacion financiera (tarjetas de credito, comisiones, productos bancarios) en ingles y hindi, sin depender de APIs alojadas ni de GPU.

Se trata de un modelo transformer encoder de 271 millones de parametros con salida de embeddings de 768 dimensiones, entrenado mediante fine-tuning sobre el modelo base del autor y distribuido en formato GGUF. Su relevancia actual radica en que ofrece un rendimiento en recall@10 comparable a `gemini-embedding-2` de Google (0,6966 frente a 0,695) con un cuarto del ancho del vector (768 frente a 3072 dimensiones), lo que reduce el tamano del indice de 431 MB a 108 MB para 35.110 fragmentos.

La build GGUF esta pensada para inferencia en CPU y despliegue en el borde (edge), con dos unicos ficheros: Q8_0 (310 MB, 8,68 bits por peso) como cuantizacion recomendada y f16 (558 MB) como referencia sin perdida. No requiere Python en la ruta de servicio y permite cargar el modelo mediante mmap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, pooling mean) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (configuracion de servidor recomendada: `-c 512`) |
| Tipos de cuantizacion | Q8_0 (8,68 bits/peso) y f16 |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Dimensiones del embedding | 768 |
| Tamano de fichero | Q8_0: 310 MB; f16: 558 MB |
| Pooling | Mean (almacenado en el GGUF) |
| Libreria | llama.cpp (probado con build 12855) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 271 millones de parametros que produce embeddings normalizados de 768 dimensiones mediante mean pooling. La build GGUF conserva el mismo comportamiento de normalizacion y pooling que el modelo original en PyTorch, de modo que las representaciones son intercambiables con las del checkpoint base. La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados; unicamente indica que se trata de un fine-tuning del modelo `argot-labs/artha-embed-indianfs-v1` sobre el dominio de servicios financieros indios.

Un aspecto tecnico destacable es el diseno de los prompts asimetricos: las consultas deben ir precedidas del prefijo `task: search result | query: `, mientras que los documentos no llevan prompt alguno (se entrenaron y puntuaron como `Page title — Section | text`). La model card advierte de que anadir un prompt de documento (`title: none | text: `) degrada el recall@10 de 0,698 a 0,679, y omitir el prompt de consulta lo baja a 0,630. Ademas, el config del modelo aplico el prompt de documento hasta el 4 de diciembre de 2026, por lo que cualquier indice construido con `encode_document()` antes de esa fecha debe reindexarse. La tokenizacion correcta es critica: una diferencia silenciosa en el manejo de BOS/EOS puede provocar una caida de 5 puntos en recall que se confunde con un problema de cuantizacion.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica (retrieval) y busqueda por similitud.
- Soporte nativo de RAG (Retrieval-Augmented Generation) sobre corpus documentales financieros.
- Procesamiento bilingue ingles-hindi en el mismo espacio vectorial.
- Inferencia en CPU sin GPU ni Python en la ruta de servicio, mediante `llama-server --embeddings`.
- Compatibilidad con busqueda hibrida (el autor publica una guia especifica sobre hybrid search).
- Salida normalizada de 768 dimensiones apta para almacenes vectoriales convencionales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas (feature-extraction), no generativo.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica en portales bancarios: indexar la documentacion de productos (tarjetas, comisiones, prestamos) y recuperar los fragmentos relevantes ante consultas de clientes en ingles o hindi, aprovechando el recall@10 de 0,6966 sobre el benchmark del autor.
- Construccion de pipelines RAG on-premise: desplegar `llama-server` con el fichero Q8_0 en un servidor sin GPU y conectar el endpoint `/v1/embeddings` a un almacen vectorial, manteniendo los documentos dentro de la infraestructura del banco.
- Atencion al cliente automatizada: alimentar un sistema de respuestas con los fragmentos recuperados sobre comisiones y condiciones de tarjetas, donde el contexto de 512 tokens es suficiente para fragmentos documentales.
- Cumplimiento normativo y auditoria documental: indexar politicas internas y circulares regulatorias en ingles y hindi para localizar clausulas concretas por similitud semantica, con la ventaja de que ningun documento sale de la maquina que construye el indice.
- Despliegue en el borde (edge): ejecutar el modelo en hardware modesto (el autor documenta funcionamiento en 2 CPUs y 4 GB de RAM) para sucursales o dispositivos con conectividad limitada.
- Deduplicacion y agrupacion de documentos financieros: calcular embeddings de 35.110 fragmentos a 8,8 documentos por segundo en CPU para detectar contenido duplicado o agrupar productos similares.
- Migracion desde APIs alojadas: sustituir `gemini-embedding-2` o `text-embedding-3-small` por este modelo para eliminar el coste por token y la dependencia de proveedor, manteniendo un rendimiento de recuperacion equivalente con un indice cuatro veces mas pequeno.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.490 preguntas y 35.110 fragmentos de referencia, con el mismo orden de indice para todas las filas:

| Proveedor | Modelo | Dims | Indice / 35k | r@1 | r@3 | r@5 | r@10 | r@30 |
|---|---|---|---|---|---|---|---|---|
| Google | embeddinggemma2 | 768 | 108 MB | 0,243 | 0,403 | 0,493 | 0,583 | 0,697 |
| OpenAI | text-embedding-3-small | 1536 | 216 MB | 0,298 | 0,427 | 0,486 | 0,566 | 0,692 |
| Google | gemini-embedding-2 (ancho nativo) | 3072 | 431 MB | 0,370 | 0,548 | 0,617 | 0,695 | 0,805 |
| Google | gemini-embedding-2 (truncado MRL) | 768 | 108 MB | 0,363 | 0,536 | 0,617 | 0,691 | 0,802 |
| Argot Labs | artha-embed-indianfs-v1-gguf (Q8_0) | 768 | 108 MB | 0,3765 | 0,5537 | 0,6208 | 0,6966 | 0,7980 |

Metricas de inferencia de la build GGUF (Apple M1 Pro, solo CPU, 4 vCPU en contenedor Docker, batch 1, proceso caliente):

| Metrica | Q8_0 |
|---|---|
| Tamano de fichero | 310 MB (8,68 bpw) |
| Embedding de consulta, p50 / p90 | 149,8 ms / 187,0 ms |
| Construccion de indice | 8,8 docs/s |
| RSS maximo | 1,16 GB |

Fidelidad de la cuantizacion: Q8_0 mantiene un coseno de 0,99964, una perdida de 0,14 puntos en recall@10 y un solapamiento del top-10 del 98,6 %. El fichero f16 presenta coseno 1,000000 y top-10 identico al fp32. La latencia de consulta es alta para un modelo de 271 M porque la ruta esta optimizada para throughput de documentos por lotes, no para latencia de consulta individual.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el RSS maximo medido es de 1,16 GB con Q8_0.
- GPU recomendadas: no aplica para esta build; esta disenada para CPU. Para latencia critica, el autor recomienda un runtime de CPU dedicado en lugar de esta ruta.
- Cabe en cualquier equipo consumer: el autor documenta ejecucion en 2 CPUs y 4 GB de RAM.
- Opciones de despliegue: `llama-server` de llama.cpp con `--embeddings --pooling mean -c 512 -b 512 -ub 512`; requiere una build reciente (probado con la 12855) y la CLI `hf` de `huggingface_hub` para la descarga.
- Latencia y throughput: 149,8 ms p50 y 187,0 ms p90 por embedding de consulta; 8,8 documentos por segundo en construccion de indice sobre 35.110 fragmentos.
- Carga mediante mmap, sin Python en la ruta de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Dims | Contexto | r@10 | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| artha-embed-indianfs-v1-gguf (Q8_0) | 271 M | 768 | 512 | 0,6966 | Apache 2.0 | Local, CPU, GGUF |
| gemini-embedding-2 (Google) | no disponible | 3072 / 768 (MRL) | no disponible | 0,695 / 0,691 | API propietaria | API alojada |
| text-embedding-3-small (OpenAI) | no disponible | 1536 | no disponible | 0,566 | API propietaria | API alojada |
| embeddinggemma2 (Google) | no disponible | 768 | no disponible | 0,583 | no disponible en la informacion | Local / API |

Frente a `gemini-embedding-2`, el modelo de Argot Labs iguala el recall@10 con un cuarto del ancho vectorial y un indice de 108 MB frente a 431 MB, a costa de un r@30 ligeramente inferior (0,798 frente a 0,805). Frente a `text-embedding-3-small` y `embeddinggemma2`, la mejora en r@10 es de 13 y 11 puntos respectivamente. La ventaja diferencial es la ejecucion local sin coste por token ni salida de documentos de la infraestructura propia.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Dominio restringido a servicios financieros indios; el rendimiento fuera de ese dominio no esta documentado.
- Solo dos idiomas: ingles e hindi. No se han publicado resultados para otras lenguas.
- Contexto limitado a 512 tokens; fragmentos documentales mas largos deben dividirse.
- La omision del prompt de consulta (`task: search result | query: `) reduce el recall@10 de 0,698 a 0,630; el prompt debe aplicarse de forma consistente.
- Indices construidos con `encode_document()` antes del 4 de diciembre de 2026 aplicaron un prompt de documento que ahora esta vacio y deben reindexarse.
- Diferencias silenciosas de tokenizacion (BOS/EOS) pueden degradar el recall hasta 5 puntos y confundirse con un fallo de cuantizacion.
- Q8_0 pierde 0,14 puntos de recall@10 respecto a fp32; usar f16 si se requiere fidelidad exacta.
- Latencia de consulta alta para un modelo de este tamano (149,8 ms p50 en CPU), no apta para escenarios de baja latencia estricta.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; al ser un modelo de retrieval, el riesgo de alucinacion recae en el generador que consuma los fragmentos recuperados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no detalladas en la model card.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/argot-labs/artha-embed-indianfs-v1-gguf
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Sitio de Argot Labs: https://argot-labs.github.io/
- Blog, como se construyo el modelo: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Blog, inferencia en 2 CPUs y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- Blog, busqueda hibrida: https://argot-labs.github.io/blog/hybrid-search/
- Repositorio argot-inference en GitHub: https://github.com/argot-labs/argot-inference
