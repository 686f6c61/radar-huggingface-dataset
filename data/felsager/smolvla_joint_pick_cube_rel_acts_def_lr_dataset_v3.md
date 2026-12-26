# felsager/smolvla_joint_pick_cube_rel_acts_def_lr_dataset_v3

## Resumen

SmolVLA es un modelo visión-lenguaje-acción (VLA) compacto desarrollado en el ecosistema LeRobot de Hugging Face, diseñado para control robótico mediante aprendizaje por imitación. Este repositorio concreto, `felsager/smolvla_joint_pick_cube_rel_acts_def_lr_dataset_v3`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de 1000 episodios y 239.580 fotogramas a 30 FPS, con la tarea de recoger cubos de cuatro colores (azul, amarillo, verde y rojo) usando un robot `ur5e_hand_e` equipado con tres cámaras.

El modelo consume el estado articular (10 dimensiones) y tres flujos de imagen de 480x640 píxeles (`top`, `wrist` y `empty_camera_0`) y produce un vector de acción continuo de 10 dimensiones. Con 450.046.176 parámetros, es lo bastante pequeño para ejecutarse en hardware de consumo, lo que lo convierte en un caso práctico de política robótica de bajo coste computacional publicada con licencia Apache 2.0.

Su relevancia radica en que demuestra el flujo completo de LeRobot: fine-tuning de un VLA preentrenado con datos teleoperados propios, despliegue mediante `lerobot-rollout` y publicación reproducible en el Hub. No obstante, este checkpoint concreto está especializado en una tarea muy acotada y no incluye resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA (paper arXiv:2506.01844); detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de acción); ventana de observación no especificada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/INT8) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 10,6 GB) |

Otros datos relevantes:

| Campo | Valor |
|---|---|
| Modelo base | lerobot/smolvla_base |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist (y empty_camera_0 en las observaciones) |
| Entrada `observation.state` | STATE, forma (10,) |
| Entradas visuales | VISUAL, forma (3, 480, 640) cada una |
| Salida `action` | ACTION, forma (10,) |
| Dataset de entrenamiento | felsager/vla_cubes_v3 |
| Episodios / fotogramas | 1000 / 239580 a 30 FPS |
| Tareas | "pick up the blue/yellow/green/red cube." |
| Descargas / likes | 11 / 0 |
| Creado / actualizado | 2026-10-05 / 2026-12-26 |

## Arquitectura y entrenamiento

SmolVLA es una política visión-lenguaje-acción presentada en el artículo arXiv:2506.01844, descrita por sus autores como un modelo compacto y eficiente que alcanza rendimiento competitivo con menor coste computacional y puede desplegarse en hardware de consumo. El repositorio no detalla la arquitectura interna (número de capas, mecanismo de atención, codificador visual o integración de la instrucción en lenguaje), por lo que esos datos quedan como no disponibles en la información proporcionada.

Este checkpoint se obtiene por fine-tuning desde `lerobot/smolvla_base` con el framework LeRobot 0.6.2 sobre el dataset `felsager/vla_cubes_v3`. La configuración de entrenamiento documentada es: 80.000 pasos, tamaño de lote 128, optimizador AdamW, tasa de aprendizaje 0,0001 (1e-4) y semilla 0. El conjunto de datos contiene 1000 episodios y 239.580 fotogramas a 30 FPS, con cuatro instrucciones de tarea distintas correspondientes a las cuatro variantes de color del cubo. No se documenta el uso de RLHF, DPO ni datos de preferencia, ni la composición léxica de las instrucciones más allá de las cuatro tareas citadas.

## Capacidades

- Control robótico de imitación para la tarea de recoger un cubo de color (azul, amarillo, verde o rojo) con el robot `ur5e_hand_e`.
- Consumo de estado articular (10 dimensiones) y tres imágenes simultáneas de 480x640 píxeles (`top`, `wrist`, `empty_camera_0`).
- Generación de acciones continuas de 10 dimensiones a 30 FPS, condicionadas por una instrucción en lenguaje natural.
- Condicionamiento por instrucción textual entre las cuatro tareas de color entrenadas.
- Ejecución con `lerobot-rollout`, incluido control de duración de la ejecución.
- Fine-tuning adicional sobre el mismo pipeline (`lerobot-train`) con el modelo base como punto de partida.
- No se documenta soporte de tool calling, agentes multi-paso, razonamiento explícito, visión de propósito general ni capacidades de audio. Los idiomas soportados no están disponibles.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo puede ejecutar la recogida de un cubo identificado por color sobre un robot UR5e con configuración de cámaras conocida, usando la instrucción textual para seleccionar el objeto objetivo.
- Punto de partida para políticas propias: útil como referencia de fine-tuning de SmolVLA con un dataset teleoperado nuevo, replicando la configuración documentada (80.000 pasos, lote 128, LR 1e-4) para adaptar el modelo a otra tarea u otro robot.
- Validación de pipelines de LeRobot: sirve para probar el flujo completo de grabación de datos, entrenamiento y despliegue con `lerobot-rollout` antes de invertir en un dataset propio.
- Investigación en aprendizaje por imitación de bajo coste: con 450 millones de parámetros y licencia Apache 2.0, permite experimentar con políticas VLA en GPU de consumo sin restricciones de licencia para uso comercial.
- Evaluación de robustez en visión multi-cámara: al depender de tres vistas, es útil para estudiar cómo afecta la oclusión o el cambio de cámara a la precisión de la política en tareas de manipulación.
- Benchmark interno de manipulación: puede usarse como línea base de éxito en la tarea de recogida de cubos de color frente a políticas propias entrenadas con el mismo dataset `felsager/vla_cubes_v3`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política; el apartado de evaluación está vacío y solo contiene la plantilla comentada. No se han documentado tasas de éxito en robot real ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el repo pesa 10,6 GB y el modelo tiene 450 millones de parámetros, pero no se indican precisión ni memoria observada.
- GPU recomendadas: no disponibles. Los autores de SmolVLA indican que el modelo puede desplegarse en hardware de consumo, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: indicada de forma genérica por la descripción del modelo base ("consumer-grade hardware"), sin modelos concretos.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) y entrenamiento con `lerobot-train` en dispositivo `cuda`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son los formatos estándar para políticas de acción en LeRobot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observaciones | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/smolvla_joint_pick_cube_rel_acts_def_lr_dataset_v3 | 450.046.176 | 3 imagenes 480x640 + estado (10,) | No publicado | apache-2.0 | Hugging Face (11 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | apache-2.0 (heredada por el fine-tuning) | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se dispone de comparativas numéricas con alternativas de la misma categoría en la información proporcionada. La única referencia directa es el modelo base `lerobot/smolvla_base`, del que este checkpoint es un fine-tuning.

## Limitaciones y advertencias

- Especialización muy estrecha: entrenado solo para recoger cubos de cuatro colores con un `ur5e_hand_e` y tres cámaras concretas; fuera de esa configuración no hay garantía de funcionamiento.
- Sin resultados de evaluación: la model card no reporta tasas de éxito, trials ni condiciones de prueba, por lo que no hay evidencia cuantitativa de rendimiento.
- Dependencia de nombres de cámara: las claves de observación (`observation.images.top`, `observation.images.wrist`, `observation.images.empty_camera_0`) deben coincidir exactamente en el despliegue; un desajuste invalida la política.
- Idiomas y sesgos: no hay información sobre idiomas soportados, sesgos conocidos ni comportamiento fuera de las cuatro instrucciones entrenadas. Riesgo de alucinación no evaluado; en políticas de acción, el riesgo se traduce en acciones erróneas sobre el robot.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales ni garantías sobre el dataset de entrenamiento.
- Caveat de producción: la inferencia se ejecuta a 30 FPS sobre hardware real; no se documentan latencias medidas ni estabilidad a largo plazo.
- Repositorio de baja adopción: 11 descargas y 0 likes, actualizaciones recientes, sin garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_def_lr_dataset_v3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_v3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v3
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
