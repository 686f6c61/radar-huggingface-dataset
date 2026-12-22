# BabaOriley/so101_tabletop_smolvla

## Resumen
so101_tabletop_smolvla es una política de imitación robótica basada en SmolVLA, un modelo visión-lenguaje-acción (VLA) compacto desarrollado por Hugging Face y publicado en el paper arXiv:2506.01844. BabaOriley ha ajustado el modelo base `lerobot/smolvla_base` sobre un dataset propio de simulación (`BabaOriley/so101_tabletop_sim`) para la tarea de recoger cubos de colores y depositarlos en una caja verde usando un robot `so_follower` con dos cámaras (frontal y de muñeca).

El modelo consume el estado articular del robot (6 dimensiones) y tres imágenes RGB de 256x256 píxeles, y produce un vector de acción de 6 dimensiones. Con 450 millones de parámetros, está diseñado para ejecutarse en hardware de consumo, lo que lo hace relevante para experimentación en robótica de bajo coste y flujos de aprendizaje por imitación con LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
SmolVLA es un modelo visión-lenguaje-acción compacto que combina un codificador visual, un modelo de lenguaje y un módulo de acción para generar comandos motores a partir de observaciones multimodales y una instrucción en lenguaje natural. El modelo base `lerobot/smolvla_base` se ajustó con 20.000 pasos de entrenamiento, batch size 64, optimizador AdamW, learning rate 0,0001 y semilla 1000, usando LeRobot 0.7.0.

El dataset de ajuste contiene 150 episodios y 32.550 fotogramas a 30 FPS, con cuatro tareas de recogida y colocación de cubos (azul, verde, rojo y amarillo) en una caja verde. La entrada incluye `observation.state` de forma (6,), tres imágenes de (3, 256, 256) y la instrucción textual de la tarea; la salida es una acción de forma (6,). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Generación de acciones robóticas de 6 dimensiones a partir de observaciones visuales y estado articular.
- Comprensión de instrucciones en lenguaje natural para seleccionar la tarea (color del cubo objetivo).
- Procesamiento multimodal con tres cámaras RGB de 256x256.
- Ejecución de políticas de imitación entrenadas para el robot `so_follower`.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling ni agentes multi-paso.

## Casos de uso
- Recogida y colocación de cubos en simulación: el modelo está entrenado específicamente para cuatro tareas de pick-and-place con cubos de colores, por lo que puede ejecutarse directamente con `lerobot-rollout` sobre el robot `so_follower`.
- Experimentación en aprendizaje por imitación: sirve como punto de partida para ajustar políticas VLA con datasets propios usando `lerobot-train` y el modelo base `lerobot/smolvla_base`.
- Validación de pipelines de robótica de bajo coste: al tener 450 millones de parámetros, puede desplegarse en GPUs de consumo para probar flujos completos de LeRobot antes de escalar a modelos mayores.
- Docencia e investigación en VLA: permite estudiar el comportamiento de un modelo visión-lenguaje-acción compacto con un dataset pequeño (150 episodios) y reproducible.
- Benchmarking de políticas de imitación: puede compararse con otras políticas entrenadas sobre el mismo dataset para evaluar variantes de arquitectura o hiperparámetros.
- Prototipado de tareas tabletop: el escenario de simulación con cubos y caja verde es un caso controlado para validar calibración de cámaras, puertos y claves de observación antes de pasar a entornos reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors, la inferencia en precisión completa rondaría varios GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el paper de SmolVLA indica que está diseñado para desplegarse en hardware de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento), con soporte de dispositivo `cuda` en el entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría.

## Limitaciones y advertencias
- El modelo está entrenado únicamente para cuatro tareas concretas de recogida y colocación de cubos; no generaliza a otras tareas fuera de ese dominio.
- No se han publicado resultados de evaluación, por lo que no hay evidencia cuantitativa de tasa de éxito.
- El entrenamiento se realizó sobre datos de simulación (`so101_tabletop_sim`), lo que puede limitar la transferencia a entornos reales.
- Requiere que los nombres de cámara y las claves de observación coincidan exactamente con los usados en el entrenamiento (`front`, `wrist`, y las claves `observation.images.camera1/2/3`).
- No dispone de capacidades de lenguaje general, razonamiento ni tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben revisarse.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución.

## Enlaces
- Hugging Face: https://huggingface.co/BabaOriley/so101_tabletop_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/BabaOriley/so101_tabletop_sim
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=BabaOriley/so101_tabletop_sim
