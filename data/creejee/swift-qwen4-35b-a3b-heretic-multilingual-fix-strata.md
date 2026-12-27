# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata

## Resumen
Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata es un paquete de pesos en formato nativo `.strata` (v3) publicado por CreeJee, derivado de una cadena de merges sobre la familia Qwen4-35B-A3B de arquitectura MoE (35.000 millones de parametros totales, 3.000 millones activos segun la nomenclatura del modelo). El modelo combina varias fuentes: la base `ukisai/Swift-Qwen4-35B-A3B`, la variante sin censura `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, el motor `strata-engine/Qwen4-35B-A3B-Strata`, los LoRA de correccion `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`.

El objetivo del modelo es ofrecer una variante multimodal (image-text-to-text) con capacidades de razonamiento y decodificacion especulativa, con menor tasa de rechazos de seguridad ("abliterated" / "heretic") y correcciones de fuga multilingue y de longitud de contexto. Se distribuye en tres packs `.strata` de distinta precision (Compact-v3, Balanced-v3 y Ultra de 6,21 bits) junto con embeddings por capa (`PLE-Q4.gguf`, `PLE-Q8_0.gguf`), drafter MTP, drafter DFlash2, torre de vision y un adaptador de bucle de razonamiento.

Es relevante ahora porque el ecosistema Strata `0.2.35+` ha retirado el ejecutable independiente `strata-q4-lite` y permite ejecutar estos packs v3 directamente sobre el motor principal, con soporte para CUDA, HIP, SYCL y Metal, lo que reduce la friccion de despliegue en hardware heterogeneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4-35B-A3B), con torre de vision de 27 capas y drafter MTP |
| Parametros totales | 20.480.395.008 segun metadatos del Hub (nomenclatura comercial 35B) |
| Parametros activos | 3.000.000.000 segun nomenclatura A3B (no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Packs `.strata` v3 (Compact-v3, Balanced-v3, Ultra 6,21-bit), `S8_K` con FWHT-128, `Q4_0`, `selq4`, `q4_lite`; embeddings `PLE-Q4` y `PLE-Q8_0` |
| Idiomas soportados | no disponible (incluye modulos de correccion multilingue y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3, GGUF (`PLE-Q4`, `PLE-Q8_0`), safetensors (adaptador Loop), `.pack` (DFlash2), `mmproj` GGUF (vision) |

## Arquitectura y entrenamiento
El modelo es un merge de multiples contribuciones: la arquitectura base MoE de Qwen4-35B-A3B, la variante `Uncensored-Heretic` que ortogonaliza 44 tensores de proyeccion BF16 en las capas 18 a 39 (sin modificar los 40 expertos enrutados), y dos LoRA de correccion (`langleak-fix` con escala 1.0 y `Multilingual-Fix v3.2` con rango 37, escala 0.80 aplicada a `lm_head`). El merge se realiza en una sola pasada en FP32 a partir de BF16 puro.

Los packs `.strata` v3 emplean cuantizacion QAT con `S8_K` y transformada FWHT-128, verificada mediante coseno antes de la escritura (rango 0,997063 a 0,999425 en el pack Compact-v3) y validacion SHA-256 de las 6 secciones. El repo incluye un drafter MTP canonico de diciembre (`e45bb952`, 357,8 MiB) y dos drafters DFlash2 (`DF2P` `selq4` y `Q4_0`) con taps de bloque en las capas 19, 23, 27, 31 y 35, que habilitan decodificacion especulativa en CUDA, HIP y Metal.

## Capacidades
- Generacion de texto multimodal: pipeline `image-text-to-text` con torre de vision de 27 capas (`qwen3vl_merger`, convertible a `mmproj` GGUF de 334 tensores).
- Razonamiento multi-paso mediante adaptador de bucle test-time (`Qwen4-35B-A3B-Loop.safetensors`).
- Decodificacion especulativa acelerada con drafters MTP y DFlash2.
- Capacidades multilingues mejoradas respecto a la base, con correccion especifica para coreano.
- Reduccion de rechazos de seguridad ("abliterated" / "heretic") orientada a investigacion y escritura creativa.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion.
- Soporte de agentes: no disponible explicitamente en la informacion.

## Casos de uso
- Evaluacion de alineacion y seguridad: el modelo permite estudiar el efecto de la ortogonalizacion de rechazos en 44 tensores de proyeccion, comparando comportamiento con y sin los LoRA de correccion en un entorno controlado.
- Escritura creativa sin restricciones: la variante Heretic reduce rechazos, lo que resulta util para narrativa, guiones y generacion de dialogos en entornos de investigacion local.
- Procesamiento de imagenes y texto: la torre de vision de 27 capas permite tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados y VQA basica.
- Despliegue en estaciones de trabajo modestas: el pack Compact-v3 (14,21 GiB) cabe en GPUs de 8-12 GB de VRAM con 16 GB de RAM, adecuado para prototipado en equipos de desarrollo.
- Investigacion multilingue: los modulos `Multilingual-Fix` y `langleak-fix` estan orientados a corregir fugas de idioma y problemas de contexto largo, utiles para evaluar modelos en coreano y otros idiomas.
- Aceleracion de inferencia con decodificacion especulativa: los drafters MTP y DFlash2 permiten reducir latencia en generacion autoregresiva sobre CUDA, HIP o Metal.
- Razonamiento iterativo: el adaptador Loop permite experimentar con bucles de razonamiento test-time en tareas de matematicas o logica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de fidelidad son las metricas de coseno pre-escritura (0,997063 a 0,999425) y la validacion SHA-256 de las 6 secciones de los packs.

## Requisitos de hardware
- VRAM estimada para inferencia: 8-12 GB con el pack Compact-v3 (14,21 GiB); 16-24 GB con Balanced-v3 (23,16 GiB); 24-32+ GB con Ultra (26,15 GiB).
- RAM del sistema: 16+ GB con Compact, 32+ GB con Balanced, 48-64+ GB con Ultra; los embeddings PLE ocupan 10,73 GiB (Q4) o 20,27 GiB (Q8_0) en RAM del host sin usar VRAM.
- GPU recomendadas: NVIDIA con CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- Cabe en GPU de consumo: si, con el pack Compact-v3 en GPUs de 8-12 GB (por ejemplo RTX 3060 12 GB o RTX 4070); Balanced-v3 en GPUs de 16-24 GB (RTX 4080/4090); Ultra en GPUs de 24-32 GB o superiores.
- Opciones de despliegue: motor Strata `0.2.35+` (nativo para packs v3), con scripts `qwen4_strata_to_gguf.py`, `iq_pack.py --compat-bf16`, `qwen4_strata_pack_fix.py --q4s --strata`, `qwen4_mtp_strata_rt.py` y `qwen4_vision_strata_to_gguf.py`; importacion directa de GGUF de 2 shards mediante el repo hermano `Heretic-Multilingual-Fix-GGUF`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata | 20,48 B (metadatos) | no disponible | Apache 2.0 | Hugging Face, formato `.strata` v3 |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B-A3B (nomenclatura) | no disponible | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B-A3B | no disponible | no disponible | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata | 35B-A3B | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Modelo "abliterated" / "heretic": los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados, lo que implica riesgo de generar contenido inapropiado o danino; se distribuye estrictamente "AS IS" para investigacion y experimentacion controlada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al tratarse de un merge de multiples fuentes, el comportamiento puede degradarse respecto a la base.
- Longitud de contexto no documentada, lo que impide garantizar el rendimiento en tareas de contexto largo pese a las correcciones `langleak-fix`.
- Idiomas soportados no especificados; las mejoras multilingues se limitan a lo declarado por los LoRA de correccion.
- Dependencia del ecosistema Strata: los packs `.strata` v3 requieren el motor `0.2.35+` y una preparacion local de `Q4S v6` para su ejecucion; la importacion directa de GGUF exige el repo hermano.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara que los usuarios asumen toda la responsabilidad sobre las salidas.
- El numero de parametros en metadatos (20,48 B) no coincide con la nomenclatura comercial (35B), lo que puede inducir a error en estimaciones de memoria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Repo hermano GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante sin censura: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Motor Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
