# maternion/Nemotron-3.5-Transcribe-30B-A4B-NVFP4-GGUF

## Resumen

Nemotron-3.5-Transcribe-30B-A4B es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA dentro de su familia Nemotron. Combina un codificador de audio con un decodificador de lenguaje de tipo Mixture-of-Experts (MoE) de 30B parámetros totales y aproximadamente 4B activos (de ahí el sufijo A4B), lo que permite transcripción de audio con un coste computacional por token relativamente bajo. El checkpoint original se distribuye en precisión mixta NVFP4/FP8 mediante modelopt de NVIDIA.

La ficha que nos ocupa no es el modelo original, sino una conversión no oficial a formato GGUF publicada por el usuario maternion, que preserva los pesos NVFP4 y FP8 del checkpoint en lugar de recuantizar desde BF16. Esto permite ejecutar el modelo en llama.cpp manteniendo la precisión numérica original del decodificador, con el codificador de audio exportado por separado como mmproj en BF16. Es relevante para quienes quieran desplegar ASR de gran escala en infraestructura propia con llama.cpp sin pasar por los frameworks de NVIDIA.

El modelo está pensado para transcripción de audio multilingüe y conversacional, con soporte de decodificación especulativa mediante un cabezal MTP/NextN integrado en el propio GGUF. La licencia es OpenMDW-1.1, una licencia abierta específica para modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador de audio + decodificador de lenguaje MoE (Nemotron-H, con capas de atención y atención lineal) |
| Parámetros totales | 32.913.278.764 (~32,9B) |
| Parámetros activos | ~4B (MoE, según nomenclatura A4B) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantización | NVFP4 (116 tensores), F8_E4M3 (50 tensores), BF16 (7 tensores), F32 (576 tensores de escalas/normas); codificador de audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (decodificador: 19,16 GiB; mmproj audio: 1,37 GiB) |

## Arquitectura y entrenamiento

El decodificador sigue la arquitectura Nemotron-H MoE, que combina capas de atención estándar con capas de atención lineal, e incorpora un cabezal MTP (Multi-Token Prediction) / NextN que actúa como borrador para decodificación especulativa. En la conversión GGUF, ese cabezal se pliega en el bloque 52 del fichero principal con `nextn_predict_layers = 1`. El codificador de audio (`perception.safetensors` en el checkpoint original) se exporta como mmproj en BF16, que es el formato que espera el cargador mtmd de llama.cpp.

El checkpoint original de NVIDIA usa precisión mixta mediante modelopt: los expertos MoE y parte de las proyecciones de atención se almacenan en NVFP4 con sus escalas de bloque, mientras que otras proyecciones de atención y atención lineal se guardan en FP8 (F8_E4M3) con escalas por tensor. La conversión de maternion no recuantiza el decodificador: conserva esos tipos y sus tensores `.scale` y `.input_scale` asociados, evitando la pérdida adicional que introduciría una recuantización desde BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) y transcripción de audio.
- Procesamiento de audio conversacional (pipeline `automatic-speech-recognition`, tag `conversational`).
- Decodificación especulativa mediante cabezal MTP/NextN integrado para acelerar la generación.
- Procesamiento multimodal audio-texto a través del cargador mtmd de llama.cpp.
- Generación de texto (el decodificador es un modelo de lenguaje completo; el GGUF puede usarse en modo solo texto con `llama-cli`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio conversacional en texto con un decodificador de 30B MoE que mantiene calidad de lenguaje, adecuado para actas y resúmenes posteriores.
- Subtitulado automático de vídeo: integración en pipelines de procesamiento por lotes usando `llama-mtmd-cli` con `--audio` para generar transcripciones sincronizadas.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones para auditoría de calidad y extracción de intenciones, aprovechando el bajo coste por token del MoE (~4B activos).
- Investigación en ASR: evaluación de un modelo de gran escala en formato GGUF sobre hardware propio, sin depender de frameworks de NVIDIA.
- Despliegue en infraestructura heterogénea: al funcionar en backends CPU, CUDA/HIP (ROCm), Metal y Vulkan, permite transcripción en estaciones de trabajo sin GPU NVIDIA.
- Prototipado rápido local: con un fichero de 19,16 GiB más 1,37 GiB de mmproj, se puede montar un servicio de transcripción en una sola máquina con llama.cpp.
- Generación de texto auxiliar: el decodificador puede usarse en modo solo texto para tareas de post-procesado de transcripciones (puntuación, normalización, resumen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el decodificador ocupa 19,16 GiB y el mmproj 1,37 GiB; se necesita al menos ~21 GB libres para cargar ambos, más overhead de contexto y KV cache.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB, justo para ambos ficheros con contexto moderado), RTX 6000 Ada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con contexto limitado; en GPUs de 16 GB no cabe el decodificador completo en VRAM y requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp (obligatorio build b12818 o superior, commit `a38695013`), con `llama-mtmd-cli` para audio y `llama-cli` para texto. No se menciona soporte en vLLM, TGI u Ollama en la información disponible.
- Backends soportados: CPU, CUDA/HIP (ROCm), Metal y Vulkan (FP8 y matmul con escalas en Vulkan desde el PR #29791).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-30B-A4B (esta conversión GGUF) | ~32,9B totales / ~4B activos | no disponible | GGUF (NVFP4/FP8 preservados) | OpenMDW-1.1 | Conversión no oficial de maternion |
| Nemotron-3.5-Transcribe-30B-A4B-IQ-GGUF (maternion) | ~32,9B totales / ~4B activos | no disponible | GGUF (cuantizado desde BF16) | OpenMDW-1.1 | Misma familia, recuantizado con pérdida adicional |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4 (original) | ~32,9B totales / ~4B activos | no disponible | Safetensors NVFP4/FP8 | OpenMDW-1.1 | Requiere frameworks de NVIDIA (NeMo) |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por NVIDIA; la calidad del GGUF depende de la corrección de los tres parches locales aplicados al script de conversión.
- Requiere llama.cpp build b12818 o superior (commit `a38695013`); builds anteriores rechazan los tipos NVFP4/FP8 o cargan sin aplicar las escalas, produciendo resultados incorrectos.
- El modelo solo se ha verificado con `GGUFReader` y una prueba de carga; no hay evidencia publicada de calidad de transcripción en esta conversión concreta.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe sin consultar la model card original de NVIDIA.
- Riesgo de alucinación inherente a los decodificadores de lenguaje de gran escala, especialmente en audio con ruido o solapamiento de hablantes.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial; no es una licencia permisiva tipo Apache 2.0.
- El uso de `-no-cnv` no existe en esta build; debe usarse `-st` / `--single-turn` para una sola interacción.
- El modelo base original usa precisión mixta NVFP4/FP8, lo que puede introducir diferencias numéricas frente a una versión BF16 completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maternion/Nemotron-3.5-Transcribe-30B-A4B-NVFP4-GGUF
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4
- Conversión alternativa IQ-GGUF: https://huggingface.co/maternion/Nemotron-3.5-Transcribe-30B-A4B-IQ-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- NeMo Speech (fine-tuning y serving): https://github.com/NVIDIA-NeMo/Speech
- Paper técnico de Nemotron-3.5-Transcribe: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de soporte de escalas FP8/NVFP4: https://github.com/ggml-org/llama.cpp/commit/a38695013
- PR #28898 (soporte de escalas de cuantización): https://github.com/ggml-org/llama.cpp/pull/28898
- PR #29791 (FP8 y matmul con escalas en Vulkan): https://github.com/ggml-org/llama.cpp/pull/29791
- arXiv 2310.09424: https://arxiv.org/abs/2310.09424
