# felsager/smolvla_joint_pick_cube_rel_acts_old_def_lr_dataset_v4

## Resumen

SmolVLA es un modelo vision-lenguaje-accion (VLA) compacto y eficiente para robótica, desarrollado por Hugging Face como parte del ecosistema LeRobot y publicado en el artículo 2506.01844. Esta ficha concreta, `felsager/smolvla_joint_pick_cube_rel_acts_old_def_lr_dataset_v4`, es un fine-tuning de `lerobot/smolvla_base` entrenado por el usuario felsager sobre el dataset propio `felsager/vla_cubes_v4` para una tarea concreta: recoger cubos de colores (azul, amarillo, verde y rojo) con un brazo robótico UR5e equipado con mano diestra.

El modelo recibe observaciones multiseñal (estado articular de 10 dimensiones y tres cámaras RGB de 480x640 a 30 FPS) y produce un vector de acción continuo de 10 dimensiones. Con 450 millones de parámetros y licencia Apache 2.0, está pensado para desplegarse en hardware de consumo, lo que lo hace especialmente interesante para laboratorios e investigadores que quieren reproducir experimentos de imitación robótica sin infraestructura de gran escala.

La relevancia de esta ficha es acotada pero real: demuestra el flujo completo de LeRobot (grabación de datos, fine-tuning, rollout en robot real) y sirve como ejemplo reproducible de un policy VLA entrenado con 1.000 episodios y casi 240.000 frames.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, tipo SmolVLA (transformer multimodal con codificador visual y salida de acciones continuas); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 450.046.176 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de política robótica; ventana de observación no especificada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (las observaciones de texto son instrucciones en inglés: "pick up the blue/yellow/green/red cube.") |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería LeRobot) |

Especificaciones adicionales de la política:

| Parametro | Valor |
|---|---|
| Robot objetivo | `ur5e_hand_e` |
| Cámaras | `top`, `wrist` (y `empty_camera_0` en las observaciones) |
| Entrada de estado | `observation.state` (10,) |
| Entrada visual | 3 x (3, 480, 640) |
| Salida | `action` (10,) |
| Tamaño del repo | 10,6 GB |
| Modelo base | `lerobot/smolvla_base` |
| Dataset de entrenamiento | `felsager/vla_cubes_v4` |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura vision-language-action que combina un codificador visual con un modelo de lenguaje compacto para mapear observaciones multimodales (imágenes de cámaras e instrucciones textuales) a acciones de control robótico. En esta ficha concreta, la entrada incluye el estado articular del robot (10 dimensiones), tres flujos de imagen RGB de 480x640 píxeles y una instrucción de tarea en inglés; la salida es un vector de acción de 10 dimensiones. El modelo parte del checkpoint base `lerobot/smolvla_base` y se afina mediante aprendizaje por imitación (behavior cloning) usando el pipeline `lerobot-train`.

El entrenamiento se realizó sobre el dataset `felsager/vla_cubes_v4`, con 1.000 episodios, 239.640 frames a 30 FPS y cuatro tareas textuales ("pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube.", "pick up the red cube."). La configuración reportada por el autor es: 80.000 pasos, batch size 256, optimizador AdamW, learning rate 0,0001, semilla 0 y LeRobot 0.6.2. No se indica en la información disponible si hubo etapas de RLHF, DPO u otro ajuste por preferencias, ni datos sobre composición o tokens de entrenamiento del modelo base.

## Capacidades

- Generación de acciones robóticas continuas (10 dimensiones) condicionadas por observaciones visuales y estado articular.
- Comprensión de instrucciones de tarea en inglés para cuatro objetivos de recogida de cubos (azul, amarillo, verde, rojo).
- Procesamiento multimodal: tres cámaras RGB de 480x640 y estado articular de 10 dimensiones.
- Ejecución de políticas de imitación entrenadas con LeRobot (`lerobot-rollout`).
- Integración en el flujo de entrenamiento de LeRobot (`lerobot-train`).
- No se reporta soporte de tool calling, function calling, agentes multi-paso, modo thinking, visión general más allá de las cámaras del robot, audio ni capacidades multilingües.

## Casos de uso

- Recogida de cubos de colores con un UR5e en laboratorio: la política ejecuta la instrucción "pick up the blue cube." (u otra de las cuatro) a partir de las cámaras `top` y `wrist`, útil para reproducir experimentos de aprendizaje por imitación.
- Benchmark de referencia para VLA compactos: sirve como política base afinada para comparar tiempos de entrenamiento, éxito de recogida y requisitos de hardware frente a otros modelos VLA.
- Demostración didáctica del pipeline LeRobot: documenta de extremo a extremo la grabación de 1.000 episodios a 30 FPS, el fine-tuning de `smolvla_base` y el rollout, ideal para tutoriales y formación.
- Prototipado de control robótico en hardware de consumo: al ser un modelo de 450 millones de parámetros, permite validar la arquitectura VLA en estaciones con GPU no empresariales antes de escalar.
- Pruebas de robustez ante variaciones de iluminación y posiciones de objetos: al tratarse de un dataset controlado con cuatro clases de cubos, se puede usar para medir degradación al cambiar condiciones.
- Generación de datos sintéticos de acciones para simulación: las trayectorias aprendidas pueden reutilizarse como referencia en simuladores robóticos para arrancar políticas nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet.") y no incluye métricas de éxito, MMLU, HumanEval, GSM8K ni datos comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 millones de parámetros, una estimación habitual en FP16 rondaría 0,9-1,8 GB solo de pesos, más memoria para las tres cámaras y buffers de observación, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponibles; el modelo base SmolVLA se describe como desplegable en hardware de consumo, pero no se listan modelos concretos (A100, H100, RTX 4090, etc.).
- ¿Cabe en GPU de consumo? No confirmado explícitamente; la descripción del modelo base indica que "can be deployed on consumer-grade hardware", pero no se especifican modelos ni cuantizaciones.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot y `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ejecución se realiza a 30 FPS según la frecuencia del dataset, pero no se reportan métricas de latencia del policy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `felsager/smolvla_joint_pick_cube_rel_acts_old_def_lr_dataset_v4` | 450.046.176 | No disponible | Apache 2.0 | Hugging Face Hub | Fine-tune de SmolVLA para recogida de cubos con UR5e |
| `lerobot/smolvla_base` | No disponible en la información proporcionada | No disponible | Apache 2.0 (según el modelo base de esta ficha) | Hugging Face Hub | Modelo base genérico del que parte este fine-tune |
| Otros VLA compactos (p. ej. Octo, OpenVLA) | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa queda limitada a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan; el modelo está entrenado con un dataset restringido a cuatro colores de cubos y un robot concreto, por lo que su generalización fuera de esa distribución es incierta.
- Riesgo de alucinación: no aplica en el sentido textual habitual, pero sí existe riesgo de acciones erróneas o inseguras fuera del dominio de entrenamiento; no se han publicado tasas de éxito.
- Limitaciones de contexto o idioma: las instrucciones de tarea son en inglés y limitadas a las cuatro frases del dataset; no se documenta soporte multilingüe ni de instrucciones abiertas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de `lerobot/smolvla_base` y del artículo 2506.01844; conviene revisar las condiciones del modelo base y del dataset `felsager/vla_cubes_v4`.
- Caveat importante para producción: la model card no aporta resultados de evaluación en robot real, y la configuración de cámaras (`top`, `wrist`, `empty_camera_0`) debe coincidir exactamente con las claves de observación del entrenamiento; cualquier cambio de robot, cámara o iluminación puede degradar el comportamiento.
- El tamaño del repositorio (10,6 GB) es elevado para un modelo de 450 millones de parámetros, probablemente por incluir checkpoints y artefactos de entrenamiento; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_old_def_lr_dataset_v4
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
