# leejeonghun/smolvla_pick-two-cubes

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta, `leejeonghun/smolvla_pick-two-cubes`, es un ajuste fino del modelo base `lerobot/smolvla_base` entrenado por el usuario leejeonghun para una tarea específica de manipulación: recoger un cubo (rojo o verde) y depositarlo en una caja. El modelo tiene 450 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve el problema de las políticas de imitación robótica de bajo coste computacional: en lugar de depender de modelos VLA de gran escala, SmolVLA busca rendimiento competitivo en hardware de consumo. Esta instancia particular es una política de imitación entrenada con 50 episodios y 26.056 fotogramas a 30 FPS, sobre un robot de tipo `so_follower` (SO-100/SO-101) con dos cámaras (`overhead` y `wrist`).

Es relevante ahora porque demuestra el flujo completo de LeRobot: grabación de datos, ajuste fino de un VLA preentrenado y despliegue en un robot de bajo coste. No obstante, se trata de un modelo altamente especializado en una única tarea y sin resultados de evaluación publicados, por lo que su utilidad fuera de ese escenario concreto es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; política de imitación con encoder visual y decoder de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Camaras | overhead, wrist |
| Entrada observation.state | STATE, shape (6,) |
| Entrada observation.images.camera1 | VISUAL, shape (3, 256, 256) |
| Entrada observation.images.camera2 | VISUAL, shape (3, 256, 256) |
| Entrada observation.images.camera3 | VISUAL, shape (3, 256, 256) |
| Entrada observation.images.empty_camera_0 | VISUAL, shape (3, 480, 640) |
| Salida action | ACTION, shape (6,) |
| Tamano del repo | 0,9 GB |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un encoder visual con un modelo de lenguaje compacto para generar comandos de acción continuos (vectores de 6 dimensiones correspondientes a las articulaciones del robot). La arquitectura sigue el diseño descrito en el paper arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de mayor tamaño y permitir el despliegue en hardware de consumo. El modelo procesa simultáneamente observaciones visuales de varias cámaras e instrucciones de tarea en lenguaje natural.

Este ajuste fino se entrenó durante 20.000 pasos con batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000, usando LeRobot 0.6.0. El dataset contiene 50 episodios y 26.056 fotogramas a 30 FPS, con dos tareas: "Pick up the red cube and put it in the box." y "Pick up the green cube and put it in the box.". Es un entrenamiento de imitación supervisada (behavior cloning) sobre el modelo base preentrenado, no se documenta RLHF ni DPO. No se detalla la composición del dataset de preentrenamiento del modelo base ni el número de tokens empleados.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y una instrucción de tarea.
- Percepción visual multi-cámara: procesa tres cámaras de 256x256 y una cámara adicional de 480x640.
- Seguimiento de instrucciones en lenguaje natural para tareas concretas de recogida y colocación de objetos.
- Ejecución de dos tareas específicas: recoger el cubo rojo o el cubo verde y depositarlo en una caja.
- Integración con el ecosistema LeRobot para entrenamiento y despliegue (`lerobot-train`, `lerobot-rollout`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; las instrucciones de entrenamiento están en inglés.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recoger un cubo y depositarlo en una caja, adecuado para demostraciones de manipulación con robots SO-100/SO-101.
- Prototipado de políticas de imitación: sirve como referencia para evaluar el flujo de LeRobot (grabación, entrenamiento, despliegue) antes de escalar a tareas propias.
- Investigación en VLA de bajo coste: permite estudiar el rendimiento de un VLA de 450 M de parámetros en hardware de consumo para tareas de manipulación simples.
- Clasificación y selección por color: las dos tareas entrenadas implican distinguir cubos rojo y verde, útil como base para tareas de selección visual.
- Docencia y formación en robótica: ejemplo reproducible de ajuste fino de un VLA con un dataset pequeño (50 episodios) y configuración documentada.
- Benchmark interno de hardware: al ser un modelo pequeño y ligero (0,9 GB), permite medir latencia de inferencia en distintas GPUs para políticas robóticas.
- Base para ajustes finos adicionales: al derivar de `lerobot/smolvla_base`, puede reentrenarse con nuevos datasets para tareas de manipulación relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en tareas reales ni de comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros, los pesos en fp32 ocupan aproximadamente 1,8 GB y en fp16 aproximadamente 0,9 GB, a lo que hay que sumar el coste de los encoders visuales y del procesamiento de imágenes.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es compatible con GPUs de consumo; el paper de SmolVLA indica que está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, aunque no se documenta una cifra oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de CUDA (`--policy.device=cuda` en entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para políticas robóticas de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leejeonghun/smolvla_pick-two-cubes | 450 M | no disponible | Pick-and-place de cubos (SO-100) | Apache 2.0 | Hugging Face (45 descargas) |
| lerobot/smolvla_base | no disponible | no disponible | VLA base preentrenado | no disponible | Hugging Face |
| Politicas de imitacion tipo ACT/DP (LeRobot) | variable (menor) | no disponible | Manipulacion por imitacion | variable | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados para esta política ni datos de rendimiento del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para dos tareas concretas (recoger cubo rojo o verde y ponerlo en la caja); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real, por lo que se desconoce su fiabilidad.
- Dependencia del hardware: requiere un robot `so_follower` y una configuración de cámaras concreta (`overhead`, `wrist`, más las claves de observación exactas); un cambio de cámara o de robot puede invalidar la política.
- Dataset pequeño: 50 episodios y 26.056 fotogramas; puede presentar sobreajuste y escasa robustez ante cambios de iluminación, posición de objetos o distractores.
- Idiomas: las instrucciones de tarea están en inglés; no se documenta soporte multilingüe.
- Sesgos: no documentados, pero al entrenarse con un dataset reducido puede heredar sesgos de las posiciones y condiciones de grabación.
- Riesgo de alucinación: en el contexto robótico, se traduce en acciones incorrectas o inseguras; requiere supervisión y paradas de seguridad en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Fecha del modelo: creado el 2026-11-29; verificar compatibilidad con la versión actual de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leejeonghun/smolvla_pick-two-cubes
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/leejeonghun/pick-two-cubes_20261129_195856
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=leejeonghun/pick-two-cubes_20261129_195856
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
