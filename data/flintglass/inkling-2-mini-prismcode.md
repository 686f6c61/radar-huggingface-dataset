# flintglass/Inkling-2-Mini-PrismCode

## Resumen

Flintglass Inkling-2-Mini-PrismCode es un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini` (Apache-2.0), especializado en generacion de codigo Python verificado por ejecucion. Lo desarrolla el usuario independiente flintglass como parte de su coleccion "Prism Open-Source Agent & RAG Stack". El modelo resuelve el problema de la calidad y verbosidad en la generacion de codigo: parte de un base de 26.388 millones de parametros y lo entrena mediante RLVR (Reinforcement Learning with Verifiable Rewards) puramente on-policy, sin SFT sintetico ni destilacion de modelos propietarios.

La relevancia del modelo reside en su metodologia y en los resultados reportados: mejora HumanEval+ de 75,00% a 87,80% (+12,80 puntos) y reduce el numero de tokens de salida en un 47%, lo que se traduce en una inferencia aproximadamente 1,9 veces mas rapida. El modelo mantiene la licencia Apache-2.0 del base y se distribuye tambien en cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K) para inferencia local.

Se trata de un modelo multimodal image-text-to-text segun sus tags, con pipeline declarado de text-generation y soporte unicamente para ingles. Su punto fuerte es el codigo Python, no el razonamiento general ni el multilingueismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de `thinkingmachines/Inkling-2-Mini`); detalles internos no disponibles |
| Parametros totales | 26.388.641.280 (~26,4 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); bfloat16 para pesos completos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo secundario |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Tamano del repo | 54,9 GB |
| Tag de pipeline | text-generation (tags incluyen image-text-to-text) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `thinkingmachines/Inkling-2-Mini`, un transformer decoder-only de aproximadamente 26,4 mil millones de parametros. No se publican en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto del base. Los tags indican capacidades image-text-to-text, aunque el pipeline declarado es text-generation.

El entrenamiento es un RLVR puramente on-policy con el algoritmo PPO-Clipped GRPO: `r=32`, 40 pasos, `K=8` rollouts por prompt, 32 prompts por paso y scheduler de learning rate coseno de `3e-5` a `3e-6`. La innovacion clave es el verificador de ejecucion en vivo: cada rollout se ejecuta en un subproceso Python aislado contra tests unitarios reales de problemas de codigo de pesos abiertos permisivos, sin solapamiento con HumanEval+/MBPP+ y sin completions de LLM propietarios. El reward shaping asigna `+1,00` si pasan todos los tests, `+0,08` por bloque de codigo limpio, `+0,05` por solucion concisa (<= 240 tokens) y `-0,15` por error de sintaxis Python. No hubo SFT sintetico ni destilacion propietaria.

## Capacidades

- Generacion de codigo Python con verificacion por ejecucion de tests unitarios.
- Razonamiento de codigo orientado a soluciones concisas (penalizacion de salidas largas durante el entrenamiento).
- Soporte de modo de razonamiento configurable via `reasoning_effort` en el chat template (los ejemplos usan `0.0`).
- Capacidad multimodal image-text-to-text segun los tags del modelo (no detallada en la model card).
- Generacion de texto conversacional en ingles.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte explicito de agentes multi-paso.
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso

- Generacion de funciones Python en produccion: el modelo produce codigo conciso y verificado por ejecucion, adecuado para autocompletar o generar utilidades en pipelines de CI/CD donde la correccion funcional es critica.
- Asistente de coding en IDE: con salidas un 47% mas cortas que el base, reduce latencia y coste por token en integraciones de autocompletado.
- Generacion de tests unitarios y edge cases: el entrenamiento contra EvalPlus (80x mas tests de borde) lo hace util para proponer casos limite en funciones existentes.
- Refactorizacion y simplificacion de codigo: la recompensa por concision (<= 240 tokens) favorece soluciones compactas y legibles.
- Evaluacion automatizada de soluciones: puede usarse como generador de candidatos en harness de evaluacion tipo EvalPlus o HumanEval.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF Q4_K_M permiten ejecucion en hardware consumer via llama.cpp u Ollama para asistencia de codigo offline.
- Educacion y revision de codigo: explicacion y correccion de funciones Python en ingles, con respuestas breves.

## Benchmarks y rendimiento

Resultados EvalPlus strict reportados por el autor (greedy, `temperature=0.0`, `reasoning_effort=0.0`, `max_tokens=1024`, 542 tareas):

| Benchmark | Tareas | Base `Inkling-2-Mini` | PrismCode | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus strict) | 164 | 75,00% (123/164) | 87,80% (144/164) | +12,80 pts | 610,0 -> 319,0 (-48%) |
| MBPP+ (EvalPlus strict) | 378 | 76,46% (289/378) | 78,84% (298/378) | +2,38 pts | 442,8 -> 238,3 (-46%) |
| EvalPlus macro average | 542 | 75,73% | 83,32% | +7,59 pts | 526,4 -> 278,7 (-47%) |
| EvalPlus micro average | 542 | 76,01% (412/542) | 81,55% (442/542) | +5,54 pts | — |

Baselines en `PrismCode-Hard` citados por el autor: `Gemma-4-31B-IT` 90,76%, `GPT-OSS-120B †` 89,95%, `DeepSeek-V3.2` 83,15%, `Qwen3.6-35B-A3B †` 83,15%, `Qwen3.8-27B` 81,25%. No se reportan resultados de MMLU, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 53 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPU de 80 GB (A100 80GB, H100) o multi-GPU.
- Cuantizacion GGUF Q4_K_M: alrededor de 15-17 GB estimados; Q5_K_M y Q6_K algo superiores (estimaciones, no confirmadas en la model card).
- GPU consumer: Q4_K_M podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen limitado; en GPUs de 16 GB probablemente no.
- Despliegue: `transformers` (ejemplo oficial con `trust_remote_code=True`), llama.cpp y Ollama via los GGUF; no se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; el autor reporta inferencia ~1,9x mas rapida que el base por la reduccion de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo (EvalPlus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismCode | ~26,4 B | no disponible | 83,32% macro (reportado) | Apache-2.0 | HF (safetensors + GGUF) |
| Inkling-2-Mini (base) | ~26,4 B | no disponible | 75,73% macro (reportado) | Apache-2.0 | HF |
| Qwen3.8-27B | 27 B (aprox.) | no disponible | 81,25% en PrismCode-Hard (citado) | no disponible | HF |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 90,76% en PrismCode-Hard (citado) | no disponible | HF |

Nota: los porcentajes de Qwen3.8-27B y Gemma-4-31B-IT corresponden a `PrismCode-Hard`, no a EvalPlus, por lo que no son directamente comparables con la fila EvalPlus del modelo.

## Limitaciones y advertencias

- Entrenado exclusivamente para Python; el rendimiento en otros lenguajes no esta evaluado y probablemente sea inferior.
- Solo soporta ingles segun el campo `language`.
- El autor advierte que las tareas de test de `PrismCode-Hard` comparten el mismo pipeline generador sintetico que el split de entrenamiento (problemas disjuntos, pero no OOD humano independiente), y que la seleccion de checkpoints uso monitoreo de validacion/benchmark: riesgo de sobreajuste al benchmark.
- Riesgo de alucinacion en APIs, librerias y firmas de funciones no vistas durante el entrenamiento.
- La atribucion CC BY 4.0 de `nvidia/OpenCodeInstruct` debe respetarse en usos derivados de las mezclas de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de atribucion del upstream.
- No se documentan longitudes de contexto ni limites de tokens de entrada; planificar produccion sin asumir ventanas largas.
- Modelo de nicho con 149 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado.
- No se documenta soporte de tool calling ni de agentes, pese a formar parte del stack "Agent & RAG" del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-GGUF
- Coleccion Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento citado: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- EvalPlus (benchmark): https://github.com/evalplus/evalplus
