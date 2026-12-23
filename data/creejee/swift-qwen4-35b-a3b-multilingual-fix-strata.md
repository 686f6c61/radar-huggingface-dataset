# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata es un merge de modelos de la familia Qwen4 con arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, empaquetado en el formato nativo `.strata` v3 del motor de inferencia Strata. Lo publica el usuario CreeJee a partir de cinco modelos base: `ukisai/Swift-Qwen4-35B-A3B`, `strata-engine/Qwen4-35B-A3B-Strata`, y tres LoRA de corrección (`Baguvics/...langleak-fix-LoRA`, `LPFchan/...Multilingual-Fix-LoRA` y `RadixArk/...Dflash2`).

El modelo resuelve dos problemas concretos: por un lado, aplica parches de fidelidad multilingüe y de fuga de contexto largo (langleak) sobre el modelo Swift original; por otro, distribuye los pesos en packs cuantizados con precisión variable (Compact-v3 de 14,21 GiB, Balanced-v3 de 23,16 GiB y Ultra de 26,15 GiB) que permiten ejecutar un MoE de 35B en GPUs de consumo de 8 a 24 GB de VRAM, delegando las embeddings por capa (PLE) a RAM del sistema.

La relevancia actual reside en que combina decodificación especulativa (drafters MTP y DFlash2), torre de visión de 27 capas y un adaptador opcional de razonamiento en tiempo de test (`Loop`), todo bajo licencia Apache 2.0 y con verificación SHA-256 por secciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer con capas SSM; empaquetado `.strata` v3 con layout FWHT-128 en Sección 1 |
| Parametros totales | 20.480.395.008 (metadatos del Hub); etiquetado comercial como 35B-A3B |
| Parametros activos | ~3B (según la denominación A3B; no se detalla el reparto exacto por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | S8_K (131 proyecciones/cabeza), BF16 (60 proyecciones `ssm_a`/`ssm_b`), Q4S v6, Q4_0, Q8_0 (PLE), selector-Q4 (DFlash2) |
| Idiomas soportados | no disponibles (incluye parche Multilingual-Fix v3.2 y tag `korean`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (Compact-v3, Balanced-v3, Ultra), GGUF (PLE-Q4, PLE-Q8_0, mmproj de visión), `.pack` (DFlash2), safetensors (adaptador Loop) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE con proyecciones SSM (`ssm_a`, `ssm_b`) y atención estándar, sobre la que se aplica un merge de cinco fuentes: el modelo Swift destilado de UkisAI, el pack Strata QAT original, dos LoRA de corrección (langleak-fix con `scale=1.0` sobre 190 pesos del tronco, y Multilingual-Fix v3.2 con `rank=37` y `scale=0.80` sobre `lm_head`), y el drafter DFlash2. El parcheo se realiza en la Sección 1 (16 KiB, layout `0x20`, FWHT-128) desde BF16 puro, con redondeo de una sola pasada a S8_K y BF16.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documentan innovaciones de inferencia: decodificación especulativa con dos drafters alternativos (MTP canónico `1207` de 357,8 MiB y DFlash2 `DF2P` con taps de bloque en las capas 19, 23, 27, 31 y 35), embeddings por capa (PLE) descargables a RAM del sistema, y un adaptador de bucle de razonamiento en tiempo de test (`Loop`, 140,5 MiB). La verificación de fidelidad reporta coseno mínimo de 0,9999836 en las proyecciones S8_K y 0,999422 en `lm_head`, con validación SHA-256 de las 6 secciones en los tres packs.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de bucle de razonamiento opcional (`--loop-adapter`).
- Capacidades multimodales de imagen a texto mediante la torre de visión de 27 capas (`Qwen4-35B-A3B-Vision.strata`, convertible a `mmproj` GGUF de 334 tensores).
- Decodificación especulativa para acelerar la generación (MTP y DFlash2).
- Soporte multilingüe reforzado mediante el parche Multilingual-Fix v3.2; el tag `korean` sugiere cobertura específica de coreano, aunque no se detallan los idiomas.
- Corrección de fuga de contexto largo (langleak-fix).
- Ejecución en múltiples backends: NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente multimodal en local: desplegando el pack Compact-v3 (14,21 GiB) junto con `Qwen4-35B-A3B-Vision.strata` en una GPU de 16 GB, el modelo puede responder preguntas sobre imágenes en entornos sin conexión, útil para análisis de documentos escaneados o soporte técnico con capturas.
- Atención al cliente multilingüe: el parche Multilingual-Fix y el tag `korean` permiten atender conversaciones en varios idiomas; con el pack Balanced-v3 (23,16 GiB) en una RTX 4090 de 24 GB se obtiene un equilibrio entre precisión y huella de memoria.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse mediante el motor Strata en flujos de revisión automática, aprovechando la decodificación especulativa MTP para reducir la latencia en generaciones largas de código.
- Razonamiento con bucle de test-time: activando el adaptador `Loop` (140,5 MiB) se pueden resolver problemas matemáticos o de planificación que requieren varios pasos de verificación interna antes de emitir la respuesta final.
- Despliegue en hardware de consumo: con el pack Compact-v3 en 8-12 GB de VRAM más 16 GB de RAM del sistema (donde residen las PLE en Q4), es viable ejecutar el modelo en GPUs como la RTX 4060 Ti o la RTX 4070, ampliando el acceso a un MoE de 35B.
- Servidor de inferencia en Apple Silicon: el soporte Metal del motor Strata permite ejecutar el pack Balanced-v3 en Macs con memoria unificada de 32 GB o más, útil para desarrollo y prototipado sin GPU dedicada.
- Evaluación de precisión en investigación: el pack Ultra de 6,21 bits (26,15 GiB) ofrece una versión de alta fidelidad para comparar el impacto de la cuantización en tareas de razonamiento y visión frente a los packs Compact y Balanced.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8-12 GB con Compact-v3 (14,21 GiB), 16-24 GB con Balanced-v3 (23,16 GiB), 24-32 GB con Ultra (26,15 GiB). Las PLE se cargan en RAM del sistema (Q4: 10,73 GiB; Q8_0: 20,27 GiB) y no consumen VRAM.
- RAM del sistema recomendada: 16 GB o más con Compact-v3, 32 GB o más con Balanced-v3, 48-64 GB o más con Ultra.
- GPUs recomendadas: NVIDIA A100/H100 para producción de alto rendimiento; RTX 4090 (24 GB) para Balanced-v3 o Ultra; RTX 4060 Ti/4070 (8-16 GB) para Compact-v3; AMD RDNA2/3/3.5/4, Strix Halo y Radeon 890M mediante HIP; Intel Arc mediante SYCL; Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, con Compact-v3 en GPUs de 8-12 GB y Balanced-v3 en GPUs de 16-24 GB.
- Opciones de despliegue: motor Strata 0.2.35+ (engine 0.1.85+), con preparación local Q4S v6; importación directa de GGUF de 2 shards en Strata 0.2.35+ desde los repos hermanos `GSQ-RCO-GGUF` o `Unsloth-UD-GGUF`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa con MTP o DFlash2 está orientada a reducir la latencia de decode, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata (este) | 20,48B totales / ~3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, formato `.strata` v3 y GGUF |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| strata-engine/Qwen4-35B-A3B-Strata | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF de 2 shards) |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF de 2 shards) |

Los modelos comparables son las fuentes del merge y los repositorios GGUF hermanos del mismo autor; no se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, código o visión no está verificado de forma independiente.
- La longitud de contexto no está documentada; el parche langleak-fix sugiere que existían fugas en contextos largos, pero no se especifica la ventana soportada.
- Los idiomas soportados no están listados; el tag `korean` y el parche Multilingual-Fix indican cobertura parcial, pero no se garantiza un rendimiento homogéneo en castellano u otros idiomas.
- El modelo depende del motor Strata 0.2.35+ (engine 0.1.85+); el ejecutable `strata-q4-lite` está retirado y la preparación Q4S v6 requiere varios scripts (`qwen4_strata_to_gguf.py`, `iq_pack.py`, `qwen4_strata_pack_fix.py`, entre otros), lo que añade complejidad operativa.
- La cuantización S8_K y los packs Compact/Balanced introducen pérdida de precisión respecto a BF16; el coseno mínimo reportado (0,9999836) es sobre las proyecciones parcheadas, no sobre la salida final del modelo.
- El adaptador `Loop` emite advertencias al usarse con `--model-path`, según la documentación del autor.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y los términos de los modelos base del merge deben verificarse individualmente.
- Riesgo de alucinación no cuantificado; al no haber evaluación publicada, no se puede estimar su tasa en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Repo GGUF hermano (GSQ-RCO): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Repo GGUF hermano (Unsloth-UD): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
