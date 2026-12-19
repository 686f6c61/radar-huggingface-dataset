# advanced-control/act_piper_pick_sinkcup_1219

## Resumen

`advanced-control/act_piper_pick_sinkcup_1219` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica presentada en el artículo arXiv:2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario `advanced-control` dentro del ecosistema LeRobot de Hugging Face y está orientado a una tarea concreta de manipulación: recoger una taza del fregadero con un robot Piper.

La política consume el estado articular del robot (vector de 7 dimensiones) y tres cámaras RGB de 360x640 píxeles (`camera_hand`, `camera_chest` y `camera_top`), y produce un vector de acción de 7 dimensiones. Se entrenó sobre el dataset `advanced-control/piper_pick_sinkcup_1219`, compuesto por 45 episodios y 27.351 fotogramas a 15 FPS, durante 100.000 pasos con AdamW y una tasa de aprendizaje de 1e-5.

Su relevancia es acotada pero práctica: es un ejemplo reproducible de flujo completo de aprendizaje por imitación en LeRobot (grabación de datos teleoperados, entrenamiento y despliegue con `lerobot-rollout`), con pesos en safetensors y licencia Apache 2.0. No es un modelo de lenguaje ni un modelo fundacional generalista: es un controlador visual-motor específico para una tarea y un robot determinados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT): transformer con codificador visual y decodificador de acciones que predice chunks de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo robótico; la tarea se especifica con la cadena `"task"`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso de control, predice un chunk de varias acciones futuras. La arquitectura combina un backbone de visión (codificador de imágenes) con un transformer que fusiona las observaciones visuales de las tres cámaras y el estado articular de 7 dimensiones, y un decodificador que emite el chunk de acciones de 7 dimensiones. Este enfoque reduce el error de acumulación típico de las políticas paso a paso y suaviza la ejecución en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 45 episodios teleoperados (27.351 fotogramas a 15 FPS) de la tarea "pick sinkcup" con un robot Piper. La configuración documentada es: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni refuerzo; es aprendizaje supervisado puro a partir de demostraciones. Tampoco se detalla la composición del dataset más allá de los recuentos de episodios y fotogramas.

## Capacidades

- Control robótico visual-motor: genera comandos de acción de 7 dimensiones a partir de tres vistas de cámara y del estado articular.
- Aprendizaje por imitación: reproduce la tarea de recoger una taza del fregadero aprendida de demostraciones teleoperadas.
- Predicción de chunks de acciones: emite secuencias cortas de acciones, lo que mejora la estabilidad frente a políticas de un solo paso.
- Fusión multimodal de observaciones: integra tres cámaras RGB (mano, pecho y vista superior) con el estado del robot.
- Integración con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable con `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión generalista ni capacidades multilingües: es una política específica de control.

## Casos de uso

- Recogida de objetos en entorno de laboratorio: el modelo ejecuta la tarea "pick sinkcup" sobre un robot Piper con las tres cámaras configuradas, sirviendo como referencia reproducible de una política ACT entrenada de principio a fin.
- Base para fine-tuning en tareas similares: al estar en LeRobot y con licencia Apache 2.0, puede usarse como punto de partida para reentrenar con nuevos datasets de recogida de objetos en el mismo robot.
- Validación de pipelines de aprendizaje por imitación: permite comprobar el flujo completo (dataset, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Benchmark interno de manipulación: útil como línea base cuantitativa (tasa de éxito, tiempo por episodio) frente a políticas nuevas en el mismo robot y configuración de cámaras.
- Docencia e investigación en robótica: ejemplo didáctico de ACT con configuración de entrenamiento documentada (pasos, batch, optimizador, semilla) y dataset público asociado.
- Integración en cadenas de evaluación automatizada: el script `lerobot-rollout` con `--duration` permite ejecuciones acotadas y repetibles para medir robustez ante cambios de posición, iluminación o distractores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y tres cámaras de 360x640, el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se documenta con `--policy.device=cuda`, sin especificar modelo de GPU.
- GPU de consumo: por tamaño de parámetros (≈0,2 GB de pesos), es previsible que quepa en cualquier GPU consumer moderna (RTX 3060 o superior), aunque no hay confirmación en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset se grabó a 15 FPS, lo que da una referencia del régimen de control esperado, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_pick_sinkcup_1219 | 51,7 M | 3 camaras 360x640 + estado (7,) | No disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Otras politicas ACT en LeRobot Hub | variable | variable segun tarea | variable | variable | Hugging Face |
| Diffusion Policy (LeRobot) | variable | variable | variable | variable | Hugging Face |
| no disponible (modelos comparables concretos con datos publicados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de rendimiento de esta política ni de comparativas directas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasa de éxito ni métricas en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Especificidad extrema: entrenada para una única tarea ("pick sinkcup") y un robot concreto (Piper) con una configuración exacta de tres cámaras; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación (`camera_hand`, `camera_chest`, `camera_top`) y con la resolución 360x640; un cambio de montaje o resolución degrada el comportamiento.
- Dataset pequeño: 45 episodios y 27.351 fotogramas son una base limitada, con riesgo de sobreajuste a posiciones, iluminación y condiciones de la demostración.
- Sesgos de datos: al provenir de teleoperación humana, hereda los sesgos de velocidad, trayectoria y estilo del operador.
- Riesgo de alucinación en sentido literal no aplica, pero sí riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento; se recomienda supervisión y límites de seguridad en el robot.
- Licencia Apache 2.0: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento documentado.
- Sin información sobre cuantización ni despliegue en hardware embebido: no se documentan variantes optimizadas para CPU o edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pick_sinkcup_1219
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pick_sinkcup_1219
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pick_sinkcup_1219
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
