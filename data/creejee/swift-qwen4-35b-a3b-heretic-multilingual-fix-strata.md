# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata

## Resumen
Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata es un paquete de pesos en formato Strata `v3` para el motor `strata` (versiones `0.2.32`–`0.2.35`), derivado de una fusión de seis modelos base de la familia Qwen4-35B-A3B: la arquitectura original `ukisai/Swift-Qwen4-35B-A3B`, la variante abliterada `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, el paquete QAT `strata-engine/Qwen4-35B-A3B-Strata`, dos LoRA de corrección (`Baguvics/...-langleak-fix-LoRA` y `LPFchan/...-Multilingual-Fix-LoRA`) y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`. Lo publica el usuario `CreeJee` y se distribuye bajo licencia Apache 2.0.

El modelo es una mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y 3.000 millones activos por token, con capacidades de visión (`image-text-to-text`), pensamiento multimodal y decodificación especulativa mediante Multi-Token Prediction (MTP). Su rasgo más distintivo es que combina ajustes multilingües (incluido un parche específico para coreano y corrección de fuga de idioma) con una ortogonalización de la dirección de rechazo (`Heretic v3`) que elimina o reduce sustancialmente las negativas de seguridad incorporadas: 44 tensores de proyección BF16 de las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados.

La relevancia práctica es doble. Por un lado, ofrece tres paquetes cuantizados (Compact-v3, Balanced-v3 y Ultra) que van desde 14,21 GiB hasta 26,15 GiB en disco y permiten ejecutarlo desde una GPU de 8–12 GB hasta un entorno de 24–32 GB de VRAM. Por otro lado, al estar integrado en el motor `strata` con importación directa de GGUF y soporte nativo de MTP y visión, se convierte en una alternativa lista para producción local sobre CUDA, HIP, SYCL y Metal, siempre con las cautelas propias de un modelo sin refusals.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con Per-Layer Embedding (PLE) y Multi-Token Prediction (MTP); soporte de visión |
| Parametros totales | 35B nominales (20.480.395.008 parametros de pesos reportados por el Hub) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata v3 nativo: Compact-v3 (~Q4), Balanced-v3 (~6 bit), Ultra (6,21 bit); PLE en Q4 y Q8_0; importacion GGUF heredada |
| Idiomas soportados | no disponibles en metadatos; el nombre e informacion de la model card indican soporte multilingue con correccion especifica para coreano y parche de fuga de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (Q4S v6/`q4_lite`), GGUF (PLE-Q4, PLE-Q8_0, importacion de 2 shards), `.pack` DFlash2, `Qwen4-35B-A3B-MTP.strata` |

## Arquitectura y entrenamiento
El modelo es un transformer MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token, al que se le añaden dos componentes específicos del ecosistema Strata: Per-Layer Embedding (PLE), que mantiene las tablas de embedding por capa en RAM del host (variantes Q4 de 10,73 GiB y Q8_0 de 20,27 GiB, sin consumo de VRAM), y Multi-Token Prediction (MTP) para decodificación especulativa de tipo drafter (`Qwen4-35B-A3B-MTP.strata`, 357,8 MiB), más soporte de visión empaquetado como GGUF. La ficha menciona también un componente `dflash2` para aceleración de decodificación.

El entrenamiento no es de un solo origen: resulta de una fusión (merge) en precisión FP32 a partir de pesos BF16 puros que integra `Swift-Qwen4-35B-A3B` como base, la ortogonalización Heretic v3 de la dirección de rechazo (44 tensores de proyección BF16, capas 18..39, sin modificar los 40 expertos enrutados), el `langleak-fix` de Baguvics (escala 1,0) y el `Multilingual-Fix v3.2` de LPFchan (rango 37, escala 0,80, aplicado a `lm_head`). Los paquetes Strata v3 se presentan como QAT (quantization-aware training) y, según la model card, funcionan nativamente en el motor principal `strata` tras una preparación local de Q4S v6; el antiguo ejecutable `strata-q4-lite` queda retirado desde `v0.2.32`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento multi-paso, con decodificación especulativa mediante MTP y `dflash2`.
- Procesamiento de imagen y texto (`image-text-to-text`, con el módulo de visión empaquetado).
- Código y matemáticas: capacidades estándar atribuidas a la familia Qwen4-35B-A3B (no hay benchmarks específicos en la información disponible).
- Soporte multilingüe reforzado mediante los parches `Multilingual-Fix` y `langleak-fix`, con atención especial al coreano.
- Comportamiento sin negativas de seguridad incorporadas: ortogonalización `Heretic v3` que reduce o elimina los refusals por defecto.
- Importación directa de GGUF de dos shards en Strata `0.2.35+`, lo que permite usar los expertos MoE destilados originales de Swift si se prefiere.
- Compatible con NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- Etiquetas think: la model card no menciona explícitamente un modo de pensamiento con literales; la presencia de `vision` y `mtp` sugiere un estilo de respuesta tipo Qwen multimodal.

## Casos de uso
- Asistente técnico local multilingüe: el modelo está pensado para conversaciones en varios idiomas con corrección de fuga de idioma (`langleak-fix`) y parche multilingüe específico, lo que resulta adecuado para soporte en coreano y en otros idiomas con cambios de idioma frecuentes.
- Generación de código con MoE eficiente: al activar solo 3B de los 35B por token, puede servir en pipelines de desarrollo local (autocompletado, refactorización, generación de tests) donde el coste por token y la latencia importan más que un modelo denso de 35B.
- Análisis de imágenes en producción local: el pipeline `image-text-to-text` con módulo de visión permite hacer OCR ligero, descripción de capturas, inspección de pantallazos o clasificación visual sin depender de APIs en la nube.
- Investigación sobre alineación y seguridad: la variante Heretic v3 permite estudiar el comportamiento de un modelo sin refusals frente a su original, lo que la model card señala como uso principal (research, alignment evaluation).
- Escritura creativa y generación de contenido controlado: con los refusals reducidos, es adecuado para redacción literaria o escenarios de ficción donde un modelo con guardarraíles fuertes se bloquea con frecuencia.
- Despliegue en estaciones de trabajo modestas: el paquete Compact-v3 (14,21 GiB) cabe en GPUs de 8–12 GB de VRAM o en Apple Silicon con 16 GB+ de RAM unificada, y el PLE-Q4 de 10,73 GiB permite colocar las tablas de embedding en RAM del host y dejar toda la VRAM para la parte compute.
- Evaluación de decodificación especulativa: la combinación de MTP (`Qwen4-35B-A3B-MTP.strata`) y `dflash2` es una plataforma para medir ganancias de throughput en memoria local sin cambiar la arquitectura base.
- Traducción o asistentes multilingües en entornos sin conexión: al ejecutarse con el motor Strata via CUDA, HIP, SYCL o Metal, se puede desplegar en entornos air-gapped.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Compact-v3 (`.strata`, 14,21 GiB): 8–12 GB de VRAM y 16+ GB de RAM; cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 o Apple Silicon de 16–24 GB unificados.
- Balanced-v3 (`.strata`, 23,16 GiB): 16–24 GB de VRAM y 32+ GB de RAM; apto para RTX 3090, RTX 4090, RTX 4080 Super o A6000.
- Ultra 6,21-bit (`.strata`, 26,15 GiB): 24–32+ GB de VRAM y 48–64+ GB de RAM; recomendado para A100 40/80 GB, H100, L40S o configuraciones multi-GPU.
- PLE-Q4 (GGUF, 10,73 GiB) y PLE-Q8_0 (GGUF, 20,27 GiB): alojar en RAM del sistema (0 VRAM), lo que reduce el presupuesto de GPU para el resto de la red.
- MTP (`Qwen4-35B-A3B-MTP.strata`, 357,8 MiB): opcional, pero recomendado para acelerar la decodificación.
- Motores y plataformas: `strata` (principal, soporta Q4S v6 nativo mediante scripts `qwen4_strata_to_gguf.py`, `iq_pack.py --compat-bf16`, `qwen4_strata_pack_fix.py --q4s --strata`, `write_main_profile` y `qwen4_mtp_strata_rt.py` / `qwen4_vision_strata_to_gguf.py`); importación directa de GGUF de dos shards en Strata `0.2.35+`; ecosistema GGUF (llama.cpp y compatibles) mediante los repos hermanos de CreeJee.
- Backends de aceleración: NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal (`pack_fix` layout y `qwen4_mtp_strata_to_gguf.py`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata (objeto) | 35B MoE / 3B activos | no disponible | sin benchmarks publicados en la informacion disponible | Apache 2.0 | Hugging Face (`CreeJee/...-Strata`), 14.696 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B MoE / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (base) | 35B MoE / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata (base) | 35B MoE / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | 35B MoE / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Repos hermanos CreeJee (GGUF, Basalt, oMLX, Radiance) | mismos pesos en otros formatos | no disponible | sin benchmarks publicados en la informacion disponible | Apache 2.0 | Hugging Face (enlazados desde la model card) |

## Limitaciones y advertencias
- Modelo abliterado: la ortogonalización Heretic v3 reduce o elimina los refusals de seguridad; puede producir contenido sensible y no debe usarse sin supervisión en productos orientados a usuario final sin un sistema de filtrado externo.
- Uso recomendado y bajo responsabilidad del usuario: la model card lo enmarca como material para investigación, evaluación de alineación, escritura creativa y experimentación local, distribuido "AS IS" bajo Apache 2.0.
- Riesgo de alucinación: no se han publicado benchmarks en la información disponible que permitan acotar la fiabilidad factual o de código.
- Idiomas y sesgos: los idiomas soportados no se detallan en los metadatos; el ajuste multilingüe se centra en coreano y en la corrección de fugas de idioma. El comportamiento fuera de esas lenguas no está documentado y el sesgo de los datos de entrenamiento originales no se ha medido.
- Longitud de contexto: no disponible; no conviene asumir ventanas muy largas sin verificar en la práctica.
- Dependencia del motor `strata`: los paquetes `.strata` v3 requieren el motor y scripts concretos indicados en la model card. El antiguo ejecutable `strata-q4-lite` está retirado, por lo que las instalaciones anteriores deben migrar a `0.2.32`–`0.2.35`.
- Tamaño del repositorio: 103,6 GB; conviene descargar solo los paquetes concretos (Compact, Balanced, Ultra y, si procede, PLE y MTP) para evitar un clon completo.
- Verificación de integridad: el repo incluye `SHA256SUMS.txt`; el uso de cualquiera de los paquetes debería validarse contra ese archivo.
- No es un modelo de referencia para evaluación comparativa: no hay puntuaciones oficiales de MMLU, HumanEval, GSM8K ni de visión que permitan confrontarlo con otros modelos de la misma categoría.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base (uncensored): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Base LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repo hermano GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Repo hermano Heretic-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-GGUF
- Repo hermano Heretic-Cyber-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Repo hermano Multilingual-Fix-GSQ-RCO-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Repo hermano Multilingual-Fix-Unsloth-UD-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Repo hermano Strata (Std/Heretic/Cyber): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Repo hermano Basalt (Std/Heretic/Cyber): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Repo hermano AMD ROCm (Radiance): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Repo hermano Apple Silicon (oMLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/creejee
