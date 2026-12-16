# Harsha001/mammoth-1-ROCmFPX

## Resumen

mammoth-1-ROCmFPX es una cuantizacion en formato GGUF del modelo `baselabs/mammoth-1`, un modelo de decision de 27B parametros desarrollado por Base Labs y post-entrenado a partir de Qwen3.5-27B. La cuantizacion la publica el usuario Harsha001 en Hugging Face, dirigida especificamente a GPUs AMD (ROCm) y al ecosistema Strix Halo (`gfx1151`), usando los formatos ROCmFPX/ROCmFP4.

A diferencia de un modelo conversacional al uso, mammoth-1 recibe un estado (`state`) y un conjunto de preguntas (`questions`) y devuelve una probabilidad para cada opcion de cada pregunta en un unico prefill compartido. Las preguntas pueden ser de tipo `noul` (si/no), `choice` (eleccion entre opciones nombradas) o `score` (niveles ordenados). La inferencia se realiza con `llama-decide`, una herramienta del fork `HarshaVardhan3002/ROCmFPX` de llama.cpp, no con un servidor de chat convencional.

La relevancia practica es doble: por un lado, permite ejecutar un modelo de 27B en GPUs AMD de consumo o integradas (Strix Halo) gracias a cuantizaciones de 4 bits de 14-15 GB; por otro, ofrece un formato de inferencia orientado a calibracion de decisiones (evaluacion de tareas roboticas, modos de fallo, progreso), distinto del tipico text-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-27B, con atencion block-bidirectional en las capas de atencion completa (segun la model card) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX `Q8_0_ROCMFPX`, ROCmFPX `Q6_0_ROCMFPX` (listado como `Q6_K_ROCMFPX`), ROCmFP4 `Q4_0_ROCMFP4_STRIX`, ROCmFP4 `Q4_0_ROCMFP4_FAST`; existe `Q3_0_ROCMFPX` no publicado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (formato ROCmFPX/ROCmFP4; requiere fork de llama.cpp) |
| Modelo base | baselabs/mammoth-1 |
| Tamano del repo | 79.0 GB |
| Pipeline (Hub) | text-classification |
| Libreria | gguf |
| Descargas | 3369 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es `baselabs/mammoth-1`, un modelo de 27B parametros post-entrenado a partir de Qwen3.5-27B. La model card describe la arquitectura como un transformer con atencion block-bidirectional en las capas de atencion completa, junto con 256 etiquetas de respuesta (`qwen35.decision.*`), que se conservan embebidas en los GGUF bajo el prefijo `qwen35.decision.*`. Esta configuracion permite que `llama-decide` funcione sin archivos adicionales.

Las cuantizaciones se generaron con el siguiente proceso: conversion a BF16 con `convert_hf_to_gguf.py` del fork ROCmFPX (`fb08d7c` mergeado sobre llama.cpp upstream), calculo de importance matrix sobre el modelo BF16 con el texto de calibracion `calibration_datav3` en fragmentos de 512 tokens, y cuantizacion con `llama-quantize --imatrix` para cada tipo. La evaluacion de calidad se hizo expandiendo cada cuantizacion a F16 y puntuando con kernels F16 estandar en una GPU NVIDIA, ya que los kernels CUDA propios del fork no son correctos en NVIDIA. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion y decision estructurada: devuelve probabilidades por opcion para preguntas de tipo `noul` (si/no), `choice` (opciones nombradas con descripcion) y `score` (niveles ordenados).
- Evaluacion de estados: acepta un `state` en texto o JSON (por ejemplo, observaciones de un episodio robotico y fuerza del gripper).
- Prefill compartido: todas las preguntas de una peticion se resuelven en un unico prefill, lo que reduce coste frente a consultas independientes.
- Atencion block-bidirectional entrenada para las capas de atencion completa, con opcion `--causal` para usar atencion causal estandar.
- Opcion `--debias N` para promediar sobre N desplazamientos ciclicos de las etiquetas de respuesta.
- Generacion de texto conversacional: la etiqueta `conversational` aparece en los tags del Hub, aunque la model card indica que un servidor de chat normal no es la forma prevista de uso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el caso de uso previsto es la evaluacion de decisiones.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion automatica de episodios roboticos: dado un `state` con la tarea, las observaciones y la fuerza del gripper, el modelo devuelve la probabilidad de exito (`noul`), el modo de fallo mas probable (`choice`) y el nivel de progreso alcanzado (`score`). Es el ejemplo exacto que documenta la model card.
- Monitorizacion de agentes en produccion: clasificar si una trayectoria de agente ha cumplido su objetivo y que categoria de fallo domina, usando `choice` con criterios predefinidos.
- Sistemas de recompensa o filtrado de datos: usar las probabilidades de `score` como senal de calidad para ordenar o descartar trayectorias antes de entrenar otros modelos.
- Despliegue en hardware AMD de consumo o integrado: la cuantizacion `Q4_0_ROCMFP4_STRIX` (14.8 GB) esta ajustada para Strix Halo (`gfx1151`), lo que permite ejecutar un modelo de 27B en equipos con memoria unificada de 128 GB.
- Clasificacion de texto con etiquetas personalizadas: cualquier tarea de clasificacion se puede formular como una pregunta `choice` con criterios descritos en lenguaje natural, sin reentrenamiento.
- Calibracion de umbrales de decision: al devolver probabilidades por opcion, permite fijar umbrales de aceptacion o revision humana en flujos automatizados.
- Evaluacion comparativa de politicas: ejecutar el mismo `state` con distintas variantes y comparar las distribuciones de probabilidad entre opciones.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion frente al modelo BF16 (55 GB, perplejidad 6.8738) sobre WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribucion del siguiente token respecto a BF16 (menor es mejor) y "Same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16. Estas cifras miden la fidelidad de los pesos, no la precision de decision, que no se midio.

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `mammoth-1-Q8_0_ROCMFPX.gguf` | 27.8 GB | 6.8803 | 0.0058 | 97.26% | 8 bits, el mas cercano a BF16 |
| `mammoth-1-Q6_K_ROCMFPX.gguf` | 22.2 GB | 6.8779 | 0.0065 | 96.74% | 6 bits, casi tan cercano como 8 bits |
| `mammoth-1-Q4_0_ROCMFP4_STRIX.gguf` | 14.8 GB | 6.9821 | 0.0370 | 90.98% | Recomendado; receta 4 bits para Strix Halo (`gfx1151`) |
| `mammoth-1-Q4_0_ROCMFP4_FAST.gguf` | 14.3 GB | 6.9557 | 0.0379 | 91.21% | El mas pequeno; 4 bits orientado a velocidad (una escala por bloque) |
| `Q3_0_ROCMFPX` (no publicado) | 14.9 GB | 7.0924 | 0.0549 | 89.54% | Mas grande que ambos 4 bits y mas lejos de BF16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card tampoco publica precision de decision para ninguna de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14.3 GB (`Q4_0_ROCMFP4_FAST`), 14.8 GB (`Q4_0_ROCMFP4_STRIX`), 22.2 GB (`Q6_K_ROCMFPX`) y 27.8 GB (`Q8_0_ROCMFPX`), segun el tamano de archivo declarado.
- GPU recomendadas: el autor apunta a GPUs AMD con ROCm, en concreto Strix Halo (`gfx1151`) para la receta `STRIX` y RX 7900 (`gfx1100`) como ejemplo de compilacion con `-DAMDGPU_TARGETS=gfx1100`. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, las variantes de 4 bits (14-15 GB) caben en GPUs AMD de consumo con al menos 16 GB de VRAM, y en equipos Strix Halo con memoria unificada de 128 GB. La variante de 8 bits (27.8 GB) requiere al menos 32 GB.
- Opciones de despliegue: `llama-decide`, herramienta del fork `HarshaVardhan3002/ROCmFPX`, compilada con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`. Requiere un build ROCmFPX de llama.cpp; no es compatible con llama.cpp estandar ni con servidores de chat convencionales. Se ha ejecutado tambien con backend CPU para el ejemplo de la model card.
- Latencia y throughput estimados: no disponible.
- Advertencia de hardware: la model card indica que los archivos no se han probado todavia en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| mammoth-1-ROCmFPX (esta ficha) | ~27B | no disponible | MIT | GGUF ROCmFPX/ROCmFP4, fork llama.cpp | Cuantizacion no oficial de baselabs/mammoth-1 para AMD |
| baselabs/mammoth-1 | ~27B | no disponible | no disponible en la informacion | Checkpoint original BF16 (55 GB) | Modelo base, runtime PyTorch de Base Labs |
| baselabs/elephant-1 (hermano 9B) | 9B | no disponible | no disponible en la informacion | Runtime PyTorch de Base Labs | Usado para validar `llama-decide` frente al runtime original (probabilidades dentro de 0.004) |

No se dispone de datos suficientes para comparar rendimiento (benchmarks) con alternativas de la misma categoria. La model card no menciona modelos de decision comparables adicionales.

## Limitaciones y advertencias

- No es un release oficial de Base Labs ni de Baseten; todo el credito del modelo corresponde a Base Labs.
- Los archivos solo cargan en un build ROCmFPX de llama.cpp; no funcionan con llama.cpp upstream ni con servidores de chat estandar.
- No se han probado en hardware AMD todavia, segun la model card.
- La precision de decision no se ha medido: las metricas publicadas (PPL, KLD, Same top) evaluan fidelidad de pesos sobre texto plano con atencion causal, no exactitud en tareas de decision.
- Los kernels CUDA propios del fork no son correctos en NVIDIA; la evaluacion de calidad se hizo expandiendo a F16, no con los kernels del fork.
- El archivo `Q6_K_ROCMFPX` no es un `Q6_K` estandar de llama.cpp: sus pesos son del tipo ROCmFPX `Q6_0_ROCMFPX` y requieren el mismo fork.
- `Q3_0_ROCMFPX` no se publica porque es mas grande que las variantes de 4 bits y esta mas lejos de BF16.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero al ser una cuantizacion no oficial conviene verificar la licencia del modelo base `baselabs/mammoth-1`, que no aparece en la informacion disponible.
- Para produccion, la model card advierte explicitamente de que un servidor de chat normal no es la forma adecuada de usar este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/mammoth-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/mammoth-1
- Repositorio ROCmFPX (herramienta `llama-decide`): https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX (formatos): https://github.com/charlie12345/ROCmFPX
- Otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
