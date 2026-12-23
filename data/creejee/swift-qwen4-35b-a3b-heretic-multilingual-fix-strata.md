# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata es un merge de multiples derivados del modelo Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. Combina el modelo base `ukisai/Swift-Qwen4-35B-A3B` con las variantes `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, `strata-engine/Qwen4-35B-A3B-Strata` y `RadixArk/Qwen4-35B-A3B-Dflash2`, ademas de dos LoRA de correccion: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`.

El modelo emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la convencion de nomenclatura "A3B". El merge se realiza en una unica pasada en FP32 a partir de BF16 puro, con el objetivo de eliminar o reducir los rechazos de seguridad integrados (abliteracion) y corregir problemas de fuga entre idiomas (langleak) y de multilingue.

Es relevante porque distribuye pesos en formato propietario `.strata` (v3) con cuantizacion QAT (Quantization-Aware Training), acompanados de packs GGUF auxiliares, un drafter MTP, un modulo de vision y adaptadores de bucle de razonamiento, todo bajo licencia Apache 2.0. El repositorio ocupa 103,9 GB y acumula 6.087 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con atencion por capas y modulo de vision; nomenclatura Qwen4 |
| Parametros totales | 20.480.395.008 (~20,5 B segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (Compact-v3, Balanced-v3), ~6,21 bits (Ultra), Q4_0 (dflash2), Q8_0 (PLE), S8_K, FWHT-128 |
| Idiomas soportados | no disponibles (etiqueta "multilingual-fix" y "korean" en tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (v3), GGUF (PLE-Q4, PLE-Q8_0), safetensors (adaptador Loop), `.pack` (dflash2) |

## Arquitectura y entrenamiento

El modelo es un merge de seis componentes: el base `ukisai/Swift-Qwen4-35B-A3B`, la variante abliterada `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, el motor `strata-engine/Qwen4-35B-A3B-Strata`, el drafter `RadixArk/Qwen4-35B-A3B-Dflash2` y dos LoRA de correccion (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` con `scale=1.0` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` con `rank=37, scale=0.80` aplicada sobre `lm_head`). El merge se ejecuta en una sola pasada en FP32 desde BF16 puro.

La componente "Heretic v3" aplica ortogonalizacion de rechazos sobre 44 tensores de proyeccion BF16 en las capas 18 a 39, sin modificar ninguno de los 40 expertos enrutados (`0/40`). El modelo incluye un drafter MTP (Multi-Token Prediction) canonico `1207` (`e45bb952`), un selector DFlash2 `DF2P` con taps de bloque en las capas 19, 23, 27, 31 y 35, un tower de vision de 27 capas (`qwen3vl_merger`, convertible a `mmproj` GGUF de 334 tensores) y un adaptador opcional de bucle de razonamiento en tiempo de inferencia (`Loop.safetensors`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en los modelos base.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) mediante el tower de vision de 27 capas.
- Decodificacion especulativa mediante drafter MTP (`Qwen4-35B-A3B-MTP.strata`) y DFlash2 (`dflash2/*.pack`).
- Modo de razonamiento con bucle de test-time (`Loop.safetensors`, activable con `--loop-adapter`).
- Soporte multilingue con correccion especifica de fuga entre idiomas (langleak-fix) y multilingue (Multilingual-Fix v3.2); se menciona coreano en los tags.
- Cuantizacion QAT nativa con geometria `q4_lite` y verificacion FWHT-128 `S8_K`.
- Compatibilidad con multiples backends: NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- **Investigacion de alineacion y seguridad**: el modelo esta disenado para evaluar comportamientos sin rechazos integrados, lo que permite estudiar sesgos y respuestas en entornos controlados de investigacion.
- **Escritura creativa sin restricciones**: la abliteracion reduce los rechazos integrados, lo que resulta util para generacion literaria que requiera explorar temas sensibles bajo responsabilidad del usuario.
- **Inferencia multimodal local**: el tower de vision de 27 capas permite procesar imagenes junto con texto en equipos de consumo (8-12 GB VRAM con el pack Compact-v3).
- **Despliegue en hardware heterogeneo**: la compatibilidad con CUDA, HIP, SYCL y Metal permite ejecutar el modelo en GPUs NVIDIA, AMD, Intel Arc y Apple Silicon, lo que facilita entornos de desarrollo diversos.
- **Generacion acelerada con decodificacion especulativa**: el drafter MTP y DFlash2 reducen la latencia de decodificacion en aplicaciones interactivas.
- **Procesamiento multilingue con correccion de fuga**: las LoRA de correccion langleak y multilingue mejoran la coherencia entre idiomas en tareas de traduccion o generacion multilingue.
- **Razonamiento extendido con bucle de test-time**: el adaptador Loop permite iterar el razonamiento en tareas complejas de matematicas o logica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: 8-12 GB con el pack Compact-v3 (14,21 GiB), 16-24 GB con Balanced-v3 (23,16 GiB), 24-32+ GB con Ultra (26,15 GiB).
- **RAM del sistema**: 16+ GB para Compact-v3, 32+ GB para Balanced-v3, 48-64+ GB para Ultra.
- **Per-Layer Embedding (PLE)**: `PLE-Q4.gguf` (10,73 GiB) y `PLE-Q8_0.gguf` (20,27 GiB) se cargan en RAM del sistema sin consumir VRAM.
- **GPUs recomendadas**: no se especifican modelos concretos, pero se menciona compatibilidad con NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- **Opciones de despliegue**: motor `strata` nativo (v0.2.35+), importacion directa de GGUF de 2 shards en Strata 0.2.35+, y el repositorio hermano `Heretic-Multilingual-Fix-GGUF`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata | ~20,5 B (metadatos) | no disponible | Apache 2.0 | Hugging Face (Strata v3, GGUF) |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | no disponible | no disponible | no disponible | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Contenido sin filtros**: el modelo aplica abliteracion (ortogonalizacion de rechazos) que reduce o elimina los rechazos de seguridad integrados; el autor lo distribuye estrictamente "AS IS" para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada.
- **Responsabilidad del usuario**: el usuario asume toda la responsabilidad sobre las salidas generadas.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad factual; al ser un merge de multiples derivados, el riesgo de alucinacion no esta caracterizado.
- **Idiomas**: la lista de idiomas soportados no esta disponible; aunque se menciona coreano y correccion multilingue, no hay cobertura documentada.
- **Contexto**: la longitud de contexto no esta disponible, lo que limita la planificacion de despliegues con ventanas largas.
- **Formato propietario**: los pesos principales usan el formato `.strata` v3, que requiere el motor Strata 0.2.35+ y un proceso de preparacion local (`qwen4_strata_to_gguf.py`, `iq_pack.py`, etc.) para su uso; no es un formato estandar de la comunidad.
- **Verificacion de integridad**: el repositorio incluye `SHA256SUMS.txt` con checksums de todos los packs; se recomienda verificarlos antes de su uso.
- **Licencia**: Apache 2.0 permite uso comercial, pero las implicaciones de la abliteracion en entornos productivos deben evaluarse por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Repositorio GGUF hermano: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Motor Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
