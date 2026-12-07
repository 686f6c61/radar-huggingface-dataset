# argot-labs/artha-embed-indianfs-v1-mlx

## Resumen

Artha Embed IndianFS v1 (MLX) es la compilación para Apple Silicon del modelo de embeddings `artha-embed-indianfs-v1` de Argot Labs, especializado en recuperación de información (retrieval) para el dominio de servicios financieros de la India. Se distribuye en dos checkpoints MLX: fp16 en la raíz del repositorio (542 MB) y una variante cuantizada a 8 bits afines con grupo de 64 en el subdirectorio `8bit/` (288 MB). Con 271 millones de parámetros, está pensado para ejecutarse íntegramente en la GPU de un Mac con chip de la serie M, sin servidor GPU ni factura por token.

El modelo resuelve un problema concreto: desplegar un motor de búsqueda semántica y RAG sobre documentación bancaria y financiera india (en inglés e hindi) en hardware local, manteniendo los documentos dentro de la máquina donde se construye el índice. La ventana de entrada está limitada a 256 tokens, y la salida se devuelve ya con mean-pooling y normalización L2 aplicados dentro del propio módulo.

La relevancia de esta compilación radica en que ni `mlx-embeddings` ni `mlx-lm` pueden reconstruir el checkpoint original (arquitectura `embedding_gemma2`), por lo que el repositorio incluye `mlx_arch.py`, un port de menos de 200 líneas de la implementación de referencia que carga los pesos publicados sin renombrar parámetros. La licencia es Apache 2.0 y el modelo base es de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo embedding_gemma2 (Gemma 2 adaptado a embeddings, con embeddings por capa PLE y proyección de salida) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada máxima |
| Tipos de cuantizacion | fp16; 8 bits afines (affine), group size 64 |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tokenizer.json; código de arquitectura en mlx_arch.py |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings derivado de la familia Gemma 2, con una arquitectura que incluye embeddings por capa (per-layer embeddings, PLE) y una proyección de salida, tal como se describe en `modeling_embedding_gemma2.py`. La salida se calcula mediante mean-pooling y normalización L2 dentro del propio módulo. La implementación MLX replica op por op la implementación de referencia, incluyendo un detalle de corrección: el pooling y la normalización se realizan en fp32 porque la norma L2 en fp16 desborda por encima de ~256 y devuelve `inf`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo está especializado en el dominio financiero indio y entrenado para la tarea de recuperación con un formato de prompt específico: las consultas deben llevar el prefijo `task: search result | query: `, mientras que los documentos no llevan prompt (se entrenaron y puntuaron como `Page title — Section | text`). Añadir un prompt de documento (`title: none | text: `) degrada la calidad de recuperación.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y RAG.
- Salida normalizada L2 lista para similitud coseno.
- Búsqueda bilingüe inglés-hindi en el dominio financiero y bancario indio.
- Soporte de prompt de consulta específico que mejora la recuperación (recall@10 de .630 a .698 con el prompt).
- Ejecución en GPU de Apple Silicon mediante MLX (M1 y posteriores).
- Cuantización a 8 bits para reducir memoria manteniendo velocidad similar a fp16.
- No soporta tool calling, agentes, visión ni audio según la información disponible.
- No es un modelo generativo: su pipeline es `feature-extraction`.

## Casos de uso

- Búsqueda semántica sobre documentación bancaria: indexar políticas, tarifas y condiciones de productos financieros indios y recuperar fragmentos relevantes con el prompt de consulta adecuado, todo en local.
- RAG para atención al cliente: construir un índice de 35.000 fragmentos (como en la evaluación del autor) y alimentar un LLM generativo con los pasajes recuperados, sin enviar documentos a APIs externas.
- Asistente interno de cumplimiento normativo: recuperar cláusulas y secciones de normativa financiera india en inglés o hindi para que analistas consulten rápidamente.
- Búsqueda en aplicaciones de banca móvil: desplegar el modelo cuantizado a 8 bits (288 MB) en el propio Mac del desarrollador o en un portátil para prototipar funciones de búsqueda antes de pasar a producción.
- Indexación de bases de conocimiento internas: usar el throughput de ~36-37 documentos/s en M1 Pro para construir índices de decenas de miles de fragmentos en minutos.
- Evaluación comparativa de proveedores de embeddings: el modelo base se comparó contra `gemini-embedding-2` de Google, por lo que sirve para decidir si se necesita una API de pago o basta con inferencia local.
- Procesamiento de documentación con privacidad estricta: al no requerir clave de API ni salida de documentos de la máquina, encaja en entornos donde los datos financieros no pueden salir del dispositivo.

## Benchmarks y rendimiento

Datos de la model card para la compilación MLX (Apple M1 Pro, 32 GB, MLX en GPU, batch 1, 1.490 consultas, proceso caliente):

| Build | Tamano | Query p50 / p90 | Index build | Peak RSS |
|---|---|---|---|---|
| fp16 | 542 MB | 13,3 ms / 14,1 ms | 37,0 docs/s | 1,59 GB |
| 8-bit g64 | 288 MB | 12,6 ms / 14,4 ms | 35,9 docs/s | 1,34 GB |

Fidelidad respecto al modelo original:

| Build | Similitud coseno | Solapamiento top-10 | Recall@10 |
|---|---|---|---|
| fp16 | 0,9999983 | .998 | .698 |
| 8-bit g64 | 0,99979 | .988 | .6960 (−0,2 pt) |

La model card menciona una comparación del modelo base contra `gemini-embedding-2` de Google (768 dimensiones) sobre 1.490 preguntas y 35.110 fragmentos, pero la tabla de resultados está incompleta en la información disponible; no se reproducen aquí las cifras de r@1, r@3, r@5, r@10 ni r@30 porque no aparecen completas.

## Requisitos de hardware

- VRAM/memoria unificada: 1,59 GB de RSS pico en fp16 y 1,34 GB en 8 bits (en M1 Pro con 32 GB).
- GPU recomendadas: cualquier chip Apple M1 o posterior (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: MLX con `mlx_arch.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta compilación.
- Latencia: 13,3 ms p50 por consulta en fp16 y 12,6 ms en 8 bits; p90 de 14,1 y 14,4 ms respectivamente.
- Throughput de indexación: 37,0 docs/s en fp16 y 35,9 docs/s en 8 bits sobre 35.110 fragmentos.
- Dependencias: `mlx`, `huggingface_hub`, `tokenizers` y `mlx_arch.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artha Embed IndianFS v1 (MLX) | 271 M | 256 tokens | en, hi | Apache 2.0 | Hugging Face, local en Apple Silicon |
| Artha Embed IndianFS v1 (base) | 271 M | 256 tokens | en, hi | Apache 2.0 | Hugging Face |
| `gemini-embedding-2` (Google) | no disponible | no disponible | no disponible | propietaria (API) | API de pago |

La comparación con `gemini-embedding-2` aparece mencionada en la model card del modelo base, pero los resultados numéricos completos no están disponibles en la información proporcionada. No se dispone de datos de otros modelos de embeddings comparables en la información recibida.

## Limitaciones y advertencias

- Ventana de entrada muy corta: 256 tokens; los documentos largos deben fragmentarse.
- Especialización de dominio: orientado a servicios financieros indios; su rendimiento fuera de ese dominio no está documentado.
- Solo dos idiomas: inglés e hindi.
- El prompt de consulta es obligatorio para un rendimiento óptimo; sin él, recall@10 cae de .698 a .630.
- No añadir prompt de documento: `title: none | text: ` reduce recall@10 a .679.
- Cambio de configuración: hasta el 2026-12-04 el config aplicaba un prompt de documento en `encode_document()`; los índices construidos antes de esa fecha deben re-codificarse.
- La cuantización a 8 bits reduce el recall@10 en 0,2 puntos y no mejora la latencia (12,6 ms frente a 13,3 ms); solo ahorra memoria.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los pasajes recuperados pueden ser irrelevantes si se usa fuera de dominio.
- Dependencia de MLX: no es portable a CUDA ni a CPU de forma directa con esta compilación.
- No se han documentado sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base.

## Enlaces

- Hugging Face (MLX): https://huggingface.co/argot-labs/artha-embed-indianfs-v1-mlx
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Argot Labs: https://argot-labs.github.io/
- Blog sobre cómo se construyó: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Blog sobre inferencia en 2 CPUs y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- Repositorio argot-inference: https://github.com/argot-labs/argot-inference
