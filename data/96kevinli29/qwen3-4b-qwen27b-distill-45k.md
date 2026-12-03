# 96kevinli29/Qwen3-4B-Qwen27B-Distill-45k

## Resumen

Qwen3-4B-Qwen27B-Distill-45k es un ajuste fino supervisado (SFT de parametros completos) del modelo base Qwen/Qwen3-4B-Base, publicado por el usuario 96kevinli29 en Hugging Face. El objetivo del ajuste es especializar al modelo en la resolucion de problemas matematicos mediante razonamiento largo paso a paso (long chain-of-thought), destilando trazas de razonamiento generadas por un modelo mayor (Qwen3.8-27B en modo thinking) y filtradas por correccion verificada.

El modelo emplea la plantilla de chat de Qwen y produce la respuesta dentro de etiquetas think, tras lo cual emite la solucion final encerrada en `\boxed{}`. Se trata, por tanto, de un modelo de 4.022 millones de parametros orientado exclusivamente a matematicas, sin ajuste para seguridad conversacional ni para uso de herramientas.

Su relevancia radica en que demuestra una tecnica de destilacion de razonamiento (distillation de trazas long-cot) sobre un modelo pequeno y con licencia Apache 2.0, lo que permite desplegar razonamiento matematico de varios pasos en hardware modesto. No obstante, el propio autor advierte de que solo el primer checkpoint fue evaluado de forma parcial y de que el modelo raiz no cuenta con evaluacion de benchmarks publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16k durante el entrenamiento; uso recomendado con max_model_len=20480 en vLLM |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parametros. Sobre el se aplico un ajuste fino de parametros completos (full-parameter SFT) durante 3 epocas, con tasa de aprendizaje 2e-5 y longitud de secuencia de hasta 16k tokens. El conjunto de entrenamiento consta de aproximadamente 45.000 problemas matematicos con trazas de razonamiento largas, generadas por Qwen3.8-27B en modo thinking y filtradas para conservar unicamente aquellas con resultado verificado como correcto.

El formato de entrenamiento sigue la plantilla de chat de Qwen: el turno del asistente se compone de un bloque de etiquetas think seguido de la solucion final, y el prompt del usuario se sufija con la instruccion "Please reason step by step, and put your final answer within \boxed{}.". El token de fin de secuencia se fija a `<|im_end|>`. La innovacion principal es la destilacion de trazas long-cot desde un modelo de 27B a uno de 4B, lo que transfiere patrones de razonamiento extendido a un modelo mucho mas ligero.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso mediante cadenas de pensamiento largas (long-cot).
- Resolucion de problemas matematicos con salida final estructurada en `\boxed{}`.
- Modo thinking: el modelo razona dentro de etiquetas think antes de emitir la respuesta final.
- Generacion de texto conversacional segun la plantilla de chat de Qwen.
- Soporte de tool calling / function calling: no disponible (el autor indica que no esta ajustado para uso de herramientas).
- Soporte de agentes y razonamiento multi-paso general: no disponible; el razonamiento multi-paso se limita al dominio matematico.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales adicionales (vision, audio): no disponibles.

## Casos de uso

- Resolucion automatizada de problemas matematicos: el modelo genera una traza de razonamiento completa y una respuesta final en `\boxed{}`, lo que facilita la extraccion automatica de resultados en pipelines de correccion.
- Generacion de datasets de razonamiento matematico: puede emplearse para producir trazas long-cot sinteticas que sirvan como datos de entrenamiento o aumentacion para otros modelos.
- Tutoria matematica paso a paso: su formato de razonamiento explicito permite mostrar al estudiante el desarrollo completo de la solucion, no solo el resultado.
- Evaluacion de tecnicas de destilacion: sirve como caso de estudio para investigar la transferencia de razonamiento desde modelos de 27B a modelos de 4B con licencia permisiva.
- Despliegue en hardware modesto para inferencia matematica: al ser un modelo de 4B con licencia Apache 2.0, puede ejecutarse en GPUs de consumo para tareas de resolucion de problemas sin dependencia de APIs externas.
- Verificacion y generacion de soluciones en entornos educativos o de investigacion: su salida estructurada permite integrarlo en herramientas de autoevaluacion de ejercicios matematicos.

## Benchmarks y rendimiento

El autor solo reporta una comprobacion parcial del primer checkpoint (step 703): AIME 2026 con avg@32 de 8,8 (%). El checkpoint raiz (step 2109, 3 epocas) y el resto de checkpoints no fueron evaluados con benchmarks. No se han publicado resultados completos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Benchmark | Checkpoint | Resultado |
|---|---|---|
| AIME 2026 (avg@32) | step 703 | 8,8 % |
| Resto de benchmarks | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB solo para pesos, mas memoria para KV cache; con contexto de 16k-20k el consumo total puede superar los 16-20 GB.
- GPU recomendadas para precision completa y contexto largo: A100 (40/80 GB), H100, L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: vLLM (ejemplo oficial del autor con `max_model_len=20480`), transformers; llama.cpp/Ollama/TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles; el autor advierte de que muchas respuestas a problemas dificiles agotan el presupuesto de 16k tokens antes de responder, lo que incrementa la latencia en esos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Qwen27B-Distill-45k | 4,02B | 16k entrenamiento / 20k en vLLM | Matematicas long-cot destilado | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4,02B | no disponible en la informacion | Base generalista | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (modelo profesor) | no disponible | no disponible | Razonamiento thinking | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional ni para uso de herramientas (tool use).
- Riesgo de alucinacion en dominios fuera de las matematicas y en problemas matematicos fuera de la distribucion de entrenamiento.
- Muchas respuestas a problemas dificiles agotan el presupuesto de 16k tokens antes de emitir la respuesta final, lo que provoca fallos por truncamiento.
- Solo se evaluo de forma parcial el primer checkpoint (step 703); el checkpoint raiz y el resto no tienen evaluacion publicada, por lo que su rendimiento real es incierto.
- Soporte limitado al ingles; no se documentan capacidades multilingues.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Modelo de 4B: capacidad de razonamiento acotada en comparacion con el modelo profesor de 27B del que se destilaron las trazas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen27B-Distill-45k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
