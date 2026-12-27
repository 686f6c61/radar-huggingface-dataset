# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata es un paquete de pesos en formato nativo `.strata` (versión v3) derivado por fusión de varios modelos y adaptadores basados en la familia Qwen4-35B-A3B, una arquitectura MoE con capacidades multimodales (image-text-to-text). Lo publica el usuario CreeJee en Hugging Face y se distribuye bajo licencia Apache 2.0. El repositorio integra cinco modelos base: Swift-Qwen4-35B-A3B, Qwen4-35B-A3B-Strata, dos LoRA de corrección (langleak-fix y Multilingual-Fix) y un drafter Dflash2.

El modelo está pensado para ejecutarse en el motor Strata 0.2.35+ (componente `strata-q4-lite`, engine 0.1.85+), con soporte para CUDA 12/13, AMD HIP, Intel Arc SYCL y Apple Silicon Metal. El repositorio ofrece tres variantes de pack (Compact-v3, Balanced-v3 y Ultra) con distintos niveles de precisión y requisitos de memoria, además de companions opcionales para embeddings por capa (PLE), drafter MTP, drafting especulativo DFlash2, torre de visión y un adaptador de bucle de razonamiento.

Su relevancia radica en que empaqueta un modelo MoE multimodal de gran tamaño en formatos cuantizados verificados con checksums SHA-256 por sección, permitiendo su despliegue en GPUs de consumo y workstations con 8-32 GB de VRAM, algo poco habitual en modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con torre de visión y proyecciones SSM; etiquetas del repo indican `moe`, `vision`, `mtp` |
| Parametros totales | 20.480.395.008 (según metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | S8_K (131 proyecciones/cabeza), BF16 (60 proyecciones `ssm_a`/`ssm_b`), Q4S v6, Q4_0, Q8_0, Ultra 6.21-bit |
| Idiomas soportados | no disponible (etiqueta `korean` y `multilingual-fix` presentes, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (nativo), GGUF (PLE-Q4, PLE-Q8_0, mmproj), `.pack` (DFlash2), `.safetensors` (Loop adapter) |

## Arquitectura y entrenamiento

El modelo es una fusión (merge) de cinco componentes base: `ukisai/Swift-Qwen4-35B-A3B`, `strata-engine/Qwen4-35B-A3B-Strata`, `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`, `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` y `RadixArk/Qwen4-35B-A3B-Dflash2`. La arquitectura subyacente es un transformer MoE con capacidades multimodales (pipeline `image-text-to-text`) e incluye proyecciones SSM (`ssm_a`, `ssm_b`) y un módulo MTP (Multi-Token Prediction) para decodificación especulativa. El parcheo se realiza en Section 1 con layout de 16 KiB (`0x20`) y transformada FWHT-128, redondeando a S8_K y BF16 en una sola pasada.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el proceso original. Las innovaciones técnicas destacables documentadas son: la cuantización QAT con verificación de fidelidad coseno (mínimo 0.9999836 en Section 1, 0.999422 en `lm_head`), el uso de Per-Layer Embedding (PLE) en Q4 y Q8_0 como lookup en RAM del sistema, la decodificación especulativa mediante DFlash2 (`DF2P` selector-Q4 con taps de bloque en las capas 19, 23, 27, 31 y 35) y un adaptador opcional de bucle de razonamiento en tiempo de test.

## Capacidades

- Generación de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento multimodal image-text-to-text mediante la torre de visión de 27 capas (`qwen3vl_merger`, convertible a mmproj GGUF de 334 tensores).
- Decodificación especulativa con MTP (drafter `1207`) y DFlash2 para acelerar la generación.
- Razonamiento iterativo opcional mediante el adaptador Loop (`--loop-adapter`).
- Capacidades multilingües reforzadas por el adaptador Multilingual-Fix v3.2 (rank 37, scale 0.80, aplicado a `lm_head`) y la etiqueta `korean`.
- Soporte de cuantización mixta S8_K/BF16 con fidelidad verificada por SHA-256 por sección.
- No se documenta explícitamente tool calling, function calling ni soporte de agentes en la información disponible.

## Casos de uso

- Asistente multimodal en local: el modelo procesa entradas de imagen y texto, permitiendo construir un asistente que responde preguntas sobre capturas, diagramas o documentos escaneados sin depender de APIs externas, dado que la torre de visión se distribuye como companion opcional de 851.8 MiB.
- Despliegue en estaciones de trabajo con VRAM limitada: la variante Compact-v3 (14.21 GiB) cabe en GPUs de 8-12 GB de VRAM con 16+ GB de RAM del sistema, lo que permite servir el modelo en equipos consumer de gama alta.
- Servicio de inferencia en producción con cuantización de alta precisión: la variante Ultra (26.15 GiB, 6.21 bits) ofrece mayor fidelidad para tareas sensibles a la precisión numérica en GPUs de 24-32 GB (RTX 4090, A6000, H100).
- Aceleración de latencia mediante decodificación especulativa: el drafter DFlash2 (`--drafting dflash2`) y el MTP reducen el coste por token en escenarios de generación larga, útil en chatbots de atención al cliente con respuestas extensas.
- Razonamiento multi-paso con bucle de test-time: el adaptador Loop permite iterar sobre la respuesta para tareas de razonamiento complejo o verificación de código, activable mediante `--loop-adapter`.
- Integración en pipelines con verificación de integridad: los checksums SHA-256 de seis secciones y del fichero completo permiten validar la integridad de los pesos antes de cargarlos en entornos de producción o CI.
- Experimentación con cuantización QAT: el repositorio documenta el flujo de preparación `Q4S v6` (`qwen4_strata_to_gguf.py`, `iq_pack.py --compat-bf16`, `write_main_profile`), útil para investigadores que quieran reproducir o adaptar el pipeline de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento documentado es la fidelidad coseno de la cuantización en Section 1 (mínimo 0.9999836) y en `lm_head` (0.999422), junto con la validación SHA-256 de las seis secciones (6/6 PASS) para Compact-v3, Balanced-v3 y Ultra.

## Requisitos de hardware

- VRAM estimada para inferencia según variante: Compact-v3, 8-12 GB VRAM (14.21 GiB de pack); Balanced-v3, 16-24 GB VRAM (23.16 GiB); Ultra, 24-32+ GB VRAM (26.15 GiB).
- RAM del sistema: 16+ GB para Compact-v3, 32+ GB para Balanced-v3, 48-64+ GB para Ultra; los PLE-Q4 (10.73 GiB) y PLE-Q8_0 (20.27 GiB) se cargan en RAM del sistema con 0 VRAM de GPU.
- GPUs recomendadas: NVIDIA CUDA 12/13 (RTX 4090, A6000, A100, H100 según variante), AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- Cabe en GPU consumer: Compact-v3 en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090); Balanced-v3 en RTX 4090 (24 GB); Ultra requiere GPUs de 24-32+ GB.
- Opciones de despliegue: motor Strata 0.2.35+ (engine 0.1.85+, componente `strata-q4-lite`), con ruta alternativa de importación GGUF de 2 shards en repos hermanos `GSQ-RCO-GGUF` y `Unsloth-UD-GGUF`.
- Latencia y throughput: no disponibles; el uso de DFlash2 y MTP está orientado a reducir latencia de decodificación, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata (este) | 20.48B (metadatos), 35B-A3B nominal | no disponible | Apache 2.0 | Hugging Face, formato `.strata` v3 y GGUF |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | no disponible | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata (base) | 35B-A3B nominal | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | 35B-A3B nominal | no disponible | no disponible | Hugging Face |

Los modelos comparables son los propios componentes base de la fusión; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una fusión de modelos base, hereda los sesgos de sus componentes originales sin documentación específica.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que cuantifiquen este riesgo.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y la lista de idiomas soportados no está disponible; las etiquetas `korean` y `multilingual-fix` sugieren refuerzo multilingüe pero no constituyen una garantía formal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los cinco modelos base fusionados, ya que no se documentan en esta ficha.
- Requisito de motor específico: los packs `.strata` v3 requieren Strata 0.2.35+ (engine 0.1.85+); el ejecutable `strata-q4-lite` está retirado en todas las plataformas, lo que obliga a actualizar el motor antes de usar el modelo.
- Preparación local obligatoria: la ruta nativa exige una preparación única de `Q4S v6` con varios scripts (`qwen4_strata_to_gguf.py`, `iq_pack.py`, `qwen4_strata_pack_fix.py`, `write_main_profile`, `qwen4_mtp_strata_rt.py`), lo que añade complejidad operativa frente a un GGUF estándar.
- Compatibilidad de drafter: los packs DFlash2 requieren `--drafting dflash2` y tienen variantes específicas por backend (CUDA/HIP/Metal usan `selq4`; Intel SYCL usa el `q4_0` base), por lo que una configuración incorrecta degrada o impide la decodificación especulativa.
- El adaptador Loop emite advertencias cuando se combina con `--model-path`, según la model card; su uso debe validarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Repositorio hermano GGUF (GSQ-RCO): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Repositorio hermano GGUF (Unsloth-UD): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
