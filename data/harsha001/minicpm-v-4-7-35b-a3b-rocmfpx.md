# Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFPX es una cuantizacion del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B publicada por el usuario Harsha001 en Hugging Face. El modelo base tiene 34.659.889.792 parametros y una arquitectura Mixture of Experts (MoE) con 35B parametros totales y 3B activos, segun indica el propio nombre del checkpoint. Esta version concreta redistribuye los pesos en formatos propietarios ROCmFPX (ROCmFP2/4/6/8 y ROCmI4), disenados para GPU AMD mediante un fork de llama.cpp.

La relevancia de esta ficha radica en que el modelo original es un VLM (vision-language model), pero la cuantizacion ROCmFPX no incluye el proyector de vision, por lo que estos ficheros solo sirven para texto. Ademas, solo cargan en el fork ROCmFPX; llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos de cuantizacion. El repo ocupa 174,2 GB e incluye actualmente dos ficheros: `Q8_0_ROCMFPX_AGENT` (34 GB) y `Q4_0_ROCMFP4_STRIX` (18 GB), este ultimo optimizado para AMD Strix Halo (gfx1151).

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, siempre que se respeten las obligaciones de atribucion y aviso de cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; modelo base MiniCPM-V-4.7-35B-A3B |
| Parametros totales | 34.659.889.792 (~34,7B) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP2, ROCmFP4, ROCmFP6, ROCmFP8, ROCmI4 (formato propietario ROCmFPX); ficheros publicados: Q8_0_ROCMFPX_AGENT y Q4_0_ROCMFP4_STRIX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos propietarios ROCmFPX, no compatibles con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM-V-4.7-35B-A3B, un transformer MoE con 35B parametros totales y aproximadamente 3B activos por token. Es un modelo vision-language, aunque la cuantizacion ROCmFPX no incluye el proyector de vision y, por tanto, esta version solo procesa texto. El checkpoint base pesa 65 GB en BF16 y tiene una perplejidad de 6,1663 en WikiText-2 test (40 chunks de 512 tokens).

El proceso de cuantizacion seguido por el autor fue: conversion con `convert_hf_to_gguf.py --no-mtp --outtype bf16` de llama.cpp upstream (se omite la cabeza MTP porque el checkpoint no incluye pesos MTP pese a que la config lista una capa), generacion de una importance matrix con 300 chunks de 512 tokens de WikiText-103 train, y cuantizacion con `llama-quantize --imatrix` del fork ROCmFPX (commit `fb08d7c`). Las mediciones de perplejidad y divergencia KL se hicieron en backend CPU (`-dev none --no-op-offload`) porque los kernels CUDA del fork para estos tipos no son correctos en NVIDIA. La cuantizacion es determinista y da ficheros identicos byte a byte en x86 y ARM.

## Capacidades

- Generacion de texto en ingles y otros idiomas (no se detallan idiomas soportados).
- Razonamiento y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling y function calling: el fichero `Q8_0_ROCMFPX_AGENT` incorpora routing especifico para agentes y tool calls, y la receta `Q4_0_ROCMFP4_COHERENT` (retirada) protegia tensores importantes para tool calls, JSON y codigo.
- Capacidades de agente y razonamiento multi-paso, segun el etiquetado `agent` de las recetas.
- Capacidades de vision: el modelo base es un VLM, pero esta cuantizacion ROCmFPX no incluye el proyector de vision, por lo que no procesa imagenes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el fichero `Q4_0_ROCMFP4_STRIX` (18 GB) esta optimizado para Ryzen AI Max (gfx1151) y permite ejecutar un MoE de 35B con 3B activos en un equipo con memoria unificada de 128 GB, manteniendo una perplejidad de 6,3571 frente a 6,1663 del BF16.
- Agentes con tool calling en produccion: el fichero `Q8_0_ROCMFPX_AGENT` (34 GB) incorpora routing para agentes y tool calls, con una fidelidad al BF16 del 96,16% en same-top y KLD de 0,0087, adecuado para pipelines donde la precision en la seleccion de herramientas es critica.
- Generacion de codigo y JSON estructurado: las recetas con proteccion de tensores para tool calls, JSON y codigo (como la retirada `Q4_0_ROCMFP4_COHERENT`) estan pensadas para tareas de generacion de codigo y salidas estructuradas, aunque en la version actual el fichero recomendado para 4 bits es `Q4_0_ROCMFP4_STRIX`.
- Despliegue en estaciones de trabajo AMD con ROCm: el fork ROCmFPX ofrece kernels HIP/ROCm y Vulkan para tipos de baja precision orientados a AMD, lo que permite servir el modelo con `llama-server` en GPUs como RX 7900 (gfx1100) o Strix Halo (gfx1151).
- Experimentacion con cuantizacion de baja precision: el repo documenta mediciones exhaustivas de PPL, KLD y same-top para multiples recetas (ROCmFP2, ROCmFP4, ROCmFP6, ROCmFP8, ROCmI4), lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion en un MoE de 35B.
- Evaluacion de calidad de cuantizaciones en CPU: el autor publica el metodo de medicion (WikiText-2 test, 40 chunks de 512 tokens, backend CPU) y los resultados, util para reproducir y comparar recetas de cuantizacion en otros modelos.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad (PPL), divergencia KL (KLD) y same-top frente al modelo BF16 (PPL 6,1663) en WikiText-2 test (40 chunks de 512 tokens). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Fichero | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `Q8_0_ROCMFPX_AGENT` | 34 GB | 6,1528 | 0,0087 | 96,16% | 8 bits con routing para agentes/tool calls, el mas cercano al BF16 |
| `Q4_0_ROCMFP4_STRIX` | 18 GB | 6,3571 | 0,0689 | 89,03% | 4 bits recomendado para Strix Halo (gfx1151) |
| `Q6_K_ROCMFPX_AGENT_LEAN` (retirado) | 27 GB | 6,1383 | 0,0128 | 95,34% | 6 bits con routing para agentes |
| `Q4_0_ROCMFP4` (retirado) | 22 GB | 6,2530 | 0,0344 | 92,54% | 4 bits equilibrado, mejor calidad de los 4 bits |
| `Q4_0_ROCMFP4_COHERENT` (retirado) | 19 GB | 6,3375 | 0,0597 | 89,81% | Protege tensores de tool calls/JSON/codigo |
| `Q4_0_ROCMFP4_FAST` (retirado) | 18 GB | 6,3100 | 0,0691 | 89,33% | 4 bits orientado a velocidad (4,25 bpw) |
| `Q4_0_ROCMI4` (retirado) | 18 GB | 6,1835 | 0,0654 | 89,78% | Enteros con signo de 4 bits, ruta W4A4 experimental |
| `Q2_0_ROCMFPX` (retirado) | 11 GB | 8,3989 | 0,5395 | 72,42% | 2,50 bpw, perdida clara de calidad |

## Requisitos de hardware

- VRAM estimada para inferencia: 34 GB para `Q8_0_ROCMFPX_AGENT` y 18 GB para `Q4_0_ROCMFP4_STRIX` (tamano de los ficheros; hay que anadir el overhead de contexto y buffers de inferencia).
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max, gfx1151) para el fichero STRIX; AMD RX 7900 (gfx1100) como objetivo alternativo del fork; el autor indica que los kernels CUDA del fork no son correctos en NVIDIA para estos tipos.
- Cabe en consumer GPU: si, en GPUs AMD con 24 GB o mas para el fichero de 4 bits (18 GB); el fichero de 8 bits (34 GB) requiere 48 GB o memoria unificada de 128 GB como la de Strix Halo.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), usando `llama-server`. No es compatible con llama.cpp estandar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada para este modelo. El autor menciona como referencia que DeepSeek-V4.1-Flash-1214 corre a unos 21 tokens por segundo en un Strix Halo de 128 GB, pero no da cifras para MiniCPM-V-4.7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFPX (este) | 34,7B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, solo fork ROCmFPX | Solo texto; sin proyector de vision |
| openbmb/MiniCPM-V-4.7-35B-A3B (base) | 34,7B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, llama.cpp estandar | VLM completo con vision; BF16 65 GB |
| DeepSeek-V4.1-Flash-1214 (mencionado por el autor) | no disponible | no disponible | no disponible | Hugging Face (GGUF para Strix Halo) | ~21 tok/s en Strix Halo 128 GB, con vision y MTP |

## Limitaciones y advertencias

- Solo texto: el modelo base es un VLM, pero la cuantizacion ROCmFPX no incluye el proyector de vision; para entrada de imagen hay que usar llama.cpp upstream con cuantizaciones estandar.
- Compatibilidad restringida: los ficheros solo cargan en el fork ROCmFPX; llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos de cuantizacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible; como cualquier modelo de lenguaje, puede generar contenido incorrecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribucion y aviso de cambios; no se indican restricciones adicionales.
- Caveat de produccion: las mediciones de calidad se hicieron en CPU; en GPU AMD los kernels pueden reordenar operaciones y algunas rutas cuantizan activaciones (especialmente la ruta W4A4 ROCmI4), por lo que los resultados en GPU pueden ser ligeramente peores. Los kernels CUDA del fork no son correctos en NVIDIA.
- El repo ha eliminado varios ficheros (Q6, Q4 alternativos, Q2, ROCmI4) por espacio; solo quedan dos ficheros publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
