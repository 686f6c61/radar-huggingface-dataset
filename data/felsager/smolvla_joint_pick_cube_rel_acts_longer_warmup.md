# felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup

## Resumen

`felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup` es un modelo de vision-language-action (VLA) compacto basado en SmolVLA, desarrollado sobre la arquitectura de LeRobot y afinado por el usuario felsager a partir del checkpoint base `lerobot/smolvla_base`. Resuelve el problema de control robótico por imitación: recibe observaciones multimodales (estado articular e imágenes de cámaras) y emite un vector de acciones continuas para que un robot manipulador ejecute tareas de picking. El modelo está afinado especificamente para la tarea "recoger un cubo de color" (azul, amarillo, verde o rojo) con un robot `ur5e_hand_e`.

Su relevancia ahora reside en que los VLA desplegables en hardware asequible están pasando de demostración a herramienta práctica: SmolVLA propone un modelo de ~450 millones de parámetros con un coste computacional reducido que puede ejecutarse en equipos de consumo, y esta variante concreta documenta un protocolo de entrenamiento reproducible (80.000 pasos, batch 256, AdamW, lr 0,001) sobre un dataset de 1.000 episodios y 239.640 fotogramas a 30 FPS. El interés técnico está en la combinación de tres cámaras (top, wrist y empty_camera_0), estado de 10 dimensiones y una salida de acción también de 10 dimensiones, con "rel_acts" y "longer_warmup" en el nombre, que apuntan a acciones relativas y un calentamiento más largo durante el entrenamiento.

Al ser un modelo de robótica, no es un modelo de lenguaje general: sus "idiomas" no están definidos y la interacción se produce mediante instrucciones de tarea cortas y observaciones sensoriales, no mediante conversación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA) sobre transformers; política de imitación de LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo autoregresivo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,6 GB, librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que, según los datos del Hub, parte de `lerobot/smolvla_base` y se afina para una política robótica concreta. El artículo de referencia es arXiv:2506.01844, que describe un modelo compacto y eficiente que obtiene rendimiento competitivo con menor coste computacional y puede desplegarse en hardware de consumo. La política consume `observation.state` (vector de 10 dimensiones), tres flujos visuales de 3x480x640 (`top`, `wrist`, `empty_camera_0`) y produce un vector `action` de 10 dimensiones. El sufijo "rel_acts" del nombre indica el uso de acciones relativas y "longer_warmup" un calentamiento prolongado del schedule de aprendizaje.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `felsager/vla_cubes_v4`: 1.000 episodios, 239.640 fotogramas a 30 FPS, con cuatro instrucciones de tarea ("pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube.", "pick up the red cube."). La configuración registrada es de 80.000 pasos, batch de 256, optimizador AdamW, tasa de aprendizaje 0,001 y semilla 0. Los detalles de la composición del dataset, la resolución de las cámaras durante el entrenamiento o la presencia de fases de RLHF/DPO no están documentados en la información disponible.

## Capacidades

- Control robótico por imitación: genera trayectorias de acción continuas (10 dimensiones) a partir de observaciones de estado e imágenes.
- Percepción visual multimodal: procesa simultáneamente tres cámaras a 480x640 píxeles.
- Seguimiento de instrucciones de tarea cortas: distinguen entre recoger un cubo azul, amarillo, verde o rojo.
- Manipulación de brazo robótico: la configuración objetivo es `ur5e_hand_e` con cámara cenital y cámara de muñeca.
- Integración con el ecosistema LeRobot: entrenamiento, rollout e inspección mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No se documenta soporte de tool calling, capacidades de agente autónomo multi-paso, razonamiento textual, matemáticas, visión generalista ni audio.

## Casos de uso

- Automatización de picking en línea de laboratorio: la política permite que un UR5e con mano ejecute la tarea "pick up the <color> cube" de forma repetible, usando las tres vistas para localizar el cubo y la muñeca para cerrar la pinza con precisión; es adecuado porque los datos de entrenamiento cubren exactamente esas cuatro instrucciones.
- Banco de pruebas para investigación en VLA: el checkpoint sirve como referencia reproducible de un pipeline LeRobot completo (dataset, configuración, rollout), útil para comparar metodologías de imitación en un entorno controlado de cubos de colores.
- Prototipado rápido en robots de bajo coste: al proceder de un modelo de ~450 millones de parámetros, puede ejecutarse en hardware de consumo, lo que permite iterar sobre políticas sin acceso a clústeres GPU.
- Generación de datos sintéticos o aumentados: ejecutando el rollout con `--strategy.type=base` sobre variaciones del entorno se pueden registrar trayectorias para analizar cobertura y fallos del policy.
- Evaluación de esquemas de acciones relativas: su nombre indica acciones relativas y un warmup extendido, lo que lo convierte en candidato para comparar frente al checkpoint base si esas modificaciones mejoran la estabilidad del control.
- Integración de demostraciones educativas: la curva de aprendizaje de LeRobot es baja y el modelo trae un comando de ejecución listo para usar, lo que facilita talleres y cursos de robótica con control por visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación con el aviso de que todavía no se han aportado resultados del robot real; tampoco hay métricas de éxito por tarea, latencia ni throughput documentadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors, el peso en precisión completa ocupa alrededor de 1,8 GB y bajaría sensiblemente con cuantización, aunque no se documentan tipos de cuantización.
- GPU recomendadas: no disponibles en la documentación; el artículo de SmolVLA indica que el modelo puede desplegarse en hardware de consumo, sin listar modelos concretos.
- Cabe en GPU de consumo: presumiblemente sí según el artículo de SmolVLA, pero la información proporcionada no detalla qué tarjetas se han validado para esta variante.
- Opciones de despliegue: LeRobot (CLI `lerobot-rollout` con `--policy.path=...`), que es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Requiere un robot físico `ur5e_hand_e` y cámaras configuradas con nombres coincidentes con las claves de observación (`top`, `wrist`, `empty_camera_0`) para la ejecución documentada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup | 450.046.176 | no disponible | Apache 2.0 | Hugging Face (9 descargas, 0 likes) | Finetune de SmolVLA para picking de cubos con UR5e |
| lerobot/smolvla_base | no disponible | no disponible | no disponible en la información | Hugging Face | Checkpoint base del que deriva este modelo |
| Otros VLA compactos (p. ej. variantes de OpenVLA) | no disponible en la información | no disponible | no disponible | no disponible | No hay datos comparables en la información proporcionada |

No hay datos de rendimiento ni de parámetros de los modelos alternativos en la información disponible, por lo que la comparativa se limita a los vínculos de procedencia del Hub.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento con solo cuatro instrucciones de color puede inducir un sesgo fuerte hacia esos objetos y escenas concretos.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe el riesgo de que el policy genere acciones plausibles pero incorrectas si la escena se aleja de la distribución de `vla_cubes_v4`.
- Limitaciones de contexto e idioma: no es un modelo de texto; no se documentan idiomas soportados ni comprensión de instrucciones fuera de las cuatro tareas entrenadas.
- Licencia: Apache 2.0, lo que en principio permite uso comercial, pero el modelo está entrenado para un robot y unas cámaras específicos (`ur5e_hand_e`, `top`, `wrist`, `empty_camera_0`) y su traslado a otro hardware no está validado.
- Sin evaluación en robot real: la model card indica explícitamente que no hay resultados de evaluación, por lo que no debe asumirse una tasa de éxito conocida.
- Advertencia de las etiquetas think: no aplica a esta ficha; la model card no menciona etiquetas think ni modo de razonamiento.
- El modelo base debe citarse junto con la metodología SmolVLA (arXiv:2506.01844) y LeRobot según las instrucciones de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
