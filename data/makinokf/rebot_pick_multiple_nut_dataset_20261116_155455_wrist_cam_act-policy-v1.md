# MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_wrist_cam_act-policy-v1

## Resumen

Este repositorio contiene una política de imitación basada en ACT (Action Chunking with Transformers), entrenada con LeRobot para el robot `rebot_b601_follower`. No es un modelo de lenguaje: es un modelo de control robótico que consume el estado articular (7 dimensiones) y una imagen de cámara (480x640, tres canales) para producir comandos de acción de 7 dimensiones. La tarea aprendida es concreta y acotada: "pick the nut." (recoger una tuerca).

El modelo se ha entrenado mediante aprendizaje por imitación a partir de 189 episodios de teleoperación (48.429 fotogramas a 30 FPS) recogidos en el dataset `MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455`. ACT predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y estabiliza la ejecución en robots reales. El checkpoint final tiene 51.670.663 parámetros y un tamaño de repo de 0,2 GB.

Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de LeRobot (grabación de datos, entrenamiento ACT y despliegue con `lerobot-rollout`) para una tarea de manipulación de pick-and-place. No incluye evaluación en robot real ni resultados de benchmarks publicados, por lo que debe tratarse como una política experimental ligada a un hardware y una configuración de cámaras específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con un cuello de botella latente y decodificación de chunks de acciones. La política consume `observation.state` de forma `(7,)` y la imagen `observation.images.right` de forma `(3, 480, 640)`, y predice `action` de forma `(7,)`. La innovación central de ACT es predecir secuencias cortas de acciones futuras en lugar de una sola acción, lo que mitiga la acumulación de errores y mejora la suavidad del movimiento. El entrenamiento se realizó con LeRobot 0.6.0 durante 30.000 pasos, batch de 32, optimizador AdamW, learning rate 1e-5 y semilla 1000.

Los datos provienen de 189 episodios teleoperados (48.429 fotogramas a 30 FPS) sobre el robot `rebot_b601_follower`, con cámaras `top` y `right`. La model card indica que la política fue entrenada con la cámara `right` como entrada visual (aunque el nombre del repo menciona `wrist_cam`), por lo que la correspondencia exacta de nombres de cámara debe verificarse antes del despliegue. No se documenta uso de RLHF, DPO ni aumento de datos adicional.

## Capacidades

- Control robótico de manipulación para la tarea "pick the nut." sobre el robot `rebot_b601_follower`.
- Predicción de chunks de acciones de 7 dimensiones a partir de estado articular e imagen.
- Aprendizaje por imitación a partir de datos teleoperados; no requiere recompensas ni entorno simulado.
- Ejecución en bucle cerrado con `lerobot-rollout` a 30 FPS.
- Integración con el ecosistema LeRobot (entrenamiento, evaluación y despliegue vía CLI).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües: es una política específica de tarea.

## Casos de uso

- Automatización de pick-and-place de piezas pequeñas (tuercas) en una celda de laboratorio con el robot `rebot_b601_follower`, usando la política tal cual con la cámara `right`.
- Base de referencia para validar un pipeline completo de LeRobot: grabar dataset, entrenar ACT y desplegar con `lerobot-rollout` antes de escalar a tareas más complejas.
- Punto de partida para fine-tuning en tareas de recogida similares (tornillos, arandelas) reutilizando el mismo robot y disposición de cámaras.
- Estudio de aprendizaje por imitación con action chunking: comparar el comportamiento de ACT frente a políticas de paso único en la misma tarea.
- Docencia y demostraciones de robótica de manipulación en entornos controlados con hardware de bajo coste.
- Pruebas de robustez ante cambios de iluminación, posición de la pieza o distractores, midiendo la tasa de éxito de forma empírica antes de cualquier uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos safetensors el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32, aproximadamente 0,2 GB en el repo).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; una RTX 3060 o superior es más que adecuada. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), librería `lerobot` en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles; el control se ejecuta a 30 FPS según la tasa del dataset, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repo) | 51,7 M | no aplica | pick the nut (rebot_b601_follower) | apache-2.0 | Hugging Face |
| Diffusion Policy | no disponible | no aplica | manipulación por imitación | no disponible | implementaciones en LeRobot |
| VQ-BeT | no disponible | no aplica | manipulación por imitación | no disponible | implementaciones en LeRobot |
| SmolVLA | no disponible | no aplica | políticas VLA generales | no disponible | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Política específica de tarea y hardware: solo se ha entrenado para "pick the nut." con el robot `rebot_b601_follower` y la cámara `right`; no generaliza a otros robots, objetos o disposiciones de cámara sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real, por lo que el rendimiento real es desconocido.
- Discrepancia de nombres de cámara: el repo menciona `wrist_cam` pero la model card entrena con `right`; es necesario verificar los nombres de las observaciones antes del despliegue.
- Sensible a cambios de iluminación, posición de la pieza, fondo y calibración del robot; el rendimiento puede degradarse fuera de las condiciones de recogida de datos.
- Riesgo de sobreajuste a los 189 episodios y a la distribución concreta del dataset; no se documentan técnicas de aumento de datos.
- Licencia apache-2.0 permite uso comercial, pero el modelo depende de LeRobot y de la cita del método ACT; revisar las licencias de las dependencias.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código, razonamiento ni tareas multimodales generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_wrist_cam_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
