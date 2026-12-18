# cssam/act_toy_blocks_d1_d2_full_150k

## Resumen

`cssam/act_toy_blocks_d1_d2_full_150k` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada en Hugging Face por el usuario `cssam` y entrenada con la librería LeRobot de Hugging Face. ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de manipulación robótica y suele dar tasas de éxito altas a partir de datos de teleoperación.

El modelo está especializado en una tarea concreta de bloques de juguete (`toy_blocks_d1_d2_full`), con 150 000 pasos de entrenamiento según el nombre del repositorio. Sus pesos suman 51 673 736 parámetros y ocupan unos 0,2 GB en formato safetensors, lo que lo hace muy ligero y desplegable en hardware modesto.

Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de LeRobot (entrenamiento con `lerobot-train`, evaluación con `lerobot-record` sobre un robot SO-100 follower) y como punto de partida para quien quiera entrenar políticas ACT propias con su propio dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y transformer |
| Parametros totales | 51 673 736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible (no aplica: modelo de robótica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual con un transformer que predice un chunk de acciones futuras en lugar de una sola acción por paso. Esta predicción por chunks mitiga el problema de la acumulación de errores en políticas de imitación y permite un control más suave y estable. El paper de referencia es arXiv:2304.13705.

El entrenamiento se ha realizado con LeRobot sobre el dataset `cssam/toy_blocks_d1_d2_full`, presumiblemente compuesto por episodios teleoperados de una tarea con bloques de juguete. El sufijo `150k` del identificador sugiere 150 000 pasos de entrenamiento, aunque la model card no detalla hiperparámetros, número de episodios, composición del dataset ni si hubo aumentos de datos. No se documenta ningún tipo de RLHF/DPO, lo cual es esperable en una política de imitación supervisada.

## Capacidades

- Control robótico por imitación: genera trayectorias de acción a partir de observaciones visuales y del estado del robot.
- Predicción de action chunks: emite secuencias cortas de acciones, no solo el siguiente paso.
- Integración con LeRobot: compatible con `lerobot-train` para reentrenamiento y `lerobot-record` para evaluación e inferencia.
- Evaluación sobre robot SO-100 follower (`so100_follower`) según el ejemplo de la model card.
- Especialización en la tarea `toy_blocks_d1_d2_full`; no se documentan capacidades de generalización a otras tareas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Replicación de experimentos ACT: usar el checkpoint como referencia para validar un pipeline de LeRobot antes de entrenar con datos propios, comparando curvas de pérdida y tasas de éxito.
- Entrenamiento de políticas propias por transferencia: partir de la configuración ACT de este modelo y sustituir el dataset `toy_blocks_d1_d2_full` por episodios teleoperados de una tarea nueva.
- Evaluación en robot SO-100: ejecutar `lerobot-record --robot.type=so100_follower --policy.path=cssam/act_toy_blocks_d1_d2_full_150k` para medir la tasa de éxito en la tarea de bloques.
- Docencia y formación en robótica de imitación: el modelo es lo bastante pequeño (51,7 M de parámetros, 0,2 GB) para demostrar el ciclo completo teleoperación-entrenamiento-despliegue en una sesión práctica.
- Benchmark interno de políticas: usar este checkpoint como línea base al comparar nuevas arquitecturas o hiperparámetros sobre el mismo dataset de bloques.
- Prototipado de bajo coste: al caber en GPU de consumo, permite iterar sobre la política y el entorno de simulación o robot real sin infraestructura de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (51,7 M de parámetros, ~0,2 GB de pesos más activaciones del codificador visual y del transformer); no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el cuello de botella será la latencia del bucle de control, no la memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con CUDA; también es viable en CPU para pruebas, aunque con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), carga directa de safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cssam/act_toy_blocks_d1_d2_full_150k | 51,7 M | no aplica | no disponible | Apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper arXiv:2304.13705) | no disponible | no aplica | tasas de éxito altas reportadas en el paper | no disponible | paper y código de referencia |
| Políticas LeRobot (p. ej. Diffusion Policy, TDMPC) | no disponible | no aplica | no disponible | no disponible | Hugging Face (LeRobot) |

No se dispone de datos comparativos publicados para este checkpoint concreto frente a otras políticas del mismo dataset.

## Limitaciones y advertencias

- Especialización estrecha: entrenado para la tarea `toy_blocks_d1_d2_full`; no hay evidencia de generalización a otras tareas, objetos o entornos.
- Sin métricas publicadas: no se reportan tasas de éxito ni curvas de evaluación, por lo que el rendimiento real es desconocido.
- Dependencia del dataset: el comportamiento está ligado a la distribución de los episodios teleoperados; cambios en iluminación, cámara o posición inicial pueden degradar el control.
- Riesgo de sobreajuste: 150 000 pasos sobre un único dataset puede favorecer el sobreajuste; no se documenta validación.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; revisar obligaciones de la licencia en producción.
- Sin soporte documentado de cuantización ni de despliegue fuera de LeRobot.
- Modelo de robótica: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto (MMLU, HumanEval, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/cssam/act_toy_blocks_d1_d2_full_150k
- Dataset: https://huggingface.co/datasets/cssam/toy_blocks_d1_d2_full
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
