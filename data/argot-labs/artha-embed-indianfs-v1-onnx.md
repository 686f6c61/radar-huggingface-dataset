# argot-labs/artha-embed-indianfs-v1-onnx

## Resumen

Artha Embed — IndianFS v1 (ONNX, int8) es la versión de despliegue en CPU del modelo de embeddings `argot-labs/artha-embed-indianfs-v1`, desarrollado por Argot Labs. Se trata de un export a ONNX con cuantización int8 de solo pesos, pensado para construir índices vectoriales y hacer recuperación (retrieval) en pipelines RAG sobre documentación financiera del mercado indio, sin necesidad de GPU ni de runtime PyTorch. El modelo base deriva de la familia `embedding_gemma2_text` y cuenta con 271 millones de parámetros.

El problema que resuelve es concreto: los flujos RAG en servicios financieros indios generan muchas codificaciones pequeñas e independientes y sensibles a la latencia (una consulta cada vez, miles de documentos en la fase de indexación), un patrón que no encaja bien con un forward pass en GPU ni con un coste por token de una API alojada. Esta build ofrece el mismo embedding en un grafo ONNX de 408 MB que corre en CPU, con una latencia de 19 ms por consulta y una pérdida de calidad de solo 0,14 puntos de recall@10 respecto a fp32.

Es relevante ahora porque demuestra que un modelo de embeddings especializado en dominio puede desplegarse en hardware propio modesto (2 CPUs y 4 GB de RAM según el blog del autor) manteniendo competitividad frente a embeddings frontera alojados. La licencia Apache 2.0 y la disponibilidad del tokenizador en el propio repositorio facilitan su integración en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (familia `embedding_gemma2_text`), exportado a ONNX |
| Parámetros totales | 271.002.648 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card trunca a 256 tokens) |
| Tipos de cuantización | int8 de solo pesos (escalas por canal de salida), tabla de embeddings en fp16, activaciones en fp32 |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, int8), `model.safetensors` fp16 en la raíz del repo (solo para mostrar el tamaño en el Hub) |

## Arquitectura y entrenamiento

El modelo es un encoder de texto de la familia `embedding_gemma2_text` con 271 millones de parámetros, adaptado al dominio de servicios financieros indios. La build ONNX aplica pooling medio y normalización L2 internamente al grafo, de modo que la salida es directamente el embedding final y no los estados por token. Las únicas entradas son `input_ids` y `attention_mask`.

La cuantización es de solo pesos: los pesos se guardan en int8 con una escala por canal de salida y las activaciones permanecen en fp32. El autor descarta explícitamente la cuantización dinámica de activaciones porque degrada el coseno a 0,943 y rompe la estructura de vecinos, aunque el fichero parezca correcto. La granularidad por canal y una ruta fusionada de desquantización dentro del matmul mantienen los 8 bits prácticamente sin pérdida. El modelo base se entrenó con un formato de documento `Page title — Section | text` y un prompt de consulta `task: search result | query: `. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda vectorial.
- Extracción de características (`feature-extraction`) para construir índices RAG.
- Recuperación multilingüe inglés-hindi en el dominio financiero indio.
- Codificación de consultas con prompt específico (`task: search result | query: `) y de documentos sin prompt.
- Ejecución en CPU sin GPU, sin runtime PyTorch y sin claves de API.
- Pooling medio y normalización L2 integrados en el grafo ONNX.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de visión ni audio.

## Casos de uso

- Búsqueda semántica sobre documentación regulatoria india: se indexan circulares, folletos y guías con `encode_document()` y se consultan con el prompt de consulta, aprovechando el recall@10 de 0,698 sobre 1.490 preguntas y 35.110 fragmentos.
- Asistente RAG de atención al cliente bancaria: el modelo recupera los fragmentos relevantes de productos, comisiones y condiciones antes de pasarlos a un LLM generativo, con 19 ms por consulta en CPU.
- Indexación de bases de conocimiento internas en hardware propio: el build procesa 11,9 documentos por segundo y completa 35.110 fragmentos en 49 minutos, sin que los documentos salgan de la máquina.
- Despliegue en sucursales o entornos con conectividad limitada: al requerir solo 2,3 GB de RSS en servicio y no necesitar GPU ni API, encaja en servidores modestos o contenedores ARM64.
- Deduplicación y agrupación de documentos financieros por similitud de embedding, usando el coseno de documento de 0,99934 frente a fp32 como garantía de fidelidad.
- Búsqueda bilingüe inglés-hindi en portales de servicios financieros, cubriendo las dos lenguas declaradas por el modelo.
- Filtrado previo en pipelines de compliance: recuperar cláusulas y secciones relevantes de contratos antes de una revisión humana.

## Benchmarks y rendimiento

Resultados de recuperación sobre 1.490 preguntas y 35.110 fragmentos, según la model card:

| Proveedor | Modelo | Dims | Índice / 35k | r@1 | r@3 | r@5 | r@10 | r@30 |
|---|---|---|---|---|---|---|---|---|
| Google | `embeddinggemma2` | 768 | 108 MB | .243 | .403 | .493 | .583 | .697 |
| OpenAI | `text-embedding-3-small` | 1536 | 216 MB | .298 | .427 | .486 | .566 | .692 |
| Google | `gemini-embedding-2` (API) | 3072 | 431 MB | .370 | .548 | .617 | .695 | .805 |
| Google | `gemini-embedding-2` (API, MRL truncado) | 768 | 108 MB | no disponible | no disponible | no disponible | no disponible | no disponible |

Métricas de la build int8 frente a fp32:

| Métrica | Valor |
|---|---|
| recall@10 | .6966 (fp32: .698; diferencia −0,14 pt) |
| Coseno de documento | 0,99934 (mínimo 0,99875) |
| Solapamiento de vecinos top-10 | 96,4 % |
| Codificación de consulta p50 / p90 | 19,2 ms / 21,3 ms (Apple M1 Pro, CPU, 4-6 hilos) |
| Construcción de índice | 11,9 docs/s (35.110 fragmentos en 49 min) |
| RSS máximo en servicio | 2,3 GB |
| Tamaño de fichero | 408 MB (grafo fp32: 1.085 MB) |

## Requisitos de hardware

- VRAM: no requiere GPU; el grafo int8 ocupa 408 MB en disco y 2,3 GB de RSS en servicio.
- GPU recomendadas: ninguna necesaria. El autor la posiciona para CPU sin presupuesto de GPU.
- Cabe en cualquier CPU consumer; el benchmark se hizo en un Apple M1 Pro con 4-6 hilos y también en un contenedor Linux ARM64.
- Despliegue mediante `onnxruntime` (versión 1.23 o superior obligatoria), `tokenizers`, `numpy` y `huggingface_hub`.
- ONNX Runtime 1.20 no fusiona `DequantizeLinear + MatMul`, lo que eleva la latencia a 210 ms por consulta en lugar de 19 ms; es imprescindible verificar `ort.__version__`.
- Latencia estimada: 19,2 ms p50 y 21,3 ms p90 por consulta en CPU; throughput de indexación de 11,9 docs/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Dims | Contexto | Licencia | Despliegue | r@10 |
|---|---|---|---|---|---|---|
| Artha Embed IndianFS v1 (ONNX int8) | 271 M | no disponible | no disponible | Apache 2.0 | CPU / ONNX | .6966 |
| `embeddinggemma2` | no disponible | 768 | no disponible | no disponible | no disponible | .583 |
| `text-embedding-3-small` | no disponible | 1536 | no disponible | propietaria | API | .566 |
| `gemini-embedding-2` | no disponible | 3072 | no disponible | propietaria | API alojada | .695 |

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona ni soporta tool calling.
- El prompt de consulta es obligatorio: sin `task: search result | query: ` el recall@10 cae de .698 a .630.
- No debe añadirse prompt de documento: `title: none | text: ` baja el recall@10 a .679. La configuración cambió el 2026-12-04, por lo que los índices construidos antes con `encode_document()` deben reindexarse.
- Cobertura lingüística limitada a inglés e hindi; el rendimiento en otras lenguas no está documentado.
- La cuantización int8 de solo pesos es la única receta válida; la cuantización dinámica de activaciones degrada la calidad (coseno 0,943).
- La latencia depende críticamente de ONNX Runtime ≥ 1.23; versiones anteriores multiplican por más de diez el tiempo por consulta.
- Especializado en servicios financieros indios: fuera de ese dominio puede rendir peor que embeddings generalistas.
- Riesgo de alucinación no aplica directamente, pero la recuperación puede devolver fragmentos irrelevantes en consultas ambiguas.
- Licencia Apache 2.0 permite uso comercial, aunque conviene revisar las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1-onnx
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Argot Labs: https://argot-labs.github.io/
- Blog de construcción: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Blog sobre inferencia en 2 CPUs y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- Repositorio argot-inference: https://github.com/argot-labs/argot-inference
