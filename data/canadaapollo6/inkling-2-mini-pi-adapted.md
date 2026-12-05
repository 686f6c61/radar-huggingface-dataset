# CanadaApollo6/Inkling-2-Mini-pi-adapted

## Resumen

Inkling-2-Mini-pi-adapted es un adaptador LoRA (PEFT) sobre el modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado originalmente por harness-hub y replicado en esta cuenta como espejo. Su proposito es servir de motor para el agente de programacion pi (earendil-works/pi) en su nivel de esfuerzo de razonamiento "high", entrenado mediante aprendizaje por refuerzo con GRPO y async-GRPO a traves de TRL. No modifica la capacidad bruta del modelo base, sino que lo hace mas eficiente en el uso de herramientas y tokens dentro de un bucle de agente.

El adaptador resuelve un problema concreto: bajo un presupuesto de tiempo limitado (1 hora por tarea), el modelo base agota el tiempo en tareas de Terminal-Bench 2.1. El adaptador reduce el numero de llamadas a herramientas (22-33% menos) y los tokens de salida (38-40% menos), lo que se traduce en +12,7 puntos en Terminal-Bench 2.1 con presupuesto de 1 hora (44,2% a 56,9% avg@3). Con presupuesto amplio (4 horas), la precision es practicamente equivalente al modelo base.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, no los del modelo base. La licencia es Apache-2.0. La fecha de creacion registrada es 2026-12-04 y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal del modelo base Inkling-2-Mini |
| Parametros totales | no disponible (el repo solo contiene el adaptador, 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 131k tokens en la configuracion de evaluacion; se probo tambien 256k en variantes de benchmark |
| Tipos de cuantizacion | no disponible en esta ficha; existe version GGUF en harness-hub/Inkling-2-Mini-pi-adapted-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, que es un modelo multimodal image-text-to-text. El entrenamiento se realizo con TRL usando GRPO y async-GRPO, tecnicas de aprendizaje por refuerzo que optimizan directamente la recompensa de la tarea en lugar de imitar trayectorias. El dataset empleado es harness-hub/UltraTerminal. El objetivo del entrenamiento no fue aumentar la tasa de acierto absoluta, sino reducir el coste por tarea resuelta: menos llamadas a herramientas y menos tokens generados.

La evaluacion se realizo bajo el harness pi 1.7.0, con esfuerzo de razonamiento "high", temperatura 1.0, contexto de 131k tokens, hasta 32k tokens de salida por turno y un limite de 100 pasos, en HF Sandboxes con vLLM nightly. El autor advierte que sus puntuaciones base difieren de las de la model card oficial de Inkling-2-Mini (71,6% en Terminal-Bench 2.1 con pi v0.83.0) y que solo deben compararse base y adaptador dentro de esta misma ficha. Existe un adaptador previo para esfuerzo "none" (harness-hub/Inkling-2-Mini-pi-adapted-preview).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) heredado del modelo base.
- Ejecucion de tareas de agente de programacion dentro del harness pi, incluyendo uso de terminal y edicion de codigo.
- Uso eficiente de herramientas (tool calling): reduce llamadas a herramientas entre un 22% y un 33% por tarea resuelta.
- Razonamiento multi-paso con limite de 100 pasos por tarea en la configuracion evaluada.
- Modo de razonamiento "high" (el adaptador esta entrenado especificamente para este nivel de esfuerzo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de decodificacion especulativa con un drafter (segun la model card, hasta 2,1 veces mas rapido).

## Casos de uso

- Agente de programacion autonomo en terminal: el adaptador esta disenado para operar bajo pi resolviendo tareas de Terminal-Bench, por lo que encaja en pipelines de agentes que ejecutan comandos, inspeccionan ficheros y aplican parches con un presupuesto de tiempo acotado.
- Reduccion de coste en CI/CD: al generar un 38-40% menos de tokens de salida por tarea resuelta, disminuye el coste de inferencia en pipelines que ejecutan agentes sobre repositorios en cada commit.
- Tareas de reparacion de bugs (SWE-bench Pro): obtiene 70,6% frente a 66,7% del base con una sola tentativa y 2 horas de presupuesto, adecuado para flujos de resolucion automatica de issues.
- Entornos con timeout estricto: en escenarios donde cada tarea tiene un limite de 1 hora, el adaptador reduce los timeouts de 124 a 67 de 267 intentos, lo que lo hace preferible al base en orquestadores con SLA.
- Evaluacion y benchmarking de agentes: sirve como referencia de eficiencia (llamadas a herramientas y tokens) frente al modelo base en la misma configuracion de harness.
- Despliegue con decodificacion especulativa: la model card documenta un drafter que acelera la inferencia 2,1 veces, util para servir el adaptador en produccion con vLLM.
- Merge con el modelo base: al ser un adaptador PEFT, puede fusionarse con Inkling-2-Mini para obtener un unico modelo con las mismas capacidades y sin la sobrecarga del adaptador.

## Benchmarks y rendimiento

| Benchmark | Presupuesto | Inkling-2-Mini | Adaptador | Diferencia (puntos) |
|---|---|---|---|---|
| Terminal-Bench 2.1, avg@3 | 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3 | 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| Terminal-Bench 2.1, avg@3 | 4 h | 58,1% | 61,0% | +3,0 ± 4,7 |
| Terminal-Bench 2.1, pass@3 | 4 h | 69,7% | 73,0% | +3,4 ± 7,3 |
| Terminal-Bench 2.1, avg@3 | 256k, 4 h | 57,3% | 56,2% | −1,1 ± 5,5 |
| Terminal-Bench 2.1, pass@3 | 256k, 4 h | 70,8% | 68,5% | −2,2 ± 7,0 |
| SWE-bench Pro (hard 51), 1 intento | 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Terminal-Bench 4.1 (subconjunto de 10 tareas), avg@3 | 2 h | 10,0% | 10,0% | 0 |
| Terminal-Bench 4.1 (subconjunto de 10 tareas), avg@3 | 256k, 6 h | 10,0% | 6,7% | −3,3 |

El intervalo ± es el intervalo de confianza del 95% de la diferencia pareada. Solo las ganancias de Terminal-Bench 2.1 con 1 hora son estadisticamente significativas. La mejora con 1 hora se concentra en las 55 tareas de dificultad media (+14,5 ± 8,3 puntos); en las dificiles es +6,7 ± 9,6, dentro del ruido. Por pass@3, 14 tareas las resuelve solo el adaptador y 1 solo el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Inkling-2-Mini y de la cuantizacion empleada.
- GPU recomendadas: no disponibles; la evaluacion se realizo en HF Sandboxes con vLLM nightly, sin especificar el hardware.
- Compatibilidad con GPU de consumo: no disponible. Existe una version GGUF en el repositorio de harness-hub, lo que sugiere viabilidad en llama.cpp, pero no se confirma el hardware minimo.
- Opciones de despliegue documentadas: vLLM (con decodificacion especulativa mediante drafter, hasta 2,1 veces mas rapido), transformers, llama.cpp y merge PEFT con el modelo base.
- Latencia y throughput: no se publican cifras absolutas; si se documenta que en las tareas resueltas por ambos modelos el tiempo medio de resolucion baja de 17 a 10 minutos con presupuesto de 1 hora, y la mediana de 12 a 8 minutos con presupuesto amplio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 (1 h, avg@3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (este) | no disponible (adaptador) | 131k en evaluacion | 56,9% | Apache-2.0 | Hugging Face (espejo de harness-hub) |
| Inkling-2-Mini (base) | no disponible | no disponible | 44,2% | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-pi-adapted-preview | no disponible (adaptador) | no disponible | no disponible | Apache-2.0 | Hugging Face (harness-hub) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no aumenta la capacidad del modelo base con tiempo ilimitado: con 4 horas por tarea la mejora es de +3,0 puntos y no es significativa.
- Con contexto de 256k y presupuesto amplio (4-6 horas) el adaptador rinde ligeramente peor que el base (−1,1 y −3,3 puntos respectivamente).
- Las mejoras significativas se limitan a tareas de dificultad media; en tareas dificiles la diferencia queda dentro del ruido estadistico.
- Esta entrenado para esfuerzo de razonamiento "high"; para esfuerzo "none" existe otro adaptador (preview) y no se garantiza el comportamiento en otros niveles.
- Las puntuaciones de esta ficha no son comparables con las de la model card oficial de Inkling-2-Mini: usan pi 1.7.0, HF Sandboxes y vLLM nightly, frente a pi v0.83.0 en la card oficial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un adaptador de un modelo base, hereda los del modelo original.
- Idiomas soportados: no disponibles.
- El repositorio es un espejo de harness-hub/Inkling-2-Mini-pi-adapted; el credito corresponde a los autores originales.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini de forma independiente.
- El repositorio solo contiene el adaptador (0,1 GB); es necesario descargar el modelo base por separado.

## Enlaces

- Repositorio del adaptador (espejo): https://huggingface.co/CanadaApollo6/Inkling-2-Mini-pi-adapted
- Repositorio original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Version GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Adaptador para esfuerzo "none": https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
