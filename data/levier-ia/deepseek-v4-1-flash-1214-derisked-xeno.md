# Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-XENO es un repositorio de pesos cuantizados y comprimidos de forma sin pérdida (lossless) sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por Levier-IA. Su propósito es permitir ejecutar el modelo en hardware de gama workstation con memoria unificada, en concreto plataformas NVIDIA DGX Spark con GPU GB10 (`sm_121`), mediante un stack propietario de códecs y planificación de memoria llamado TensorFold.

El stack combina dos formatos de compresión sin pérdida verificada con `memcmp == 0`: `XNT1 mode 3` (`v7e4`) para pesos BF16 y `XNF8` (`XNF8EN01`) para los shards Engram FP8 E4M3 con escalas UE8M0. Según la model card, el repositorio soporta tres topologías: un modo dual-Spark con dos nodos sirviendo modelos distintos en paralelo, un modo de cirugía de sidecars persistente y un modo tensor-parallel de dos nodos con contexto declarado de 1M de tokens.

Es relevante ahora porque demuestra una ruta de despliegue de un modelo de frontera en dos nodos DGX Spark con ahorros medidos de 36,81 GB en Engram y una reducción del 97,5 % en memoria compartida (Shmem) en el arranque, en un contexto donde la memoria unificada de GB10 es la restricción principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado del modelo base DeepSeek-V4.1-Flash-1214; la model card no detalla si es transformer, MoE o híbrido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M en modo TP=2 (Mode C); 512K en los modos de un solo Spark / dual-Spark reportados |
| Tipos de cuantizacion | XNT1 mode 3 (`v7e4`) BF16 lossless a 2,9 bpw (TP=2) y 1,55 bpw (TP=1); XNF8 (`XNF8EN01`) para shards Engram FP8 E4M3 + UE8M0; tag `exl3`; etiquetas de lossless-bf16 y lossless-fp8 |
| Idiomas soportados | en, fr, zh |
| Licencia | mit (en la metadata de Hugging Face); la model card cita Apache-2.0 en el badge del proyecto GitHub — discrepancia no resuelta |
| Formato de pesos | safetensors; formatos propios adicionales `.xnf8` y códec XNT1 |
| Tamano del repositorio | 378,1 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | no disponible |
| Hardware objetivo | NVIDIA DGX Spark (GB10, `sm_121`), 1x y 2x nodos |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base ni del repositorio derivado: no hay número de tokens, composición del dataset, ni referencia a RLHF, DPO o SFT. Lo que sí detalla es la capa de empaquetado y ejecución denominada TensorFold, que actúa sobre el modelo base sin alterarlo funcionalmente:

- Códec `XNT1 mode 3` (`v7e4`) para tensores BF16: comprime los shards `00001` y `00041` de TP=2 de 2.360.719.872 B a 1.566.622.244 B (66,35–66,38 %), un ahorro de 794.097.628 B, con 0 errores SHA-256 sobre 8.174 comprobaciones y 38,586 GB/s en CUDA `sm_121`. En TP=1 ahorra 808,32 MiB con 0 discrepancias SHA-256.
- Códec `XNF8` para los shards Engram en FP8 E4M3 con escalas UE8M0: cuatro shards TP=2 pasan de 202.758.048.784 B a 165.944.952.320 B (154,55 GiB, 81,84 %), un ahorro de 36,81 GB. Usa `O_DIRECT` con alineación de 512 B, CRC32C y fallback `XNF8_MODE_RAW`.
- Pool multihilo persistente de 16 hilos `pthreads` (`xnf8_scatter_rows_mt`) que acelera el scatter NEON sobre L1 de 0,39 a 4,60 GB/s (11,87x); en decodificación por lotes con CUDA en Blackwell alcanza 8,07 GB/s.
- Arranque con `O_TMPFILE` sobre NVMe en lugar de staging `memfd` en RAM: `fdatasync()`, `posix_fadvise(POSIX_FADV_DONTNEED)` y limpieza inmediata `xeno_xnt_cuda_v3_cleanup()`, reduciendo Shmem de un pico de 12.287 MiB a 314 MiB / 297 MiB (-97,5 %) en TP=2 v1.1.
- Otras etiquetas presentes en la metadata: `tensorfold`, `engram`, `dual-spark`, `xnt1`, `xnf8`, `tp2`.

## Capacidades

- Generación de texto a partir del modelo base `DeepSeek-V4.1-Flash-1214`; las capacidades concretas del base no se detallan en la model card.
- Visión nativa con CUDA declarada en el modo dual-Spark (Node 1, `prefill 1.634 tok/s`, `75,17 tok/s @ C=4`).
- Soporte de arrays JSON de tool calling, mencionado explícitamente para el nodo que sirve DeepSeek.
- Capacidad multilingüe limitada a los idiomas declarados: inglés, francés y chino.
- Memoria extendida declarada de 1M de tokens en el modo TP=2 (Mode C), con 9/9 aciertos en Needle-in-a-Haystack en el rango 8K–128K.
- Adaptadores de sidecar `SELFWRITE` de bajo rango en 4 slots, con ortogonalización FP64 Gram-Schmidt (fuga por coseno medida por debajo de 1,7e-17), clamps por norma de Frobenius de 0,03–0,05 y `alpha.txt` / `bank.json` conmutables en caliente en ambos ranks sin reiniciar contenedores.
- Supervisión de flota con `sparkDash` y conmutación sin carrera de topologías mediante `switch-levier-model.sh` (`mode-a`, `mode-b-selfwrite`, `mode-c`, `qwen4`, `status`).
- Sidecar de torneo persistente `XVM v5` con UCB1 determinista, archivo de frontera de Pareto, `FalsifierOracle` exhaustivo y WAL JSONL encadenado por hash con reanudación desde diario.

## Casos de uso

- Inferencia de contexto largo en dos nodos DGX Spark: el modo TP=2 declara 1M de tokens de ventana y 9/9 en Needle-in-a-Haystack entre 8K y 128K, lo que permite tareas de recuperación de información y resumen sobre documentos extensos en hardware local sin recurrir a la nube.
- Despliegue de dos workloads heterogéneos en paralelo: el modo dual-Spark sirve `Qwen4-35B-A3B-XENO` a 199,45 tok/s con C=8 en el nodo 0 y DeepSeek V4.1 Flash a 75,17 tok/s con C=4 en el nodo 1, con 274,62 tok/s combinados y 0 OOM, útil para particionar un clúster pequeño entre un modelo rápido y un modelo de contexto amplio.
- Puesta a punto de adaptadores sin reinicios: los sidecars `SELFWRITE` de 4 slots permiten cambiar `alpha.txt` y `bank.json` en caliente, lo que simplifica experimentos de especialización por dominio en entornos de investigación.
- Servicio con tool calling en producción: el soporte declarado de arrays JSON de tool calling y la ventana de 512K/1M permiten implementar agentes que encadenan múltiples llamadas a herramientas con estado conversacional largo, separando el nodo de DeepSeek para tareas con herramientas y el de Qwen4 para atención conversacional.
- Ahorro de almacenamiento y ancho de banda en despliegues de memoria unificada: `XNF8` reduce cuatro shards Engram de 202,76 GB a 165,94 GB con verificación CRC32C y comparación byte a byte, de modo que un despliegue en GB10 evita 36,81 GB de transferencia y de ocupación de disco.
- Fusión local de shards sin descarga: el comando `xeno-xnf8 merge` reconstruye `engram-l1-r0of1.xnf8` y `engram-l14-r0of1.xnf8` a partir de `r0of2` + `r1of2` con 0 B descargados de Hugging Face, útil en entornos con conectividad limitada o replicación entre sitios.
- Automatización de evaluación y depuración: el sidecar `XVM v5` con `FalsifierOracle` y diario WAL JSONL encadenado por hash permite trazar y auditar experimentos de cirugía de pesos con reanudación tras fallo.
- Perfilado de rendimiento en Blackwell: los datos medidos sobre `sm_121` (38,586 GB/s en XNT1 CUDA, 8,07 GB/s en decodificación por lotes XNF8) sirven de referencia para dimensionar despliegues equivalentes en GB10.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K ni similares). Los únicos datos medidos disponibles corresponden a rendimiento y compresión del propio stack:

| Medición | Contexto | Resultado |
|---|---|---|
| Decodificación TP=2 | Mode C, 2.9 bpw | 48,85 tok/s (+2,3 %) |
| Multi-petición C=4 | TP=2 | 97,55 tok/s (referencia v1.0: 104,08) |
| Prefill | Node 1, dual-Spark, 1.55 bpw | 1.634 tok/s |
| Decodificación C=4 | Node 1, dual-Spark, 1.55 bpw | 75,17 tok/s |
| Decodificación agregada dual-Spark | Mode A | 274,62 tok/s combinados, 0 OOM, 0 reinicios |
| Aceleración scatter XNF8 NEON | L1 `.xnf8` | 0,39 → 4,60 GB/s (11,87x) |
| Decodificación por lotes XNF8 CUDA | Blackwell `sm_121` | 8,07 GB/s |
| Compresión XNT1 TP=2 | shards 00001 y 00041 | 2.360.719.872 → 1.566.622.244 B (66,35–66,38 %), 0/8.174 errores SHA-256 |
| Compresión XNF8 Engram | 4 shards TP=2 | 202.758.048.784 → 165.944.952.320 B (81,84 %), -36,81 GB |
| Arranque `O_TMPFILE` | TP=2 v1.1 | Shmem 12.287 MiB → 314 / 297 MiB (-97,5 %) |
| Needle-in-a-Haystack | 8K–128K, TP=2 | 9/9 |
| Fuga por coseno de adaptadores `SELFWRITE` | ortogonalización FP64 | < 1,7e-17 |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma explícita. El repositorio ocupa 378,1 GB; el modo TP=2 a 2,9 bpw y el modo de un Spark a 1,55 bpw operan sobre 2 y 1 nodos DGX Spark respectivamente (memoria unificada de GB10, no especificada en la model card).
- GPU recomendadas: NVIDIA DGX Spark con GB10 (`sm_121`), en configuraciones de 1 y 2 unidades. Los códecs XNT1 y XNF8 tienen rutas CUDA específicas para `sm_121` y scatter NEON.
- GPU de consumo: no disponible; el despliegue descrito es específico de GB10/Blackwell y no se mencionan RTX 4090 ni equivalentes.
- Topologías de despliegue: `sparkDash` como supervisor de modelos y conmutador `switch-levier-model.sh`; tensor parallellism de dos nodos (TP=2) y modo de un solo nodo (TP=1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: prefill de 1.634 tok/s y decodificación de 75,17 tok/s con C=4 en un nodo; 48,85 tok/s en decodificación TP=2 y 97,55 tok/s con C=4; 274,62 tok/s combinados en el modo dual-Spark.
- Almacenamiento: se recomienda NVMe, ya que el arranque con `O_TMPFILE`, `fdatasync` y `POSIX_FADV_DONTNEED` está diseñado para evitar staging en RAM y opera sobre disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO | no disponible | 1M (TP=2), 512K en modos de un Spark | MIT (metadata HF); Apache-2.0 en badge del proyecto GitHub | Hugging Face, 378,1 GB, 93 descargas |
| Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO | no disponible | 512K | no disponible | Hugging Face (referenciado) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen4-35B-A3B-XENO-v7e4 | 35B totales, A3B (activos no detallados) | 512K | no disponible | citado en la model card |

Los datos de parámetros, contexto y licencia de los comparadores no están disponibles en la información proporcionada; la comparación se limita a los campos presentes.

## Limitaciones y advertencias

- No hay benchmarks de calidad independientes (MMLU, HumanEval, GSM8K) que permitan verificar que la compresión lossless se traduce en calidad idéntica al base más allá de las comprobaciones `memcmp == 0` y SHA-256 declaradas por el autor.
- La compresión se ha validado con comprobaciones de integridad, pero las metricas de rendimiento proceden exclusivamente del autor y no han sido replicadas de forma independiente.
- Discrepancia de licencia: la metadata de Hugging Face indica MIT, mientras que la model card muestra un badge Apache-2.0. Conviene verificar los términos antes de uso comercial.
- Idiomas soportados limitados a inglés, francés y chino; no hay evidencia de rendimiento en castellano.
- Fuerte acoplamiento a hardware concreto: rutas CUDA para `sm_121` (Blackwell/GB10) y scatter NEON; no se describe portabilidad a otras GPUs.
- El contexto de 1M de tokens solo se declara en el modo TP=2; en configuraciones de un solo Spark el contexto indicado es 512K.
- La verificación de contexto largo se limita a Needle-in-a-Haystack entre 8K y 128K (9/9), por debajo del máximo declarado de 1M, por lo que no hay evidencia publicada de rendimiento cerca del límite de ventana.
- Requiere un stack de software propietario (`sparkDash`, `switch-levier-model.sh`, formato `.xnf8`, códec XNT1) que no es compatible con runtimes estándar de inferencia.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de tasas de alucinación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO
- Variante de un solo Spark: https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO
- Repositorio GitHub del stack: https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-2x-DGX-Sparks
- Variante de un solo nodo en GitHub: https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-One-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Proyecto referenciado `bahira/xeno-lang` (XVM v5 / Persistent Mode v2.0): citado en la model card sin URL disponible
