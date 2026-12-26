# BurnyCoder/occam-rl-chain-accuracy-seed17

## Resumen

`occam-rl-chain-accuracy-seed17` es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder como parte de una serie de experimentos exploratorios ("occam's razor reinforcement learning / LLM as a judge") orientados a estudiar cómo el RL afecta a la exactitud en tareas aritméticas encadenadas del tipo "chain sum" (sumas y restas de cuatro términos). El adaptador se entrenó durante 64 actualizaciones en 5,5 minutos, con un pico mínimo de memoria GPU libre de 5738 MiB.

El modelo resuelve un problema muy acotado: producir una respuesta final etiquetada con etiquetas answer y un razonamiento paso a paso antes de ella. Es relevante ahora no por su rendimiento absoluto, sino como artefacto reproducible de investigación: documenta métricas de recompensa, tasas de acierto estricto y laxo (237/256 y 234/256 respectivamente) y permite inspeccionar fenómenos de recompensa y fallos de razonamiento detectados durante el entrenamiento. No es un modelo de propósito general ni está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base tiene 0,8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con aprendizaje por refuerzo sobre Qwen/Qwen3.5-0.8B. El entrenamiento consistió en 64 actualizaciones completadas en 5,5 minutos con un mínimo de 5738 MiB de memoria GPU libre. Se monitorizaron varias métricas de recompensa: 237/256 respuestas correctas, 0/256 bonificaciones pagadas, 9/64 grupos con recompensa variable, 0/64 con bonificación variable, 0/64 entre respuestas correctas con variación, gradiente positivo en 64/64 pasos y 192 tensores modificados. La exactitud estricta en cuatro términos fue de 234/256.

El protocolo experimental se documenta en el repositorio de GitHub del autor, con enmiendas y comparativas entre semillas. Entre los hallazgos relevantes del propio autor destaca que, de 9 grupos que contenían un éxito y un fallo estricto, 8 incluían un entero etiquetado incorrecto junto a uno correcto; además, 254/256 respuestas incluyeron un envío válido y 239/256 terminaron con el entero correcto según un diagnóstico laxo. No se proporcionan datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset más allá de estos recuentos por grupo.

## Capacidades

- Aritmética encadenada de suma y resta de cuatro términos (formato "chain sum").
- Generación de razonamiento paso a paso antes de la respuesta final.
- Formato de respuesta con etiquetas answer para extracción automática.
- Fine-tuning por RL sobre un modelo base de 0,8B mediante LoRA.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá de lo heredado del modelo base.

## Casos de uso

- Reproducibilidad de experimentos de RL: usar el adaptador como semilla 17 de referencia para comparar algoritmos de refuerzo y políticas de recompensa en tareas aritméticas de formato controlado.
- Investigación en evaluación de razonamiento: analizar el desacoplamiento entre exactitud estricta (234/256) y diagnósticos laxos (239/256) para estudiar fallos de etiquetado y recompensa.
- Estudio de alineamiento débil en modelos pequeños: examinar cómo un LoRA de bajo coste (5,5 minutos de entrenamiento) modifica 192 tensores de un modelo base de 0,8B.
- Docencia y prototipado en RLHF/RLAIF: demostrar el flujo completo de cálculo de recompensa, bonus y variación de recompensa por grupo con métricas auditables.
- Benchmarking de adaptadores LoRA: servir como caso base frente a otras semillas (seed17 frente a otras seeds del mismo protocolo) para medir varianza de entrenamiento.
- Análisis de artefactos de evaluación: inspeccionar los 9 grupos problemáticos documentados para diseñar parsers de respuesta más robustos en tareas de aritmética etiquetada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de entrenamiento y evaluación sobre el conjunto de "chain sum", recogidas en la tabla siguiente:

| Metrica | Valor |
|---|---|
| Respuestas correctas | 237/256 |
| Exactitud estricta en cuatro terminos | 234/256 |
| Bonus pagado | 0/256 |
| Recompensa variable | 9/64 |
| Bonus variable | 0/64 |
| Entre correctas con variacion | 0/64 |
| Gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Envios validos | 254/256 |
| Entero final correcto (diagnostico laxo) | 239/256 |

## Requisitos de hardware

- Memoria GPU: el entrenamiento requirió un mínimo de 5738 MiB de memoria libre (dato reportado por el autor).
- Tamaño del artefacto: 0,1 GB, compatible con cualquier GPU consumer para carga del adaptador.
- Modelo base de 0,8B: cabe en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090) en cuantizaciones bajas.
- Despliegue: al ser PEFT, requiere cargar Qwen/Qwen3.5-0.8B y el adaptador con la librería PEFT; no se documenta compatibilidad específica con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| occam-rl-chain-accuracy-seed17 | LoRA sobre 0,8B | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | Hugging Face |
| Otras semillas del mismo protocolo | LoRA sobre 0,8B | No disponible | Apache 2.0 | Repositorio del autor |

No se dispone de datos de rendimiento comparativos con modelos de la misma categoría; la comparación se limita a los artefactos de la misma serie experimental.

## Limitaciones y advertencias

- Modelo de investigación exploratoria, no validado para uso en producción.
- Dataset y tarea extremadamente acotados (sumas y restas de cuatro términos); no hay evidencia de generalización fuera de ese dominio.
- El único ejemplo held-out documentado (51 - 11 + 37 + 14) produce 88 en lugar de la referencia 91, lo que evidencia errores de cálculo.
- 8 de 9 grupos con éxito y fallo estricto contenían un entero etiquetado incorrecto junto a uno correcto, lo que indica problemas de etiquetado o de formato de recompensa.
- No se documentan sesgos, idiomas ni limitaciones de contexto.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero la licencia del modelo base Qwen/Qwen3.5-0.8B debe verificarse por separado.
- No se ha publicado evaluación con benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed17
- Protocolo: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
