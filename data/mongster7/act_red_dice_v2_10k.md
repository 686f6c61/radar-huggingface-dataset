# mongster7/act_red_dice_v2_10k

## Resumen

ACT red dice v2 10k es una política de robótica entrenada con el algoritmo Action Chunking Transformer (ACT) sobre el framework LeRobot 0.7.0. La desarrolla el usuario mongster7 y resuelve una tarea de manipulación muy concreta: recoger un dado rojo y depositarlo en una caja con el brazo robótico de bajo coste SO-101. No es un modelo de lenguaje: es un controlador visuomotor que mapea una imagen de cámara de muñeca más el estado articular a una secuencia de acciones.

El modelo se publica como checkpoint intermedio (paso 10.000 de un entrenamiento de 30.000) de una ejecución concreta, con dos checkpoints hermanos en los pasos 20.000 y 30.000. Su interés es práctico para quien trabaje con brazos SO-101 y quiera reproducir o comparar un pipeline completo de imitación: el autor documenta dataset, hiperparámetros, hardware y comandos de despliegue.

Con 51.668.614 parámetros y un repositorio de 0,2 GB, es un modelo pequeño que se puede ejecutar en una GPU de portátil. La relevancia ahora es la de los modelos de política ligeros y reproducibles para robótica de escritorio, donde el cuello de botella no es el tamaño del modelo sino la calidad y cantidad de demostraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política visuomotora con encoder de imagen y decoder transformer de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de un frame más estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visuomotora que predice fragmentos de acciones (action chunks) en lugar de una acción por paso, lo que reduce el error de acumulación y suaviza el control. La observación combina una imagen de cámara de muñeca a 640×480 con el estado de 6 articulaciones; la salida es una secuencia de comandos articulares. La implementación corresponde a LeRobot 0.7.0.

El entrenamiento se hizo sobre el dataset mongster7/so101_act_red_dice_v2, con 24 episodios, 14.309 frames y 25 fps, con batch size 16. El autor reporta un tiempo de aproximadamente 1 h 53 min para los 30.000 pasos en una RTX 5070 Laptop. En el checkpoint de 10.000 pasos la pérdida es 0,133, con l1_loss 0,103 y kld_loss 0,003. No se documenta composición adicional del dataset, aumentos de datos ni fases de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Control visuomotor de pick-and-place para la tarea "Pick up the red dice and place it in the box".
- Predicción de action chunks a partir de imagen de muñeca y estado de 6 articulaciones.
- Ejecución sobre el brazo SO-101 follower mediante lerobot-rollout.
- Funcionamiento a 25 fps con cámara OpenCV de 640×480.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión general, audio ni modo de pensamiento.
- Especialización estrecha: no generaliza a otras tareas sin reentrenamiento.

## Casos de uso

- Reproducción de un pipeline de imitación completo: sirve como referencia para validar la cadena dataset → entrenamiento ACT → rollout en LeRobot con parámetros e hiperparámetros documentados.
- Recogida de objetos en línea de laboratorio: el modelo ejecuta la tarea de dado rojo a caja sobre SO-101, útil como banco de pruebas de agarre y posicionamiento.
- Comparación de checkpoints: al existir versiones de 10k, 20k y 30k del mismo run, permite estudiar la evolución de la pérdida y del comportamiento frente al sobreajuste.
- Base para fine-tuning en tareas similares: se puede partir de estos pesos y reentrenar con un dataset propio de pocas decenas de episodios para otra pieza u otro contenedor.
- Docencia y prototipado en robótica de bajo coste: el modelo cabe en un portátil con GPU y el hardware SO-101 es asequible, lo que facilita prácticas de aprendizaje por imitación.
- Evaluación de robustez de políticas ACT: útil para medir cómo afectan cambios de iluminación, posición inicial o cámara a un modelo entrenado con 24 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento en el paso 10.000: loss 0,133, l1_loss 0,103 y kld_loss 0,003. No hay tasas de éxito en evaluación ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos en safetensors de 0,2 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: RTX 5070 Laptop, ~1 h 53 min para 30.000 pasos.
- GPU recomendadas: cualquier GPU consumer reciente debería bastar para inferencia; para entrenamiento se documenta una RTX 5070 Laptop.
- Cabe en GPU consumer: sí, según el hardware de entrenamiento reportado.
- Opciones de despliegue: lerobot-rollout con robot.type=so101_follower y cámara OpenCV; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles; la ejecución se fija a 25 fps y 30 s de duración en el comando de ejemplo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas ACT o alternativas comparables con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea y un único objeto (dado rojo) sobre SO-101; no generaliza a otras tareas.
- Dataset pequeño: 24 episodios y 14.309 frames, lo que limita la robustez ante variaciones de iluminación, fondo o posición.
- Checkpoint intermedio: corresponde al paso 10.000 de 30.000; el autor publica versiones de 20k y 30k que podrían comportarse mejor.
- Sin evaluación publicada: no hay tasas de éxito ni validación en entornos distintos al de entrenamiento.
- Dependencia de hardware y calibración: requiere el brazo SO-101, cámara de muñeca a 640×480 y el puerto e ID de follower correctos.
- Sin capacidades de lenguaje, razonamiento ni tool calling; no debe presentarse como un modelo general.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantías del autor sobre el rendimiento en producción.
- Riesgo de sobreajuste a la disposición exacta de la mesa y de la caja usadas en la grabación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mongster7/act_red_dice_v2_10k
- Checkpoint 20k: https://huggingface.co/mongster7/act_red_dice_v2_20k
- Checkpoint 30k: https://huggingface.co/mongster7/act_red_dice_v2_30k
- Dataset: https://huggingface.co/datasets/mongster7/so101_act_red_dice_v2
