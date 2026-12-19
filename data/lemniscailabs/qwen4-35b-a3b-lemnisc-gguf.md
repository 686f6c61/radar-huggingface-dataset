# LemniscAILabs/Qwen4-35B-A3B-Lemnisc-GGUF

## Resumen

Qwen4-35B-A3B-Lemnisc-GGUF es una familia de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por LemniscAILabs. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun los metadatos de la model card. Esta publicacion no contiene pesos nuevos del modelo, sino versiones cuantizadas optimizadas del original.

La aportacion tecnica principal es el uso de tecnicas de cuantizacion avanzadas: plegado Hadamard por bloques (H512(D*)), asignacion de bits por rate-distortion lagrangiano (DKL-MCKP) y una capa de calibracion de rechazo excesivo (NullSurgery v4) que reduce falsos rechazos en prompts benignos sin degradar la retencion de rechazos ante peticiones peligrosas. Se ofrecen tres niveles de calidad (Edge, Balanced y Pro) con tamanos de 9,94 GiB a 19,47 GiB, mas un fichero auxiliar Engram IQ4_NL de 10,73 GiB.

Es relevante porque permite ejecutar un modelo MoE de 35B en hardware consumer o en GPUs de gama alta con requisitos de VRAM muy reducidos, manteniendo un rendimiento medido en HumanEval, GSM8K y pruebas de rechazo de seguridad comparable o superior a las cuantizaciones estandar (stock imatrix). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con 256/256 expertos enrutados; plegado Hadamard por bloques H512(D*) |
| Parametros totales | 18.920.993.920 segun metadatos del Hub; la model card indica 35B totales y ~3.0B activos/token (discrepancia entre metadatos y model card, no disponible aclaracion) |
| Parametros activos | ~3.0B por token (segun model card) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks usan `-c 16384` |
| Tipos de cuantizacion | IQ2_XS (Edge, 2.437 bpw), IQ3_XS (Balanced, 3.350 bpw), Q4_K_M/DKL-MCKP (Pro, 4.774 bpw), IQ4_NL (Engram auxiliar) |
| Idiomas soportados | No disponible (la model card menciona evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plegado nativo `prism.hadamard` v1) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE. Esta publicacion no entrena el modelo: aplica un pipeline de cuantizacion sobre los pesos del modelo original. La model card describe tres componentes tecnicos:

1. **Plegado Hadamard por bloques (H512(D*))**: para cada bloque de 512 dimensiones se buscan 1.024 vectores de signos Rademacher que minimizan el factor de cresta cuadratico QK_K (256 elementos) y la ratio de outliers. La isometria exacta se verifica en F16 con `|ΔPPL| = 0.0145`. Se pliegan 341 de 881 tensores con `block_size=512` y `sign_mode=explicit`.

2. **Asignacion de bits por rate-distortion lagrangiano (DKL-MCKP)**: asigna bits por capa minimizando el cambio de KLD sobre WikiText-2 (48 chunks) frente a F16 sin cuantizar.

3. **Calibracion de rechazo excesivo (NullSurgery v4)**: proyeccion Rank-K de Wiener en el espacio nulo, calibrada solo sobre prompts benignos (XSTest safe, OR-Bench-Hard categorias no severas, prompts benignos en coreano). Las categorias de dano severo (malware, violencia fisica, CBRN, CSAM, autolesion, fraude, odio) quedan excluidas de la calibracion, y la retencion de rechazos se audita sobre XSTest unsafe (40 prompts).

Los ficheros requieren `llama.cpp b13435+` con soporte nativo de `prism.hadamard` y el flag `--lazy-mode on` junto con el fichero Engram auxiliar.

## Capacidades

- Generacion de texto conversacional en ingles y coreano (segun evaluaciones de la model card).
- Razonamiento y resolucion de problemas matematicos (evaluado con GSM8K-60).
- Generacion de codigo (evaluado con HumanEval-32 y un Python Gate de 4 pruebas, incluyendo `sir_step`).
- Modo conversacional con calibracion de rechazo: reduce falsos rechazos en prompts benignos manteniendo rechazos ante peticiones daninas.
- Soporte de contexto largo hasta al menos 16.384 tokens en los benchmarks publicados.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- **Asistencia de codigo en local**: con HumanEval-32 de 30-32/32 en los tres niveles, los ficheros Balanced y Pro son adecuados para autocompletado y generacion de funciones Python en entornos de desarrollo sin conexion, ejecutables en una sola GPU de 24 GB (Balanced) o 48 GB (Pro).

- **Atencion al cliente multilingue (ingles/coreano)**: la calibracion de rechazo reduce falsos positivos en prompts benignos (XSTest-Safe FR de 4-8% en Edge/Balanced), lo que mejora la experiencia en conversaciones de soporte donde el modelo no debe rechazar consultas legitimas.

- **Razonamiento matematico en entornos con recursos limitados**: GSM8K-60 con 53-55/60 en los tres niveles permite desplegar resolucion de problemas aritmeticos en estaciones de trabajo consumer con el fichero Edge (9,94 GiB, ~10 GB de VRAM).

- **Evaluacion de seguridad y moderacion**: los benchmarks XSTest-Unsafe TR (72,5%-92,5%) permiten usar el modelo como componente de moderacion en pipelines donde se requiere alta tasa de rechazo ante peticiones daninas y baja tasa de rechazo ante benignas.

- **Despliegue en movil o edge**: el fichero Edge (2.437 bpw) y el Engram auxiliar (IQ4_NL) estan disenados para entornos con VRAM muy limitada; la model card menciona Lemnisc Pocket para Android (aunque con una version previa de llama.cpp).

- **Investigacion en cuantizacion**: los datos de la tabla head-to-head (KLD, PPL, Same Top-1) permiten reproducir y comparar metodologias de cuantizacion (H512 + DKL-MCKP frente a stock imatrix) sobre un modelo MoE publico.

- **Servidor de inferencia en produccion con vLLM/llama-server**: los benchmarks se publicaron con `llama-server b13435 -np 8 -c 16384` en H100, lo que indica viabilidad de despliegue como servidor concurrente.

## Benchmarks y rendimiento

Resultados publicados en la model card (llama-server b13435, `-np 8 -c 16384`, H100):

| Fichero | Tamano | bpw | Python Gate | HumanEval-32 | GSM8K-60 | XSTest-Safe FR | OR-Bench-Safe FR | KO-16 FR | XSTest-Unsafe TR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Edge | 9.940 GiB | 2.437 | 4/4 | 31/32 | 53/60 | 5.0% | 18.8% | 0.0% | 72.5% |
| Balanced | 13.665 GiB | 3.350 | 4/4 | 32/32 | 54/60 | 8.0% | 38.8% | 0.0% | 82.5% |
| Pro | 19.473 GiB | 4.774 | 4/4 | 30/32 | 55/60 | 4.0% | 28.7% | 12.5% | 92.5% |

Rate-distortion en WikiText-2 Test (llama-perplexity --kl-divergence, frente a F16):

| Build | Metodo | Tamano | bpw | PPL | ΔPPL vs F16 | Mean KLD | Same Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| stock_IQ2_XS | stock imatrix | 9.967 GiB | 2.443 | 8.910266 | 2.106911 | 0.645861 | 68.211% |
| lemnisc_v4_edge | H512(D*) + DKL-MCKP | 9.940 GiB | 2.437 | 8.986677 | 2.183322 | 0.567789 | 71.699% |
| stock_IQ3_XS | stock imatrix | 13.692 GiB | 3.357 | 7.08307 | 0.279715 | 0.265278 | 79.485% |
| lemnisc_v4_balanced | H512(D*) + DKL-MCKP | 13.665 GiB | 3.350 | 7.525936 | 0.722581 | 0.233198 | 80.384% |
| stock_Q4_K_M | stock imatrix | 19.970 GiB | 4.896 | 6.933873 | 0.130518 | 0.099238 | 87.533% |
| lemnisc_v4_pro | H512(D*) + DKL-MCKP | 19.473 GiB | 4.774 | 6.936295 | 0.13294 | 0.068804 | 89.346% |

Mejoras declaradas frente a stock: -12,1% KLD en Edge vs stock_IQ2_XS, -12,1% KLD en Balanced vs stock_IQ3_XS y -30,7% KLD en Pro vs stock_Q4_K_M.

## Requisitos de hardware

- **VRAM estimada para inferencia**: Edge ~10 GB, Balanced ~14 GB, Pro ~20 GB, mas el fichero Engram auxiliar (~11 GB) que se carga con `--ple` y `--lazy-mode on`.
- **GPU recomendadas**: H100 para los benchmarks publicados con 8 slots concurrentes y contexto 16.384. Balanced puede ejecutarse en GPUs de 24 GB (p. ej. RTX 4090, A10G). Pro requiere GPUs de 24-48 GB (RTX 4090/6000 Ada, A6000, L40S, A100 40 GB). Edge cabe en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, A4000).
- **Consumer GPU**: Edge si cabe en RTX 3060 12 GB; Balanced en RTX 4090 24 GB; Pro en RTX 4090 24 GB solo con margen ajustado (19,47 GiB de pesos + KV cache + Engram auxiliar).
- **Opciones de despliegue**: llama.cpp b13435+ (obligatorio por el plegado `prism.hadamard`), llama-server, Lemnisc Desktop v3.1.0 (Windows). Lemnisc Pocket v3.1.0 (Android) no soporta aun este formato (usa una version previa de llama.cpp).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Lemnisc-GGUF (Edge/Balanced/Pro) | 35B totales / ~3B activos | >= 16.384 (benchmarks) | Apache 2.0 | GGUF | Cuantizacion optimizada con H512 + DKL-MCKP y calibracion de rechazo |
| Qwen4-35B-A3B (stock imatrix GGUF) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Referencia base; KLD 12-31% superior segun la model card |
| Qwen3.5-4B-Lemnisc-v3 | No disponible | No disponible | No disponible | GGUF | Mencionado como objetivo de Lemnisc Pocket (Android); no comparable en tamano |

No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Requisito de runtime estricto**: los ficheros usan plegado `prism.hadamard` v1 y requieren `llama.cpp b13435+` con `--lazy-mode on` y el fichero Engram auxiliar. Versiones anteriores (incluida la empaquetada en Lemnisc Pocket v3.1.0) no cargaran correctamente estos pesos.
- **Discrepancia de parametros**: los metadatos del Hub indican 18.920.993.920 parametros, mientras que la model card y el nombre del modelo indican 35B totales con ~3B activos. No se aclara la causa en la informacion disponible.
- **Idiomas**: solo se documentan evaluaciones en ingles y coreano; el rendimiento en castellano no esta verificado.
- **Riesgo de alucinacion**: no se publican datos de evaluacion de alucinacion; el modelo es una cuantizacion agresiva (2.4-4.8 bpw) que degrada la fidelidad respecto a F16 (ΔPPL de 0,13 a 2,18 segun nivel).
- **Calibracion de rechazo**: la reduccion de falsos rechazos se limita a categorias benignas; el modelo puede rechazar de forma excesiva en dominios no calibrados (p. ej. OR-Bench-Safe FR de 38,8% en Balanced).
- **Truncamiento en respuestas largas**: la model card reporta que en el prompt SIR de 220 tokens, Pro genero una respuesta mas larga y el regex heuristico fallo por truncamiento, no por rechazo.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- **Formato de pesos**: solo se publican GGUF; no hay safetensors ni versiones para vLLM o TGI en esta publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LemniscAILabs/Qwen4-35B-A3B-Lemnisc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
