# mongster7/act_red_dice_v2_30k

## Resumen

ACT red dice v2 30k es una política robótica entrenada con el algoritmo Action Chunking Transformer (ACT) sobre el framework LeRobot 0.7.0, publicada por el usuario mongster7 en Hugging Face. No es un modelo de lenguaje: es un modelo de imitación (behavior cloning) que traduce observaciones visuales y de estado articular en secuencias de acciones motoras para un brazo robótico SO-101. Concretamente, resuelve una tarea única y muy acotada: coger un dado rojo y depositarlo en una caja.

El modelo consume imágenes de una cámara montada en la muñeca del robot a 640×480 y 25 fps, junto con el estado de 6 articulaciones, y produce comandos de acción. Se ha entrenado sobre un dataset propio de 24 episodios y 14.309 fotogramas, durante 30.000 pasos con batch size 16 en una GPU RTX 5070 Laptop (aproximadamente 1 h 53 min). Los pesos ocupan unos 0,2 GB y suman 51.668.614 parámetros.

Su relevancia es la de un artefacto de referencia reproducible: demuestra el flujo completo de LeRobot (dataset, entrenamiento ACT, checkpoint y rollout) para manipulación robótica de bajo coste con el robot SO-101. No debe confundirse con un modelo generalista; su utilidad está limitada a la tarea y al entorno físico con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación robótica que predice "chunks" de acciones futuras en lugar de una acción por paso, lo que reduce el error de acumulación y suaviza el control. En este caso, el modelo combina la observación visual de una cámara de muñeca (640×480, 25 fps) con el estado de 6 articulaciones del SO-101, y genera comandos motores para la tarea de pick-and-place del dado rojo.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `mongster7/so101_act_red_dice_v2` (24 episodios, 14.309 fotogramas, 25 fps), con batch size 16 y 30.000 pasos. En el checkpoint final se reporta loss 0.064, l1_loss 0.061 y kld_loss 0.000. No se documentan aumentos de datos, RLHF/DPO ni otras innovaciones técnicas más allá del propio esquema ACT. Existen checkpoints intermedios de 10k y 20k de la misma ejecución.

## Capacidades

- Control robótico de manipulación: ejecuta la tarea "coger el dado rojo y ponerlo en la caja" sobre un brazo SO-101.
- Imitación visual-motora: integra imagen de cámara de muñeca con estado articular de 6 ejes.
- Generación de chunks de acción para control continuo a 25 fps.
- Rollout reproducible mediante `lerobot-rollout` con configuración de robot y cámaras por línea de comandos.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de audio o texto.
- No dispone de modo "thinking" ni etiquetas think; es una política puramente reactiva.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para validar el pipeline de LeRobot 0.7.0 con el robot SO-101 y comparar curvas de pérdida entre 10k, 20k y 30k pasos.
- Docencia y formación en robótica de bajo coste: permite mostrar de extremo a extremo cómo se pasa de un dataset de 24 episodios a una política desplegable en hardware asequible.
- Benchmark interno de pick-and-place: se puede usar como línea base para medir mejoras al cambiar el número de episodios, la resolución de cámara o el número de pasos.
- Prototipado de automatización de clasificación de objetos pequeños: con reentrenamiento sobre un dataset análogo, el mismo esquema ACT podría adaptarse a tareas de recogida y depósito en celdas de montaje.
- Validación de infraestructura de rollout: útil para comprobar puertos serie, calibración de cámaras y configuración de `so101_follower` antes de entrenar políticas propias.
- Demostración de investigación reproducible: al publicar dataset, checkpoints intermedios y comando de ejecución, facilita la auditoría y replicación por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento en el checkpoint de 30.000 pasos: loss 0.064, l1_loss 0.061 y kld_loss 0.000. No hay tasas de éxito en entorno real, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos de 0,2 GB, la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB libres, aunque el consumo real depende del pipeline de LeRobot y de la resolución de imagen.
- GPU recomendadas: RTX 5070 Laptop fue suficiente para entrenar 30k pasos en ~1 h 53 min; para inferencia en tiempo real basta una GPU consumer moderna o incluso CPU, aunque no se documenta latencia.
- Cabe en GPU consumer: sí, por tamaño de pesos.
- Opciones de despliegue: `lerobot-rollout` con estrategia `base` y `policy.path=mongster7/act_red_dice_v2_30k`; requiere robot `so101_follower`, puerto serie (p. ej. `/dev/ttyACM0`) y cámara OpenCV a 640×480 y 25 fps.
- Latencia y throughput: no disponibles; el comando de ejemplo fija `--fps=25` y `--duration=30`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_red_dice_v2_30k | ACT / imitación robótica | 51,7 M | no aplica | Apache 2.0 | Hugging Face (lerobot) |
| act_red_dice_v2_20k | ACT / imitación robótica | no disponible | no aplica | Apache 2.0 | Hugging Face (mismo autor) |
| act_red_dice_v2_10k | ACT / imitación robótica | no disponible | no aplica | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de información sobre otras políticas ACT comparables de terceros en la documentación proporcionada; la comparación más directa son los checkpoints intermedios de la misma ejecución.

## Limitaciones y advertencias

- Especialización extrema: solo se ha entrenado para la tarea "coger el dado rojo y ponerlo en la caja"; no generaliza a otros objetos, posiciones o entornos sin reentrenamiento.
- Dataset muy pequeño: 24 episodios y 14.309 fotogramas implican alto riesgo de sobreajuste al entorno, iluminación y disposición exactos del entrenamiento.
- Sin evaluación en entorno real publicada: las métricas reportadas son de pérdida de entrenamiento, no de tasa de éxito; no hay evidencia cuantitativa de robustez.
- Dependencia de hardware concreto: requiere robot SO-101, cámara de muñeca a 640×480 y 25 fps, y calibración correcta; cambios en la cámara o en el montaje pueden degradar el comportamiento.
- Riesgo de fallo silencioso: al ser una política de imitación, puede ejecutar acciones plausibles pero incorrectas ante distribuciones de entrada no vistas, sin mecanismo de verificación.
- Sesgos: no aplican sesgos lingüísticos, pero sí sesgos de recogida de datos (posiciones, colores, condiciones de luz del dataset original).
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el uso en producción exige validación propia.
- Idiomas: no aplica; no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mongster7/act_red_dice_v2_30k
- Dataset: https://huggingface.co/datasets/mongster7/so101_act_red_dice_v2
- Checkpoint 10k: https://huggingface.co/mongster7/act_red_dice_v2_10k
- Checkpoint 20k: https://huggingface.co/mongster7/act_red_dice_v2_20k
- Checkpoint 30k: https://huggingface.co/mongster7/act_red_dice_v2_30k
