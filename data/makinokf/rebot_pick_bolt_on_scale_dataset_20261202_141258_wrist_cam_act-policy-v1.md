# MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258_wrist_cam_act-policy-v1

## Resumen

Esta ficha describe una política de imitación robótica denominada ACT (Action Chunking with Transformers), publicada por el usuario MakinoKF en Hugging Face bajo el identificador `rebot_pick_bolt_on_scale_dataset_20261202_141258_wrist_cam_act-policy-v1`. No se trata de un modelo de lenguaje, sino de un controlador visomotor entrenado con LeRobot para una tarea concreta de manipulación: recoger un tornillo ("pick the bolt."). El modelo consume el estado articular del robot y una imagen de cámara y produce una acción de 7 dimensiones.

La arquitectura ACT predice trozos (chunks) de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y permite un control más fluido en tareas de manipulación de precisión. El modelo tiene 51.670.663 parámetros (dato real de los pesos en safetensors) y se distribuye en un repositorio de 0,2 GB con licencia Apache 2.0.

Su relevancia es acotada: es una política específica para un robot `rebot_b601_follower` con dos cámaras (`top`, `left`), entrenada sobre 40 episodios y 12.712 fotogramas a 30 FPS. Sirve como ejemplo reproducible de entrenamiento de políticas con LeRobot y como punto de partida para tareas de ensamblaje con tornillos, pero no es un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación visomotora |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política, no publicada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo robótico; no procesa lenguaje natural de forma generativa, solo la instrucción textual de la tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer que aprende por imitación a partir de datos de teleoperación. En lugar de predecir una única acción por paso, genera un chunk de acciones futuras, lo que mitiga el error compounding típico de las políticas paso a paso. La entrada del modelo son las observaciones del robot: `observation.state` con forma `(7,)` y `observation.images.left` con forma `(3, 480, 640)`. La salida es `action` con forma `(7,)`. El modelo está asociado al paper arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.0 durante 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. El dataset de entrenamiento es `MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258`, con 40 episodios, 12.712 fotogramas a 30 FPS y la tarea "pick the bolt.". No se documenta composición del dataset, aumentación de datos ni técnicas de RLHF/DPO (no aplicables a una política de imitación).

## Capacidades

- Control visomotor para manipulación robótica: genera acciones de 7 dimensiones a partir de estado articular e imagen.
- Ejecución de una tarea concreta de pick-and-place: recoger un tornillo.
- Aprendizaje por imitación a partir de teleoperación, con predicción de chunks de acciones.
- Integración con el ecosistema LeRobot: `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan modos de razonamiento, visión generativa ni audio.

## Casos de uso

- Recogida de tornillos en línea de ensamblaje: la política ejecuta la tarea "pick the bolt." sobre el robot `rebot_b601_follower` con las cámaras `top` y `left`, adecuada para puestos de alimentación de piezas pequeñas.
- Base para fine-tuning en tareas de atornillado: al ser una política ACT entrenada con LeRobot, se puede reentrenar con `lerobot-train` sobre un dataset ampliado para añadir variantes de la tarea.
- Prueba de concepto de imitación visomotora: sirve para validar el pipeline completo de LeRobot (grabación, entrenamiento y rollout) en un robot de bajo coste.
- Investigación en manipulación de precisión: el chunking de acciones de ACT es útil para estudiar estabilidad en tareas que requieren agarre fino.
- Automatización de kitting en almacén: la política puede integrarse en una celda que alimente tornillos a un ensamblaje posterior, siempre que el robot y las cámaras coincidan con la configuración de entrenamiento.
- Docencia y reproducción de experimentos: el repositorio pequeño (0,2 GB) y la licencia Apache 2.0 facilitan su uso en cursos y laboratorios de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,67 M de parámetros, los pesos ocupan aproximadamente 0,2 GB en FP32 y menos de 0,1 GB en FP16, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, una RTX 3060 o superior es suficiente. Para entrenamiento con batch 32 se recomienda una GPU con al menos 8-12 GB de VRAM, aunque el dato no está confirmado.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con `--policy.path` apuntando al repositorio; el entrenamiento se realiza con `lerobot-train` y `--policy.type=act`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ACT, MakinoKF) | 51,67 M | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | variable | no disponible | variable según dataset | Apache 2.0 | Hugging Face |
| Políticas Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización extrema: solo se ha entrenado para la tarea "pick the bolt." con el robot `rebot_b601_follower` y las cámaras `top` y `left`; no generaliza a otras tareas, objetos o configuraciones.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dataset pequeño: 40 episodios y 12.712 fotogramas son insuficientes para robustez ante cambios de iluminación, posiciones de objeto o distracciones.
- Dependencia de hardware: requiere el robot y las cámaras exactas del entrenamiento; cambios en la disposición de cámaras invalidan la política.
- Sesgos conocidos: no documentados, pero al ser imitación de teleoperación hereda los sesgos de las demostraciones humanas.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveat para producción: la falta de resultados de evaluación y de datos de seguridad hace recomendable validar la política en un entorno controlado antes de desplegarla.

## Enlaces

- Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258_wrist_cam_act-policy-v1
- Dataset: https://huggingface.co/datasets/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258
