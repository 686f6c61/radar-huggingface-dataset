# DamiaPoquet/Qwen4-35B-A3B-Ampere-W4W8-Universal

## Resumen

Qwen4-35B-A3B-Ampere-W4W8-Universal es una cuantizacion optimizada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. El autor de esta cuantizacion, DamiaPoquet, la ha disenado especificamente para GPUs Ampere de consumo (SM86, RTX 3090 de 24 GB), con el objetivo de hacer viable la inferencia de un modelo de aproximadamente 57.000 millones de parametros totales en hardware consumer sin sacrificar el contexto nativo de 448.000 tokens.

La relevancia de esta ficha radica en que combina varias tecnicas de compresion: cuantizacion W4A16 de los expertos enrutados, W8A16 en componentes sensibles como el `lm_head` y el `out_proj` de Gated DeltaNet, preservacion en BF16 de la torre de vision y una tabla PLE (N-gram) en FP8 E4M3 descargada a NVMe. El resultado es un peso en GPU de 18,884 GiB con `--language-model-only`, lo que deja margen para una cache KV de 779.689 tokens en una sola RTX 3090.

El modelo base es multimodal (pipeline image-text-to-text), soporta tool calling, modo razonamiento y decodificacion especulativa multi-paso (MTP) con drafter de Qwen de diciembre de 2026. La licencia es Apache 2.0, lo que facilita su uso comercial. Esta cuantizacion concreta esta pensada para vLLM nightly, no para la version estable v0.35.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (GDN) y QSA (Qwen Sparse Attention), vision tower y MTP drafter |
| Parametros totales | 57.074.920.083 (segun safetensors) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 448.000 tokens (`--max-model-len=458752`) |
| Tipos de cuantizacion | W4A16 simetrica g128 (expertos enrutados, QSA q/k/v/o, shared_expert), W8A16 simetrica g128 (`lm_head`, GDN `out_proj`), BF16 (embed_tokens, routers, norms, vision tower, PLE proj), FP8 E4M3 (tabla PLE N-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`, libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos por capa, combinando atencion hibrida: por un lado Gated DeltaNet (GDN) con estado recurrente y proyecciones `in_proj_qkv/z` y `out_proj`, y por otro QSA (Qwen Sparse Attention) con proyecciones q/k/v/o. Incluye ademas un `shared_expert` y una torre de vision (`model.visual.*`) que permite el procesamiento multimodal image-text-to-text. El modelo incorpora un drafter MTP (multi-token prediction) multi-paso publicado por Qwen el 2026-12-07, con `mtp.layers.0` calibrado sobre estados ocultos reales de la capa 39 del backbone ya cuantizado.

La cuantizacion de DamiaPoquet se ha realizado con AutoRound SignRoundV2, usando calibracion con el chat template de Qwen4 sobre datos de codigo, razonamiento, herramientas y chat. La tabla PLE N-gram de 20,5B parametros se toma verbatim del modelo oficial Qwen4-35B-A3B-FP8 y se descarga a NVMe (`--engram-config={"disk_offload":true}`), ocupando 19,074 GiB en disco y 0 GiB en VRAM. La innovacion principal es la asimetria de precision: los expertos enrutados en W4A16, el `lm_head` en W8A16 (que reduce a la mitad el ancho de banda de la proyeccion de verificacion MTP k=3) y los componentes sensibles al estado recurrente en W8A16 o BF16. Los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo `reasoning high` verificado en benchmarks.
- Generacion de codigo, incluyendo contextos largos de hasta 380K tokens de codigo.
- Capacidades multimodales image-text-to-text gracias a la torre de vision preservada en BF16 (activable o desactivable con `--language-model-only`).
- Soporte de tool calling / function calling, segun los tags y la calibracion del autor sobre datos de herramientas.
- Decodificacion especulativa MTP k=3 con `index_share_for_mtp_iteration=true`, que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento de contexto largo con 448K tokens y cache KV de 779.689 tokens en una sola RTX 3090.

## Casos de uso

- Asistencia de codigo en produccion sobre GPU consumer: con 448K de contexto y prefill de 6.519 tok/s en 16K de codigo, el modelo puede ingerir repositorios completos o diffs extensos en una sola RTX 3090 para tareas de revision, refactorizacion o generacion de tests.
- Analisis de documentos largos y NIAH (Needle in a Haystack): la cache KV de 779.689 tokens permite procesar contratos, informes o expedientes de cientos de miles de tokens con decodificacion estable (188 tok/s a 131K).
- Agentes autonomos con tool calling: el soporte de function calling y el modo razonamiento `high` (170 tok/s a C=1, 347,3 tok/s agregados a C=4) lo hacen adecuado para pipelines de agentes multi-paso que requieren invocar APIs y razonar sobre resultados.
- Atencion al cliente automatizada multimodal: la torre de vision permite procesar imagenes adjuntas en conversaciones multi-turno, con contexto suficiente para historiales largos y sin perder el hilo.
- Generacion de codigo por lotes en servidores de una sola GPU: con C=4 agregado de 320,3 tok/s en codigo de 2K y eficiencia de 1,305 tok/J, es viable servir varias peticiones concurrentes en una RTX 3090 de 300 W.
- Procesamiento de imagenes y texto combinados en entornos con presupuesto de VRAM ajustado: la opcion `--language-model-only` libera la torre de vision (0 GiB) cuando solo se necesita texto, y se reactiva en 1x o 2x 24 GB para multimodal completo.
- Despliegue en estaciones de trabajo con NVMe: la tabla PLE en FP8 descargada a disco (19,074 GiB) permite mantener el modelo en VRAM sin penalizar el contexto, util para entornos sin GPUs de datacenter.

## Benchmarks y rendimiento

El autor publica metricas de calidad de la cuantizacion y benchmarks completos en una RTX 3090 (24 GB, 300 W) con vLLM nightly. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Calidad de la cuantizacion (frente a BF16):

| Metrica | Valor |
|---|---:|
| NLL medio teacher-forced (nats/tok) | 1,08137 |
| Perplejidad media | 2,9487 |
| NLL del teacher BF16 (nats/tok) | 1,08764 |
| Divergencia KL media vs. BF16 | 0,08888 |
| Acuerdo Top-1 medio vs. BF16 | 92,77% |

Rendimiento en RTX 3090 (448K, 300 W), comparativa de backends:

| Metrica | Humming W4A8 (recomendado) | Humming W4A16 | Marlin W4A16 | Ref. W4A16 estandar |
|---|---:|---:|---:|---:|
| VRAM libre en carga/idle | 19,12 GiB / 1.527 MiB | 19,12 GiB / 1.523 MiB | 19,12 GiB / 1.413 MiB | 19,77 GiB / 1.329 MiB |
| Capacidad KV GPU+host | 779.689 tok | 779.689 tok | 779.689 tok | 455.166 tok |
| Prefill frio 2K prosa / 16K codigo | 6.619 / 6.519 tok/s | 5.786 / 5.311 tok/s | 5.529 / 5.361 tok/s | 5.252 / 5.390 tok/s |
| Prefill frio 131K / 380K codigo | 6.105 / 4.328 tok/s | 5.056 / 3.739 tok/s | 5.101 / 3.767 tok/s | 4.829 / 3.568 tok/s |
| Decode C=1 2K / 16K codigo | 208,4 / 195,7 tok/s | 218,9 / 211,1 tok/s | 199,4 / 191,9 tok/s | 180,2 / 163,1 tok/s |
| Decode C=1 131K / 380K codigo | 188,0 / 183,8 tok/s | 211,2 / 172,3 tok/s | 184,9 / 218,1 tok/s | 176,8 / 163,7 tok/s |
| Tasa de verificacion bruta 2K / 380K | 78,8 / 67,9 Hz | 79,7 / 68,8 Hz | 77,0 / 65,8 Hz | 64,4 / 56,5 Hz |
| C=4 agregado 2K codigo / prosa | 320,3 / 339,9 tok/s | 293,6 / 320,5 tok/s | 285,3 / 308,5 tok/s | 232,8 / 253,2 tok/s |
| Razonamiento high 2K C=1 / C=4 agg | 170,0 / 347,3 tok/s | 168,8 tok/s (C=1) | 166,9 tok/s (C=1) | 143,3 / 192,8 tok/s |
| Eficiencia energetica pico 2K C=4 prosa | 1,305 tok/J (212,9 Wh/1M) | 1,195 tok/J | 1,158 tok/J | 0,922 tok/J (301,3 Wh/1M) |

Escalado de contexto con Humming W4A8 en RTX 3090 (300 W):

| Carga / contexto | TTFT | Prefill (tok/s) | Decode por usuario | MTP k=3 (t/step) | VRAM pico | Estado |
|---|---:|---:|---:|---:|---:|---|
| Frio 2K codigo (C=1) | 323 ms | 6.342 | 208,4 tok/s | 2,65 (78,8 Hz) | 23.252 MiB | 0 preempciones |
| Frio 16K codigo (C=1) | 2,51 s | 6.519 | 195,7 tok/s | 2,47 (79,3 Hz) | 23.252 MiB | 0 preempciones |
| Frio 64K codigo (C=1) | 10,28 s | 6.378 | 199,0 tok/s | 2,52 (79,1 Hz) | 23.252 MiB | 0 preempciones |
| Frio 131K codigo (C=1) | 21,47 s | 6.105 | 188,0 tok/s | 2,53 (74,5 Hz) | 23.252 MiB | 0 preempciones |

## Requisitos de hardware

- VRAM estimada: 18,884 GiB de pesos en GPU con `--language-model-only` (19,12 GiB en carga real con buffers); 19,716 GiB con vision activada (9,86 GiB/GPU a TP=2). La tabla PLE no ocupa VRAM (19,074 GiB en NVMe).
- GPU recomendadas: RTX 3090 (24 GB, SM86, Ampere) es el objetivo principal; compatible tambien con 2x 24 GB a TP=2. No hay datos de rendimiento para A100, H100 u otras GPUs en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB; con vision activada requiere 1x o 2x 24 GB.
- Opciones de despliegue: vLLM nightly (minimo `899943466f2d`, recomendado diciembre 8+ post-`88d02a4a` / `#72080`; no compatible con `v0.35.0`). Backends verificados: `marlin` y `humming` (ambos a TP=1 y TP=2), con `humming 0.1.20` como recomendado. Configuracion de referencia: `--max-model-len=458752`, `--max-num-seqs=4`, `CUDA_MODULE_LOADING=LAZY`, `HiSparseConnector` con pool de host de 12 GiB y `--engram-config={"disk_offload":true}`.
- Latencia y throughput: TTFT de 323 ms a 2K y 21,47 s a 131K; decode de 188-208 tok/s a C=1; agregado de 320-340 tok/s a C=4; 42/42 celdas de benchmark superadas con 0 OOM de CUDA y 0 preempciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ampere-W4W8-Universal (esta ficha) | 57,07B totales, A3B activos | 448K | Apache 2.0 | Hugging Face, vLLM nightly | Cuantizacion W4/W8 para RTX 3090 |
| Qwen/Qwen4-35B-A3B (base) | 57,07B totales, A3B activos | no disponible en la informacion | Apache 2.0 | Hugging Face | Modelo original multimodal con MTP |
| Qwen/Qwen4-35B-A3B-FP8 | 57,07B totales, A3B activos | no disponible en la informacion | Apache 2.0 | Hugging Face | Version FP8 oficial; fuente de la tabla PLE |
| Referencia W4A16 estandar (wasifb, BF16 lm_head, 384K) | no disponible | 384K | no disponible | no disponible | Baseline comparativo usado por el autor; menor throughput y eficiencia |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de vLLM nightly: no funciona con la version estable v0.35.0 ni con versiones anteriores a `899943466f2d`; requiere el commit recomendado de diciembre 8 o posterior.
- Perdida de calidad por cuantizacion: el acuerdo Top-1 frente a BF16 es del 92,77% y la divergencia KL media es de 0,08888, por lo que existe degradacion medible respecto al modelo original.
- La tabla PLE N-gram requiere 19,074 GiB de almacenamiento NVMe y su descarga a disco; sin ella el modelo no opera segun la configuracion documentada.
- Idiomas soportados no disponibles en la informacion; no se puede confirmar cobertura multilingue mas alla del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se asumen los del modelo base Qwen4-35B-A3B, no evaluados en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la fidelidad de la cuantizacion en dominios distintos a los de calibracion (codigo, razonamiento, herramientas y chat).
- Los benchmarks se han medido exclusivamente en RTX 3090 a 300 W; el rendimiento en otras GPUs Ampere o en configuraciones TP distintas no esta documentado.
- El autor no publica evaluaciones de seguridad, sesgo ni robustez adversarial para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-Ampere-W4W8-Universal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo FP8 oficial (fuente de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio vLLM: https://github.com/vllm-project/vllm
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni otros repositorios adicionales.
