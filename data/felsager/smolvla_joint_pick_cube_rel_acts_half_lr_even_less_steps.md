# felsager/smolvla_joint_pick_cube_rel_acts_half_lr_even_less_steps

## Resumen
`felsager/smolvla_joint_pick_cube_rel_acts_half_lr_even_less_steps` es un ajuste fino (fine-tune) de una política robótica SmolVLA basada en el modelo base `lerobot/smolvla_base`, entrenada con la librería LeRobot para una tarea concreta de manipulación: recoger cubos de distintos colores. El entrenamiento se ha realizado con el dataset `felsager/vla_cubes_v4` (1.000 episodios, 239.640 frames a 30 FPS) sobre un robot `ur5e_hand_e` con dos cámaras (`top` y `wrist`, más una entrada visual adicional denominada `empty_camera_0`).

SmolVLA es un modelo vision-language-action (VLA) compacto diseñado para ejecutar tareas de control robótico en hardware de consumo, con unos 450 millones de parámetros totales y salida de acciones continuas. Su relevancia aquí es limitada y muy específica: no es un modelo generalista, sino un checkpoint experimental para una tarea de laboratorio concreta, con 17 descargas y sin resultados de evaluación publicados.

Los parámetros del ajuste fino (30.000 pasos, batch 128, tasa de aprendizaje 0,0005, optimizador AdamW) indican una búsqueda de configuración de entrenamiento (el nombre del repositorio alude a "rel_acts", "half_lr" y "even_less_steps"), por lo que debe interpretarse como un artefacto de experimentación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA) basada en transformer multimodal, integrada en LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control por pasos; no se documenta ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (instrucciones de tarea en inglés: "pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube.", "pick up the red cube.") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist (y empty_camera_0) |
| Entrada `observation.state` | STATE, forma (10,) |
| Entradas visuales | VISUAL, forma (3, 480, 640) cada una |
| Salida `action` | ACTION, forma (10,) |
| Libreria | lerobot |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura SmolVLA descrita en el artículo arXiv:2506.01844, un VLA compacto que combina percepción visual y comprensión de instrucciones en lenguaje natural para producir acciones motoras continuas. La política consume tres señales visuales de 480x640 píxeles (cámara superior, cámara de muñeca y una tercera entrada `empty_camera_0`), un vector de estado del robot de dimensión 10 y la instrucción textual de la tarea, y devuelve un vector de acción también de dimensión 10.

El ajuste fino se realizó con LeRobot 0.6.2 sobre el dataset `felsager/vla_cubes_v4`, compuesto por 1.000 episodios y 239.640 frames grabados a 30 FPS, con cuatro instrucciones de recogida de cubos (azul, amarillo, verde y rojo). La configuración de entrenamiento fue de 30.000 pasos, tamaño de lote 128, optimizador AdamW, tasa de aprendizaje 0,0005 y semilla 0. No se documenta el número de tokens, la composición detallada del dataset ni el uso de RLHF o DPO; al tratarse de aprendizaje por imitación en robótica, la supervisión proviene directamente de las trayectorias demostradas.

## Capacidades
- Generación de acciones motoras continuas para control robótico (salida de 10 dimensiones).
- Comprensión de instrucciones en lenguaje natural restringidas a cuatro tareas de recogida de cubos por color.
- Percepción visual multimodal a partir de tres cámaras simultáneas (top, wrist y empty_camera_0).
- Condicionamiento por estado propioceptivo del robot (vector de 10 dimensiones).
- Ejecución de políticas de imitación en bucle cerrado con LeRobot (`lerobot-rollout`).
- No se documenta soporte de tool calling, razonamiento multi-paso, agentes, visión generalista ni audio.
- No se documenta un "modo thinking" ni etiquetas think.

## Casos de uso
- Recogida de cubos en laboratorio: es el uso directo para el que se entrenó; el modelo ejecuta la instrucción de recoger un cubo de color concreto sobre un UR5e con pinza `hand_e`.
- Validación de configuraciones de entrenamiento: sirve para comparar hiperparámetros (tasa de aprendizaje reducida, menos pasos) frente a otros checkpoints del mismo autor, ya que el nombre del repositorio refleja variantes de entrenamiento.
- Reproducción de experimentos de imitación: el dataset `vla_cubes_v4` y la configuración documentada permiten reproducir el ajuste fino con `lerobot-train` y evaluar diferencias en la política resultante.
- Integración en pipelines de LeRobot: puede usarse como ejemplo de referencia para montar el flujo `lerobot-rollout` con dos cámaras OpenCV a 640x480 y 30 FPS.
- Investigación sobre políticas VLA compactas: con 450 millones de parámetros, es un candidato para estudiar el comportamiento de SmolVLA en tareas de manipulación sencillas con hardware modesto.
- Base para ajustes finos adicionales: al derivar de `lerobot/smolvla_base` y estar bajo Apache-2.0, puede reentrenarse sobre otros datasets de recogida de objetos.
- Benchmark interno de estabilidad de políticas: útil como caso de estudio de cómo varía el comportamiento al reducir la tasa de aprendizaje y los pasos de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (repo de 4,0 GB, que incluye checkpoints y artefactos), la inferencia en precisión nativa requiere aproximadamente entre 2 y 4 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no especificadas por el autor. SmolVLA se presenta como desplegable en hardware de consumo.
- GPU de consumo: no hay confirmación oficial para este checkpoint concreto; por tamaño de parámetros es plausible en tarjetas consumer con 8 GB o más, pero no está verificado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de generación de texto.
- Latencia y throughput: no disponibles. La política está pensada para operar a 30 FPS según la frecuencia del dataset, pero no hay mediciones publicadas.
- Dependencias de despliegue: robot `ur5e_hand_e`, dos cámaras OpenCV a 640x480 y 30 FPS, y LeRobot 0.6.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (felsager/smolvla_...) | 450.046.176 | No disponible | Ninguno | Apache-2.0 | Hugging Face (17 descargas) |
| lerobot/smolvla_base | No disponible en la informacion | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| Otras políticas VLA de la familia LeRobot | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Ausencia total de evaluación: no hay tasas de éxito publicadas, por lo que no se puede afirmar que la política funcione de forma fiable.
- Tarea extremadamente restringida: solo cubre cuatro instrucciones de recogida de cubos por color; no generaliza a otras tareas ni objetos.
- Dependencia de hardware concreto: entrenada para `ur5e_hand_e` con cámaras `top`, `wrist` y `empty_camera_0`; los nombres de cámara deben coincidir con las claves de observación.
- Idioma: las instrucciones están en inglés; no se documenta soporte multilingüe.
- Riesgo de sobreajuste al dataset: 1.000 episodios en un entorno controlado; el comportamiento fuera de ese dominio (iluminación, posiciones, distractores) no está validado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y LeRobot también deben cumplir sus respectivas licencias.
- Repositorio experimental: el nombre sugiere una variante de hiperparámetros ("half_lr", "even_less_steps") y no una versión final; conviene tratarlo como artefacto de investigación.
- El contenido de la model card menciona etiquetas de plantilla sin rellenar en la sección de evaluación; no debe interpretarse como evidencia de rendimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_half_lr_even_less_steps
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
