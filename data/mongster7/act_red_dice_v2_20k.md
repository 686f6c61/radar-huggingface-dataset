# mongster7/act_red_dice_v2_20k

## Resumen

ACT red dice v2 20k es una política de control robótico basada en la arquitectura Action Chunking Transformer (ACT), publicada por el usuario mongster7 en Hugging Face bajo la librería LeRobot. El modelo resuelve una tarea concreta de manipulación pick-and-place: recoger un dado rojo y depositarlo en una caja, sobre el brazo robótico de bajo coste SO-101. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un controlador visuomotor entrenado por imitación a partir de demostraciones humanas.

El checkpoint publicado corresponde al paso 20.000 de un entrenamiento de 30.000 pasos, con un total de 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. La observación combina una cámara de muñeca a 640×480 píxeles con el estado articular de 6 grados de libertad, y produce acciones a 25 fps. Se distribuye con licencia Apache 2.0.

Su relevancia es práctica antes que investigadora: demuestra que es posible entrenar una política de manipulación funcional en menos de dos horas sobre una GPU de portátil (RTX 5070 Laptop) y desplegarla con la herramienta `lerobot-rollout`. Resulta útil como referencia reproducible para quienes trabajan con robots SO-101 y quieren evaluar el flujo completo de LeRobot (dataset, entrenamiento, rollout) sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.7.0 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política por pasos; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica; entrada visual y estado articular) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación típico de las políticas paso a paso. En este caso, la entrada combina la imagen de la cámara de muñeca (640×480) con el vector de estado de 6 articulaciones del SO-101, y la salida es una secuencia de comandos articulares ejecutada a 25 fps. El modelo se entrenó con imitación supervisada (behavior cloning) sobre el dataset `mongster7/so101_act_red_dice_v2`, compuesto por 24 episodios y 14.309 fotogramas a 25 fps.

El entrenamiento usó un batch size de 16 y se ejecutó en una RTX 5070 Laptop, completando los 30.000 pasos en aproximadamente 1 hora y 53 minutos. En el checkpoint del paso 20.000, la pérdida reportada es de 0,081 en total, con l1_loss de 0,074 y kld_loss de 0,001. La componente KLD muy baja indica que la rama variacional (CVAE) apenas aporta señal en este punto, algo habitual cuando la tarea es poco ambigua. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Control visuomotor de manipulación: ejecuta la tarea "Pick up the red dice and place it in the box" sobre el brazo SO-101.
- Predicción de chunks de acción a partir de imagen de muñeca y estado articular de 6 ejes.
- Operación a 25 fps, alineada con la frecuencia del dataset de entrenamiento.
- Integración nativa con LeRobot 0.7.0 mediante `lerobot-rollout`.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento.
- No procesa audio ni texto; su entrada es exclusivamente visual y proprioceptiva.

## Casos de uso

- Replicación de experimentos de imitación: sirve como punto de partida para reproducir el pipeline completo de LeRobot (dataset, entrenamiento ACT, rollout) y validar la configuración en un SO-101 real.
- Clasificación y recogida de objetos en línea de laboratorio: el modelo demuestra el ciclo pick-and-place sobre un objeto concreto y puede adaptarse a otros objetos reentrenando con un dataset equivalente.
- Base para comparativas de checkpoints: al existir versiones de 10k, 20k y 30k del mismo entrenamiento, permite analizar la evolución de la política y el sobreajuste a lo largo del entrenamiento.
- Docencia en robótica de bajo coste: el hardware (SO-101) y el tiempo de entrenamiento (menos de 2 horas en una GPU de portátil) hacen viable su uso en cursos y talleres.
- Pruebas de despliegue en entornos controlados: útil para medir latencia, estabilidad y tasa de éxito de una política ACT antes de invertir en datasets mayores.
- Generación de datos sintéticos de evaluación: el modelo puede ejecutarse en simulación o en banco de pruebas para producir trayectorias de referencia y comparar con nuevas políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento en el paso 20.000 (loss 0,081; l1_loss 0,074; kld_loss 0,001) y no incluye tasas de éxito ni evaluaciones cuantitativas de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB con los pesos en safetensors (51,7 M de parámetros); el cuello de botella real es el procesamiento de imagen a 640×480.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; el entrenamiento se completó en una RTX 5070 Laptop.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 5070 y superiores.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=mongster7/act_red_dice_v2_20k`; requiere conexión al robot SO-101 follower por puerto serie (`/dev/ttyACM0`) y cámara OpenCV en el índice 0.
- Latencia y throughput: no disponibles de forma explícita; el bucle opera a 25 fps según la configuración del rollout.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT red dice v2 20k (este) | 51,7 M | Pick-and-place dado rojo sobre SO-101 | no disponible | Apache 2.0 | Hugging Face |
| ACT red dice v2 10k | no disponible | Misma tarea, checkpoint anterior | no disponible | Apache 2.0 | Hugging Face |
| ACT red dice v2 30k | no disponible | Misma tarea, checkpoint final | no disponible | Apache 2.0 | Hugging Face |

No se dispone de información sobre otras políticas ACT comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para un único objeto (dado rojo), una única tarea y un único robot; no generaliza a otros objetos ni entornos sin reentrenamiento.
- Dataset pequeño: 24 episodios y 14.309 fotogramas son insuficientes para garantizar robustez ante cambios de iluminación, posición de cámara o fondo.
- Sin evaluación publicada: no hay tasas de éxito ni métricas de generalización, por lo que el rendimiento real en producción es desconocido.
- Checkpoint intermedio: el paso 20.000 no es el final del entrenamiento (30.000), por lo que puede no representar el mejor estado de la política.
- Dependencia de hardware concreto: requiere un SO-101 follower, cámara de muñeca a 640×480 y LeRobot 0.7.0; cambios en la cinemática o en la cámara invalidan el modelo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Riesgo de sobreajuste a la posición inicial del dado y de la caja; no se documenta ninguna estrategia de domain randomization.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mongster7/act_red_dice_v2_20k
- Dataset de entrenamiento: https://huggingface.co/datasets/mongster7/so101_act_red_dice_v2
- Checkpoint 10k: https://huggingface.co/mongster7/act_red_dice_v2_10k
- Checkpoint 30k: https://huggingface.co/mongster7/act_red_dice_v2_30k
