# flintglass/PrismCode-27B

## Resumen

PrismCode-27B es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario flintglass, orientado especificamente a la generacion de codigo Python verificado por ejecucion. El modelo se entrena mediante RLVR (Reinforcement Learning with Verifiable Rewards) usando el algoritmo GRPO con PPO-clipped, sin SFT sintetico ni destilacion de modelos propietarios. Su objetivo es mejorar la precision en tareas de programacion evaluadas con los conjuntos EvalPlus estrictos, que incluyen tests unitarios de casos limite significativamente mas duros que HumanEval y MBPP estandar.

Con 27.781.427.952 parametros totales y un tamano de repositorio de 55,6 GB en safetensors, el modelo se posiciona como un especialista en codigo dentro de la familia "Flintglass 27B Quartet", que incluye tambien PrismAgent-27B, PrismVerify-27B y PrismSQL-27B. Su relevancia actual radica en que demuestra que el RLVR on-policy con recompensas de ejecucion reales puede mejorar la resolucion de tareas de codigo sin recurrir a datos sinteticos de SFT, manteniendo la licencia Apache-2.0 del modelo base.

La model card reporta mejoras medibles sobre el base en EvalPlus: +1,22 puntos en HumanEval+ y +1,32 puntos en MBPP+, con una reduccion del 28% en tokens generados en MBPP+. Aunque las mejoras son modestas en terminos absolutos, la reduccion de tokens y el enfoque de entrenamiento sin destilacion lo hacen interesante para pipelines de generacion de codigo donde el coste por token importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.8-27B, tag qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repositorio separado); bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en flintglass/PrismCode-27B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de la familia Qwen3, y se especializa mediante RLVR con el algoritmo GRPO en variante PPO-clipped. La configuracion de entrenamiento reportada incluye `r=32`, 20 pasos, `K=8` rollouts por prompt y una recompensa basada en la ejecucion de tests unitarios en subproceso aislado. No se aplica penalizacion por acortamiento de tokens, lo que permite al modelo aprender a ser mas conciso sin sesgar la recompensa hacia respuestas cortas artificialmente.

El entrenamiento es "pure on-policy", es decir, las rollouts se generan con la politica actual del modelo en cada paso, y no se utilizan datos de SFT sintetico ni destilacion de modelos propietarios. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset de prompts ni si se aplico RLHF o DPO adicional. Tampoco se especifica si se emplearon innovaciones como decodificacion especulativa o atencion lineal; el tag `qwen3_5` sugiere la arquitectura base, pero no se aportan detalles adicionales.

## Capacidades

- Generacion de codigo Python: funcion principal del modelo, entrenado especificamente para resolver tareas de programacion con tests unitarios estrictos.
- Razonamiento sobre algoritmos: la model card incluye ejemplos de funciones con requisitos de complejidad (por ejemplo, merge de intervalos en O(n log n)).
- Generacion de texto conversacional: pipeline declarado como text-generation y conversational, con plantilla de chat via `apply_chat_template`.
- Modo sin thinking: la evaluacion se realiza con `enable_thinking=False`, lo que sugiere que el modelo base soporta etiquetas think y este ajuste se evalua en modo directo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo `language: en`.
- Capacidades especiales: verificacion por ejecucion como reward durante el entrenamiento; no se declaran capacidades de vision o audio pese al tag image-text-to-text del repositorio.

## Casos de uso

- Generacion de funciones Python en produccion: el modelo puede generar funciones con requisitos algoritmicos concretos (por ejemplo, merge de intervalos, parsing, transformaciones de datos) y se ha entrenado con recompensas de tests unitarios, lo que reduce la tasa de errores en casos limite frente al base.
- Asistente de coding en IDE: integrado via transformers o endpoints compatibles, puede completar funciones y snippets en Python con una reduccion del 28% en tokens generados en MBPP+, lo que disminuye la latencia y el coste por completion.
- Generacion de tests unitarios: aunque el modelo esta orientado a resolver tareas, su entrenamiento con EvalPlus estricto lo hace util para proponer casos de prueba adicionales en pipelines de CI.
- Refactorizacion automatizada: puede reescribir funciones existentes para cumplir requisitos de complejidad o estilo, usando la plantilla de chat para recibir el codigo original y las instrucciones.
- Educacion y tutoria de programacion: al ser conversacional y generar codigo comentado, puede usarse en entornos de aprendizaje para explicar soluciones paso a paso en ingles.
- Evaluacion comparativa de modelos de codigo: sirve como referencia de RLVR on-policy sin SFT sintetico para investigadores que quieran reproducir o comparar tecnicas de entrenamiento con recompensas verificables.
- Despliegue en entornos con recursos limitados: la disponibilidad de GGUF Q4_K_M, Q5_K_M y Q6_K permite ejecutar el modelo en GPUs de consumo o en CPU con llama.cpp/Ollama, aunque con perdida de precision respecto a bfloat16.

## Benchmarks y rendimiento

Resultados reportados en la model card con decodificacion greedy (`temperature=0.0`, `enable_thinking=False`) sobre EvalPlus estricto:

| Benchmark | Tareas | Qwen/Qwen3.8-27B (base) | PrismCode-27B | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus strict) | 164 | 88,41% (145/164) | 89,63% (147/164) | +1,22 pts | 272,1 -> 247,9 (-9%) |
| MBPP+ (EvalPlus strict) | 378 | 78,57% (297/378) | 79,89% (302/378) | +1,32 pts | 154,2 -> 111,6 (-28%) |
| EvalPlus macro average | 542 | 83,49% | 84,76% | +1,27 pts | no disponible |
| EvalPlus micro average | 542 | 81,55% (442/542) | 82,84% (449/542) | +1,29 pts | no disponible |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 64-80 GB de VRAM.
- GPU recomendadas para bfloat16: A100 80GB, H100 80GB, o multiples GPUs con `device_map="auto"`.
- Cuantizaciones GGUF: Q4_K_M, Q5_K_M y Q6_K permiten reducir el footprint; Q4_K_M podria caber en GPUs de consumo de 24 GB (RTX 3090/4090) con contexto limitado, aunque no se especifican tamanos exactos por cuantizacion.
- Cabe en consumer GPU: si, en formato GGUF Q4_K_M o Q5_K_M en GPUs de 24 GB o superiores; en bfloat16 no cabe en GPUs de consumo.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`), llama.cpp/Ollama mediante GGUF, y presumiblemente vLLM/TGI por compatibilidad con transformers, aunque no se confirma en la model card.
- Latencia y throughput estimados: no disponibles; la reduccion del 28% en tokens medios en MBPP+ sugiere menor latencia por tarea en ese benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| PrismCode-27B | 27,78B | no disponible | 89,63% | 79,89% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | 88,41% | 78,57% | Apache-2.0 | Hugging Face |
| PrismAgent-27B (flintglass) | 27B (por nombre) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| PrismSQL-27B (flintglass) | 27B (por nombre) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos hermanos ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion en Python: el entrenamiento se centra en tareas EvalPlus de Python; el rendimiento en otros lenguajes no esta documentado.
- Idioma: solo se declara soporte de ingles (`language: en`); el rendimiento en castellano no esta verificado.
- Mejoras modestas: las ganancias sobre el base son de +1,22 a +1,32 puntos en EvalPlus, por lo que no debe esperarse una mejora dramatica en codigo general.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs inexistentes o soluciones que pasan tests superficiales pero fallan en produccion; se recomienda verificacion por ejecucion.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion; el modelo base Qwen/Qwen3.8-27B tambien es Apache-2.0.
- Sin datos de sesgos: la model card no documenta evaluaciones de sesgo, toxicidad o seguridad.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita la planificacion de casos de uso con documentos largos.
- Repositorio con pocas descargas (339) y 0 likes en el momento de la consulta: menor validacion comunitaria que modelos establecidos.
- Tag image-text-to-text en el repositorio sin capacidades de vision declaradas: posible inconsistencia de metadatos que conviene verificar antes de asumir soporte multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo hermano PrismAgent-27B: https://huggingface.co/flintglass/PrismAgent-27B
- Modelo hermano PrismVerify-27B: https://huggingface.co/flintglass/PrismVerify-27B
- Modelo hermano PrismSQL-27B: https://huggingface.co/flintglass/PrismSQL-27B
