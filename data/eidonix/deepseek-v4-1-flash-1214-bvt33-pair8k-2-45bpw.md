# eidonix/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.45bpw

## Resumen

DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.45bpw es una cuantizacion de punto fijo estatico (PTQ, sin QAD) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario eidonix el 27 de diciembre de 2026. El checkpoint emplea el codec BVT v3.3 PAIR8K (`bvt_pair_e4m3_v1`), basado en una LUT compartida de pares E4M3 de 8 KiB y asignacion de tasa dual desacoplada `(W1, W2)`, y reduce la tasa de bits de la moe enrutada a 2,449994 bpw efectivos.

El objetivo es servir un modelo MoE de gran tamano en hardware Blackwell con `TP=2` manteniendo la columna vertebral no-MoE (embeddings, atencion/MLA, capas densas, expertos compartidos, torre de vision y `lm_head`) en la precision original del modelo base. La calibracion se realizo con los trazas de `EidoCal-PTQ v1.1.0` (1.046.313 tokens activos, mezcla `mix_E`), bajo licencia Apache-2.0.

La relevancia practica esta en la huella residente: 155,04 GiB en 80 shards BVT con `TP=2`, lo que permite 7,53 M tokens de KV puramente en VRAM con la torre de vision activa. El autor declara explicitamente que no se infiere tamano de pesos ni VRAM a partir del recuento de parametros sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformers, `deepseek_v41`), spina no-MoE en precision base |
| Parametros totales | no disponible (recuento sin verificar; no inferir tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BVT v3.3 PAIR8K, `e4m3_pair8k`, 2,449994 bpw efectivos (2,443273 bpw de codigo), PTQ estatico |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (80 shards BVT, 388,0 GB de repo) |

Datos adicionales del codec y del despliegue:

| Parametro | Valor |
|---|---|
| Contrato de codec | `bvt_pair_e4m3_v1` |
| LUT | `codebook_lut_u16`, pares E4M3 compartidos de 8 KiB |
| Grado de tensor paralelo | `tp_degree: 2` |
| Esquema de tasa | `R200..R400`, DP desacoplado `(W1, W2)` de 5 tasas |
| Flags | `apply_h128_in: true`, `apply_h128_mid: true`, `w2_output_h512_fused: false` |
| Huella residente MoE (`TP=2`) | 155,04 GiB en 80 shards (77,52 GiB por rank) |
| Integridad | `SHA256SUMS.txt`, 0 NaN/Inf declarados |
| Commit del modelo base | `1589ebaad349c28fa53ee02584ff0b48c1728522` |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura MoE de la familia DeepSeek, con atencion MLA y torre de vision. Sobre el se aplica una cuantizacion BVT: el codec PAIR8K cuantifica los pesos de la moe enrutada mediante una LUT compartida de pares E4M3 (8 KiB, `codebook_lut_u16`), con grado de tensor paralelo 2 y tasas duales desacopladas `(W1, W2)` seleccionadas dentro del rango `R200..R400`. La capa `w2_output` no usa fusion `h512`.

No hay un entrenamiento adicional: es PTQ puro con cero QAD. La calibracion usa el conjunto congelado `EidoCal-PTQ v1.1.0` (`eidonix/eidocal-ptq-traces-deepseek-v41-flash`, Apache-2.0), con 1.046.313 tokens activos en la mezcla `mix_E`: 55% raw, 20% assistant y 25% agentic. La integridad del artefacto se verifica con `SHA256SUMS.txt` (0 NaN/Inf segun el autor). El serving nativo en Blackwell se realiza con FlashInfer y las recetas `hyperflare-blackwell-recipes`.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`).
- Soporte de vision: la torre de vision se conserva en la precision original del modelo base.
- Soporte de razonamiento multi-paso y agentic, segun la mezcla de calibracion `mix_E`, que reserva el 25% de tokens a traces agenticos.
- Codigo y matematicas: no verificados en los benchmarks publicados; el modelo base los incluye, pero no se aportan metricas.
- Multi-turno: dotado por la ventana de contexto del modelo base; el autor no publica el valor.
- Decodificacion especulativa MTP-7: 7 tokens por paso, con 53,2% de aceptacion.
- No se documenta tool calling / function calling en la informacion disponible.

## Casos de uso

- **Servicio de chat en produccion sobre Blackwell**: el checkpoint se sirve con `TP=2` y 155,04 GiB residentes, lo que encaja en dos aceleradores RTX PRO 6000 Blackwell Max-Q. El prompting conversacional se usa directamente en el API de endpoints compatibles.
- **Asistentes agenticos multi-paso**: la calibracion con 25% agentic reduce el sesgo de servido en razonamiento encadenado; las trazas agenticas son el escenario natural.
- **Analisis de documentos con imagen**: la torre de vision activa permite uso multimodal sin volver a empaquetar pesos, y el KV puramente VRAM de 7,53 M tokens con MTP-7 soporta ventanas muy largas en produccion.
- **Inferencia de codigo asistida**: el modelo base soporta generacion de codigo; este artefacto mantiene la spina y `lm_head` sin cuantizar, por lo que el overhead de precision se concentra en los expertos enrutados.
- **Evaluacion y A/B de esquemas de cuantizacion**: el checkpoint compara de forma reproducible contra BVT v3.2 e2m1 al mismo bpw (2,450), lo que lo convierte en una base de referencia para estudios de compresion MoE.
- **Despliegue on-premise con perdida acotada**: la licencia MIT permite redistribucion comercial y modificacion sin obligaciones de ShareAlike, adecuada para entornos corporativos cerrados.

## Benchmarks y rendimiento

Evaluado en `2x NVIDIA RTX PRO 6000 Blackwell Max-Q` a 300 W con GDDR7 a 14.001 MHz, vision activa y sin MTP para KLD; el 0 de tokens faltantes. La comparativa es contra BVT v3.2 e2m1 al mismo bpw (2,450) y los datos son del autor.

| Benchmark | BVT v3.3 PAIR8K (2,450 bpw) | BVT v3.2 e2m1 (2,450 bpw) | Delta |
|---|---:|---:|---:|
| EidoCal-PTQ v1.1.0 `eval_confirm_1152` (19.493 pos) | 0,07326 (93,11% T1) | 0,07825 (92,65% T1) | -6,38% (`p_boot` = 0,0048) |
| EidoCal-PTQ v1.1.0 `eval_dev_384` (6.514 pos) | 0,06827 (93,86% T1) | 0,07695 (93,35% T1) | -11,28% (`p_boot` = 0,0048) |
| EidoCat v2.2.0 `full256` (4.096 pos) | 0,03386 (91,36% T1) | 0,03958 (90,23% T1) | -14,45% (+1,13 pp T1) |
| EidoCat v2.2.0 `ctrl32` (512 pos) | 0,03006 (94,14% T1) | 0,03036 (93,56% T1) | -1,00% (+0,59 pp T1) |
| OOD-15 (960 pos) | 0,03501 (93,12% T1) | 0,03501 (91,67% T1) | empate KL (+1,45 pp T1) |
| KV en VRAM (`TP=2`, vision ON) | 7,53 M (MTP-7) / 7,79 M (No-MTP) | 7,43 M / 7,69 M | +102 K tokens KV |
| Decode `C=1 0K` (MTP-7, 300 W stock) | 181,95 tok/s (53,2% acc) | 168,04 tok/s (49,5% acc) | +8,3% |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni similares; los benchmarks disponibles pertenecen a las suites propias EidoCal-PTQ, EidoCat y OOD-15 del autor.

## Requisitos de hardware

- VRAM estimada: 155,04 GiB residentes en `TP=2`, es decir, 77,52 GiB por rank para los 80 shards BVT. La huella total incluye el KV en VRAM.
- GPUs recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell Max-Q (evaluado a 300 W, GDDR7 a 14.001 MHz, vision activa). El codec esta orientado a Blackwell (`blackwell` en tags); no se documenta compatibilidad con H100, A100 ni arquitecturas anteriores.
- Consumer GPU: no cabe. La huella minima documentada es de 155 GiB en dos aceleradores, muy por encima de los 24-32 GiB de una RTX 4090 o similar.
- Opciones de despliegue: serving nativo en Blackwell via FlashInfer y las recetas `hyperflare-blackwell-recipes`; el checkpoint es compatible con `transformers` y con endpoints compatibles, aunque el formato BVT no es GGUF y no esta soportado por llama.cpp ni Ollama.
- Latencia y throughput: en `C=1` con 0 K de contexto y MTP-7 a 300 W, 181,95 tok/s con 53,2% de aceptacion. El resto de condiciones no se publica.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Huella de pesos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K (eidonix) | MoE + PTQ BVT 2,45 bpw | no disponible | 155,04 GiB (TP=2) | KLD 0,07326 en `eval_confirm_1152` (93,11% T1) | MIT | HF safetensors |
| DeepSeek-V4.1-Flash-1214 (base) | MoE nativo | no disponible | no disponible | teacher TP4 de referencia | no disponible | HF |
| BVT v3.2 e2m1 (mismo bpw) | MoE + PTQ e2m1 | no disponible | 7,43 M KV (TP=2) | KLD 0,07825 (92,65% T1), +3-14% de KLD frente a PAIR8K | MIT | HF |

No hay modelos comparables ajenos a la familia BVT con los que el autor haya publicado comparativa; no disponible.

## Limitaciones y advertencias

- Recuento de parametros sin verificar: no se debe inferir tamano de pesos ni VRAM a partir del numero de parametros del modelo base.
- Los benchmarks son propiedad del autor (EidoCal-PTQ, EidoCat, OOD-15) y no estan normalizados contra pruebas estandar; la comparativa con modelos ajenos es imposible.
- El checkpoint requiere Blackwell y `TP=2`; no hay camino documentado en GPU consumer ni en servidores de generacion anterior. El codigo BVT no es GGUF.
- Al ser PTQ estatico sin QAD, la degradacion puede ser sensible fuera de las distribuciones de calibracion (`mix_E`); la ventana de OOD-15 muestra empate en KL pero con 1,45 pp en T1.
- El ambito multiidioma no esta declarado en la metadata (`Idiomas: no disponibles`); no se puede asumir castellano u otros idiomas sin verificacion empirica.
- La licencia MIT del artefacto no cubre las obligaciones del modelo base si las hubiera; el autor no publica la licencia del modelo base.
- Riesgo de alucinacion y sesgos: heredados del modelo base y no evaluados en este artefacto.
- Metricas de decodificacion medidas a 300 W con `C=1`; throughput a lotes mayores y a contextos largos no se documenta.
- El repo ocupa 388,0 GB, lo que exige planificacion de almacenamiento y descarga.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.45bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Trazas de calibracion: `eidonix/eidocal-ptq-traces-deepseek-v41-flash` (Hugging Face, Apache-2.0)
- Toolkit BVT: `eidonix-ai/bvt`
- FlashInfer (serving blackwell): `local-inference-lab/flashinfer`
- Recetas HyperFlare Blackwell: `local-inference-lab/hyperflare-blackwell-recipes`
- Fichero de integridad: `SHA256SUMS.txt` en el repo del modelo
