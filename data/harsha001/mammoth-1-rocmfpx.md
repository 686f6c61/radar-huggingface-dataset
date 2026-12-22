# Harsha001/mammoth-1-ROCmFPX

## Resumen

`Harsha001/mammoth-1-ROCmFPX` es una coleccion de cuantizaciones GGUF en formato ROCmFPX del modelo `baselabs/mammoth-1`, un modelo de decision de 27B parametros desarrollado por Base Labs y post-entrenado a partir de Qwen3.5-27B. No es un modelo conversacional al uso: recibe un estado (texto o JSON) y un conjunto de preguntas con opciones, y devuelve una probabilidad calibrada para cada opcion de cada pregunta a partir de un unico prefill compartido.

El repo lo publica el usuario Harsha001 (no es una release oficial de Base Labs ni de Baseten) y ofrece cuatro variantes de cuantizacion (8 bits, 6 bits y dos de 4 bits) orientadas a GPU AMD, en particular al Strix Halo (`gfx1151`) y a la RX 7900 (`gfx1100`). Se ejecuta mediante `llama-decide`, una herramienta del fork HV3002/ROCmFPX de llama.cpp, no con un servidor de chat convencional.

Su relevancia actual es practica: permite desplegar un modelo de decision de 27B en hardware AMD con 14,3-27,8 GB de pesos segun cuantizacion, manteniendo una divergencia KL respecto a BF16 entre 0,0058 y 0,0379 en WikiText-2. El autor advierte explicitamente de que los ficheros no se han probado todavia en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-27B, con atencion bidireccional por bloques en las capas de atencion completa y 256 etiquetas de respuesta |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX: Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado como Q6_K en el repo), Q4_0_ROCMFP4_STRIX, Q4_0_ROCMFP4_FAST; Q3_0_ROCMFPX no publicado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tipos propietarios ROCmFPX, requieren fork de llama.cpp) |

Tamano del repo: 79,0 GB. Modelo base: `baselabs/mammoth-1` (BF16 de 55 GB, perplejidad 6,8738).

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B parametros post-entrenado desde Qwen3.5-27B por Base Labs como "decision model". La innovacion clave es la cabeza de decision: en lugar de generar texto autoregresivamente, el modelo evalua simultaneamente todas las opciones de todas las preguntas planteadas sobre un estado dado, usando atencion bidireccional por bloques en las capas de atencion completa y un vocabulario de 256 etiquetas de respuesta. Esa configuracion (`qwen35.decision.*`) se incrusta en los GGUF, de modo que `llama-decide` no necesita ficheros adicionales.

El proceso de cuantizacion documentado por el autor es: conversion a BF16 con `convert_hf_to_gguf.py` del fork, generacion de una importance matrix sobre texto de calibracion general (`calibration_datav3`) en bloques de 512 tokens, y cuantizacion con `llama-quantize --imatrix`, una pasada por tipo, sobre ROCmFPX `fb08d7c` fusionado en llama.cpp upstream. La evaluacion de calidad se hizo expandiendo cada cuantizacion a F16 y midiendo con kernels F16 estandar en GPU NVIDIA, porque los kernels CUDA propios del fork para estos tipos no son correctos en NVIDIA.

## Capacidades

- Clasificacion y decision estructurada: devuelve probabilidades calibradas por opcion para preguntas de tipo `noul` (si/no), `choice` (eleccion entre opciones con nombre) y `score` (niveles ordenados).
- Evaluacion multi-pregunta en un unico prefill: varias preguntas sobre el mismo estado se responden en una sola pasada.
- Procesamiento de estados en texto libre o JSON estructurado.
- Razonamiento sobre trazas de observaciones secuenciales (por ejemplo, logs de robotica o de agentes).
- Opciones de inferencia: `--debias N` (promediado sobre N desplazamientos ciclicos de las etiquetas) y `--causal` (atencion causal estandar en lugar de la mascara bidireccional entrenada).
- No dispone de modo conversacional, tool calling, vision ni audio documentados en esta ficha.

## Casos de uso

- Evaluacion automatica de tareas de robotica: dado un estado con la tarea, las observaciones y telemetria (por ejemplo, fuerza del gripper en newtons), el modelo devuelve la probabilidad de exito, el modo de fallo mas probable y el nivel de progreso alcanzado, como se muestra en el ejemplo de la model card.
- Verificacion de cumplimiento en pipelines de agentes: clasificar si una trayectoria de acciones cumplio una politica o un objetivo, con probabilidades calibradas que permiten fijar umbrales de aceptacion.
- Control de calidad en generacion de datos sinteticos: puntuar cada muestra con una pregunta `score` de niveles ordenados para filtrar por calidad antes de entrenar.
- Enrutado de decisiones en sistemas multi-agente: usar las probabilidades de una pregunta `choice` para seleccionar la siguiente accion o herramienta sin necesidad de un LLM generativo adicional.
- Analisis de logs y trazas de sistemas: convertir observaciones textuales o JSON en etiquetas de estado y causa raiz mediante preguntas `noul` y `choice`.
- Investigacion en calibracion de modelos: el modelo esta disenado para producir probabilidades, lo que lo hace adecuado para estudiar calibracion, sesgo de etiquetas (con `--debias`) y efectos de la mascara de atencion (con `--causal`).
- Despliegue en estaciones AMD de sobremesa o portatiles Strix Halo: las variantes de 4 bits (14,3-14,8 GB) caben en memoria unificada de 32 GB o mas, permitiendo inferencia local sin GPU NVIDIA.

## Benchmarks y rendimiento

Metricas de cuantizacion frente a BF16 (perplejidad 6,8738) en WikiText-2 test, 40 bloques de 512 tokens, con atencion causal estandar:

| Fichero | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `mammoth-1-Q8_0_ROCMFPX.gguf` | 27,8 GB | 6,8803 | 0,0058 | 97,26% | 8 bits, el mas cercano a BF16 |
| `mammoth-1-Q6_K_ROCMFPX.gguf` | 22,2 GB | 6,8779 | 0,0065 | 96,74% | 6 bits, tipo real Q6_0_ROCMFPX |
| `mammoth-1-Q4_0_ROCMFP4_STRIX.gguf` | 14,8 GB | 6,9821 | 0,0370 | 90,98% | Recomendado, receta para `gfx1151` |
| `mammoth-1-Q4_0_ROCMFP4_FAST.gguf` | 14,3 GB | 6,9557 | 0,0379 | 91,21% | El mas pequeno, una escala por bloque |
| `Q3_0_ROCMFPX` (no publicado) | 14,9 GB | 7,0924 | 0,0549 | 89,54% | Mayor que los 4 bits y mas lejos de BF16 |

No se han publicado resultados de benchmarks de exactitud de decision (accuracy) en la informacion disponible. La verificacion de `llama-decide` frente al runtime PyTorch de Base Labs se hizo sobre el modelo hermano `elephant-1` de 9B (diferencias de probabilidad inferiores a 0,004); para `mammoth-1` solo se ejecuto el ejemplo de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,3 GB (Q4 FAST), 14,8 GB (Q4 STRIX), 22,2 GB (Q6), 27,8 GB (Q8), mas overhead de contexto KV.
- GPU objetivo: AMD con ROCm, en particular Strix Halo (`gfx1151`) y RX 7900 (`gfx1100`). Compilacion con `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` o `-DGGML_VULKAN=ON`.
- Cabe en GPU de consumo: si, las variantes de 4 bits en tarjetas AMD con 16 GB o mas, y en equipos Strix Halo con memoria unificada de 32 GB o mas.
- Despliegue: exclusivamente mediante `llama-decide` del fork HV3002/ROCmFPX; no es compatible con vLLM, TGI, Ollama ni llama.cpp upstream sin el fork.
- Latencia y throughput: no disponibles. El autor indica que los ficheros no se han probado en hardware AMD real.
- Ejemplo de ejecucion: `build/bin/llama-decide -m mammoth-1-Q4_0_ROCMFP4_STRIX.gguf -ngl 999 -f request.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `Harsha001/mammoth-1-ROCmFPX` | 27B | no disponible | GGUF ROCmFPX (4/6/8 bits) | MIT | Requiere fork de llama.cpp y `llama-decide` |
| `baselabs/mammoth-1` (BF16) | 27B | no disponible | safetensors BF16 (55 GB) | MIT (segun el repo derivado) | Runtime PyTorch de Base Labs |
| `baselabs/elephant-1` | 9B | no disponible | no disponible | no disponible | Hermano de 9B usado para validar `llama-decide` |
| Cuantizaciones GGUF estandar de Qwen3.5-27B | 27B | no disponible | GGUF Q4_K_M, Q6_K, Q8_0 | segun modelo base | No incluyen la cabeza de decision ni la mascara bidireccional |

No se dispone de datos comparativos de exactitud de decision frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros no se han probado en hardware AMD real; el autor lo advierte de forma explicita.
- Solo cargan en una build ROCmFPX de llama.cpp; no funcionan con llama.cpp upstream, Ollama, vLLM ni TGI.
- No es un modelo de chat: usarlo con un servidor conversacional no es la forma prevista y degrada su funcion.
- Los kernels CUDA del fork para estos tipos de cuantizacion no son correctos en NVIDIA.
- La calidad se midio en perplejidad y KLD sobre texto plano, no en exactitud de decision; el impacto real de la cuantizacion en las tareas de decision no esta medido.
- El fichero etiquetado `Q6_K_ROCMFPX` no es un Q6_K estandar de llama.cpp, sino el tipo ROCmFPX `Q6_0_ROCMFPX`.
- La variante Q3 no se publica por ser mayor que las de 4 bits y estar mas lejos de BF16.
- No es una release oficial de Base Labs ni de Baseten.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el ejemplo de la model card esta en ingles.
- La licencia MIT permite uso comercial, pero el modelo base y el fork de llama.cpp pueden tener sus propias condiciones que conviene revisar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/mammoth-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/mammoth-1
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Modelo relacionado mencionado en la card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
