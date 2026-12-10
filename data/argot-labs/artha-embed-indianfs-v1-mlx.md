# argot-labs/artha-embed-indianfs-v1-mlx

## Resumen

Artha Embed — IndianFS v1 (MLX) es una compilación para Apple Silicon del modelo de embeddings `argot-labs/artha-embed-indianfs-v1`, desarrollado por Argot Labs. Se trata de un modelo de recuperación de información (retrieval) especializado en el sector financiero indio, pensado para construir índices vectoriales y pipelines de RAG (generación aumentada por recuperación) sobre documentación bancaria y financiera. La versión MLX permite ejecutar el modelo en la GPU de cualquier Mac con chip de la serie M, sin servidor GPU, sin clave de API y sin que los documentos salgan del equipo local.

Arquitectura `embedding_gemma2` con 271 millones de parámetros, salida de embedding media-pooled y normalizada L2 dentro del propio módulo, y una longitud máxima de entrada de 256 tokens. El repositorio incluye dos checkpoints: fp16 (542 MB) en la raíz y 8 bits afín con grupo de 64 (288 MB) en el subdirectorio `8bit/`, además del código de arquitectura (`mlx_arch.py`) necesario para cargarlos, ya que las librerías `mlx-embeddings` y `mlx-lm` no reconstruyen este checkpoint mediante `load()`.

Su relevancia actual radica en que ofrece una vía local y privada para RAG financiero en el entorno de desarrollo más común (un Mac), con latencias de 13,3 ms por consulta en fp16 y 12,6 ms en 8 bits, y una pérdida de calidad mínima respecto a la versión fp32 de referencia. Soporta inglés e hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | embedding_gemma2 (transformer con per-layer embeddings y proyección de salida) |
| Parametros totales | 271.002.648 (271,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada como máximo |
| Tipos de cuantizacion | fp16 y 8 bits afín (group size 64) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un codificador de embeddings basado en la arquitectura `embedding_gemma2`, que incorpora per-layer embeddings (PLE) y una proyección de salida específica. La compilación MLX es un port fiel de la implementación de referencia (`modeling_embedding_gemma2.py`), con la misma estructura de capas, nombres de parámetros y numérica op por op, de modo que los pesos publicados cargan sin renombrar. El código de arquitectura ocupa menos de 200 líneas y es la única dependencia más allá de `mlx` y un tokenizador.

Una decisión técnica destacable es que el pooling y la normalización se ejecutan en fp32 dentro del port: la función `linalg.norm` en fp16 desborda por encima de una norma de ~256 en este modelo y devuelve `inf`, por lo que se trata de una corrección de corrección numérica, no de una optimización de velocidad. El modelo base se entrenó con documentos formateados como `Page title — Section | text` y consultas con el prefijo `task: search result | query: `. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda por similitud.
- Salida media-pooled y normalizada L2 integrada en el módulo, lista para indexación vectorial.
- Soporte bilingüe inglés-hindi, orientado a documentación financiera india.
- Especialización en dominio bancario y de servicios financieros indios.
- Uso como extractor de características (`feature-extraction`) en pipelines de RAG.
- Ejecución local en GPU de Apple Silicon mediante MLX.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica sobre documentación bancaria: el modelo indexa fragmentos de políticas, tarifas y condiciones de productos financieros y recupera los pasajes relevantes para una consulta en inglés o hindi, con una ventana de 256 tokens adecuada para chunks cortos.
- RAG local con privacidad de datos: al ejecutarse en la GPU de un Mac sin salir del equipo, permite construir índices sobre documentos financieros confidenciales sin enviarlos a una API externa.
- Asistente de atención al cliente en banca: recupera la sección exacta de un contrato o folleto de producto (por ejemplo, la comisión anual de una tarjeta premium) para fundamentar la respuesta del generador.
- Búsqueda híbrida en aplicaciones financieras: combinable con búsqueda léxica (BM25) para mejorar la recuperación en terminología bancaria específica, según el enfoque descrito por Argot Labs.
- Indexación de bases documentales a escala media: con un rendimiento de construcción de índice de 37,0 documentos/s en fp16 sobre 35.110 chunks, es viable para corpus de decenas de miles de fragmentos en un portátil.
- Prototipado rápido de sistemas de recuperación: al no requerir servidor GPU ni clave de API, permite iterar sobre pipelines de RAG en el propio portátil del desarrollador.
- Filtrado y deduplicación semántica de documentación regulatoria o de productos financieros mediante similitud de embeddings.

## Benchmarks y rendimiento

Resultados de recuperación sobre 1.490 preguntas y 35.110 chunks (la tabla de la model card aparece truncada en la información disponible; solo se recogen los datos completos de latencia y los parciales de recuperación):

| Build | Tamano | Latencia consulta p50 / p90 | Construccion de indice | RSS pico |
|---|---|---|---|---|
| fp16 | 542 MB | 13,3 ms / 14,1 ms | 37,0 docs/s | 1,59 GB |
| 8 bits g64 | 288 MB | 12,6 ms / 14,4 ms | 35,9 docs/s | 1,34 GB |

Calidad respecto a la referencia fp32:

| Build | Similitud coseno | Solapamiento top-10 | recall@10 |
|---|---|---|---|
| fp16 | 0,9999983 | 0,998 | no disponible |
| 8 bits | 0,99979 | 0,988 | 0,6960 (frente a 0,698 en fp32) |

Efecto del prefijo de consulta (fp32, 1.490 preguntas): con el prefijo `task: search result | query: ` el recall@10 es 0,698; sin él baja a 0,630. Añadir un prefijo de documento (`title: none | text: `) lo reduce a 0,679. El resto de resultados comparativos frente a proveedores externos (incluido `gemini-embedding-2`) no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: 542 MB para fp16 y 288 MB para 8 bits en pesos; RSS pico medido de 1,59 GB (fp16) y 1,34 GB (8 bits) durante la indexación.
- GPU: cualquier Apple Silicon de la serie M1 o posterior; los benchmarks se tomaron en un M1 Pro con 32 GB.
- No requiere GPU NVIDIA ni CUDA; no se han publicado cifras para A100, H100 o RTX 4090.
- Cabe holgadamente en cualquier Mac con chip M1 o superior, incluidos modelos con 8 GB de memoria unificada.
- Despliegue mediante MLX con `mlx_arch.py` incluido en el repositorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 13,3 ms por consulta en fp16 y 12,6 ms en 8 bits (batch 1, proceso caliente); el 8 bits compra memoria, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Entorno |
|---|---|---|---|---|---|
| Artha Embed IndianFS v1 (MLX) | 271,0 M | 256 tokens | en, hi | apache-2.0 | MLX / Apple Silicon |
| Artha Embed IndianFS v1 (original) | 271,0 M | 256 tokens | en, hi | apache-2.0 | PyTorch / otros |
| gemini-embedding-2 | no disponible | no disponible | no disponible | propietaria (API) | Servicio alojado |

La model card del modelo padre compara este modelo con `gemini-embedding-2` como referencia de embeddings frontera alojados; los resultados de esa comparación no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Ventana de entrada máxima de 256 tokens: los documentos deben trocearse en chunks cortos; textos más largos se truncan.
- Solo soporta inglés e hindi; el rendimiento en otros idiomas no está documentado.
- Especializado en el dominio financiero indio; su comportamiento fuera de ese dominio no está evaluado.
- El prefijo de consulta `task: search result | query: ` es obligatorio: sin él, el recall@10 cae de 0,698 a 0,630. No debe añadirse prefijo de documento.
- Cambio importante: la configuración del modelo aplicaba un prefijo de documento (`title: none | text: `) hasta el 2026-12-04; los índices construidos con `encode_document()` antes de esa fecha deben reindexarse.
- La cuantización a 8 bits reduce el recall@10 en 0,2 puntos y el solapamiento top-10 al 0,988 respecto a fp32.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero la recuperación puede devolver pasajes irrelevantes si los chunks no respetan el formato de entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar los términos del modelo base y de los datos de entrenamiento originales.
- El código de arquitectura es un port de referencia, no una arquitectura nueva; requiere `mlx_arch.py` del repositorio, ya que `mlx-embeddings` y `mlx-lm` no cargan este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1-mlx
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Argot Labs: https://argot-labs.github.io/
- Blog sobre cómo se construyó: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Blog sobre inferencia en 2 CPUs y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- Blog sobre búsqueda híbrida: https://argot-labs.github.io/blog/hybrid-search/
- Repositorio argot-inference: https://github.com/argot-labs/argot-inference
