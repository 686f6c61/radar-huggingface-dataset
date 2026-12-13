# kossie0o0/smolvla_pick_place_v2

## Resumen

SmolVLA es una familia de modelos vision-language-action (VLA) compactos y eficientes desarrollados por Hugging Face dentro del ecosistema LeRobot, orientados a control robótico mediante imitación. El modelo base, `lerobot/smolvla_base`, se describe en el paper arXiv:2506.01844 y está pensado para ejecutarse en hardware de consumo, a diferencia de los VLA de gran escala que requieren clústeres de GPU.

La ficha que nos ocupa, `kossie0o0/smolvla_pick_place_v2`, es un fine-tuning de ese modelo base sobre un dataset propio de 50 episodios (21.485 frames a 30 FPS) para la tarea concreta "Pick up the block and put it in the box" sobre un robot SO-101 (`so_follower`). Se trata, por tanto, de una política de imitación especializada, no de un modelo de propósito general.

Con 450 millones de parámetros y 0,9 GB de pesos en safetensors, el modelo consume observaciones (estado articular de 6 dimensiones y hasta seis flujos de imagen) y produce acciones de 6 dimensiones. Su relevancia radica en que demuestra el flujo completo de fine-tuning de VLA robóticos en hardware asequible con la librería LeRobot, aunque no se han publicado resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, según paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se especifica en inglés: "Pick up the block and put it in the box") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que combina un codificador visual y un modelo de lenguaje compacto con una cabeza de acciones, siguiendo el paradigma de políticas de imitación condicionadas por lenguaje. El modelo base se presenta en el paper arXiv:2506.01844 como una alternativa eficiente a los VLA de gran escala, con el objetivo explícito de ser desplegable en hardware de consumo. La información disponible no detalla la composición exacta del backbone ni el número de tokens de entrenamiento del modelo base.

Este fine-tuning concreto se entrenó sobre el dataset `kossie0o0/so101_pick_place_box_v2` (50 episodios, 21.485 frames, 30 FPS) durante 20.000 pasos con batch size 64, optimizador AdamW, learning rate 0,0001 y semilla 1000, usando LeRobot 0.7.2. La política recibe `observation.state` de forma (6,), tres cámaras de 256x256 y dos cámaras de 480x640 (etiquetadas como `empty_camera_0` y `empty_camera_1`), y emite acciones de forma (6,). No se documenta el uso de RLHF o DPO, algo esperable en un pipeline de imitación supervisada.

## Capacidades

- Control robótico por imitación para una tarea única: recoger un bloque y depositarlo en una caja.
- Procesamiento multimodal de entrada: estado articular de 6 dimensiones más hasta seis flujos de imagen (tres a 256x256 y dos a 480x640).
- Generación de acciones continuas de 6 dimensiones a partir de observaciones visuales y propioceptivas.
- Condicionamiento por instrucción en lenguaje natural (la tarea se pasa como cadena de texto en el comando de rollout).
- Despliegue en hardware de consumo según la descripción del modelo base.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto libre: es una política de acción, no un asistente.
- Capacidades multilingües: no disponibles; la instrucción de tarea está en inglés.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recoger un bloque y colocarlo en una caja sobre un SO-101, útil como banco de pruebas de pipelines de imitación con LeRobot.
- Prototipado rápido de políticas robóticas: al partir de `smolvla_base` y requerir solo 50 episodios, sirve para validar flujos de grabación de datos, entrenamiento y rollout en horas en lugar de semanas.
- Docencia y formación en robótica de imitación: el modelo y su dataset asociado permiten demostrar el ciclo completo (hardware, calibración, teleoperación, entrenamiento, despliegue) con hardware de bajo coste.
- Investigación en eficiencia de VLA: con 450 M de parámetros y 0,9 GB, es un punto de partida para estudiar destilación, cuantización o reducción de cámaras de entrada.
- Base para fine-tuning en tareas adyacentes: el mismo comando `lerobot-train` permite reentrenar sobre nuevos datasets manteniendo la arquitectura y el pipeline.
- Evaluación de robustez de políticas: sirve para medir cómo afectan cambios de iluminación, posición de objetos o cámaras adicionales al éxito de la tarea, aunque el autor no ha publicado dichas evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía con la nota explícita de que no se han proporcionado resultados para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (0,9 GB), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, y menos con cuantización.
- GPU recomendadas: el modelo base se describe como desplegable en hardware de consumo; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, según la descripción del modelo base, aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, las cámaras y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_pick_place_v2 (este) | 450 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no aplica | reportado en arXiv:2506.01844 | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face / LeRobot |
| OpenVLA | no disponible en esta ficha | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Política de tarea única: entrenada exclusivamente para "Pick up the block and put it in the box"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito medida, por lo que se desconoce su fiabilidad en el mundo real.
- Dataset pequeño: 50 episodios y 21.485 frames limitan la diversidad de posiciones, iluminación y condiciones; es probable un sobreajuste al entorno de grabación.
- Dependencia del hardware: requiere un robot `so_follower`, calibración específica y cámaras con nombres e índices que coincidan con las claves de observación del entrenamiento.
- Cámaras declaradas vacías: dos de las entradas visuales (`empty_camera_0` y `empty_camera_1`) parecen no contener información útil, lo que puede afectar al comportamiento si se conectan cámaras reales en esas posiciones.
- Sesgos conocidos: no documentados; en políticas de imitación, los sesgos provienen del demostrador y del entorno de grabación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erráticas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Fecha de creación del repositorio inusualmente futura (2026-12-13) según los metadatos; conviene verificar la integridad del artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kossie0o0/smolvla_pick_place_v2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/kossie0o0/so101_pick_place_box_v2
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kossie0o0/so101_pick_place_box_v2
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
