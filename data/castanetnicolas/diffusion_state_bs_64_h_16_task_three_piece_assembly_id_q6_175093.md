# castanetnicolas/diffusion_state_BS_64_H_16_TASK_three_piece_assembly_ID_q6_175093

## Resumen

Diffusion Policy es una política de control visuomotor entrenada con LeRobot que trata el control robótico como un proceso generativo de difusión. En lugar de predecir una única acción, el modelo genera trayectorias de acción multim paso suaves, lo que mejora el rendimiento en tareas de manipulación con contacto rico. Este checkpoint concreto ha sido entrenado para la tarea de ensamblaje de tres piezas sobre un robot Franka Panda.

El modelo consume el estado propio del robot (9 dimensiones) y el estado del entorno (42 dimensiones), y produce acciones de 7 dimensiones. Cuenta con aproximadamente 250,7 millones de parámetros y se distribuye en formato safetensors dentro de un repositorio de 1 GB. La licencia es Apache 2.0.

Es relevante como ejemplo práctico de imitation learning aplicado a robótica de manipulación, reproducible con el ecosistema LeRobot, y útil para quienes quieran evaluar políticas de difusión en tareas de ensamblaje con contacto físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor) |
| Parametros totales | 250.669.703 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de predicción de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Diffusion Policy descrita en el paper arXiv:2303.04137, que formula el control visuomotor como un proceso generativo de difusión. La política genera trayectorias de acción multim paso, lo que produce movimientos suaves y mejora el comportamiento en tareas de manipulación con contacto. El checkpoint se ha entrenado con LeRobot versión 0.6.1.

Los datos de entrenamiento provienen del dataset castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects, con 200 episodios y 67.101 frames a 20 FPS. La tarea es "Insert the first piece into the base, then insert the second piece on top of it". La configuración de entrenamiento incluye 200.000 pasos, batch size de 64, optimizador Adam, learning rate de 0,0001 y semilla 1000. No se especifica en la información disponible el número de tokens ni si hubo RLHF o DPO (no aplica en este contexto de robótica).

## Capacidades

- Generación de trayectorias de acción multim paso para control robótico.
- Manipulación con contacto rico (ensamblaje de piezas).
- Consumo de estado del robot (9 dimensiones) y estado del entorno (42 dimensiones).
- Producción de acciones de 7 dimensiones para robot Franka Panda.
- Ejecución de la tarea específica de inserción de dos piezas sobre una base.
- Integración con el ecosistema LeRobot para rollout y entrenamiento.
- No soporta tool calling, agentes multi-step ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio como capacidades de modelo generativo de texto.

## Casos de uso

- Ensamblaje automatizado de piezas: el modelo ejecuta la secuencia de inserción de dos piezas sobre una base, adecuado por su entrenamiento específico en esa tarea con contacto rico.
- Investigación en imitation learning: sirve como referencia reproducible para comparar políticas de difusión frente a otros métodos en LeRobot.
- Evaluación de políticas de manipulación: permite medir tasas de éxito en entornos controlados con el robot Panda.
- Prototipado de pipelines de robótica: se integra con `lerobot-rollout` para desplegar la política en hardware real.
- Reentrenamiento y fine-tuning: la configuración de entrenamiento documentada permite reproducir o adaptar el modelo a datasets propios.
- Benchmarking de manipulación con contacto: útil para estudiar la robustez de políticas de difusión en tareas de inserción.
- Docencia y demostraciones: ejemplo práctico de entrenamiento de políticas con LeRobot en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 250,7 millones de parámetros y pesos en safetensors, la huella es moderada, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento), con soporte de dispositivo CUDA según la configuración de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea específica (ensamblaje de tres piezas) y un robot concreto (Franka Panda); no generaliza a otras tareas sin reentrenamiento.
- No se han publicado resultados de evaluación, por lo que se desconoce su tasa de éxito real.
- Depende de las claves de observación exactas con las que fue entrenado; los nombres de cámara deben coincidir.
- Riesgo de fallo en condiciones distintas a las del dataset (posiciones de objetos, iluminación, distracciones).
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas ni capacidades multilingües.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento en producción no está validado.
- La información sobre cuantización y requisitos de hardware es escasa, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/castanetnicolas/diffusion_state_BS_64_H_16_TASK_three_piece_assembly_ID_q6_175093
- Dataset: https://huggingface.co/datasets/castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
