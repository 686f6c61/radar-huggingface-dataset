# argot-labs/artha-embed-indianfs-v1-onnx

## Resumen

Artha Embed — IndianFS v1 (ONNX, int8) es la versión de despliegue en CPU del modelo de embeddings `artha-embed-indianfs-v1`, desarrollado por Argot Labs. Se trata de un modelo de embeddings de texto especializado en el dominio de los servicios financieros indios, exportado a formato ONNX con cuantización int8 de solo pesos para eliminar la dependencia de GPU y de PyTorch en el camino de inferencia. Con 271 millones de parámetros, genera vectores de 768 dimensiones para tareas de recuperación (retrieval) y RAG.

El modelo resuelve un problema concreto de producción: los flujos de RAG en servicios financieros indios consisten en muchas codificaciones pequeñas e independientes y sensibles a la latencia (una consulta cada vez, miles de documentos en la fase de indexación), sin oportunidad de batching ni presupuesto de GPU. Esta build ofrece la misma calidad de embeddings que el modelo fp32 (dentro de 0,14 puntos de recall@10) en un grafo ONNX de 408 MB que se ejecuta en CPU a 19 ms por consulta.

Es relevante porque demuestra que un modelo de embeddings de dominio específico puede desplegarse íntegramente en hardware propio, sin clave de API ni coste por token, manteniendo la privacidad de los documentos. Soporta inglés e hindi, y su licencia Apache 2.0 facilita la adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding_gemma2_text) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo usa truncado a 256 tokens) |
| Tipos de cuantizacion | int8 weight-only (escalas por canal de salida); tabla de embeddings en fp16; existe modelo base fp32 |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (onnx/model.onnx, int8) y safetensors (fp16, solo para mostrar el tamano en el Hub) |
| Dimension de embedding | 768 |
| Tamano en disco | 408 MB (grafo int8); 1.085 MB (grafo fp32); repo completo 1.0 GB |
| Libreria | onnxruntime (>= 1.23) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia Gemma 2 adaptado a la extracción de características (feature-extraction), con pooling de media y normalización L2 integrados en el grafo ONNX: la salida es directamente el embedding final, no los estados por token. La build ONNX aplica cuantización int8 de solo pesos con escalas por canal de salida y una ruta fusionada de desquantización dentro de la multiplicación matricial, manteniendo las activaciones en fp32 y la tabla de embeddings en fp16. El autor señala explícitamente que la cuantización dinámica de activaciones (la receta por defecto) degrada el coseno a 0,943 y rompe la estructura de vecinos, por lo que se descartó.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El modelo está especializado en el dominio de servicios financieros indios y fue entrenado con un formato de prompt concreto: las consultas deben llevar el prefijo `task: search result | query: ` y los documentos se entrenaron y puntuaron como `Page title — Section | text`. El autor advierte que añadir un prompt de documento (`title: none | text: `) reduce el recall@10 de 0,698 a 0,679, y que omitir el prompt de consulta lo baja a 0,630.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda (retrieval).
- Soporte de RAG (generación aumentada por recuperación) sobre documentación financiera.
- Búsqueda híbrida (el autor enlaza un artículo específico sobre hybrid search).
- Capacidades multilingües limitadas a inglés (en) e hindi (hi).
- Codificación de consultas y documentos con prompts asimétricos (prompt de consulta obligatorio, sin prompt de documento).
- Inferencia en CPU sin GPU, sin PyTorch y sin runtime de proveedor.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- RAG sobre normativa y productos financieros indios: el modelo indexa miles de fragmentos de documentación bancaria y recupera los pasajes relevantes para cada consulta, con soporte nativo de inglés e hindi y ejecución en CPU que evita enviar documentos sensibles a una API externa.
- Asistentes de atención al cliente en banca: se usa como recuperador en un pipeline de preguntas frecuentes (por ejemplo, "What is the annual fee?") donde cada consulta se codifica en 19 ms en CPU, adecuado para latencia interactiva sin GPU.
- Búsqueda semántica en portales de servicios financieros: con 35.110 fragmentos indexados en 49 minutos en un Apple M1 Pro, permite construir y reconstruir índices completos en hardware de oficina.
- Búsqueda híbrida (léxica + vectorial) en aplicaciones de compliance: combina el embedding con BM25 u otro recuperador léxico para localizar cláusulas regulatorias y términos exactos en documentos financieros.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse con ONNX Runtime en CPU sin clave de API, encaja en infraestructura on-premise de entidades financieras que no pueden externalizar documentos.
- Indexación por lotes de corpus documentales: el modelo procesa documentos a 11,9 docs/s en CPU, suficiente para reconstruir índices de decenas de miles de fragmentos en menos de una hora.
- Prototipado y evaluación de pipelines RAG sin coste por token: permite comparar la calidad de recuperación frente a embeddings alojados (por ejemplo, `gemini-embedding-2`) antes de decidir si se necesita una API de pago.

## Benchmarks y rendimiento

Resultados sobre 1.490 preguntas y 35.110 fragmentos, según la model card:

| Proveedor | Modelo | Dims | Indice / 35k | r@1 | r@3 | r@5 | r@10 | r@30 |
|---|---|---|---|---|---|---|---|---|
| Google | `embeddinggemma2` | 768 | 108 MB | .243 | .403 | .493 | .583 | .697 |
| OpenAI | `text-embedding-3-small` | 1536 | 216 MB | .298 | .427 | .486 | .566 | .692 |
| Google | `gemini-embedding-2` | 3072 | 431 MB | .370 | .548 | .617 | .695 | .805 |
| Argot Labs | artha-embed-indianfs-v1 (int8 ONNX) | 768 | no disponible | no disponible | no disponible | no disponible | .6966 | no disponible |

Rendimiento de inferencia (Apple M1 Pro, ARM64, CPU, 4–6 hilos, ONNX Runtime CPU execution provider):

| Metrica | Valor |
|---|---|
| Codificacion de consulta, p50 / p90 | 19,2 ms / 21,3 ms |
| Construccion de indice | 11,9 docs/s (35.110 fragmentos en 49 min) |
| RSS pico en servicio | 2,3 GB |
| Tamano de fichero | 408 MB (grafo fp32: 1.085 MB) |
| Recall@10 frente a fp32 | .6966 frente a .698 (−0,14 pt) |
| Coseno de documentos frente a fp32 | 0,99934 (minimo 0,99875) |
| Solapamiento de vecinos top-10 | 96,4 % |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- Memoria RAM: RSS pico de 2,3 GB durante el servicio; el grafo int8 ocupa 408 MB en disco.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. El modelo base fp32 puede ejecutarse en GPU si se dispone de ella.
- Cabe en cualquier equipo consumer: medido en un Apple M1 Pro con 4–6 hilos; también se validó en un contenedor Linux ARM64.
- Opciones de despliegue: ONNX Runtime (CPU execution provider) con `onnxruntime>=1.23`, `tokenizers`, `numpy` y `huggingface_hub`. No requiere PyTorch ni runtime de GPU.
- Latencia y throughput: 19,2 ms por consulta (p50) y 11,9 docs/s en indexación, según las mediciones del autor.
- Requisito crítico de versión: ONNX Runtime 1.20 no fusiona `DequantizeLinear + MatMul` para este grafo y eleva la latencia a 210 ms por consulta; desde 1.23 los pesos se pliegan en `MatMulNBits` y el coste desaparece.

## Comparativa con modelos similares

| Modelo | Parametros | Dims | Contexto | r@10 (1.490 preguntas) | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| artha-embed-indianfs-v1-onnx (este) | 271 M | 768 | no disponible | .6966 | apache-2.0 | CPU, ONNX int8 |
| embeddinggemma2 (Google) | no disponible | 768 | no disponible | .583 | no disponible | no disponible |
| text-embedding-3-small (OpenAI) | no disponible | 1536 | no disponible | .566 | propietaria | API |
| gemini-embedding-2 (Google) | no disponible | 3072 | no disponible | .695 | propietaria | API alojada |

El modelo iguala en recall@10 a `gemini-embedding-2` (.6966 frente a .695) con una dimensión de embedding cuatro veces menor (768 frente a 3.072) y sin depender de una API, aunque `gemini-embedding-2` obtiene mejor recall@30 (.805). Frente a `embeddinggemma2` y `text-embedding-3-small`, el modelo especializado en finanzas indias supera el recall@10 en más de 11 y 13 puntos respectivamente.

## Limitaciones y advertencias

- El modelo está especializado en servicios financieros indios; su rendimiento fuera de ese dominio no está documentado.
- Solo soporta inglés e hindi; no hay evidencia de calidad en otros idiomas.
- El prompt de consulta es obligatorio: sin `task: search result | query: ` el recall@10 cae de .698 a .630.
- No debe añadirse prompt de documento: `title: none | text: ` reduce el recall@10 a .679.
- Cambio de configuración: el config del modelo aplicaba un prompt de documento hasta el 2026-12-04; si se construyó un índice con `encode_document()` antes de esa fecha, debe reindexarse.
- La cuantización int8 introduce una pérdida pequeña pero real: −0,14 pt de recall@10 y coseno de documentos de 0,99934 frente a fp32.
- La cuantización dinámica de activaciones no es compatible con esta familia de modelos (degrada el coseno a 0,943).
- Es imprescindible ONNX Runtime ≥ 1.23; versiones anteriores multiplican la latencia por más de diez.
- El fichero `model.safetensors` de la raíz contiene pesos fp16 que ONNX Runtime no utiliza; descargar el repo completo incluye 542 MB adicionales innecesarios para inferencia.
- Riesgo de alucinación: no aplica directamente a un modelo de embeddings, pero los recuperadores pueden devolver pasajes irrelevantes si la consulta no sigue el formato entrenado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1-onnx
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Argot Labs: https://argot-labs.github.io/
- Blog sobre cómo se construyó: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Blog sobre inferencia en 2 CPUs y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- Blog sobre búsqueda híbrida: https://argot-labs.github.io/blog/hybrid-search/
- Repositorio argot-inference: https://github.com/argot-labs/argot-inference
