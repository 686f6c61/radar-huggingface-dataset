# autorobo/dit_vials_camdrop40_ft

## Resumen

`autorobo/dit_vials_camdrop40_ft` es una política de robótica basada en Multi-Task Diffusion Transformer (DiT), entrenada mediante aprendizaje por imitación con LeRobot y publicada por el usuario autorobo. El modelo resuelve una tarea concreta de manipulación: coger un vial y colocarlo en una gradilla, sobre un robot tipo `so101_follower` equipado con dos cámaras (una ego y una externa RealSense D455). Es relevante como ejemplo práctico de cómo el paradigma de Diffusion Policy escalado a un transformer con condicionamiento texto-visión permite abordar tareas multi-tarea con un único checkpoint.

La arquitectura subyacente, descrita en el paper Multi-Task Diffusion Transformer (arXiv:2507.05331), extiende Diffusion Policy con un Diffusion Transformer grande y condicionamiento conjunto de texto y visión. El checkpoint publicado tiene 248.855.302 parámetros (aproximadamente 249 M), aunque la model card del método menciona ~450 M para la configuración completa; el modelo entrenado aquí corresponde a una variante más pequeña.

El modelo se distribuye en formato safetensors (14,9 GB de repo, probablemente incluyendo checkpoints intermedios) bajo licencia Apache 2.0, y está pensado para ejecutarse con la CLI de LeRobot (`lerobot-rollout`) sobre hardware real. No es un modelo de lenguaje: es una política de control motor que consume estado articular e imágenes y emite acciones de 6 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) con condicionamiento texto + visión; soporta objetivos diffusion y flow-matching |
| Parametros totales | 248.855.302 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones para este checkpoint) |
| Idiomas soportados | no disponible (condicionamiento por texto en inglés en la tarea de entrenamiento: "Pick up the vial and place it in the rack") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) multi-tarea que combina un backbone transformer con un objetivo de difusión (y soporte para flow-matching) para generar trayectorias de acción condicionadas por observaciones visuales y una instrucción textual. La política consume `observation.state` de forma `(6,)`, dos imágenes RGB de `(3, 480, 640)` (`ego` y `external_D455`) y produce acciones de forma `(6,)`. El condicionamiento texto-visión permite que un mismo modelo aborde varias tareas, si bien este checkpoint se ha entrenado sobre una única instrucción.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `autorobo/vials_all_v1` (621 episodios, 387.069 frames a 30 FPS), durante 30.000 pasos con batch size 64, optimizador Adam, learning rate 2e-05 y semilla 1000. No se documenta el uso de RLHF/DPO ni detalles sobre composición exacta del dataset más allá de la tarea de manipulación de viales. El nombre del checkpoint (`camdrop40_ft`) sugiere un ajuste fino con alguna variante de augmentación o dropout de cámara, pero la model card no lo detalla.

## Capacidades

- Generación de trayectorias de acción de 6 grados de libertad para un robot `so101_follower`.
- Condicionamiento por instrucción textual (la tarea "Pick up the vial and place it in the rack").
- Percepción visual mediante dos cámaras RGB de 480x640 a 30 FPS.
- Ejecución de políticas de imitación en tiempo real vía `lerobot-rollout`.
- Soporte de objetivos de difusión y flow-matching según el framework subyacente.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades de lenguaje general; es una política de control motor.

## Casos de uso

- Automatización de laboratorio: el modelo puede ejecutar la tarea de recogida y colocación de viales en gradilla sobre un robot `so101_follower`, integrándose en flujos de preparación de muestras donde la repetibilidad es crítica.
- Base para ajuste fino en tareas de manipulación similares: al estar entrenado con DiT multi-tarea y LeRobot, sirve como punto de partida para reentrenar con nuevos datasets de pick-and-place sobre el mismo hardware.
- Investigación en aprendizaje por imitación: útil como referencia reproducible de Diffusion Policy escalada a transformer con condicionamiento texto-visión, con configuración de entrenamiento documentada.
- Prototipado de pipelines de robótica con LeRobot: permite validar el ciclo completo grabación de datos, entrenamiento y despliegue usando la CLI oficial.
- Evaluación de robustez ante variaciones de cámara: el sufijo `camdrop40` sugiere entrenamiento con dropout de cámara, lo que puede interesar a quien estudie robustez a fallos de sensores.
- Demostraciones educativas: ejemplo de política de manipulación con dos cámaras y condicionamiento textual para cursos o talleres de robótica con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~249 M parámetros, la inferencia en fp32 requiere del orden de 1 GB solo para pesos, más memoria para activaciones y procesamiento de dos imágenes de 480x640.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia, aunque no se documenta.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen del hardware del robot y de la frecuencia de control (dataset a 30 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/dit_vials_camdrop40_ft | 248.855.302 | no disponible | Manipulación pick-and-place de viales | apache-2.0 | Hugging Face |
| Diffusion Policy (original) | no disponible | no disponible | Políticas de imitación visomotoras | no disponible | Repositorio académico |
| Multi-Task DiT (paper, ~450M) | ~450 M | no disponible | Multi-tarea con condicionamiento texto-visión | no disponible | Paper arXiv:2507.05331 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único tipo de robot (`so101_follower`); no generaliza a otros robots o tareas sin reentrenamiento.
- Sin resultados de evaluación en robot real publicados; el éxito de la política no está cuantificado.
- Requiere que los nombres y la configuración de las cámaras coincidan exactamente con los usados en entrenamiento (`ego`, `external_D455`).
- El condicionamiento textual está en inglés y limitado a la instrucción de entrenamiento.
- Riesgo de sobreajuste al entorno del dataset (posiciones, iluminación, distractores) no caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero sin garantías de rendimiento en producción.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_camdrop40_ft
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper Multi-Task Diffusion Transformer: https://huggingface.co/papers/2507.05331
- Guía LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
