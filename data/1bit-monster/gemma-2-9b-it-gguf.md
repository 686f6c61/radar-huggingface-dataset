# 1bit-MONSTER/gemma-2-9b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-2-9b-it-GGUF` es un repositorio de redistribución del modelo Gemma 2 9B Instruct de Google en formato GGUF cuantizado a Q4_K_M. No se trata de un modelo nuevo ni de una cuantización propia: el autor re-hospeda los bytes generados por bartowski en una revisión concreta, sin modificarlos, y añade mediciones de rendimiento para su motor de inferencia propietario ("1bit engine") sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con iGPU Radeon 8060S).

El modelo base, Gemma 2 9B Instruct, es un transformer decoder-only de 9.241.705.984 parámetros con ventana de contexto de 8.192 tokens, entrenado por Google con datos de hasta 8 billones de tokens y optimizado mediante RLHF y DPO. Es un modelo instructivo multilingüe, con soporte destacado para inglés y varios idiomas europeos, pensado para despliegue en entornos con recursos moderados.

Su relevancia práctica radica en que permite ejecutar un modelo de 9B parámetros en formato GGUF Q4_K_M (aproximadamente 5,8 GB) sobre GPUs integradas y tarjetas de consumo mediante llama.cpp u Ollama, manteniendo la licencia original de Google (Gemma Terms of Use) y ofreciendo cifras de rendimiento medidas en un caso real concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (modelo base) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponibles en la ficha del repo; el modelo base soporta principalmente ingles y varios idiomas europeos |
| Licencia | Gemma Terms of Use (Google) |
| Formato de pesos | GGUF (`gemma-2-9b-it-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 2 9B Instruct, un transformer decoder-only denso de 9,24 mil millones de parámetros desarrollado por Google. Gemma 2 introduce innovaciones como atención con ventana deslizante alternada (sliding window attention) y logit soft-capping, que mejoran la estabilidad y la eficiencia en inferencia respecto a Gemma 1. El entrenamiento se realizó sobre aproximadamente 8 billones de tokens de datos mayoritariamente en inglés, seguido de ajuste instructivo con RLHF y DPO.

Este repositorio concreto no contiene información sobre el proceso de cuantización más allá de la referencia a bartowski como autor de la cuantización Q4_K_M. El autor declara explícitamente que los bytes se re-hospedan sin cambios en la revisión `d731033f3dc4018261fd39896e50984d398b4ac5`. La innovación del repo no es técnica sobre el modelo, sino la publicación de mediciones reproducibles en hardware Strix Halo con el motor 1bit.

## Capacidades

- Generación de texto conversacional en modo instructivo (chat multi-turno).
- Razonamiento y comprensión de instrucciones complejas.
- Generación y comprensión de código en lenguajes habituales.
- Razonamiento matemático de nivel medio.
- Capacidades multilingües del modelo base (inglés y varios idiomas europeos; el repo no detalla la lista exacta).
- Soporte de contexto largo de hasta 8.192 tokens.
- Compatibilidad con endpoints y runners que acepten GGUF (llama.cpp, Ollama, etc.).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles o equipos con GPU integrada: con 5,8 GB en Q4_K_M cabe en iGPUs como la Radeon 8060S y permite ejecutar un chatbot de 9B sin GPU dedicada, usando llama.cpp u Ollama.
- Generación de código en entornos con restricciones de red: el modelo puede integrarse en editores o scripts locales para autocompletado y explicación de código, evitando enviar datos a servicios externos.
- Resumen y análisis de documentos de hasta 8.192 tokens: útil para resumir artículos, informes o hilos de correo en pipelines internos con contexto moderado.
- Prototipado rápido de aplicaciones RAG: el GGUF se carga con llama.cpp y se conecta a un almacén vectorial sin necesidad de infraestructura de GPU dedicada.
- Evaluación comparativa de motores de inferencia: el repo publica cifras de pp512 y tg128 en Strix Halo, lo que permite usar este archivo como referencia reproducible para comparar backends (llama.cpp, Vulkan, HRX).
- Educación e investigación en IA local: al ser un modelo instructivo de tamaño medio y licencia permisiva con condiciones, es adecuado para prácticas de ajuste fino ligero, prompting y estudio de cuantización en laboratorios sin grandes presupuestos.
- Despliegue en edge computing y dispositivos embebidos con memoria unificada: el tamaño reducido tras cuantización Q4_K_M lo hace viable en mini-PCs y placas con APU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí incluye mediciones de rendimiento de inferencia en hardware Strix Halo:

| Metrica | Valor | Contexto |
|---|---|---|
| pp512 (prefill) | 326 ± 2 tok/s | AMD Ryzen AI Max+ 395, llama.cpp build `5776842df`, `--device HRX0 -ngl 99` |
| tg128 (generacion) | 12 ± 0,1 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, backend retirado) | 960 tok/s | Medicion anterior de 2026-09 |
| tg128 (Vulkan, backend retirado) | 28,4 tok/s | Medicion anterior de 2026-09 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB para el archivo Q4_K_M, más overhead del contexto (del orden de varios cientos de MB adicionales según longitud de secuencia).
- GPU recomendadas: el autor ha medido sobre AMD Ryzen AI Max+ 395 con iGPU Radeon 8060S (memoria unificada). Por tamaño, cabe en GPUs de consumo con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM; también en iGPUs con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (ruta GGUF estándar), Ollama, y el motor 1bit (`1bit serve -m gemma-2-9b-it-Q4_K_M.gguf --device hrx`). vLLM y TGI no son la ruta natural para GGUF Q4_K_M, aunque existen integraciones parciales.
- Latencia y throughput estimados: en Strix Halo con el motor 1bit, 12 tok/s de generación y 326 tok/s de prefill; con el backend Vulkan retirado se midieron 28,4 tok/s de generación y 960 tok/s de prefill. En GPU dedicada de gama alta se espera throughput notablemente superior, aunque no hay mediciones publicadas en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-2-9b-it-GGUF (este repo) | 9,24 B | 8.192 | GGUF Q4_K_M | Gemma Terms of Use | Hugging Face, 646 descargas |
| bartowski/gemma-2-9b-it-GGUF | 9,24 B | 8.192 | GGUF (multiples cuantizaciones) | Gemma Terms of Use | Hugging Face, origen de esta cuantizacion |
| google/gemma-2-9b-it | 9,24 B | 8.192 | safetensors (pesos originales) | Gemma Terms of Use | Hugging Face, modelo oficial |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 | safetensors, GGUF en mirrors | Llama 3.1 Community License | Hugging Face, oficial y mirrors |

## Limitaciones y advertencias

- Es un mirror: el autor no ha cuantizado ni modificado el archivo; cualquier problema de la cuantización Q4_K_M de bartowski se hereda tal cual.
- Solo se publica una variante de cuantización (Q4_K_M); no hay opciones de mayor o menor precisión en este repo.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y una política de usos prohibidos; es obligatorio revisar ambas antes de desplegar en producción.
- El modelo base tiene una ventana de contexto de 8.192 tokens, inferior a la de modelos competidores recientes (Llama 3.1 8B ofrece 128K), lo que limita tareas de contexto largo.
- El modelo base está entrenado mayoritariamente en inglés; el rendimiento en castellano y otros idiomas puede ser inferior.
- Riesgo de alucinación inherente a modelos de 9B parámetros sin mecanismos de verificación; no debe usarse como fuente de verdad en dominios críticos sin validación humana.
- Las cifras de rendimiento publicadas corresponden a un único entorno (Strix Halo) y a una build concreta de llama.cpp; no son extrapolables sin medir en el hardware objetivo.
- El repositorio tiene 0 likes y 646 descargas; no cuenta con validación comunitaria amplia.
- No se documentan capacidades de tool calling ni de agentes; si el caso de uso las requiere, debe verificarse empíricamente antes de asumirlas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-9b-it-GGUF
- Modelo base oficial: https://huggingface.co/google/gemma-2-9b-it
- Cuantización original de bartowski: https://huggingface.co/bartowski/gemma-2-9b-it-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia 1bit: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
