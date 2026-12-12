# ilab2021136/task3_act_replan

## Resumen

`ilab2021136/task3_act_replan` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario `ilab2021136` utilizando la librería LeRobot de Hugging Face y está asociado al paper ACT (arXiv:2304.13705). Su propósito es controlar un robot seguidor de tipo `so_follower` equipado con dos cámaras (vista superior y muñeca) para ejecutar la tarea "Move all cubes from the basket to the paper".

La política consume un vector de estado de 6 dimensiones junto con dos imágenes RGB de 480x640 y produce un vector de acción de 6 dimensiones. El checkpoint contiene 51.668.614 parámetros en formato safetensors y ocupa aproximadamente 0,2 GB en el repositorio. Fue entrenada durante 150.000 pasos con un batch de 16, tasa de aprendizaje 1e-5 y optimizador AdamW sobre un dataset de 50 episodios y 54.682 fotogramas a 30 FPS.

Es relevante como ejemplo práctico de política de manipulación entrenada con LeRobot 0.6.0 y publicada con licencia Apache 2.0, lo que facilita su reproducción y despliegue en robots de bajo coste. No obstante, se trata de un modelo específico de tarea, sin resultados de evaluación publicados y con cero descargas, por lo que su validación fuera del entorno original es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone visual con un transformer que predice secuencias de acciones (chunks) en lugar de una sola acción por paso. La política recibe `observation.state` de forma `(6,)` y dos observaciones visuales `observation.images.top` y `observation.images.wrist`, ambas de forma `(3, 480, 640)`, y emite una acción de forma `(6,)`. El robot objetivo es `so_follower` con cámaras `top` y `wrist`.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `ilab2021136/pick-cube_20261209_154111`, compuesto por 50 episodios y 54.682 fotogramas a 30 FPS, para la tarea "Move all cubes from the basket to the paper". Se usaron 150.000 pasos de entrenamiento, batch de 16, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000. No se documentan técnicas adicionales como RLHF, DPO o decodificación especulativa; el método se basa en imitación supervisada sobre datos de teleoperación.

## Capacidades

- Control robótico de manipulación mediante predicción de chunks de acción.
- Procesamiento conjunto de estado propioceptivo de 6 dimensiones y dos flujos de imagen RGB.
- Ejecución de la tarea específica de mover cubos de una cesta a un papel.
- Integración con el ecosistema LeRobot para entrenamiento y despliegue (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes de lenguaje.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la secuencia de recoger cubos de una cesta y depositarlos sobre un papel, adecuada para prototipos de manipulación con robots de tipo `so_follower`.
- Reproducción de experimentos de aprendizaje por imitación: sirve como referencia para comparar configuraciones de ACT con 50 episodios y 150.000 pasos en LeRobot 0.6.0.
- Base para fine-tuning en tareas similares: al estar en formato safetensors y licencia Apache 2.0, puede reentrenarse con `lerobot-train` sobre datasets propios de manipulación.
- Docencia y formación en robótica: permite demostrar el flujo completo de grabación, entrenamiento y despliegue de una política ACT con dos cámaras.
- Evaluación de robustez visual: al usar cámaras `top` y `wrist`, permite estudiar cómo afectan cambios de iluminación o posición de objetos a una política entrenada con pocos episodios.
- Despliegue en robot de bajo coste: el tamaño del checkpoint (0,2 GB, ~51,7 M de parámetros) permite ejecución en hardware de gama media acoplado al robot, sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint (~51,7 M de parámetros, ~0,2 GB en safetensors), es viable en GPUs consumer con 4-8 GB de VRAM en precisión original.
- GPU recomendadas: no disponibles en la documentación; por tamaño, una RTX 3060/4060 o superior sería suficiente, aunque no hay cifras oficiales.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs con al menos 4 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=ilab2021136/task3_act_replan`), y entrenamiento con `lerobot-train` usando `--policy.type=act`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilab2021136/task3_act_replan | 51.668.614 | no aplica | Manipulación pick-cube con so_follower | Apache 2.0 | Hugging Face (0 descargas) |
| Políticas ACT genéricas de LeRobot | no disponible | no aplica | Manipulación según dataset | Apache 2.0 (habitual) | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación por imitación | variable | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea: solo se ha entrenado para "Move all cubes from the basket to the paper" con un robot `so_follower` y cámaras `top` y `wrist`; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay tasas de éxito ni pruebas en robot real documentadas.
- Dataset pequeño: 50 episodios y 54.682 fotogramas pueden provocar sobreajuste y baja robustez ante cambios de iluminación, posición de objetos o distracciones.
- Riesgo de fallo por desviación de la distribución de entrenamiento (cambios de cámara, calibración o tipo de robot).
- Sin capacidades de lenguaje, razonamiento ni tool calling; no debe evaluarse como modelo de propósito general.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y de garantías hace recomendable validar en el entorno objetivo antes de producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_replan
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261209_154111
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261209_154111
