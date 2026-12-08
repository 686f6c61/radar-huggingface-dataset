# flintglass/PrismCode-35B-A3B

## Resumen

PrismCode-35B-A3B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por flintglass, orientado especificamente a la generacion de codigo Python verificado por ejecucion. Parte de una arquitectura MoE (Mixture of Experts) con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite una velocidad de inferencia propia de un modelo de clase 3B manteniendo la capacidad de un modelo de 35B. El modelo se distribuye bajo licencia Apache-2.0.

El modelo ha sido entrenado mediante GRPO (Group Relative Policy Optimization) on-policy con PPO-clipped, usando como recompensa la ejecucion aislada de tests unitarios en subprocesos. Su objetivo es mejorar la precision en tareas de codigo medidas con los suites estrictos de EvalPlus (HumanEval+ y MBPP+), que incluyen 80 veces mas casos limite que los benchmarks estandar. Segun la model card, alcanza un 89,63% en HumanEval+ strict y un 78,57% en MBPP+ strict, con una reduccion del 15% en tokens generados en MBPP+ respecto al modelo base.

Es relevante ahora porque demuestra que un ajuste fino con RL verificable sobre un MoE de 3B activos puede superar ligeramente a su base en tareas de codigo manteniendo el coste de inferencia de un modelo pequeno, y porque se ofrece con cuantizaciones GGUF (Q4_K_M, Q6_K) para despliegue en hardware consumer. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), basado en Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (3B active, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (repo flintglass/PrismCode-35B-A3B-GGUF); pesos originales en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.6-35B-A3B: un transformer con mezcla de expertos que activa aproximadamente 3B parametros de los 35,95B totales por token, lo que reduce el coste computacional de inferencia. El ajuste fino se realizo con GRPO on-policy con clipping tipo PPO (r=32, 20 pasos, K=8 rollouts por prompt), usando como funcion de recompensa la ejecucion de tests unitarios en subprocesos aislados, sin penalizacion por acortamiento de tokens. Esto incentiva soluciones correctas y concisas.

El entrenamiento emplea mezclas que incluyen nvidia/OpenCodeInstruct (NVIDIA), sujetas a atribucion CC BY 4.0. La model card indica que la seleccion de checkpoints se monitorizo con validacion y benchmarks, y que las tareas de test de PrismCode-Hard comparten el mismo pipeline de generacion sintetica que el split de entrenamiento (problemas disjuntos, no OOD humano independiente), lo que es un caveat metodologico relevante. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de codigo Python, con enfasis en funciones y tareas verificables por tests unitarios.
- Razonamiento de codigo y resolucion de problemas de programacion (EvalPlus strict).
- Generacion de texto conversacional (pipeline text-generation).
- Soporte de modo sin thinking (enable_thinking=False) en la plantilla de chat, usado en la evaluacion.
- Capacidad multimodal declarada por el tag image-text-to-text heredado del modelo base; no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: entrenamiento con recompensa de ejecucion de tests unitarios (RLVR/GRPO).

## Casos de uso

- Generacion de funciones Python en produccion: el modelo puede generar funciones completas y verificar su correccion con tests unitarios, adecuado para pipelines de CI/CD donde se ejecutan las pruebas automaticamente.
- Asistente de programacion en IDE: con 3B parametros activos, la latencia es compatible con autocompletado y sugerencias interactivas en entornos de desarrollo.
- Resolucion de problemas de codigo tipo benchmark (HumanEval+/MBPP+): util para evaluacion interna de pipelines de generacion de codigo y para tareas de sintesis de funciones con casos limite.
- Generacion de tests unitarios: el modelo, entrenado con recompensa de ejecucion, puede producir casos de prueba para funciones existentes y validar su comportamiento.
- Despliegue en hardware consumer: las cuantizaciones GGUF Q4_K_M y Q6_K permiten ejecutar el modelo en GPUs de consumo mediante llama.cpp u Ollama, con velocidad de clase 3B.
- Procesamiento por lotes de tareas de codigo: la reduccion del 15% en tokens en MBPP+ respecto al base mejora el throughput en generacion masiva de soluciones.
- Fine-tuning adicional o investigacion en RLVR: al ser Apache-2.0 y con receta GRPO documentada, sirve como punto de partida para experimentos de RL verificable en codigo.

## Benchmarks y rendimiento

Resultados EvalPlus strict (greedy, temperature=0.0, enable_thinking=False), segun la model card:

| Benchmark | Tareas | Base Qwen3.6-35B-A3B | PrismCode-35B-A3B | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (strict) | 164 | 89,02% (146/164) | 89,63% (147/164) | +0,61 pts | 271,2 -> 263,3 (-3%) |
| MBPP+ (strict) | 378 | 78,04% (295/378) | 78,57% (297/378) | +0,53 pts | 178,9 -> 152,4 (-15%) |
| EvalPlus macro average | 542 | 83,53% | 84,10% | +0,57 pts | — |
| EvalPlus micro average | 542 | 81,37% (441/542) | 81,92% (444/542) | +0,55 pts | — |

Baselines verificados en PrismCode-Hard (leaderboard.json, segun model card): Gemma-4-31B-IT 90,76%, GPT-OSS-120B (†) 89,95%, DeepSeek-V3.2 83,15%, Qwen3.6-35B-A3B (†) 83,15%, Qwen3.8-27B 81,25%. No se proporcionan los resultados de PrismCode-35B-A3B en PrismCode-Hard en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 35,95B parametros requieren aproximadamente 72 GB de VRAM (el repo pesa 71,9 GB), por lo que no cabe en GPUs consumer en precision completa.
- Cuantizacion GGUF Q4_K_M: aproximadamente 20-22 GB, viable en GPUs de 24 GB (RTX 3090/4090) con posible offload parcial.
- Cuantizacion GGUF Q6_K: aproximadamente 28-30 GB, requiere GPUs de 32 GB o superiores.
- GPU recomendadas: A100 80GB, H100 80GB para bfloat16; RTX 4090/3090 para Q4_K_M.
- Cabe en consumer GPU: si, con cuantizacion Q4_K_M en 24 GB; Q6_K en 32 GB.
- Opciones de despliegue: transformers (bfloat16), llama.cpp y Ollama (GGUF), vLLM y TGI (formato safetensors, sujeto a soporte de la arquitectura qwen3_5_moe).
- Latencia y throughput: no disponibles; la model card indica velocidad de inferencia de clase 3B por los 3B parametros activos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | EvalPlus / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismCode-35B-A3B | 35,95B | ~3B | no disponible | HumanEval+ 89,63%; MBPP+ 78,57% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.6-35B-A3B (base) | 35,95B | ~3B | no disponible | HumanEval+ 89,02%; MBPP+ 78,04% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B (segun nombre) | no disponible | no disponible | PrismCode-Hard 90,76% | no disponible | no disponible |
| Qwen3.8-27B | 27B (segun nombre) | no disponible | no disponible | PrismCode-Hard 81,25% | no disponible | no disponible |

Los datos de Gemma-4-31B-IT y Qwen3.8-27B provienen del leaderboard citado en la model card y corresponden a PrismCode-Hard, no a EvalPlus, por lo que no son directamente comparables con las cifras de EvalPlus de PrismCode.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion en codigo: aunque el entrenamiento usa recompensa de ejecucion, el modelo puede generar soluciones incorrectas que pasen tests parciales; se recomienda validacion con tests propios.
- Caveat metodologico: las tareas de test de PrismCode-Hard comparten pipeline de generacion sintetica con el split de entrenamiento (problemas disjuntos, no OOD humano independiente), y la seleccion de checkpoints uso monitorizacion de benchmarks, lo que puede inflar las cifras.
- La mejora sobre el modelo base es modesta (+0,57 pts en macro average de EvalPlus), por lo que el beneficio frente al base debe evaluarse en el caso de uso concreto.
- Atribucion obligatoria: las mezclas de entrenamiento con nvidia/OpenCodeInstruct estan sujetas a CC BY 4.0 (credito a NVIDIA OpenCodeInstruct).
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribucion correspondiente.
- El contexto maximo no esta documentado en la informacion disponible, lo que limita la planificacion de casos con entradas largas.
- El modelo tiene pocas descargas (185) y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-35B-A3B-GGUF
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento citado: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
