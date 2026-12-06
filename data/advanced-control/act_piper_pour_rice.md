# advanced-control/act_piper_pour_rice

## Resumen

`act_piper_pour_rice` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. La desarrolla el usuario `advanced-control` y está empaquetada con la librería LeRobot de Hugging Face, lo que permite ejecutarla directamente sobre un robot físico mediante la CLI `lerobot-rollout`. El modelo resuelve una tarea concreta de manipulación: verter arroz con un robot Piper, a partir de tres cámaras y el estado articular del robot.

No es un modelo de lenguaje: es una política visomotora que consume imágenes de tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) a resolución 360x640 y un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones. Con 51,67 millones de parámetros y un repositorio de 0,4 GB, es un modelo pequeño orientado a control en tiempo real, no a razonamiento general.

Su relevancia es práctica: ejemplifica el flujo completo de imitación en robótica de bajo coste (grabación de demostraciones teleoperadas, entrenamiento con LeRobot y despliegue en hardware real) con licencia Apache 2.0, lo que facilita su reutilización y adaptación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.670.663 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación definida por el chunk de acciones, no por tokens de texto) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y mejora la estabilidad del control. La política combina un codificador visual (procesa las tres cámaras) con un transformer que modela la secuencia de observaciones y genera el chunk de acciones. El modelo consume `observation.state` de shape `(7,)` y tres imágenes `(3, 360, 640)`, y emite `action` de shape `(7,)`.

El entrenamiento se realizó sobre el dataset `advanced-control/piper_pour_rice`: 30 episodios, 48.715 frames a 15 FPS, con la tarea etiquetada como "task". La configuración reportada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.6.1. No se documenta en la model card el uso de RLHF, DPO ni otras fases de ajuste posteriores; es aprendizaje supervisado a partir de demostraciones teleoperadas.

## Capacidades

- Control visomotor para manipulación robótica: genera comandos de acción de 7 dimensiones a partir de imágenes y estado articular.
- Fusión de tres vistas de cámara (`camera_hand`, `camera_chest`, `camera_top`) para percepción del entorno y del efector.
- Predicción de chunks de acción, lo que permite ejecutar secuencias cortas de movimiento con mayor coherencia que el control paso a paso.
- Ejecución en robot real mediante `lerobot-rollout` con la estrategia `base`, sin grabación de episodios.
- Entrenamiento y reentrenamiento con `lerobot-train` sobre datasets propios en formato LeRobot.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: es una política específica de tarea.

## Casos de uso

- Vertido de arroz con robot Piper: caso para el que fue entrenado; se ejecuta con `lerobot-rollout` apuntando a `advanced-control/act_piper_pour_rice` y a las cámaras del robot, con una duración acotada por `--duration`.
- Base para reentrenamiento en tareas de vertido similares: partiendo del dataset `piper_pour_rice`, se puede ajustar la política con `lerobot-train` cambiando el `repo_id` del dataset y manteniendo `--policy.type=act`.
- Prototipado de pipelines de imitación en laboratorio: sirve como referencia de configuración completa (30 episodios, 48.715 frames, 100.000 pasos) para calibrar el volumen de datos necesario en tareas de manipulación comparables.
- Evaluación de hardware de captura: al requerir tres cámaras sincronizadas a 360x640, permite validar la infraestructura de visión antes de escalar a tareas más complejas.
- Docencia y demostraciones de robótica de bajo coste: el modelo y su dataset son pequeños (0,4 GB) y de licencia permisiva, lo que facilita su uso en cursos y talleres.
- Integración en flujos LeRobot existentes: se puede desplegar junto con otras políticas ACT del Hub para comparar comportamientos sobre el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía y declara explícitamente que no se han proporcionado resultados de éxito en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,67 millones de parámetros y pesos safetensors, el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría (políticas ACT para el robot Piper o para la tarea de vertido) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Política específica de tarea: entrenada únicamente para "task" sobre el dataset `piper_pour_rice`; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento (`camera_hand`, `camera_chest`, `camera_top`); un montaje distinto invalida la política.
- Dataset pequeño: 30 episodios y 48.715 frames; la cobertura de posiciones, iluminación y distractores es limitada, con riesgo de sobreajuste al entorno de grabación.
- Sin capacidades de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; la tarea se pasa como cadena fija (`--task="task"`).
- Riesgo de alucinación en el sentido de acciones erróneas: como toda política de imitación, puede producir movimientos no vistos en las demostraciones ante estados fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan garantías ni soporte del autor.
- Sin información sobre sesgos demográficos o de otro tipo: no aplica en el sentido habitual de modelos de lenguaje, pero no se reporta análisis de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice
