# Harsha001/Ornith-1.5-122B-ROCmFPX

## Resumen

Ornith-1.5-122B-ROCmFPX es una cuantizacion en 4 bits del modelo Ornith-1.5-122B, desarrollado por Ornith AI, publicada por el usuario Harsha001 en Hugging Face. Se trata de una arquitectura MoE (Mixture of Experts) de 122.111.526.912 parametros totales, convertida a formato GGUF mediante el fork ROCmFPX de llama.cpp, que incorpora tipos de peso de bajo bit orientados a hardware AMD (Vulkan y HIP/ROCm). El modelo resuelve el problema de ejecutar un modelo de 122B parametros en equipos con memoria unificada limitada, como el AMD Strix Halo (Ryzen AI Max, `gfx1151`) con 128 GB de RAM compartida.

La relevancia de esta ficha radica en que ofrece dos recetas de cuantizacion distintas: `Q4_0_ROCMFP4` (equilibrada, 80 GB) y `Q4_0_ROCMFP4_STRIX` (optimizada para velocidad en Strix Halo, 65 GB), ambas acompanadas de un proyector de vision F16 de 0,9 GB para entrada de imagenes. El modelo base esta bajo licencia MIT y el repositorio incluye mediciones de calidad (PPL, KLD y coincidencia de top-1) frente al modelo BF16 original.

Es importante senalar que el autor ha anunciado que los archivos del repositorio se eliminaran en un plazo de una a dos semanas (aviso del 13 de diciembre de 2026), por lo que la disponibilidad futura de los pesos no esta garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | 122.111.526.912 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (equilibrada) y Q4_0_ROCMFP4_STRIX (optimizada para Strix Halo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en partes de menos de 50 GB) |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-122B, una arquitectura MoE de 122B parametros totales. La model card no proporciona detalles sobre el numero de parametros activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la longitud de contexto nativa.

La cuantizacion se realizo con el fork ROCmFPX de llama.cpp (commit `fb08d7c`). El proceso fue: conversion de BF16 a GGUF con `convert_hf_to_gguf.py --no-mtp --outtype bf16`, descartando la cabeza de prediccion multi-token (MTP) porque el fork no la usa para decodificacion; uso de la importance matrix de bartowski (`Ornith-1.5-122B-imatrix.gguf`, 573 chunks de 512 tokens de su set de calibracion v6); y cuantizacion con `llama-quantize --imatrix` desde los pesos BF16, una ejecucion por tipo. Las mediciones de perplejidad y divergencia KL se hicieron en backend CPU, ya que los kernels CUDA del fork para estos tipos no son correctos en NVIDIA.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repo).
- Entrada de imagenes mediante el proyector de vision F16 incluido (`mmproj-Ornith-1.5-122B-f16.gguf`, 0,9 GB), cargado con `--mmproj`.
- Soporte de plantilla de chat Jinja (`--jinja` en llama-server).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento y codigo: no documentadas en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el modelo esta optimizado para Ryzen AI Max (`gfx1151`) con 128 GB de memoria unificada. Configurando 96 GB de memoria para la GPU (via BIOS en Windows o limite GTT/TTM en Linux), cualquiera de las dos variantes cabe con contexto util. Es el caso de uso principal de esta cuantizacion.
- Asistente conversacional con vision en local: usando la variante equilibrada (80 GB) junto con el proyector F16, se puede mantener un chatbot que procesa imagenes sin depender de APIs externas, aprovechando la ventana de contexto del modelo base.
- Prototipado de aplicaciones con modelos de 122B en hardware de consumo: la variante Strix (65 GB) reduce el consumo de memoria un 19% respecto a la equilibrada, permitiendo dejar mas espacio para el contexto en equipos con memoria compartida.
- Evaluacion de cuantizaciones de bajo bit: el repositorio incluye metricas de PPL, KLD y coincidencia de top-1 frente a BF16, lo que permite usar estos archivos como referencia para estudiar el impacto de la cuantizacion 4-bit en modelos MoE sensibles.
- Servidor de inferencia local con llama-server: el comando documentado (`llama-server -m ... --mmproj ... -ngl 999 -fa on --jinja`) permite exponer el modelo como endpoint HTTP compatible con la API de llama.cpp para integrarlo en pipelines internos.
- Investigacion sobre kernels ROCmFPX: los archivos sirven para validar el funcionamiento de los tipos `Q4_0_ROCMFP4` en Vulkan y HIP/ROCm en hardware AMD real.

## Benchmarks y rendimiento

Mediciones de calidad frente al modelo BF16 (228 GB) en WikiText-2 test, 12 chunks de 512 tokens, backend CPU:

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original) | 4,8585 | 0 | 100% |
| Q4_0_ROCMFP4 (equilibrada, 80 GB) | 5,2165 | 0,1769 | 84,41% |
| Q4_0_ROCMFP4_STRIX (Strix, 65 GB) | 5,3642 | 0,2406 | 81,57% |
| Q4_K_M (referencia, no publicado aqui, 70 GB) | 5,1149 | 0,1564 | 84,58% |

El autor advierte que el modelo es mas sensible a la cuantizacion 4-bit que la mayoria: incluso el `Q4_K_M` estandar se aleja claramente del BF16. La muestra de 12 chunks es pequena, con un margen de aproximadamente ±0,01 en KLD. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 80 GB para la variante equilibrada y 65 GB para la variante Strix, mas 0,9 GB para el proyector de vision. En un Strix Halo de 128 GB hay que asignar 96 GB a la GPU (BIOS en Windows o limite GTT/TTM en Linux); con un reparto 64/64 ninguna variante cabe con contexto util (la Strix dejaria unos 3 GB).
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max, `gfx1151`) es el objetivo principal. No hay datos de rendimiento en NVIDIA porque los kernels CUDA del fork no son correctos para estos tipos.
- Cabe en GPU de consumo: si, en equipos con memoria unificada de 128 GB como Strix Halo; no cabe en GPUs discretas de consumo de 24 GB.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`). llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos de cuantizacion.
- Latencia y throughput: no disponibles. Las mediciones publicadas son de perplejidad y KLD en CPU, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B BF16 | 122B | no disponible | 4,8585 | MIT | Original (228 GB) |
| Ornith-1.5-122B Q4_0_ROCMFP4 | 122B | no disponible | 5,2165 | MIT | Este repo (80 GB) |
| Ornith-1.5-122B Q4_0_ROCMFP4_STRIX | 122B | no disponible | 5,3642 | MIT | Este repo (65 GB) |
| Ornith-1.5-122B Q4_K_M | 122B | no disponible | 5,1149 | MIT | bartowski/Ornith-1.5-122B-GGUF (70 GB) |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad a la cuantizacion: el modelo pierde calidad de forma notable en 4 bits; la variante Strix reduce la coincidencia de top-1 al 81,57% frente al BF16.
- Compatibilidad restringida: solo funciona en el fork ROCmFPX de llama.cpp; llama.cpp estandar, LM Studio y Ollama no cargan estos tipos.
- Sin soporte CUDA fiable: los kernels CUDA del fork para estos tipos no son correctos en NVIDIA, por lo que no hay cifras de rendimiento en GPU NVIDIA.
- Eliminacion anunciada: el autor avisa (13 de diciembre de 2026) de que los archivos se borraran en una o dos semanas; el repositorio y el README permaneceran como documentacion.
- Cabeza MTP descartada: la conversion usa `--no-mtp`, por lo que no se aprovecha la prediccion multi-token del modelo base.
- Muestra de evaluacion pequena: los datos de PPL y KLD se basan en 12 chunks de 512 tokens, con ±0,01 de margen en KLD.
- Idiomas, contexto, parametros activos y capacidades de tool calling no estan documentados en la model card.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el credito del modelo corresponde a Ornith AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ornith-1.5-122B-ROCmFPX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Importance matrix de bartowski: https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
- Otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
