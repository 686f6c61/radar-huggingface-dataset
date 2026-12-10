# cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark

## Resumen

Qwen4-35B-A3B-NVFP4-DGX-Spark es un checkpoint cuantizado en precisión mixta (NVFP4 para los expertos enrutados del MoE y FP8 por bloques para las capas densas grandes) del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos. Lo publica el usuario cfkydev y deriva del cuantizado previo RadixArk/Qwen4-35B-A3B-NVFP4, empaquetándolo con kernels CUDA/Triton específicos para la arquitectura SM121 (GB10) de NVIDIA y con lanzadores listos para uno o dos nodos DGX Spark.

El problema que resuelve es el despliegue eficiente del modelo base en hardware DGX Spark (GB10, sm_121, 128 GB de memoria unificada por nodo), donde el checkpoint original en BF16 no cabe con contexto largo. Mediante cuantización NVFP4/FP8, decodificación especulativa sin pérdida (DFlash2) y parches de kernel para prefill y decode, el autor reporta decodificación de hasta 183 tok/s en un solo nodo y 249 tok/s en dos, con contexto verificado de 512K y 1M tokens respectivamente.

Aunque el nombre comercial indica "35B-A3B", el recuento real de parámetros en los safetensors es de 56.823.261.843 (unos 56,8 mil millones totales), con un subconjunto activo por token (A3B) de aproximadamente 3 mil millones. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino. Es relevante ahora porque demuestra un flujo completo de cuantización, kernels a medida y decodificación especulativa para llevar un MoE de gran contexto a un equipo de escritorio con GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal y atención dispersa QSA; etiquetas qwen4_moe |
| Parametros totales | 56.823.261.843 (según safetensors; el nombre indica 35B) |
| Parametros activos | ~3B (según el sufijo A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | 64K por defecto en el lanzador de 1 nodo; verificado hasta 512K en 1 nodo y 1M (986.893 tokens) en 2 nodos |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados) + FP8_BLOCK_SCALES [128,128] (131 lineales densas grandes) + BF16/FP32 en capas no cuantizadas; tags adicionales fp8, 8-bit |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, ~43 GB), librería sglang |
| Tamano del repo | 45,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: quantized) |
| Derivado de | RadixArk/Qwen4-35B-A3B-NVFP4 |
| Hardware objetivo | NVIDIA DGX Spark (GB10, sm_121), 1 o 2 nodos, 200GbE RoCE v2 |
| Librería de inferencia | SGLang (imagen lmsysorg/sglang:qwen4) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) del linaje Qwen4, con atención lineal y un mecanismo de atención dispersa denominado QSA (indexer). El checkpoint conserva los expertos MoE enrutados en NVFP4 y el PLE en FP8 del cuantizado de RadixArk, y cuantiza 131 lineales densas grandes (proyecciones de atención lineal in_proj_qkv, in_proj_z, out_proj; proyecciones de self_attn q/k/v/o; y lm_head) de 3,58 GB en BF16 a 1,79 GB en FP8 con escalas por bloque [128,128]. Deja sin tocar los expertos compartidos, las hiper-conexiones, las proyecciones GDN in_proj_a/b y conv1d, los routers, el indexer QSA, las normas, los embeddings, la caché KV en BF16 y el estado GDN en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica de este checkpoint es de inferencia, no de entrenamiento: incluye parches de runtime en kernels/ y patches/ que activan kernels SM121 y optimizaciones DFlash2. En prefill se usa un MoE híbrido NVFP4 W4A4 con FlashInfer CUTLASS (para M >= 256, autotuneado en /cache/triton/) y Marlin W4A16 en decode (M < 256), un hc_mix fusionado de 4 acumuladores en BF16 Triton que reduce 5,37 GB de tráfico DRAM por chunk de 4K, y atención dispersa QSA con split de SMEM y schedule (16, 2, 1). En decode se emplea hc_mix INT8 simétrico por bloques con split-K (K=256/R=64), hc_combine fusionado con grouped_gemma_rmsnorm, GDN gated RMSNorm con FP8 y GEMM BF16 sin pérdida para M pequeño. La decodificación especulativa DFlash2 (block_size=8) es sin pérdida, con cuantización W4A16_NVFP4 del draft en runtime, AllGather empaquetado en un solo disparo y una cabeza de draft podada opcional de 40.960 tokens, mientras la verificación del objetivo sigue usando el vocabulario completo de 248.320 tokens.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo thinking activable y desactivable (thinking=off/on), según la suite de calidad del autor.
- Tool calling / function calling, validado en la suite de calidad del autor.
- Recuperación multi-turno en contexto largo (pruebas de 8K a 60K tokens).
- Compactación de contexto a 16K, 32K y 60K tokens con preservación de artefactos.
- Recuperación tipo needle-in-a-haystack a 512K (1 nodo) y 1M (2 nodos), con 4/4 aciertos en la prueba de ~1M tokens.
- Decodificación especulativa DFlash2 integrada, que acelera la generación sin pérdida de fidelidad.
- Capacidades de matemáticas y código, evaluadas en los benchmarks de decodificación del autor (JSON, Code, Math, Prose).
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistente de código en producción: el modelo soporta tool calling y generación de código; con 64K de contexto por defecto en 1 nodo y hasta 512K verificado, puede mantener el contexto de un repositorio mediano y encadenar llamadas a herramientas en pipelines de CI/CD.
- Análisis de documentos largos: con contexto verificado de 512K en un nodo y 1M en dos, es adecuado para resumir o extraer información de contratos, informes o bases de conocimiento extensas, usando la prueba de recuperación needle+port como referencia de fiabilidad.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con memoria extendida (pruebas de 8K a 60K) y compactación de contexto a 16K/32K/60K, lo que permite mantener el hilo de una sesión larga sin perder artefactos previos.
- Razonamiento matemático asistido: el modo thinking permite cadenas de razonamiento largas; el autor reporta decodificación de 81,8 tok/s en Math en 1 nodo y 122,0 tok/s en 2, suficiente para asistentes de resolución de problemas paso a paso.
- Despliegue en escritorio o laboratorio con DGX Spark: el checkpoint está empaquetado con lanzadores serve_1x_spark.sh y serve.sh, lo que permite levantar un servidor compatible con la API de SGLang en 0.0.0.0:8888 con una sola orden, útil para prototipado local sin clúster.
- Servicio con concurrencia moderada: en 2 nodos alcanza 303,3 tok/s de agregado con C=16 (TTFT máximo de 3,36 s), adecuado para equipos pequeños o demos internas con varias sesiones simultáneas.
- Investigación en cuantización y decodificación especulativa: el repo incluye BENCH_REPORT.md con tablas de KLD, ablaciones rechazadas y tiempos de kernel, lo que lo convierte en una referencia reproducible para estudiar NVFP4, FP8 por bloques y DFlash2.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Configuracion | Decode 768 tok (JSON / Code / Math / Prose) | Decode caliente 8K-60K | Agregado C=16 | Contexto verificado |
|---|---|---|---|---|
| 2x Spark FP8 stock (sin spec) | ~46 tok/s | 46,1 -> 45,7 tok/s | 199,9 tok/s (20,03 s) | 64K |
| 1x Spark (TP=1, este repo) | 183,0 / 121,7 / 81,8 / 64,5 tok/s | 95,2 -> 78,7 tok/s | 165,5 tok/s @ C=8 (3,74 s) | 512K (3/3) |
| 2x Spark (TP=2, este repo) | 249,4 / 161,7 / 122,0 / 96,6 tok/s | 137,7 -> 108,1 tok/s | 303,3 tok/s (3,36 s) | 1M (986.893 tok, 272 s TTFT, 126,1 tok/s, 4/4) |

Prefill en frío con 2 nodos: 6.007 tok/s a 64K (11,8 s), 5.882 tok/s a 128K (23,5 s), 5.625 tok/s a 256K (49,8 s), 4.706 tok/s a 512K (116,5 s) y 3.625 tok/s a ~1M (986.893 tokens en 272,3 s).

Fidelidad frente a RadixArk/Qwen4-35B-A3B-NVFP4 sin modificar: KLD mediana en decode M=1 de 0,0026 (media 0,0311), 95,31% de coincidencia top-1 y 100,0% top-5, ratio de perplejidad 0,968x; en prefill (3.723 tok, con MoE híbrido CUTLASS NVFP4 W4A4) KLD mediana 0,0089, 98,23% top-5 y ratio de perplejidad 0,946x (PPL 4,08 frente a 4,31).

Suite de calidad: 11/11 PASS con thinking off/on, tool calling, recuperación multi-turno 8K-60K y compactación 16K/32K/60K con MoE solo Marlin; 10/11 con MoE CUTLASS híbrido en prefill, donde el único fallo excede el presupuesto de 1536 tokens máximos por thinking verboso.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- 1 o 2 nodos NVIDIA DGX Spark (GB10, sm_121), con 128 GB de memoria unificada por nodo; para 2 nodos se requiere 200GbE RoCE v2.
- VRAM/memoria: el checkpoint pesa ~43 GB en 11 shards (repo de 45,1 GB). En 1 nodo, la caché KV de 524K consume 35,4 GiB; en 2 nodos, el contexto de 1M con MoE híbrido ocupa 45-47 GiB y el modo solo Marlin con 64K unos 56 GiB.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el tamaño del checkpoint y la memoria unificada requerida; está diseñado específicamente para DGX Spark.
- Despliegue mediante SGLang con la imagen lmsysorg/sglang:qwen4 y los lanzadores incluidos (serve_1x_spark.sh, serve.sh). Lanzar con sglang.launch_server directamente funciona para los pesos FP8, pero requiere montar kernels/ y patches/ para activar los kernels SM121 y DFlash2.
- Driver NVIDIA probado: 580.178.04. Se necesita huggingface_hub CLI para descargar el checkpoint y el draft RadixArk/Qwen4-35B-A3B-Dflash2.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 3,36 s con C=16 en 2 nodos y 272 s para un prefill de ~1M tokens.
- El lanzador de 1 nodo usa por defecto 0.0.0.0:8888, CONTEXT_LENGTH=65536 y MAX_TOTAL_TOKENS=524288 (verificado hasta 512K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-DGX-Spark (este) | 56,8B totales, ~3B activos | 64K por defecto; 512K (1 nodo) / 1M (2 nodos) verificados | 183 tok/s (1 nodo), 249 tok/s (2 nodos) | Apache 2.0 | Hugging Face, 265 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (no confirmado) | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismo base, NVFP4 | no disponible | no disponible | no disponible | Hugging Face |
| 2x Spark FP8 stock (sin spec) | mismo base, FP8 | 64K | ~46 tok/s | no disponible | configuración de referencia del autor |

La comparativa se limita a las variantes del mismo modelo base y a la configuración de referencia del propio autor; no se dispone de datos de benchmarks estándar ni de modelos competidores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está atado a hardware DGX Spark (GB10, sm_121); los kernels SM121 y las optimizaciones DFlash2 no funcionan en otras arquitecturas sin los parches correspondientes.
- Lanzar con sglang.launch_server sin montar kernels/ y patches/ desactiva las optimizaciones y puede degradar el rendimiento y el contexto verificado.
- Los benchmarks y la suite de calidad son reportados por el autor; no hay verificación independiente en la información disponible.
- El nombre "35B-A3B" no coincide con el recuento real de safetensors (56,8B totales); conviene usar el dato de safetensors para planificación de memoria.
- Idiomas declarados solo inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el cuantizado intermedio (RadixArk) deben verificarse por separado; el autor no detalla restricciones adicionales.
- El modo thinking verboso puede exceder presupuestos de tokens (el test de compactación a 32K con MoE CUTLASS híbrido superó el límite de 1536 tokens máximos).
- El contexto de 1M requiere 2 nodos y ~45-47 GiB de memoria; en 1 nodo el máximo verificado es 512K.
- El draft DFlash2 debe descargarse por separado (RadixArk/Qwen4-35B-A3B-Dflash2); sin él se pierde la decodificación especulativa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Draft para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Informe de benchmarks del autor: BENCH_REPORT.md (incluido en el repositorio del modelo)
- Imagen de SGLang: lmsysorg/sglang:qwen4 (docker pull lmsysorg/sglang:qwen4)
