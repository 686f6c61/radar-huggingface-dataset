# argot-labs/artha-embed-indianfs-v1-mlx

## Resumen

Artha Embed IndianFS v1 (MLX) es la compilación para Apple Silicon del modelo de embeddings `artha-embed-indianfs-v1`, desarrollado por Argot Labs y especializado en recuperación de información (retrieval) para el sector de servicios financieros de la India. Se distribuye en dos checkpoints MLX: fp16 (542 MB) y cuantización afín de 8 bits (288 MB, group size 64), junto con el código de arquitectura necesario para ejecutarlos. El modelo tiene 271 millones de parámetros, produce vectores de 768 dimensiones con mean-pooling y normalización L2 internas, y admite entradas de hasta 256 tokens.

La relevancia de esta build reside en que permite ejecutar el modelo íntegramente en la GPU de un Mac con chip de la serie M, sin servidor GPU, sin clave de API y sin coste por token, manteniendo los documentos dentro de la máquina donde se construye el índice. Está pensado para aplicaciones locales de RAG sobre hardware propio, un escenario habitual en desarrollo pero históricamente sin una ruta rápida en Apple Silicon (sin CUDA, con PyTorch MPS pagando sobrecarga de Python por llamada y ONNX CPU dejando la GPU inactiva).

El modelo base está afinado para el dominio financiero indio y se compara en su model card con embeddings frontera alojados como `gemini-embedding-2` y `text-embedding-3-small`. Soporta inglés e hindi, se publica bajo licencia Apache 2.0 y su repo ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2 (transformer encoder con per-layer embeddings y output projection), portado a MLX en `mlx_arch.py` |
| Parametros totales | 271,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada máxima |
| Tipos de cuantizacion | fp16 y 8-bit afín (group size 64) |
| Idiomas soportados | en, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `config.json`, `quant_config.json` (solo 8-bit) y `tokenizer.json` |
| Dimension de salida | 768 |
| Pooling | mean-pooling y normalización L2 internas (en fp32) |
| Libreria | mlx |
| Modelo base | argot-labs/artha-embed-indianfs-v1 |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EmbeddingGemma2, un encoder transformer con per-layer embeddings (PLE) y proyección de salida. El repositorio MLX incluye `mlx_arch.py`, un port de la implementación de referencia (`modeling_embedding_gemma2.py`) que replica la estructura de capas, los nombres de parámetros y la numerica operación por operación, de modo que los pesos publicados cargan sin renombrar. Se trata de un port, no de una arquitectura nueva, y consta de unas 300 líneas que constituyen la única dependencia más allá de `mlx` y un tokenizador. Ni `mlx-embeddings` (que carece de `embedding_gemma2` y cuyo `gemma3_text` no incluye PLE ni proyección de salida) ni `mlx-lm` (con diferencias en attention scaling, V-norm y mezcla PLE) pueden reconstruir el checkpoint mediante `load()`.

Un detalle técnico destacable es que el pooling y la normalización se ejecutan en fp32 dentro del port: el cálculo de `linalg.norm` en fp16 desborda por encima de una norma de ~256 en este modelo y devuelve `inf`, por lo que se trata de una corrección de corrección numérica, no de una optimización de velocidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada; la model card del modelo base es la referencia indicada para esos detalles.

## Capacidades

- Generación de embeddings de texto para recuperación densa (feature-extraction), con salida de 768 dimensiones mean-pooled y normalizada L2.
- Recuperación semántica y RAG sobre corpus financieros, con especialización en servicios financieros de la India.
- Búsqueda multilingüe inglés-hindi dentro de la misma ventana de 256 tokens.
- Ejecución local en GPU de Apple Silicon (M1 y posteriores) mediante MLX, sin API externa.
- Cuantización a 8 bits afín para reducir huella de memoria a costa de una pequeña pérdida de recall y mayor latencia.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- RAG local sobre documentación financiera: indexar políticas de tarjetas, condiciones de préstamos o circulares regulatorias y recuperar fragmentos relevantes en la propia máquina del desarrollador, sin que los documentos salgan del Mac.
- Asistente de atención al cliente en banca: construir un índice de preguntas frecuentes y respuestas para recuperar la respuesta correcta ante consultas de usuarios en inglés o hindi, con latencia de 13,3 ms por consulta en fp16.
- Búsqueda semántica en corpus normativos indios: el modelo está afinado para el dominio IndianFS, lo que mejora la recuperación frente a embeddings generalistas en terminología como comisiones anuales, tipos de interés o requisitos KYC.
- Prototipado y evaluación de pipelines de retrieval en portátiles: permite iterar sobre chunking, tamaño de índice y estrategias de recuperación sin coste por token ni dependencia de red.
- Indexación de bases documentales de tamaño medio: con 35.110 chunks y vectores de 768 dimensiones el payload del índice es de 108 MB, manejable en memoria de un portátil, y la construcción del índice rinde 37,0 docs/s en fp16.
- Despliegue en entornos con requisitos de privacidad o soberanía de datos: al no requerir API key ni servidor GPU, encaja en escenarios donde el documento no puede abandonar la infraestructura propia.
- Filtrado y deduplicación semántica de catálogos de productos financieros: usar los embeddings para agrupar descripciones equivalentes de productos entre entidades.

## Benchmarks y rendimiento

Resultados sobre 1.490 preguntas y 35.110 chunks, con el mismo orden de índice para todas las filas. El payload del índice a 35k se calcula como 35.110 × dims × 4 bytes.

| Proveedor | Modelo | Dims | Indice / 35k | Build | r@1 | r@3 | r@5 | r@10 | r@30 |
|---|---|---|---|---|---|---|---|---|---|
| Google | embeddinggemma2 | 768 | 108 MB | base | .243 | .403 | .493 | .583 | .697 |
| OpenAI | text-embedding-3-small | 1536 | 216 MB | base | .297 | .427 | .486 | .566 | .691 |
| Google | gemini-embedding-2 (API, ancho nativo) | 3072 | 431 MB | API alojada | .371 | .548 | .617 | .695 | .805 |
| Google | gemini-embedding-2 (API, MRL truncado) | 768 | 108 MB | API alojada | .363 | .536 | .617 | .691 | .802 |
| Argot Labs | artha-embed-indianfs-v1 | 768 | 108 MB | fine-tuned, fp32 | .377 | .552 | .618 | .699 | .796 |
| Argot Labs | artha-embed-indianfs-v1-mlx | 768 | 108 MB | fine-tuned, MLX fp16 | .3792 | .5503 | .6161 | .6980 | .7973 |
| Argot Labs | artha-embed-indianfs-v1-mlx | 768 | 108 MB | fine-tuned, MLX 8-bit | .3765 | .5544 | .6168 | .6960 | .7946 |

Rendimiento de inferencia (Apple M1 Pro, 32 GB, MLX en GPU, batch 1, 1.490 consultas, proceso caliente, solo tiempo de encoder p50/p90 y construcción de índice sobre 35.110 chunks):

| Build | Tamano | Consulta p50 / p90 | Construccion de indice | RSS pico |
|---|---|---|---|---|
| fp16 | 542 MB | 13,3 ms / 24,7 ms | 37,0 docs/s | 1,59 GB |
| 8-bit g64 | 288 MB | 20,4 ms / 62,1 ms | 35,9 docs/s | 1,34 GB |

Fidelidad respecto al modelo base: fp16 mantiene coseno de 0,9999983 y solapamiento top-10 de .998; 8-bit da coseno de 0,99979, top-10 de .988 y −0,3 puntos de recall@10 (.6960 frente a .699).

## Requisitos de hardware

- VRAM/unificada estimada: 542 MB de pesos en fp16 y 288 MB en 8-bit; RSS pico medido de 1,59 GB (fp16) y 1,34 GB (8-bit) durante la evaluación.
- GPU: cualquier chip de Apple Silicon de la serie M (M1 y posteriores) con MLX en la GPU; no requiere CUDA.
- Cabe en hardware de consumo: sí, en cualquier Mac con M1 o superior; el benchmark se ejecutó en un M1 Pro de 32 GB.
- Opciones de despliegue: MLX con `mlx_arch.py` incluido en el repo, más `mlx`, `huggingface_hub` y `tokenizers`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,3 ms p50 (24,7 ms p90) por consulta en fp16; 20,4 ms p50 (62,1 ms p90) en 8-bit; construcción de índice de 37,0 docs/s (fp16) y 35,9 docs/s (8-bit).

## Comparativa con modelos similares

| Modelo | Parametros | Dims | Contexto | r@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| artha-embed-indianfs-v1-mlx (fp16) | 271 M | 768 | 256 tokens | .6980 | Apache 2.0 | Local, MLX en Apple Silicon |
| artha-embed-indianfs-v1 (base, fp32) | 271 M | 768 | 256 tokens | .699 | Apache 2.0 | Local, referencia |
| gemini-embedding-2 | no disponible | 3072 / 768 (MRL) | no disponible | .695 / .691 | propietaria | API alojada de pago |
| text-embedding-3-small | no disponible | 1536 | no disponible | .566 | propietaria | API alojada de pago |
| embeddinggemma2 | no disponible | 768 | no disponible | .583 | no disponible en la informacion | no disponible |

El modelo afinado supera a los embeddings generalistas evaluados en recall@10 sobre el corpus financiero indio, con un índice de 108 MB, y se acerca al rendimiento de `gemini-embedding-2` a 768 dimensiones (.6980 frente a .691) sin coste por token ni salida de datos.

## Limitaciones y advertencias

- Ventana de entrada de solo 256 tokens: los documentos deben trocearse en fragmentos cortos, lo que puede perder contexto en pasajes largos.
- Solo inglés e hindi; no se ha validado para otros idiomas.
- Especialización de dominio: el ajuste fino está orientado a servicios financieros indios y puede rendir por debajo de embeddings generalistas en otros dominios.
- La build de 8 bits es más lenta que fp16 (20,4 ms frente a 13,3 ms p50) y pierde 0,3 puntos de recall@10; se elige por memoria, no por velocidad.
- Dependencia de `mlx_arch.py` incluido en el repo: no funciona con `mlx-embeddings` ni `mlx-lm` estándar y requiere cargar los pesos con el código del repositorio.
- El cálculo en fp16 desborda la norma por encima de ~256 y devuelve `inf`; el port lo corrige ejecutando pooling y normalización en fp32, pero cualquier reimplementación debe replicar ese comportamiento.
- Riesgo de alucinación no aplicable a la generación (es un modelo de embeddings), pero la recuperación puede devolver fragmentos irrelevantes si el chunking no respeta la ventana de 256 tokens.
- No se han publicado datos sobre sesgos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de ajuste fino.
- La fecha de creación del repo (2026-12-01) y el recuento de descargas (0) indican un modelo muy reciente y con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1-mlx
- Modelo base: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
