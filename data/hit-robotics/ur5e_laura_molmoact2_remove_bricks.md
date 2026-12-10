# HIT-Robotics/ur5e_Laura_molmoact2_remove_bricks

## Resumen

Este repositorio contiene una política de robótica entrenada con LeRobot sobre el modelo fundacional MolmoAct2, desarrollado por el Allen Institute for AI (Ai2). MolmoAct2 es un modelo abierto que transforma imágenes de cámara e instrucciones en lenguaje natural en secuencias de acciones ("action chunks") para robots manipuladores. Esta instancia concreta está especializada en una única tarea: retirar ladrillos de una superficie de trabajo con un brazo UR5e.

El modelo resultante es una política de imitación (imitation learning) afinada sobre 73 episodios de demostración (84.057 fotogramas a 30 FPS) capturados con dos cámaras (muñeca y cenital). Consume el estado del robot (vector de 10 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 7 dimensiones. El checkpoint ocupa 11,5 GB y contiene 5.591.928.368 parámetros en formato safetensors.

Es relevante como ejemplo práctico de cómo un modelo fundacional de robótica puede especializarse con relativamente pocos datos en una tarea de manipulación concreta, y como referencia para quienes trabajan con el stack LeRobot y el robot UR5e. No obstante, se trata de un artefacto de investigación concreto, sin evaluación publicada y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MolmoAct2 (modelo fundacional visión-lenguaje-acción, implementación LeRobot) |
| Parametros totales | 5.591.928.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés: "Remove all bricks from the field") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 11,5 GB) |

## Arquitectura y entrenamiento

La política se basa en MolmoAct2, un modelo fundacional de robótica de Ai2 que mapea observaciones visuales e instrucciones en lenguaje a trozos de acción. La implementación utilizada es la de LeRobot (versión 0.6.1), que soporta entrenamiento y evaluación del modelo regular MolmoAct2. Los detalles internos de la arquitectura (número de capas, mecanismo de atención, estrategia de fusión visión-lenguaje) no se detallan en la model card; solo se confirma que es un modelo visión-lenguaje-acción con salida de acciones en chunks.

El entrenamiento se realizó por imitación supervisada sobre el dataset `HIT-Robotics/ur5e_Laura_remove_bricks_20261209_210000`: 73 episodios, 84.057 fotogramas a 30 FPS, con la tarea "Remove all bricks from the field". La configuración fue de 15.761 pasos, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se menciona RLHF, DPO ni ningún otro refinamiento posterior; es un ajuste supervisado puro sobre demostraciones.

## Capacidades

- Generación de acciones de manipulación robótica a partir de imágenes y una instrucción en lenguaje natural.
- Control de un brazo UR5e con dos cámaras (muñeca y cenital) como entrada visual.
- Producción de vectores de acción de 7 dimensiones (típicamente posición y orientación del efector más pinza).
- Ejecución de la tarea específica "Remove all bricks from the field" en el entorno para el que fue entrenado.
- Integración con el ecosistema LeRobot para rollout y reentrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Automatización de tareas de recogida y despeje en líneas de montaje: la política puede retirar piezas (ladrillos) de una zona de trabajo con un UR5e, integrándose en una celda robotizada donde se repita la misma operación.
- Prototipado rápido de políticas de imitación: sirve como plantilla para entrenar tareas análogas con el mismo robot y cámaras, sustituyendo el dataset y reutilizando la configuración de entrenamiento documentada.
- Investigación en aprendizaje por imitación: permite reproducir el pipeline completo (grabación, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) y comparar variantes de MolmoAct2.
- Benchmark interno de manipulación: como referencia base para medir mejoras al cambiar el número de episodios, la resolución de cámara o la configuración de entrenamiento.
- Demostraciones educativas: ilustra el flujo end-to-end de LeRobot con un robot industrial UR5e y dos cámaras, útil en cursos de robótica.
- Pruebas de integración hardware-software: valida la comunicación con el UR5e, la calibración de cámaras y la latencia del bucle de control a 30 FPS en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5.591.928.368 parámetros en safetensors y pesos presumiblemente en fp32/bf16, el checkpoint completo ocupa 11,5 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead de activaciones y buffers de imagen.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 16-24 GB (RTX 4090, A5000, L4) o superior (A100, H100) sería adecuada para inferencia en precisión completa; no se confirma compatibilidad con cuantizaciones.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB, aunque no está verificado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con `--policy.device=cuda` para entrenamiento. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política robótica).
- Latencia y throughput: no disponibles. El bucle de control opera a 30 FPS según el dataset, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MolmoAct2 + UR5e) | 5.591.928.368 | no disponible | Manipulación UR5e, tarea única | apache-2.0 | Hugging Face (0 descargas) |
| MolmoAct2 base (Ai2) | no disponible en esta ficha | no disponible | Modelo fundacional robótica general | no disponible en esta ficha | Blog de Ai2 |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulación genérica | habitualmente apache-2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política especializada en una única tarea y un único robot (UR5e); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito ni condiciones de robustez documentadas, por lo que no debería desplegarse en producción sin validación propia.
- Dependencia estricta de la configuración de cámaras: los nombres (`wrist_cam`, `top_cam`), resolución (480x640) y montaje deben coincidir con los del entrenamiento.
- Dataset pequeño (73 episodios): riesgo alto de sobreajuste y baja robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- Riesgo de alucinación de acciones: como política de imitación, puede generar trayectorias no válidas fuera de la distribución de entrenamiento, con riesgo físico para el robot y el entorno.
- Licencia apache-2.0 permite uso comercial, pero el modelo base MolmoAct2 y el dataset pueden tener condiciones adicionales que deben verificarse.
- Sin soporte documentado de cuantización, tool calling, agentes ni multilingüismo.
- Cero descargas y cero likes en el momento de la ficha: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HIT-Robotics/ur5e_Laura_molmoact2_remove_bricks
- Dataset de entrenamiento: https://huggingface.co/datasets/HIT-Robotics/ur5e_Laura_remove_bricks_20261209_210000
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=HIT-Robotics/ur5e_Laura_remove_bricks_20261209_210000
- Blog de MolmoAct2 (Ai2): https://allenai.org/blog/molmoact2
- Guía LeRobot MolmoAct2: https://huggingface.co/docs/lerobot/main/en/molmoact2
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware LeRobot: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
