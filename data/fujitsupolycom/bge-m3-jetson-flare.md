# FujitsuPolycom/BGE-M3-Jetson-Flare

## Resumen
BGE-M3-Jetson-Flare es un modelo de extracción de características (embeddings densos) que empaqueta una versión adaptada y cuantizada de BAAI/bge-m3 para plataformas NVIDIA Jetson (familia Orin, arquitectura SM87 / ga10b). Lo publica el perfil FujitsuPolycom bajo licencia MIT, tomando como base el XLMRobertaModel de BAAI y exportándolo a "cores" nativos de Hyperflare/flare, sin dependencias de Python ni PyTorch en tiempo de ejecución.

Resuelve el problema de ejecutar embeddings multilingües de alta calidad y contexto largo (hasta 8.192 tokens) en hardware embebido con aproximadamente 8 GB de memoria compartida, donde la pila estándar de inferencia no cabe o no es viable. La pieza clave es el kernel FlashAttention nativo FA2SM87 con HEAD_DIM=64 sin derrames de memoria ("zero-spill"), más dos variantes: `ga10b` (BF16 sin pérdida) y `q8` (híbrida W8A8 con kernels INT8 Tensor Core IMMA.16832 y SmoothQuant). Se publica en diciembre de 2026 y está pensada para despliegues stateless de `POST /v1/embeddings`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLMRobertaModel), 24 capas, d=1024, 16 cabezas, HEAD_DIM=64 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (rama `ga10b`); híbrida Q8_PC W8A8 con IMMA.16832 + SmoothQuant, `Q8_0` grupo 32 en word embeddings y BF16 en w_qkv y w_fc2 (rama `q8`) |
| Idiomas soportados | no disponible en la model card (el modelo base BGE-M3 es multilingüe, pero el autor no declara la lista) |
| Licencia | MIT |
| Formato de pesos | "core" nativo de flare / Hyperflare (no safetensors ni GGUF); 1,07 GiB (`ga10b`) y 750 MiB (`q8`) en disco |
| Dimensión de salida | 1024 (embeddings densos normalizados L2) |
| Pipeline | feature-extraction (stateless `ENCODE` / `POST /v1/embeddings`) |
| GPU objetivo | NVIDIA Jetson Orin (ga10b, sm_87, TP=1, C=16) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de BAAI/bge-m3: un encoder XLM-RoBERTa de 24 capas con dimensión oculta de 1024 y 16 cabezas de atención (64 dimensiones por cabeza). El trabajo de esta ficha no está en el entrenamiento, sino en el port nativo a la GPU SM87 del Jetson: se exporta el encoder como un core de Hyperflare con grafos CUDA fijos (16 grafos) y kernels propios, incluido FlashAttention FA2SM87 de HEAD_DIM=64 sin spill y un GEMM INT8 de Tensor Cores con cuantización por canal y SmoothQuant fusionado.

Datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada. La rama `q8` aplica una política híbrida: `Q8_0` grupo 32 en word embeddings, `IMMA.16832.S8.S8` per-channel W8A8 en `w_o`, SmoothQuant solo en valores atípicos de `w_fc1`, y BF16 sin pérdida en `w_qkv` y `w_fc2`. No hay decodificación especulativa ni mecanismos de atención lineal.

## Capacidades
- Generación de embeddings densos normalizados de 1024 dimensiones mediante `POST /v1/embeddings`.
- Endpoint stateless (`ENCODE`) adecuado para búsqueda semántica y recuperación.
- Hasta 8.192 tokens de contexto, suficiente para documentos largos en una sola pasada.
- Atención nativa FlashAttention FA2SM87 (HD=64) con cero derrames de memoria.
- Ejecución 100% nativa en SM87 sin Python ni PyTorch en tiempo de ejecución, con aproximadamente 0 llamadas JIT a nvcc.
- Coincidencia numérica con la referencia HF PyTorch BF16: min_cos 0.999874 (`ga10b`) y 0.999597 (`q8`, 0.998374 en secuencias largas).
- Soporte de agentes multi-paso, tool calling, visión, audio o modo de razonamiento: no disponibles (es un encoder de características, no un modelo generativo).

## Casos de uso
- Búsqueda semántica en el borde: desplegar el "core" `q8` en un Jetson Orin Nano y vectorizar consultas y documentos locales para un índice de recuperación, con 1,37 GiB de memoria fija de GPU.
- RAG en entornos aislados: el endpoint `/v1/embeddings` con contexto de 8.192 tokens permite generar embeddings de chunks largos sin conexión a servicios externos, en un dispositivo compacto.
- Duplicado casi idéntico y deduplicación de corpus: procesar lotes con `b=8` a unas 137–141 docs/s en esta máquina y filtrar copias por similitud coseno.
- Clasificación y filtrado por similitud: usar los embeddings como entrada para un pequeño clasificador posterior, por ejemplo para enrutar tickets por temática en hardware instalado.
- Indexación de documentación técnica en el propio vehículo o planta: generar la base vectorial en el dispositivo y actualizarla en local sin enviar datos a la nube.
- Recomendación basada en contenido: comparar embeddings de ítems y consultas para sugerir contenido en un producto embebido con presupuesto de memoria reducido.
- Evaluación rápida de modelos de recuperación: usar la variante `ga10b` como referencia cuantitativa en benchmarks internos y la `q8` como versión de producción, dado el min_cos de 0,9996 frente a PyTorch BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible. La model card sí facilita mediciones de rendimiento y paridad numérica propias, en un Jetson Orin Nano Super 8 GB (SM87, 8 SMs, MAXN_SUPER, CUDA 13.2):

| Carga de trabajo | `ga10b` (BF16) | `q8` (Q8_PC IMMA.16832) | `q8` vs BF16 |
|---|---:|---:|---:|
| b=1 (49 tokens) | 13,23 ms (75,6 docs/s) | 12,00 ms (83,3 docs/s) | 1,10x más rápido |
| b=4 (200 tokens) | 31,47 ms (127,1 docs/s) | 28,39 ms (140,9 docs/s) | 1,11x más rápido |
| b=8 (388 tokens) | 62,34 ms (128,3 docs/s) | 58,09 ms (137,7 docs/s) | 1,07x más rápido |
| Documento largo (3.693 tokens) | 602,33 ms | 558,77 ms | 1,08x más rápido |
| RSS / Swap en vivo | 2.606 MiB / 0 kB | 2.262 MiB / 0 kB | -344 MiB RSS |
| Arranque en frío a HTTP 200 | 4,0 s | 3,6 s | -0,4 s |
| Paridad con HF PyTorch BF16 | min_cos 0,999874 | min_cos 0,999597 (0,998374 en largo) | norm 1,000000 |

Verificación adicional de `q8` en dominios fuera de distribución (multilingüe, código, JSON, matemáticas): min_cos 0,999619 y mean_cos 0,999673.

## Requisitos de hardware
- VRAM/GPU fija: 1,71 GiB en `ga10b` y 1,37 GiB en `q8` (esta última es la recomendada).
- Memoria del sistema: RSS en vivo de 2.262 MiB (`q8`) y 2.606 MiB (`ga10b`), con 0 kB de swap; pensado para Jetson Orin Nano de 8 GB.
- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b), preferiblemente Orin Nano Super 25 W con `MAXN_SUPER`; AGX Orin de 32 GB y 64 GB también funcionan.
- Almacenamiento: SSD NVMe local con 750 MiB (`q8`) o 1,07 GiB (`ga10b`).
- Cabe en consumer GPU convencional (RTX 4090, etc.): no disponible; el core está compilado específicamente para SM87 de Jetson Orin.
- Despliegue: CLI `flare` con `flare run FujitsuPolycom/BGE-M3-Jetson-Flare@q8` (o `@ga10b`), servidor HTTP con `POST /v1/embeddings` en el puerto 8081.
- Latencia y throughput: los indicados en la tabla de rendimiento (12,00 ms por lote de 1 documento de 49 tokens; hasta 140,9 docs/s con b=4; 558,77 ms para un documento de 3.693 tokens en `q8`).
- Dependencias de runtime: sin Python ni PyTorch; 16 grafos CUDA, 41 kernels (`ga10b`) o 45 (`q8`), 0 B de pila máxima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Embedding | Licencia | Plataforma objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| BGE-M3-Jetson-Flare (`q8`/`ga10b`) | no disponible | 8.192 tokens | 1024 dims | MIT | Jetson Orin SM87 (ga10b) | core flare en Hugging Face |
| BAAI/bge-m3 (base) | no disponible | 8.192 tokens | 1024 dims | MIT | GPU y CPU genéricas | Hugging Face |
| Alternativas multilingües de embedding de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los dos únicos elementos con datos comparables disponibles son el core Jetson y su modelo base BAAI/bge-m3. No se dispone de información sobre otras alternativas como multilingual-e5 o gte-multilingual en la información proporcionada, por lo que no se ofrece comparativa numérica adicional.

## Limitaciones y advertencias
- Especialización rígida: el paquete está compilado para SM87 (ga10b, Jetson Orin). No hay indicación de que funcione en GPUs consumer, A100, H100 ni en CPUs.
- Solo exponen embeddings densos de 1024 dimensiones: no genera texto, no tiene tool calling ni capacidades de agente, y no cubre embeddings dispersos ni el modo multi-vector que ofrece el propietario bge-m3 original.
- Pasada explícita del sufijo `@q8` o `@ga10b` obligatoria hasta que llegue la autodetección NVML de Tegra en `flare`.
- La model card no detalla sesgos, riesgos de alucinación (no aplica directamente a un encoder), lista de idiomas admitidos ni composición del dataset.
- La cuantización `q8` introduce una degradación mínima pero medible de la similitud coseno (0,999597 global; 0,998374 en documentos largos) frente a PyTorch BF16.
- Licencia MIT del modelo base y del core; requiere conservar los avisos de atribución de BAAI, NVIDIA/hyperflare-inference y FujitsuPolycom.
- El endpoint es stateless: sin estado de sesión, hay que gestionar la integración y el almacenamiento vectorial por separado.
- Reputación del paquete: 0 descargas y 0 "likes" en el momento de la consulta; conviene validar la firma (`publisher.json`) antes de llevarlo a producción.

## Enlaces
- Hugging Face: https://huggingface.co/FujitsuPolycom/BGE-M3-Jetson-Flare
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Repositorio de runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Jetson Orin Slim OS/runtime: https://github.com/local-inference-lab/jetson-orin-slim
- Perfil del autor: https://huggingface.co/FujitsuPolycom
