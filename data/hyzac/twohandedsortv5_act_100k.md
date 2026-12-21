# hyzac/twohandedsortv5_act_100k

## Resumen

`hyzac/twohandedsortv5_act_100k` es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) publicado en Hugging Face bajo la librería LeRobot. Lo desarrolla el usuario hyzac como parte de una línea de trabajo sobre clasificación bimanual de piezas LEGO en simulación, entrenada con el conjunto de datos `kavin734/twohandedsortv5`. El checkpoint corresponde al paso 100k de un entrenamiento de 200k, y se presenta explícitamente como referencia intermedia de esa ejecución.

El modelo resuelve una tarea concreta de manipulación: `sort_to_random`, en la que dos brazos con pinzas flotantes deben clasificar piezas en un entorno simulado. Con 34.330.192 parámetros y un repositorio de 0,1 GB en formato safetensors, es un modelo pequeño orientado a inferencia de bajo coste en robótica, no un modelo de lenguaje. Su relevancia radica en que documenta resultados de evaluación reproducibles (34/40 aciertos combinando dos conjuntos de 20 semillas) y expone el protocolo de carga estándar de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 34.330.192 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice secuencias de acciones (*action chunks*) a partir de observaciones visuales y del estado del robot, en lugar de emitir una acción por paso. El checkpoint se entrenó sobre el dataset `kavin734/twohandedsortv5` con la librería LeRobot y corresponde al paso 100k de una ejecución de 200k. No se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de refuerzo o preferencia; en imitación supervisada como ACT estos datos no suelen publicarse en la model card.

La tarea evaluada es `sort_to_random` con pinzas flotantes, ambas manos, límite de 45 segundos y 30 fps, aplicando *temporal ensemble* con coeficiente 0,01. Este parámetro de ensemble temporal es relevante porque suaviza las predicciones entre chunks consecutivos y suele marcar la diferencia entre una política estable y una que oscila.

## Capacidades

- Generación de acciones de manipulación bimanual en simulación para la tarea `sort_to_random`.
- Predicción de *action chunks* mediante ACT, con soporte de *temporal ensemble* configurable.
- Control de dos brazos con pinzas flotantes a 30 fps.
- Carga directa mediante `PreTrainedPolicy.from_pretrained` de LeRobot.
- Evaluación integrada en el script `specialist_sim.scripts.eval`.
- No dispone de capacidades de lenguaje, visión general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación de referencia en simulación: usar el checkpoint como línea base de 100k pasos para comparar contra el checkpoint final de 200k y medir la ganancia de entrenamiento adicional en la tarea `sort_to_random`.
- Investigación en imitación bimanual: reproducir el protocolo de 20 semillas fijas y el conjunto `random20` para validar que una política ACT mantiene el 85 % de acierto bajo condiciones de evaluación controladas.
- Ajuste de *temporal ensemble*: barrer el coeficiente (0,01 en la evaluación publicada) para estudiar el compromiso entre suavidad de trayectoria y capacidad de reacción en tareas de clasificación.
- Integración en pipelines de LeRobot: cargar el modelo con `PreTrainedPolicy.from_pretrained` dentro de un bucle de entrenamiento o evaluación existente sin conversión de pesos.
- Generación de datos sintéticos de demostración: ejecutar la política en el simulador para producir trayectorias adicionales que alimenten datasets de imitación posteriores.
- Estudio de robustez ante inicializaciones: emplear las semillas 0-19 y `random20` como banco de pruebas para medir la varianza de la política frente a cambios en la configuración inicial del entorno.

## Benchmarks y rendimiento

| Protocolo | Semillas | Aciertos | Tasa |
|---|---|---|---|
| `sort_to_random`, pinzas flotantes, 45 s, 30 fps, temporal ensemble 0,01 | 0-19 | 17/20 | 85 % |
| `sort_to_random`, mismas condiciones | random20 [5344, 11077, 15066, 26906, 27258, 37777, 39266, 42594, 45762, 48857, 52669, 59246, 66264, 80317, 85887, 85927, 91198, 92729, 93070, 94870] | 17/20 | 85 % |
| Combinado | 40 semillas | 34/40 | 85 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 34,3 M de parámetros en safetensors (repositorio de 0,1 GB), la huella en memoria es del orden de cientos de MB, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA es suficiente por tamaño, aunque el cuello de botella real es el simulador.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU para inferencia de la política, aunque la simulación física marcará el rendimiento global.
- Opciones de despliegue: LeRobot (`PreTrainedPolicy.from_pretrained`), script `specialist_sim.scripts.eval` con `PYTHONPATH=src .venv-lerobot/bin/python -m specialist_sim.scripts.eval hyzac/twohandedsortv5_act_100k --task sort_to_random`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la evaluación se realizó a 30 fps con límite de 45 s por episodio, pero no se publican cifras de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyzac/twohandedsortv5_act_100k` | 34.330.192 | no aplica | 34/40 (85 %) en `sort_to_random` | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Checkpoint final 200k de la misma ejecución v5 | no disponible | no aplica | no disponible en la información proporcionada | Apache 2.0 (presumible) | no disponible |
| Otros checkpoints ACT de la línea `twohandedsort` | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables alternativos en la información proporcionada; la comparativa se limita a la propia línea de checkpoints del autor.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para `sort_to_random` en el entorno de simulación `twohandedsortv5`; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Checkpoint intermedio: corresponde al paso 100k de una ejecución de 200k, por lo que no representa el mejor rendimiento esperado de la línea v5.
- Sin datos de sesgo, alucinación o multilingüismo: no aplican como tales, pero tampoco se documenta el comportamiento fuera de la distribución de entrenamiento.
- Evaluación limitada a 40 episodios: la tasa del 85 % tiene un intervalo de confianza amplio; no se reportan métricas de éxito parcial, colisiones ni tiempos de finalización.
- Dependencia del *temporal ensemble*: el resultado de 85 % se obtuvo con coeficiente 0,01; no se documenta el rendimiento sin ensemble ni con otros valores.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece garantía ni soporte del autor.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv5_act_100k
- Dataset: `kavin734/twohandedsortv5` (referenciado en la model card; no se proporciona URL directa)
- LeRobot (librería): no se proporciona URL en la información disponible
- Script de evaluación `specialist_sim.scripts.eval`: referenciado en la model card, sin URL
