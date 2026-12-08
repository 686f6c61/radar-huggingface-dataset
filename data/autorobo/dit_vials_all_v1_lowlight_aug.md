# autorobo/dit_vials_all_v1_lowlight_aug

## Resumen

`autorobo/dit_vials_all_v1_lowlight_aug` es una política de aprendizaje por imitación para robótica basada en el método Multi-Task Diffusion Transformer (DiT), una extensión de Diffusion Policy que sustituye el backbone convolutional por un Diffusion Transformer de gran tamaño y condiciona la generación de acciones mediante texto e imágenes. El modelo lo publica el usuario `autorobo` y ha sido entrenado y subido al Hub con LeRobot 0.6.1. Su propósito es ejecutar una tarea de manipulación concreta: coger un vial y colocarlo en una gradilla.

El modelo tiene 248.855.302 parámetros (frente a los ~450M que la model card atribuye al método completo) y consume dos cámaras RGB de 480x640 junto con un vector de estado de 6 dimensiones, produciendo acciones de 6 dimensiones. Se entrenó sobre el dataset `autorobo/vials_all_v1`, con 621 episodios y 387.069 fotogramas a 30 FPS, durante 10.000 pasos con batch de 64 y learning rate de 1e-05.

Es relevante para quien trabaje en manipulación robótica de precisión con hardware asequible (el robot declarado es un `so101_follower`), porque demuestra el flujo completo de LeRobot para políticas DiT multi-tarea. No obstante, no se han publicado resultados de evaluación en robots reales, por lo que su rendimiento efectivo está sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) sobre Diffusion Policy, con condicionamiento texto + vision |
| Parametros totales | 248.855.302 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de acciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Tipo de robot | so101_follower |
| Cámaras | ego, external_D455 (480x640, 3 canales) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acción | action, shape (6,) |
| Objetivos de entrenamiento | difusión y flow-matching (según el método) |
| Tamaño del repo | 9.9 GB |

## Arquitectura y entrenamiento

La política emplea un Diffusion Transformer como generador de acciones: en lugar de predecir directamente la acción, modela una distribución de acciones mediante un proceso de difusión (o de flow-matching) condicionado por las observaciones visuales de dos cámaras y por el estado del robot. El condicionamiento textual permite especificar la tarea en lenguaje natural ("Pick up the vial and place it in the rack"), lo que habilita el aprendizaje multi-tarea dentro del mismo modelo. La model card cita el paper 2507.05331 como referencia del método.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 621 episodios (387.069 fotogramas a 30 FPS) del dataset `autorobo/vials_all_v1`, durante 10.000 pasos, batch de 64, optimizador Adam, learning rate 1e-05 y semilla 1000. El sufijo `lowlight_aug` del nombre sugiere aumento de datos orientado a condiciones de baja iluminación, aunque la model card no detalla la composición exacta del dataset ni el pipeline de aumento. No se documenta RLHF, DPO ni ningún proceso de ajuste por preferencias, lo cual es coherente con una política de imitación supervisada.

## Capacidades

- Generación de trayectorias de acción de 6 dimensiones para el robot `so101_follower`.
- Manipulación de objetos: coger un vial y colocarlo en una gradilla.
- Condicionamiento por lenguaje natural para especificar la tarea.
- Percepción visual con dos cámaras simultáneas (ego y D455 externa).
- Aprendizaje multi-tarea dentro del mismo modelo (según el método DiT).
- Soporte de objetivos de difusión y flow-matching.
- Entrenamiento e inferencia integrados en el ecosistema LeRobot.
- Tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no aplica (no es un modelo de lenguaje).

## Casos de uso

- Automatización de laboratorio: el modelo puede ejecutar la tarea de recogida y colocación de viales en gradillas, adecuado para entornos donde esta operación se repite y se quiere reducir la intervención manual.
- Prototipado de políticas DiT con LeRobot: sirve como punto de partida para quien quiera entrenar su propia política `multi_task_dit` sobre un dataset propio, clonando la configuración de entrenamiento (10.000 pasos, batch 64, lr 1e-05).
- Investigación en aprendizaje por imitación: permite reproducir el flujo completo de grabación de datos, entrenamiento y despliegue con un robot `so101_follower` y dos cámaras.
- Evaluación de robustez ante baja iluminación: el sufijo `lowlight_aug` indica que el modelo fue entrenado con aumento orientado a condiciones de luz adversas, útil para estudiar degradación de políticas visuales.
- Manipulación con condicionamiento textual: el modelo acepta la instrucción de tarea en lenguaje natural, lo que facilita adaptar el mismo checkpoint a variantes de la tarea cambiando el texto de condicionamiento.
- Benchmark interno de hardware asequible: al ejecutarse sobre un robot de bajo coste, permite medir latencia y tasa de éxito en configuraciones no industriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 248,9M de parámetros en safetensors y un repo de 9,9 GB, el peso de los checkpoints sugiere que el repo incluye múltiples artefactos además de los pesos.
- GPU recomendadas: no disponible. La guía de entrenamiento de LeRobot usa `--policy.device=cuda`, pero no se especifica modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado; con ~249M de parámetros, en fp32 serían ~1 GB de pesos, lo que en principio cabría en GPUs de consumo, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a políticas robóticas).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/dit_vials_all_v1_lowlight_aug | 248,9M | no aplica | Manipulación robótica (vial a gradilla) | Apache 2.0 | Hugging Face |
| Diffusion Policy (original) | no disponible | no aplica | Manipulación robótica | no disponible | Repos de investigación |
| Multi-Task DiT (método, paper 2507.05331) | ~450M | no aplica | Manipulación multi-tarea | no disponible | Paper |

La comparación con alternativas concretas de la misma categoría (otras políticas LeRobot para `so101_follower`) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real: la tasa de éxito es desconocida.
- Entrenado para una única tarea ("Pick up the vial and place it in the rack"); generalización a otras tareas no verificada.
- Depende de la configuración exacta de cámaras (`ego`, `external_D455`) y de sus nombres en las observaciones; un cambio de montaje o de índice de cámara puede invalidar la política.
- El modelo asume el robot `so101_follower`; no se garantiza transferencia a otros robots.
- Riesgo de sobreajuste al dataset de 621 episodios y a las condiciones de iluminación del aumento aplicado.
- Sin información sobre sesgos, robustez ante distractores o cambios de posición de objetos.
- Licencia Apache 2.0 permite uso comercial, pero sin evaluación publicada el riesgo de fallo en producción es alto.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_all_v1_lowlight_aug
- Dataset: https://huggingface.co/datasets/autorobo/vials_all_v1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
- Paper del método (Multi-Task DiT): https://huggingface.co/papers/2507.05331
- Guía LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
