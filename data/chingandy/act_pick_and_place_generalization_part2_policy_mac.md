# chingandy/act_pick_and_place_generalization_part2_policy_mac

## Resumen

`act_pick_and_place_generalization_part2_policy_mac` es una política de robótica de imitación entrenada por el usuario chingandy con LeRobot. Implementa el método Action Chunking with Transformers (ACT), que predice fragmentos cortos de acciones en lugar de comandos individuales, lo que permite ejecutar tareas de manipulación como *pick and place* con mayor estabilidad que una predicción paso a paso.

El modelo se ha entrenado sobre el dataset `chingandy/lerobot_chingan_dataset_pick_and_place_generalization_part2` y contiene 51,7 millones de parámetros empaquetados en un repositorio de 0,2 GB en formato safetensors. El nombre indica una fase de generalización (part2) de una política de pick and place, orientada a un sistema robótico controlado desde macOS ("mac").

Su relevancia es limitada a la robótica open source: sirve como ejemplo reproducible de entrenamiento de ACT con LeRobot, pero no es un modelo generativo de texto ni tiene uso fuera de su configuración robótica específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.668.662 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT descrita en el paper arXiv:2304.13705. ACT utiliza un transformer encoder para procesar las observaciones (imágenes de las cámaras del robot y, previsiblemente, estado de las articulaciones) y un transformer decoder condicionado que predice un *chunk* de acciones para varios pasos futuros. Esta predicción por bloques reduce la varianza y permite mejor detección y recuperación de fallos que una política de tipo regresión directa o BC clásica.

El entrenamiento se realizó con aprendizaje por imitación a partir de datos de teleoperación del dataset `chingandy/lerobot_chingan_dataset_pick_and_place_generalization_part2`, probablemente con un SO100 follower como robot objetivo (el ejemplo de la model card muestra `--robot.type=so100_follower`). No se detalla en la información disponible el número de episodios del dataset, ni si hubo augmentación, ni la composición exacta de las observaciones. La model card ofrece los comandos `lerobot-train` y `lerobot-record` para entrenar y evaluar la política.

## Capacidades

- Control robótico por imitación para tareas de pick and place con un brazo (aparentemente SO100 follower).
- Predicción de chunk de acciones para varios pasos futuros (ACT).
- Condicionamiento multimodal sobre observaciones de cámara y estado del robot (según el formato de entrada de LeRobot).
- Inferencia integrable con `lerobot-record` para despliegue y generación de datasets de evaluación.
- No dispone de generación de lenguaje, visión general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en manipulación robótica: permite reproducir el flujo de entrenamiento ACT con LeRobot sobre datos de teleoperación y comparar tasas de éxito entre checkpoints.
- Automatización de pick and place en bancos de prueba: la política puede ejecutar recogidas y colocaciones en una configuración controlada, útil para experimentos de generalización (la fase "part2" del entrenamiento).
- Evaluación comparativa de políticas de imitación: sirve como baseline frente a políticas de regresión directa o modelos como Diffusion Policy en el mismo dataset.
- Generación de demostraciones para aprendizaje por refuerzo: las rollouts de la política pueden usarse para inicializar o guiar entrenamientos posteriores.
- Despliegue en sistemas macOS: el sufijo "mac" sugiere un pipeline de inferencia probado en macOS, útil para laboratorios que no usan estaciones Linux con GPU dedicada.
- Reproducción docente: ejemplo práctico de entrenamiento de un transformer para robótica con un único comando `lerobot-train`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7M de parámetros en precisión fp16, aproximadamente 0,1–0,2 GB solo de pesos; el consumo real depende de las imágenes de entrada y del buffer de chunk.
- GPU recomendadas: cualquier GPU consumer con CUDA (RTX 3060, RTX 4090) es suficiente; el modelo cabe también en Apple Silicon mediante MPS.
- Opciones de despliegue: LeRobot (`lerobot-record --policy.path=...`) y el resto del ecosistema LeRobot; no consta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACT pick_and_place_generalization_part2 (este) | 51,7M | Pick and place (imitación, SO100) | apache-2.0 | Hugging Face (lerobot/chingandy) |
| ACT genérico de LeRobot Hub (`lerobot/act_aloha_*` o similares) | ~51M | Manipulación de imitación | apache-2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | Manipulación de imitación | apache-2.0 | Hugging Face |

No se dispone de datos públicos de rendimiento comparativo para este checkpoint concreto.

## Limitaciones y advertencias

- Es un checkpoint experimental con 0 descargas y 0 likes; no hay validación externa conocida.
- Uso limitado a la configuración robótica con la que se entrenó (probablemente SO100 follower y cámaras concretas); generalizar a otro robot o a nuevas disposiciones del entorno exige recogida y reentrenamiento.
- No se documenta el tamaño del dataset de entrenamiento ni la tasa de éxito en las tareas evaluadas.
- El nombre "mac" sugiere evaluación en macOS, pero no se garantiza compatibilidad cross-platform ni el servidor de inferencia.
- Riesgo de fallos por sobreajuste a posiciones de objetos de los datos de demostración.
- Licencia apache-2.0 permite uso comercial, pero al ser datos de teleoperación debe verificarse que el dataset original también lo permita.

## Enlaces

- Hugging Face: https://huggingface.co/chingandy/act_pick_and_place_generalization_part2_policy_mac
- Dataset: https://huggingface.co/datasets/chingandy/lerobot_chingan_dataset_pick_and_place_generalization_part2
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
