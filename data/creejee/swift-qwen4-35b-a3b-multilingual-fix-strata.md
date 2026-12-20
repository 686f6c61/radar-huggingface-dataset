# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata es un merge de modelos derivado de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. Combina cinco modelos base: ukisai/Swift-Qwen4-35B-A3B, strata-engine/Qwen4-35B-A3B-Strata, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA y RadixArk/Qwen4-35B-A3B-Dflash2. El resultado es un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas de texto e imagen (pipeline image-text-to-text).

El modelo se distribuye en formato propietario `.strata` (packs v3 nativos) y GGUF para el motor Strata 0.2.35+, con cuantizaciones de 4 bits (Compact-v3, 14,21 GiB) hasta 6,21 bits (Ultra, 26,15 GiB). Incorpora mejoras especificas de correccion multilingue (incluyendo coreano) y de fuga de contexto largo (langleak-fix), ademas de un cabezal de vision de 27 capas, un adaptador de bucle de razonamiento y drafters especulativos MTP y DFlash2. Su relevancia radica en ofrecer una alternativa empaquetada y verificada criptograficamente para despliegue local en GPUs de consumo y estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4, con torre de vision de 27 capas |
| Parametros totales | 20.480.395.008 (metadatos del Hub; el nombre indica 35B-A3B) |
| Parametros activos | 3.000 millones (segun la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compact-v3 (4 bits, 14,21 GiB), Balanced-v3 (16-24 GB VRAM, 23,16 GiB), Ultra (6,21 bits, 26,15 GiB); PLE en Q4 y Q8_0; S8_K y BF16 en Section 1 |
| Idiomas soportados | no disponible (incluye correccion multilingue y coreano segun los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (packs nativos), GGUF (PLE-Q4, PLE-Q8_0), safetensors (adaptador Loop), `.pack` (dflash2), MTP `.strata` |

## Arquitectura y entrenamiento

El modelo es un merge de cinco variantes de la familia Qwen4-35B-A3B: la base Swift de ukisai, la variante Strata de strata-engine, dos LoRA de correccion (langleak-fix de Baguvics y Multilingual-Fix de LPFchan) y el drafter Dflash2 de RadixArk. La arquitectura es MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del nombre del modelo. Los packs `.strata` v3 parchean directamente la Section 1 (layout de 16 KiB, FWHT-128) desde BF16 puro, con 191 pesos del tronco (60 en BF16 para proyecciones ssm_a/ssm_b y 131 en S8_K), redondeados en una sola pasada.

El proceso de cuantizacion incluye verificacion de fidelidad FWHT-128 con coseno minimo de 0,9999836 y validacion SHA-256 de las 6 secciones (0..5) de cada pack. Se incluyen componentes auxiliares: PLE (Per-Layer Embedding) en GGUF Q4 (10,73 GiB) y Q8_0 (20,27 GiB) para RAM del host, un drafter MTP canonico de 357,8 MiB, drafters DFlash2 en Q4_0 y selq4 (212,3 MiB y 386,6 MiB), una torre de vision de 27 capas (851,8 MiB) y un adaptador de bucle de razonamiento (140,5 MiB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision de 27 capas con `qwen3vl_merger`.
- Decodificacion especulativa mediante drafters MTP y DFlash2 (selector-Q4 con taps en capas 19, 23, 27, 31, 35).
- Adaptador de bucle de razonamiento (Loop adapter) para razonamiento iterativo en tiempo de inferencia.
- Correccion multilingue, con enfasis en coreano segun los tags del repositorio.
- Correccion de fuga de contexto largo (langleak-fix).
- Compatibilidad con CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: el pack Compact-v3 (14,21 GiB) cabe en GPUs de 16 GB VRAM y permite ejecutar un modelo MoE de 35B con 3B activos en estaciones de trabajo sin GPU de datacenter.
- Inferencia en estaciones con 24 GB: el pack Balanced-v3 (23,16 GiB) o el Ultra (26,15 GiB) en GPUs de 24-32 GB ofrecen mayor fidelidad de pesos para tareas de razonamiento y generacion de codigo.
- Procesamiento multimodal imagen-texto: la torre de vision de 27 capas permite tareas de descripcion de imagenes, extraccion de informacion de documentos y preguntas visuales.
- Generacion acelerada con decodificacion especulativa: los drafters MTP y DFlash2 reducen la latencia de decodificacion en entornos CUDA, HIP y Metal.
- Aplicaciones multilingues: la correccion Multilingual-Fix v3.2 (rank 37, escala 0,80 sobre lm_head) y langleak-fix estan orientadas a mejorar el rendimiento en coreano y en contextos largos.
- Razonamiento iterativo: el adaptador Loop permite bucles de razonamiento en tiempo de inferencia para problemas complejos de matematicas o planificacion.
- Integracion en pipelines de investigacion: los checksums SHA-256 y la verificacion de fidelidad permiten auditar la integridad de los pesos en entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion: coseno minimo FWHT-128 de 0,9999836 en Section 1, `lm_head` de 0,999422, y validacion SHA-256 de 6/6 secciones en los tres packs. No hay datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento.

## Requisitos de hardware

- VRAM estimada: 8-12 GB para Compact-v3 (14,21 GiB), 16-24 GB para Balanced-v3 (23,16 GiB), 24-32+ GB para Ultra (26,15 GiB).
- RAM del host: 16+ GB para Compact-v3, 32+ GB para Balanced-v3, 48-64+ GB para Ultra; los PLE en GGUF (Q4 10,73 GiB, Q8_0 20,27 GiB) se cargan en RAM del sistema con 0 VRAM.
- GPUs recomendadas: NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL, Apple Silicon Metal.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o superiores con el pack Compact-v3; el Balanced-v3 requiere 24 GB.
- Opciones de despliegue: motor Strata 0.2.35+ (engine 0.1.85+) con componente `q4_lite`; importacion directa de GGUF de 2 shards en Strata 0.2.35+; repositorios hermanos GSQ-RCO-GGUF y Unsloth-UD-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | `.strata`, GGUF |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | no disponible |
| strata-engine/Qwen4-35B-A3B-Strata (base) | 35B / 3B activos | no disponible | no disponible | `.strata` |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | 35B / 3B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo es un merge de cinco fuentes; la calidad final depende de la compatibilidad de los LoRA y los pesos base, y no se han publicado evaluaciones independientes.
- No hay datos de benchmarks que permitan verificar el rendimiento real frente a los modelos base.
- El formato `.strata` v3 es propietario del motor Strata 0.2.35+; requiere el componente `q4_lite` y scripts de preparacion especificos (`qwen4_strata_to_gguf.py`, `iq_pack.py`, `qwen4_strata_pack_fix.py`).
- El ejecutable standalone `strata-q4-lite` esta retirado en todas las plataformas desde Strata 0.2.32-0.2.35.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- Los idiomas soportados no estan listados formalmente; solo se mencionan mejoras multilingues y coreano en los tags.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base pueden tener condiciones adicionales no documentadas en esta ficha.
- El tamano del repositorio (103,9 GB) implica requisitos de almacenamiento considerables para descargar todos los packs y componentes.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Repositorio GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Repositorio GGUF Unsloth-UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base strata-engine: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
