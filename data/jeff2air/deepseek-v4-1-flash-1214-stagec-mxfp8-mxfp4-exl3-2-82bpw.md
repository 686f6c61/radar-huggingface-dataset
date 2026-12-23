# jeff2air/DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw

## Resumen

DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw es una cuantización híbrida de 2,82 bits por peso (bpw) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `jeff2air`. Se trata de un empaquetado quirúrgico de pesos MoE (Mixture of Experts) que combina una columna vertebral no enrutada en `MXFP8`/`BF16` sin pérdida con expertos enrutados en dos formatos: 1.520 expertos "calientes" en `MXFP4` nativo y 13.840 expertos en trellis EXL3 `MUL1` (escalera Hessiana `w2+1b`). El objetivo es reducir el peso residente a unos 98,50 GiB por réplica para ejecutar el modelo en 2× NVIDIA DGX Spark con tensor parallelism `TP=2`.

La relevancia de este paquete es que demuestra que es posible comprimir un MoE de ~124,8 mil millones de parámetros hasta 2,82 bpw manteniendo una divergencia KL media de 0,015441 y un 96,67% de acuerdo top-1 frente a los pesos originales, superando a otras cuantizaciones de la misma clase (Avifenesh 2,8 bpw, sudoingx 2,8 bpw, Mia-AiLab v3 2,9 bpw). No obstante, requiere un motor específico (`TensorFold-Surgical`) y no es cargable por loaders EXL3 estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados y columna vertebral no enrutada; incluye drafter MTP `DSpark` de 3 capas) |
| Parametros totales | 124.816.300.754 (~124,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Híbrida: `MXFP8` (32×32) + `BF16`/`F32` en columna vertebral; `MXFP4` nativo en 1.520 expertos; EXL3 `MUL1` en 13.840 expertos; `FP8 + UE8M0` en tablas Engram; 2,82 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT (solo pesos; sin componentes AGPL-3.0) |
| Formato de pesos | safetensors (46 shards `O_DIRECT` alineados a 4.096 B) + `surgical_tiers.json`, `stage_c_splice_receipt.json`, `config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE de ~124,8 mil millones de parámetros con 40 capas (`L0..39`), una columna vertebral no enrutada que incluye CSA2, compresores, indexadores, `engram.wkv`, expertos compartidos, routers y mHC, y un drafter MTP `DSpark` de 3 capas (`mtp.0..2`) con 128 expertos `MXFP4` por capa más Markov/confidence. El paquete Stage-C `C1-A` reorganiza los expertos enrutados en dos niveles: 1.520 expertos (todos los pares `(4,4)`, `(4,5)` y `(5,5)` de `exl3_moe_plan.json`, incluidos 1.487 en `L0..19` y 1 top en `L32`) usan `MXFP4` nativo sin pérdida, mientras que los 13.840 restantes emplean trellis `MUL1` con escalera Hessiana `w2+1b` procedentes de `Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw`, recompuestos canónicamente de bloques 4D `[2, kt, nt_half, words]` a 3D `[kt, 2*nt_half, words]`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. La innovación técnica destacable de este paquete es la cuantización híbrida quirúrgica por capas y expertos, la alineación `O_DIRECT` de 4.096 B para evitar copias en memoria, y la exclusión de las tablas Engram `L1` y `L14` (94,42 GiB) que se cargan desde NVMe mediante `io_uring` y `O_DIRECT`, reduciendo la VRAM residente a 98,50 GiB por réplica en `TP=2`. Los pesos en disco son 100% stock, no abliterados; el paquete incluye opcionalmente una base de subespacio de rechazo de rango 2 (`ablit_piecrust_1214.bin`, 41 KiB) desactivada por defecto (`ABLIT_SCALE=0`).

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214.
- Capacidad multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Soporte de decodificación especulativa mediante el drafter MTP `DSpark` de 3 capas incluido en el paquete.
- Modo de razonamiento con etiquetas think (heredado del modelo base; no se detalla en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el panel de evaluación incluye un dominio "Agentic" con 16.356 posiciones.

## Casos de uso

- Despliegue en 2× NVIDIA DGX Spark con `TP=2`: el paquete está calibrado para `sm_121a` y deja el peso residente en 98,50 GiB por réplica, lo que permite servir el modelo en un nodo de dos Spark sin recurrir a cuantizaciones más agresivas.
- Inferencia de código de baja latencia: el dominio Code (162.118 posiciones evaluadas) obtiene KLD 0,00719 y 97,50% de acuerdo top-1, por lo que es adecuado para autocompletado y generación de código en producción con el motor `TensorFold-Surgical`.
- Razonamiento matemático: el dominio Math (9.064 posiciones) logra KLD 0,01542 y 95,70% de acuerdo top-1, suficiente para asistentes de resolución de problemas y verificación simbólica.
- Flujos agénticos multi-paso: el dominio Agentic (16.356 posiciones) alcanza KLD 0,01568 y 96,57% de acuerdo top-1, lo que permite orquestar agentes con llamadas a herramientas siempre que el motor exponga esa funcionalidad.
- Contextos largos: el dominio Long (16.758 posiciones) obtiene KLD 0,01973 y 96,13% de acuerdo top-1, útil para resumen de documentos extensos y análisis de repositorios.
- Evaluación de cuantizaciones: el paquete sirve como referencia reproducible (con `stage_c_splice_receipt.json` y `SHA256SUMS`) para comparar estrategias de cuantización híbrida en la clase de 2,8 bpw.
- Investigación sobre decodificación especulativa: el drafter MTP `DSpark` incluido permite medir ganancias de throughput en pipelines de generación con verificación.

## Benchmarks y rendimiento

Panel KLD nativo-1214 sobre 246.855 posiciones puntuadas, con pesos stock y `ABLIT_SCALE=0`:

| Pack | Routed bpw | Spine / Head | KLD Mean ↓ | KLD p99 ↓ | Top-1 Agree ↑ | PPL (nativo 1,5187) |
|---|---:|---|---:|---:|---:|---:|
| Stage-C C1-A (este repo) | 2,820 | Lossless MXFP8 / BF16 | 0,015441 | 0,2362 | 96,67% | 1,5298 |
| Avifenesh 2,8 bpw (MIT) | 2,794 | EXL3 K4/K5 / K5 | 0,015813 | 0,2359 | 96,61% | 1,5303 |
| sudoingx 2,8 bpw (Apache-2.0) | 2,800 | EXL3 K4 / K4 | 0,016767 | 0,2546 | 96,46% | 1,5317 |
| Mia-AiLab v3 2,9 bpw (Apache-2.0) | 2,920 | EXL3 K4/K5 / K5 | 0,022457 | 0,3320 | 95,83% | 1,5390 |
| TF-Surgical Stage-B (anterior) | 2,736 | Lossless MXFP8 / BF16 | 0,036054 | 0,6466 | 95,15% | 1,5618 |

Desglose por dominio (246.855 posiciones):

| Dominio (posiciones) | Stage-B | Avifenesh 2,8 bpw | Stage-C C1-A | Delta vs Stage-B |
|---|---:|---:|---:|---:|
| Code (162.118) | 0,01309 (96,63%) | 0,00730 (97,43%) | 0,00719 (97,50%) | -45,1% |
| Math (9.064) | 0,02152 (95,01%) | 0,01558 (95,84%) | 0,01542 (95,70%) | -28,4% |
| Agentic (16.356) | 0,03231 (94,92%) | 0,01660 (96,63%) | 0,01568 (96,57%) | -51,5% |
| Long (16.758) | 0,05785 (93,91%) | 0,02030 (96,35%) | 0,01973 (96,13%) | -65,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 98,50 GiB de pesos residentes por réplica en `TP=2` (1,23 GiB de embed/norm/head en BF16; 3,86 GiB de columna vertebral no enrutada en MXFP8/BF16/F32; 3,81 GiB de drafter MTP `DSpark`; 89,60 GiB de expertos enrutados Stage-C `C1-A`).
- Almacenamiento NVMe adicional: 94,42 GiB para las tablas Engram `L1` y `L14`, cargadas con `io_uring` y `O_DIRECT` (0 GiB de VRAM).
- GPU recomendadas: 2× NVIDIA DGX Spark con `TP=2` y arquitectura `sm_121a` (configuración objetivo del paquete).
- GPU de consumo: no disponible; el paquete no está calibrado para RTX 4090 ni GPUs consumer.
- Opciones de despliegue: motor `TensorFold-Surgical` (`dsv41-tensorfold-a`) del repositorio `jeff-defuser/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks-TensorFold-V1.54` (rama `v1.54`), o reproducción del empalme con `splice/build_stage_c_pack.py`. Los loaders EXL3 estándar y las compilaciones stock de `TensorFold` que no lean `surgical_tiers.json` no cargan el layout mixto `MXFP4 + MUL1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Routed bpw | KLD Mean | Top-1 Agree | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Stage-C C1-A (este repo) | ~124,8 mil M | no disponible | 2,820 | 0,015441 | 96,67% | MIT | Hugging Face (`jeff2air`) |
| Avifenesh 2,8 bpw | ~124,8 mil M (base) | no disponible | 2,794 | 0,015813 | 96,61% | MIT | Hugging Face |
| sudoingx 2,8 bpw | ~124,8 mil M (base) | no disponible | 2,800 | 0,016767 | 96,46% | Apache-2.0 | Hugging Face |
| Mia-AiLab v3 2,9 bpw | ~124,8 mil M (base) | no disponible | 2,920 | 0,022457 | 95,83% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere un motor no estándar (`TensorFold-Surgical`): los loaders EXL3 convencionales y las compilaciones stock de `TensorFold` no leen `surgical_tiers.json` y fallarán al cargar el layout mixto `MXFP4 + MUL1`.
- El paquete está calibrado para `TP=2` y `sm_121a` (2× DGX Spark); no se garantiza su funcionamiento en otras configuraciones de GPU o topologías.
- Las tablas Engram `L1` y `L14` (94,42 GiB) no están incluidas y deben descargarse del commit fijado `1589ebaad349c28fa53ee02584ff0b48c1728522` del modelo base; sin ellas el modelo no es funcional.
- Los pesos son stock y no abliterados; el archivo opcional `ablit_piecrust_1214.bin` solo se activa si el usuario define `TF_DSV41_ABLIT_PATH` y un `TF_DSV41_ABLIT_SCALE` distinto de cero.
- La cuantización a 2,82 bpw introduce una divergencia KL media de 0,015441 y un p99 de 0,2362 frente a los pesos nativos; en dominios como Long el p99 puede ser mayor y afectar a tareas de precisión.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación específicos.
- La licencia MIT cubre solo los pesos; el uso de componentes del motor complementario debe verificarse por separado (el autor declara cero componentes AGPL-3.0).
- El repositorio ocupa 211,2 GB y las cachés preparadas `TP=2` (`dsv41-tf-stagec-prepared-r{0,1}`) se omiten por estar ligadas a una versión concreta del motor.

## Enlaces

- Hugging Face: https://huggingface.co/jeff2air/DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor y scripts (TensorFold V1.54): https://github.com/jeff-defuser/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks-TensorFold-V1.54/tree/v1.54
- Cuantización de referencia Avifenesh: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo abliterado de origen del subespacio opcional: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
