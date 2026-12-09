# ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition

## Resumen
Qwen4-35B-A3B-CIRU-Blackwell-Edition es una cuantizacion optimizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai. Se trata de una edicion orientada especificamente al hardware NVIDIA Blackwell (arquitectura sm_120a, tarjetas RTX 5090 con 32 GB de VRAM), que combina pesos cuantizados en formato NVFP4/W4A16 con un runtime SGLang personalizado y extensiones CUDA propias para maximizar el rendimiento en esa GPU concreta.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, segun indica su identificador A3B. Soporta entrada image-text-to-text (vision), contexto largo de hasta 1 millon de tokens y decodificacion especulativa mediante un drafter MTP-3. La edicion de ciruai anade kernels Tier-B para sm_120, un parche de runtime v2.7 que corrige regresiones de precision del W4A4 anterior y un conjunto de benchmarks medidos en vivo sobre una RTX 5090.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 35B con vision y contexto de 1M en una unica GPU de consumo, algo que hace unos anos requeria multiples aceleradores profesionales. El repositorio incluye los pesos cuantizados (~39 GB), el runtime, un lanzador Docker de un solo comando y los datos de benchmark medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con Hyper-Connections y GDN (gated delta net) segun referencias del runtime |
| Parametros totales | 35B |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 512K (preset `512k`, 32 slots concurrentes) y 1M (preset `1m`, 8 slots concurrentes) |
| Tipos de cuantizacion | NVFP4 / W4A16 (trunk denso con Tensor Cores FP16, activaciones W4A16) y KV cache en FP8 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 41.9 GB, pesos cuantizados ~39 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts. La model card del autor de la cuantizacion menciona componentes especificos: Hyper-Connections, capas GDN (`out_proj`), atencion QSA (`o_proj`, `q_proj`, `in_proj_qkvz`), `shared_expert` y `lm_head` con shortlists de 248K y 48K. Tambien incorpora un drafter MTP-3 (multi-token prediction) para decodificacion especulativa, actualizado a los pesos oficiales de Alibaba `Qwen/Qwen4-35B-A3B@e45bb9529f` (actualizacion "1207") y re-cuantizado con Hessians recogidos en esa version. El runtime incluye ademas soporte opcional para un drafter alternativo, RadixArk/Qwen4-35B-A3B-Dflash2, que ocupa 790 MB BF16 adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica de esta edicion es el runtime v2.7 "Lossless W4A16": sustituye la cuantizacion dinamica de activaciones W4A4 por desquantizacion por hardware W4A16 sobre Tensor Cores FP16, con lo que logra `cos = 1.000000` en varias capas y reduce el error mediano de logprob a 0.0349 frente al oraculo BF16. Incluye correcciones de condiciones de carrera en kernels PDL de Blackwell, sincronizacion post-carga de `GemmaRMSNorm` y `RadixLinearAttention`, y un parser de tool calling corregido para peticiones no streaming.

## Capacidades
- Generacion de texto y razonamiento multi-paso, con suite de razonamiento verificada (16/16 PASS en la configuracion `c=8`).
- Generacion de codigo Python y JSON tabular con alto throughput medido (540-654 tok/s en prompts cortos).
- Vision / image-text-to-text: el pipeline declarado es `image-text-to-text` y la model card confirma vision verificada en el runtime.
- Tool calling / function calling, con parser dedicado que emite un `tool_calls` completo por bloque `<tool_call>` en modo no streaming y streaming token a token en modo `stream=True`.
- Capacidades de agente y razonamiento multi-paso, apoyadas en el drafter MTP-3 y en contexto largo.
- Contexto largo extremo: recuperacion exacta de una fecha en una ventana de 990.555 tokens de entrada (Needle HIT a 133.726 tokens con 15.537 tok/s de prefill).
- Decodificacion especulativa MTP-3 integrada, con verificacion de 32 slots concurrentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales completos de cliente y documentacion de producto en una sola ventana sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y streaming, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten invocar funciones externas y devolver resultados estructurados.
- Analisis de documentos largos con vision: al aceptar image-text-to-text y contexto de 1M, es adecuado para extraer datos de informes escaneados, facturas o contratos que combinan texto e imagenes.
- RAG de alta precision sobre corpus extensos: la recuperacion exacta en ventanas de casi un millon de tokens reduce la necesidad de fragmentar y reordenar documentos, lo que simplifica los pipelines de retrieval.
- Extraccion estructurada de JSON: el benchmark reporta 654,6 tok/s en JSON tabular, lo que lo hace apto para tareas de parsing y normalizacion de datos a gran escala en lotes.
- Razonamiento matematico y pruebas: la suite de razonamiento verificada y el rendimiento de 612 tok/s en matematicas lo hacen util para tutoria o generacion de demostraciones.
- Despliegue en estacion de trabajo unica: con una RTX 5090 de 32 GB y 32 GB de RAM de sistema, un equipo individual puede servir el modelo con 8-32 slots concurrentes, sin necesidad de infraestructura cloud.

## Benchmarks y rendimiento

| Metrica (RTX 5090, preset 512k) | Valor |
|---|---|
| Throughput JSON tabular (512 tokens) | 654,6 tok/s |
| Throughput codigo Python (400 tokens) | 540,5 tok/s |
| Throughput `B=1` (topk=2048) | 490-626 tok/s (612 math / 607 JSON / 577 code) |
| Throughput decodificacion `B=8` | 2.181 tok/s |
| Throughput `B=16` | 2.940 tok/s |
| Throughput `B=32` | 3.094 tok/s |
| Prefill Needle (133.726 tokens) | 15.537 tok/s en 8,61 s |
| Decodificacion Needle | 535,7 tok/s |
| Contexto maximo recuperado | 990.555 tokens (fecha exacta) |
| Error mediano `|Δlogprob|` vs BF16 | 0,0349 |
| Error P90 `|Δlogprob|` | 0,661 |
| MAE de PPL (9 pasajes) | 0,155 |
| Determinismo bit-exacto | 100% (`max_diff = 0.000000` en 4 flush) |
| Radix hit `bs=1` | 48/48 bit-exacto |
| Suite de razonamiento | 16/16 PASS (`c=8`) |
| Consistencia FP8-KV vs BF16-KV | 24/24 tokens identicos |

Bake-off de drafters en la misma RTX 5090:

| Drafter | KV pool / VRAM libre | Coste extra | Notas |
|---|---|---|---|
| MTP-3 `c06f` antiguo | 589.824 / 1.796 MiB | 0 B | integrado |
| MTP-3 oficial `1207` (por defecto) | 589.824 / 2.811 MiB | 0 B | integrado |
| RadixArk DFlash2 opcional | 493.248 / 1.301 MiB | +790 MB BF16 (+1,15 GB VRAM) | requiere `--dflash2` |

## Requisitos de hardware
- GPU: RTX 5090 con 32 GB de VRAM y arquitectura `sm_120a` (Blackwell). No se garantiza funcionamiento en otras GPU.
- RAM de sistema: al menos 32 GB, con aproximadamente 21,5 GB de PLE y embeddings anclados en host.
- VRAM tras cargar los 10 grafos CUDA (1-8, 16, 32): 2,17 GiB libres en el preset `512k`.
- Pesos: ~39 GB cuantizados; el repo completo ocupa 41,9 GB, por lo que se necesita espacio en disco suficiente para descarga y verificacion SHA256.
- Despliegue: Docker con NVIDIA Container Toolkit e imagen `lmsysorg/sglang:qwen4`; el repo incluye `serve.sh` y `Dockerfile`. El runtime es SGLang con overlay especifico para Blackwell (`runtime/`).
- No cabe en GPU de consumo distintas de la RTX 5090 segun la informacion disponible; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Throughput y latencia medidos: ver tabla de benchmarks; el prefill alcanza 15.537 tok/s y la decodificacion en lote llega a 3.094 tok/s con `B=32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-CIRU-Blackwell-Edition | 35B totales / ~3B activos | 512K-1M | Apache 2.0 | Cuantizacion NVFP4/W4A16 optimizada para RTX 5090; runtime SGLang propio |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Pesos originales sin cuantizar; requiere mas VRAM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | Drafter alternativo compatible, opcional en este repo |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a las metricas medidas en esta edicion.

## Limitaciones y advertencias
- La cuantizacion introduce un error residual frente a BF16 (error mediano de logprob 0,0349, P90 0,661); para tareas de altisima precision puede ser preferible el modelo base sin cuantizar.
- El runtime esta disenado exclusivamente para `sm_120a` (RTX 5090); no hay soporte documentado para A100, H100 ni otras GPU.
- Requiere Docker, NVIDIA Container Toolkit y una imagen concreta de SGLang; el proceso de instalacion no es trivial y depende de la version del runtime.
- El drafter DFlash2 opcional anade 1,15 GB de VRAM y reduce el pool de KV, lo que puede limitar el contexto efectivo.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue mas alla de lo que indique el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el runtime ni sobre los kernels personalizados.
- El numero de descargas (60) y likes (0) es bajo, lo que sugiere poca validacion comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Benchmark completo: https://llm.ciru.ai/research/qwen4-35b-blackwell/
- Guia de instalacion: ./INSTALL.md (dentro del repositorio)
- Datos medidos: ./results.json (dentro del repositorio)
