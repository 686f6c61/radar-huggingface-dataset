# DamiaPoquet/Qwen4-35B-A3B-Ampere-W3W4W8-Humming

## Resumen

Qwen4-35B-A3B-Ampere-W3W4W8-Humming es una cuantizacion optimizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario DamiaPoquet. Se trata de una version pensada especificamente para GPUs Ampere de consumo (arquitectura SM86, en particular la RTX 3090 de 24 GB), utilizando el formato `compressed-tensors` de vLLM y la tecnica AutoRound SignRoundV2 para la calibracion de los pesos. El modelo base es un Mixture-of-Experts (MoE) de Qwen con arquitectura híbrida que combina atencion lineal Gated DeltaNet y atencion QSA, e incluye una torre de vision para tareas image-text-to-text.

La relevancia de esta ficha radica en que demuestra como un modelo MoE de gran tamano puede desplegarse en una unica GPU de consumo mediante cuantizacion mixta por capas (W3/W4 para expertos enrutados, W8 para proyecciones sensibles) y una tabla PLE en FP8 descargada a NVMe. El autor reporta un footprint de pesos de 17,759 GiB en GPU con `--language-model-only` y capacidad de contexto verificada de hasta 500.000 tokens en una RTX 3090, lo que constituye un caso practico de ingenieria de despliegue para investigadores con hardware limitado.

El modelo se distribuye bajo licencia Apache 2.0 y requiere una version nightly concreta de vLLM (no compatible con `v0.35.0`), lo que condiciona su uso en produccion. La model card esta orientada casi exclusivamente a metricas de rendimiento y presupuesto de VRAM, con escasa informacion sobre capacidades cualitativas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet (atencion lineal recurrente) + QSA, con torre de vision; MTP drafter multi-step |
| Parametros totales | 54.668.438.163 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | hasta 524.288 tokens configurados (`--max-model-len=524288`); 500.000 tokens verificados en RTX 3090 |
| Tipos de cuantizacion | Mixta: W3A16 y W4A16 (expertos enrutados), W8A16 (out_proj, lm_head), W4A16 (QKV, shared_expert, MTP), BF16 (embed_tokens, routers, norms, vision tower), FP8 E4M3 (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 40 capas y 256 expertos por capa, combinando capas de atencion lineal recurrente Gated DeltaNet con mecanismo QSA. Incluye una torre de vision (`model.visual.*`) para tareas image-text-to-text, un modulo MTP (multi-token prediction) con drafter de multiples pasos actualizado el 2026-12-07, y una tabla N-gram PLE de 20,5B parametros en formato FP8 E4M3 tomada del modelo oficial Qwen4-35B-A3B-FP8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base.

La contribucion tecnica de esta version es la cuantizacion selectiva por sensibilidad: 12 capas de expertos enrutados (indices 4-12, 14, 15, 18) se cuantizan a W3A16 con formato `uint3b4`, mientras que las 28 restantes usan W4A16 `uint4b8`. Las proyecciones de estado recurrente (`out_proj` de Gated DeltaNet en 30 capas) se protegen a 8 bits por su alta sensibilidad, y el `lm_head` de 248.320 x 2.048 tambien se mantiene en W8A16, lo que segun el autor ahorra ~477 MiB de VRAM y reduce a la mitad el ancho de banda del head MTP con k=3. La calibracion se realizo con AutoRound SignRoundV2 sobre datos de codigo, razonamiento, herramientas y chat con la plantilla de Qwen4.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de proposito general; la model card reporta rendimiento en modo `reasoning high` (174,0 tok/s a C=1 en 2K).
- Codigo: la calibracion incluye datos de codigo y se reportan benchmarks de prefill y decode especificos para contextos de codigo (2K, 16K, 131K, 380K, 500K).
- Vision: pipeline `image-text-to-text`; la torre visual se preserva en BF16 y puede activarse o desactivarse con `--language-model-only`.
- Tool calling / function calling: la calibracion incluye datos de herramientas, lo que sugiere soporte, aunque no se detalla el mecanismo en la informacion disponible.
- Razonamiento multi-paso: el modelo base incluye un drafter MTP multi-step (2026-12-07) y modo de razonamiento `high`.
- Contexto largo: recuperacion verificada tipo NIAH (needle-in-a-haystack) hasta 500.000 tokens con 4/4 PASS.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona razonamiento `high`, pero no detalla etiquetas think.

## Casos de uso

- Analisis de repositorios completos en una RTX 3090: con 500.000 tokens de contexto verificados, el modelo puede ingerir codebases extensos y responder preguntas sobre ellos en una unica GPU de consumo, usando `--max-model-len=524288`.
- Procesamiento de documentos largos con vision: activando la torre visual (`18.591 GiB` de pesos), el modelo puede realizar OCR y comprension de documentos multi-pagina, adecuado para pipelines de extraccion de datos.
- Asistente de codigo con contexto de proyecto: la calibracion con datos de codigo y el rendimiento medido en prefill de codigo (6.558 tok/s a 16K) lo hacen util para autocompletado y revision en entornos con una sola GPU.
- Recuperacion aumentada sobre corpus masivos: la capacidad de 929.234 tokens KV en GPU mas offload a host permite desplegar RAG con ventanas de contexto muy amplias sin infraestructura multi-GPU.
- Servicio multi-usuario de baja concurrencia: con C=4 agregado de 332,2 tok/s en codigo y 343,7 tok/s en prosa, es viable para equipos pequenos que compartan una RTX 3090.
- Investigacion en cuantizacion: sirve como referencia reproducible de cuantizacion mixta W3/W4/W8 con metricas de calidad (NLL 1,13276, perplejidad 3,1042, KL 0,10974 frente a BF16) para estudiar el impacto de la precision en modelos MoE.
- Despliegue con offload de tabla PLE: el uso de `--engram-config={"disk_offload":true}` con 19,074 GiB en NVMe demuestra un patron para servir modelos con tablas de embeddings masivas en hardware limitado.

## Benchmarks y rendimiento

Metricas de calidad de la cuantizacion frente al modelo BF16:

| Metrica | Valor |
|---|---:|
| NLL medio teacher-forced (nats/tok) | 1,13276 |
| Perplejidad media | 3,1042 |
| NLL del teacher BF16 (nats/tok) | 1,08764 |
| Divergencia KL media vs. BF16 | 0,10974 |
| Acuerdo Top-1 medio vs. BF16 | 92,11% |

Rendimiento verificado en 1x RTX 3090 (24 GB, 300 W), vLLM nightly, contexto 512K:

| Metrica | Humming W3/W4A8 | Humming W3/W4A16 | W4W8-Universal | W4A16 estandar |
|---|---:|---:|---:|---:|
| VRAM libre en reposo | 2.345 MiB | 1.567 MiB | 1.527 MiB | 1.329 MiB |
| Capacidad KV total | 929.234 tok | 1.275.019 tok | 779.689 tok | 455.166 tok |
| Contexto maximo verificado | 500.000 tok (4/4) | 380.000 tok | 440.000 tok (4/4) | 380.000 tok (4/4) |
| Prefill frio 2K prosa | 6.851 tok/s | 5.876 tok/s | 6.619 tok/s | 5.252 tok/s |
| Prefill frio 500K | 3.846 tok/s | no disponible | no disponible | no disponible |
| Decode C=1 2K | 223,5 tok/s | 226,1 tok/s | 208,4 tok/s | 180,2 tok/s |
| Decode C=1 500K codigo | 187,2 tok/s | no disponible | no disponible | no disponible |
| C=4 agregado 2K codigo | 332,2 tok/s | 297,4 tok/s | 320,3 tok/s | 232,8 tok/s |
| Eficiencia pico 2K C=4 | 1,283 tok/J | 1,207 tok/J | 1,305 tok/J | 0,922 tok/J |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 17,759 GiB con `--language-model-only` (18,01 GiB en carga viva de vLLM); 18,591 GiB con vision activada (9,3 GiB/GPU con TP=2).
- VRAM de KV cache: 2,15 GB recomendados para contextos de 500K (929.234 tokens KV); 2,95 GB para hasta 380K con maxima capacidad KV (1.275.019 tokens).
- Almacenamiento NVMe: 19,074 GiB para la tabla PLE FP8 descargada a disco.
- GPU verificada: 1x RTX 3090 (24 GB GDDR6X, 300 W). Compatible con SM86; TP=2 verificado en el backend `humming`.
- GPU recomendadas: RTX 3090 como objetivo principal; otras Ampere SM86 con al menos 24 GB. No se documenta soporte en A100, H100 ni RTX 4090 en la informacion disponible.
- Despliegue: exclusivamente vLLM nightly (minimo `899943466f2d`, recomendado Dec 8+ post-`88d02a4a` / `#72080`); no compatible con `v0.35.0`. Backend `humming 0.1.20` con frontend Rust.
- Throughput: decode C=1 entre 187 y 226 tok/s segun contexto; C=4 agregado hasta 343,7 tok/s; prefill frio entre 3.846 y 6.851 tok/s segun longitud.
- Eficiencia energetica: hasta 1,283 tok/J (216,5 Wh por millon de tokens) en 2K C=4 con codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (Humming W3/W4A8) | 54,67B totales | 512K (500K verificado) | compressed-tensors | Apache 2.0 | RTX 3090 24 GB |
| Humming W3/W4A16 (variante) | 54,67B totales | 512K (380K verificado) | compressed-tensors | Apache 2.0 | RTX 3090 24 GB |
| W4W8-Universal (hermano) | no disponible | 448K (440K verificado) | compressed-tensors | no disponible | RTX 3090 24 GB |
| W4A16 estandar (wasifb) | no disponible | 384K (380K verificado) | compressed-tensors | no disponible | RTX 3090 24 GB |

La comparativa se limita a las variantes de cuantizacion del mismo modelo base documentadas en la model card; no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una version nightly concreta de vLLM; no funciona con `v0.35.0`, lo que implica un riesgo de rotura en actualizaciones y ausencia de soporte estable.
- La cuantizacion W3 en 12 capas de expertos introduce una perdida medible: 92,11% de acuerdo Top-1 y KL de 0,10974 frente a BF16, con NLL de 1,13276 frente a 1,08764 del teacher.
- El contexto maximo verificado (500K) depende de ajustar el KV cache a 2,15 GB y dejar ~2,3 GiB de VRAM libre; configuraciones distintas pueden provocar OOM.
- La tabla PLE requiere offload a NVMe (19,074 GiB), lo que anade dependencia de almacenamiento rapido y latencia potencial en el primer acceso.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni reportes independientes.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor no documenta terminos adicionales para la cuantizacion; conviene verificar la licencia del modelo Qwen4 original antes de uso comercial.
- El rendimiento reportado procede de un unico entorno (RTX 3090, 300 W, nightly concreto); la reproducibilidad en otras configuraciones no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-Ampere-W3W4W8-Humming
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8 (origen de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
