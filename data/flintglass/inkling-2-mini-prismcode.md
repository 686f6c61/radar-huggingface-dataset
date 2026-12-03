# flintglass/Inkling-2-Mini-PrismCode

## Resumen

Inkling-2-Mini-PrismCode es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Se trata de un modelo multimodal de tipo image-text-to-text (aunque su uso principal documentado es la generación de código Python) con 26.388.641.280 parámetros totales, según los pesos en safetensors. El objetivo del ajuste es mejorar la capacidad de resolución de problemas de programación en Python mediante aprendizaje por refuerzo con verificación de ejecución (RLVR), sin recurrir a SFT sintético ni a destilación de modelos propietarios.

La propuesta central es un entrenamiento on-policy con GRPO (PPO-Clipped) donde cada rollout se ejecuta en un subproceso Python aislado contra tests unitarios reales de problemas de programación con licencias permisivas. El resultado declarado es una mejora sustancial en los benchmarks EvalPlus estrictos: HumanEval+ pasa del 75,00% al 87,80% (+12,80 puntos) y MBPP+ del 76,46% al 78,84% (+2,38 puntos), con una reducción del 47% en tokens de salida (278,7 frente a 526,4 de media), lo que se traduce en una inferencia aproximadamente 1,9 veces más rápida.

El modelo es relevante porque demuestra que el RLVR con verificación por ejecución real, aplicado sobre un modelo base Apache-2.0, puede mejorar el rendimiento en código sin necesidad de datos sintéticos ni de modelos profesores propietarios. Su licencia permisiva y la disponibilidad de cuantizaciones GGUF lo hacen atractivo para despliegues locales y pipelines de generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); tag de libreria `inkling2_loop`; detalles internos no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); bfloat16 en transformers |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo de cuantizaciones |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo multimodal con pipeline image-text-to-text y tag de arquitectura `inkling2_loop`. No se detalla en la informacion disponible la composicion interna de la arquitectura (atencion, capas, mecanismos de vision), mas alla de que es compatible con transformers y requiere `trust_remote_code=True`. El ajuste PrismCode es un entrenamiento de refuerzo puro on-policy sobre el modelo base, sin SFT sintetico ni destilacion.

El algoritmo empleado es PPO-Clipped GRPO con `r=32`, 40 pasos, `K=8` rollouts por prompt, 32 prompts por paso y un LR coseno de 3e-5 a 3e-6. La innovacion clave es el verificador de ejecucion en vivo: cada rollout se ejecuta en un subproceso Python aislado contra tests unitarios reales de problemas de programacion con licencias permisivas y sin solapamiento con HumanEval+/MBPP+. La funcion de recompensa asigna +1,00 si pasan todos los tests, +0,08 por bloque de codigo limpio, +0,05 por solucion concisa (<=240 tokens) y -0,15 por error de sintaxis Python. El modelo base incorpora un parametro `reasoning_effort` en la plantilla de chat, que en la evaluacion se fijo a 0.0.

## Capacidades

- Generacion de codigo Python: funcion principal del ajuste, con enfasis en soluciones correctas y concisas verificadas por tests.
- Razonamiento de problemas de programacion: resolucion de tareas tipo HumanEval y MBPP con tests de borde estrictos.
- Reduccion de verbosidad: produce salidas aproximadamente un 47% mas cortas que el modelo base.
- Capacidad multimodal image-text-to-text heredada del modelo base (segun los tags del repositorio).
- Soporte de plantilla de chat con parametro `reasoning_effort` (etiquetas think controlables).
- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas en la informacion disponible.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Generacion de funciones Python en produccion: el modelo resuelve tareas de programacion con alta tasa de acierto en tests estrictos (87,80% en HumanEval+), adecuado para autocompletar o generar funciones en pipelines de CI/CD con validacion posterior por tests.
- Asistente de codigo en IDE: la reduccion del 47% en tokens de salida y la velocidad 1,9x lo hacen viable para sugerencias interactivas de baja latencia.
- Generacion de tests unitarios y soluciones de referencia: su entrenamiento con verificacion por ejecucion lo orienta a producir codigo que pasa tests, util para crear fixtures y ejemplos verificables.
- Refactorizacion y correccion de codigo Python: el modelo puede reescribir funciones de forma concisa, aprovechando la recompensa por soluciones <=240 tokens.
- Evaluacion comparativa de tecnicas RLVR: sirve como referencia reproducible de un pipeline GRPO con verificador de ejecucion para investigadores que estudian metodos de refuerzo en codigo.
- Despliegue local en entornos con requisitos de privacidad: las cuantizaciones GGUF Q4_K_M, Q5_K_M y Q6_K permiten ejecucion en hardware de consumo sin enviar codigo a servicios externos.
- Prototipado rapido de utilidades Python: generacion de funciones auxiliares (por ejemplo, fusion de intervalos en O(n log n)) con salidas compactas.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (`temperature=0.0`, `reasoning_effort=0.0`, `max_tokens=1024`) sobre las suites EvalPlus estrictas (542 tareas):

| Benchmark | Tareas | Inkling-2-Mini (base) | PrismCode | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus Strict) | 164 | 75,00% (123/164) | 87,80% (144/164) | +12,80 pts | 610,0 -> 319,0 (-48%) |
| MBPP+ (EvalPlus Strict) | 378 | 76,46% (289/378) | 78,84% (298/378) | +2,38 pts | 442,8 -> 238,3 (-46%) |
| EvalPlus Macro Average | 542 | 75,73% | 83,32% | +7,59 pts | 526,4 -> 278,7 (-47%) |
| EvalPlus Micro Average | 542 | 76,01% (412/542) | 81,55% (442/542) | +5,54 pts | no disponible |

No se han publicado resultados de otros benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 53 GB solo para pesos (26.388.641.280 parametros x 2 bytes), mas overhead de activaciones y contexto; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Cuantizaciones GGUF: Q4_K_M, Q5_K_M y Q6_K disponibles en el repo flintglass/Inkling-2-Mini-PrismCode-GGUF; Q4_K_M reduce los pesos a aproximadamente 13-15 GB, viable en GPUs de consumo de 16-24 GB (RTX 4090, RTX 3090) y en configuraciones con offload a CPU.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 completo; RTX 4090/3090 con cuantizacion Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama mediante los GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput: la model card declara una inferencia aproximadamente 1,9 veces mas rapida que el modelo base gracias a la reduccion de tokens de salida; no se proporcionan cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismCode | 26,4B | no disponible | 87,80% | 78,84% | Apache-2.0 | HF (safetensors + GGUF) |
| Inkling-2-Mini (base) | 26,4B | no disponible | 75,00% | 76,46% | Apache-2.0 | HF |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion verificable es contra el modelo base.

## Limitaciones y advertencias

- El ajuste esta orientado a Python y a tareas de programacion verificables por tests; su rendimiento en otros lenguajes o dominios no esta documentado.
- Solo declara soporte de ingles; el uso en castellano puede degradar la calidad.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir codigo sintacticamente valido pero funcionalmente incorrecto fuera de los dominios cubiertos por el entrenamiento.
- La longitud de contexto no esta publicada, lo que dificulta planificar tareas con entradas largas.
- El entrenamiento se realizo con solo 40 pasos de GRPO sobre un conjunto limitado de problemas; el riesgo de sobreajuste a estilos de tests concretos no puede descartarse.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.
- Aunque la licencia es Apache-2.0, deben revisarse las licencias de los problemas de entrenamiento y de los tests utilizados para la verificacion.
- El modelo base es multimodal, pero la model card no documenta el rendimiento de vision tras el ajuste; no se debe asumir que las capacidades de imagen se mantienen intactas.
- Repositorio con pocas descargas (137) y sin likes en el momento de la consulta: ecosistema limitado y poca validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
