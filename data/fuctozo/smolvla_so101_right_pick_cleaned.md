# FUCTOZO/smolvla_so101_right_pick_cleaned

## Resumen

`FUCTOZO/smolvla_so101_right_pick_cleaned` es un modelo de vision-language-action (VLA) compacto, un fine-tuning de `lerobot/smolvla_base` entrenado con la librería LeRobot para controlar un robot manipulador de tipo `so_follower` (SO-101). El modelo aprende una política de imitación que, a partir del estado de las articulaciones y de varias cámaras, predice una acción de 6 dimensiones para ejecutar tareas de recogida y colocación de objetos.

Con 450 millones de parámetros, SmolVLA está diseñado para ser desplegado en hardware de consumo, a diferencia de los VLA de gran escala que requieren GPUs de datacenter. Este checkpoint concreto se ha fine-tuneado sobre el dataset `FUCTOZO/so101_right_pick_cleaned` (55 episodios, 27.701 frames a 30 FPS) para dos tareas: "Pick up the object and put it in the black frame" y "Pick up the object and put it in the box".

Es relevante porque demuestra el flujo completo de imitación en robótica con hardware asequible: grabar demostraciones, entrenar una política VLA y desplegarla en un brazo robótico real mediante los comandos `lerobot-train` y `lerobot-rollout`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA), basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada textual de tarea en inglés en los ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que combina un codificador visual, un backbone de lenguaje compacto y un cabezal de acciones que produce comandos motores. El modelo consume observaciones multimodales (imágenes de varias cámaras y el estado de las articulaciones) junto con una instrucción textual de tarea, y genera un vector de acción de 6 dimensiones que se ejecuta en el robot. El paper de referencia es arXiv:2506.01844.

El fine-tuning se realizó con LeRobot 0.6.1 durante 20.000 pasos, con batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000. El dataset de entrenamiento contiene 55 episodios y 27.701 frames a 30 FPS, grabados con un robot `so_follower` y las cámaras `top_cam` y `right_cam`. No se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de acciones de control robótico de 6 dimensiones a partir de observaciones visuales y de estado.
- Comprensión de instrucciones textuales de tarea (por ejemplo, "Pick up the object and put it in the black frame").
- Procesamiento multimodal: estado de articulaciones `(6,)` y hasta cuatro entradas visuales (tres a 256x256 y una a 480x640).
- Ejecución de políticas de imitación en bucle cerrado sobre el robot `so_follower`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es una política de control, no un agente conversacional).
- Capacidades multilingües: no disponible.
- Capacidades especiales: despliegue en hardware de consumo y ejecución mediante `lerobot-rollout`.

## Casos de uso

- Recogida y colocación de objetos en un marco negro: el modelo ejecuta la tarea "Pick up the object and put it in the black frame" sobre el robot SO-101 usando las cámaras `top_cam` y `right_cam` como entrada.
- Recogida y colocación en una caja: la segunda tarea entrenada permite colocar objetos en una caja mediante la misma política.
- Investigación en imitación robótica: sirve como punto de partida para reproducir el flujo de entrenamiento de SmolVLA con LeRobot y comparar configuraciones de fine-tuning.
- Prototipado de bajo coste: al tener 450 millones de parámetros, permite validar políticas VLA en GPUs de consumo antes de escalar a modelos mayores.
- Automatización de tareas de pick-and-place en laboratorio: útil para demostrar manipulación básica con un brazo SO-101 y cámaras estándar.
- Benchmark de referencia para nuevos datasets: el checkpoint puede compararse con otros fine-tunings de `lerobot/smolvla_base` sobre el mismo robot para evaluar la calidad de los datos grabados.
- Educación y formación: permite ilustrar el ciclo completo de grabación de demostraciones, entrenamiento y despliegue en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 millones de parámetros, la inferencia en precisión completa requeriría del orden de 2 GB de pesos, aunque no se confirma el dato.
- GPU recomendadas: no disponible. La model card indica que SmolVLA puede desplegarse en hardware de consumo, sin especificar modelos concretos.
- Cabe en consumer GPU: sí, según la descripción general de SmolVLA, aunque no se detallan modelos concretos.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` para ejecución en robot; `lerobot-train` para reentrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FUCTOZO/smolvla_so101_right_pick_cleaned | 450.046.176 | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros VLA de gran escala (p. ej. RT-2, OpenVLA) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados, por lo que no se conoce la tasa de éxito real de la política.
- El modelo está entrenado para un robot y una configuración de cámaras concretos (`so_follower`, `top_cam`, `right_cam`); no se garantiza su funcionamiento con otras configuraciones.
- El dataset de entrenamiento es pequeño (55 episodios), lo que puede limitar la generalización a posiciones, iluminación o distractores no vistos.
- La entrada textual de tarea está en inglés en los ejemplos de la model card; no se documenta soporte multilingüe.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento fuera de distribución.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `lerobot/smolvla_base` y del dataset utilizado.
- El tamaño del repositorio es de 26,4 GB, lo que puede dificultar la descarga y el almacenamiento en entornos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FUCTOZO/smolvla_so101_right_pick_cleaned
- Dataset de entrenamiento: https://huggingface.co/datasets/FUCTOZO/so101_right_pick_cleaned
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=FUCTOZO/so101_right_pick_cleaned
