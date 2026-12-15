# advanced-control/act_piper_pour_rice_return2

## Resumen

`advanced-control/act_piper_pour_rice_return2` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705, y empaquetada en el formato de LeRobot. El modelo aprende a partir de datos de teleoperación y predice "chunks" de acciones (varias acciones futuras de una sola vez) en lugar de pasos individuales, lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación. En concreto, esta política está especializada en la tarea de verter arroz y regresar, sobre un robot Piper, y consume observaciones de estado articular más tres cámaras RGB.

El modelo tiene 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo hace muy ligero para inferencia en hardware modesto. No es un modelo de lenguaje: su única salida es un vector de acción de dimensión 7, y su utilidad está acotada al robot y a la tarea con los que fue entrenado. Es relevante ahora porque LeRobot se ha consolidado como el ecosistema de referencia para clonación de comportamiento en robótica open source, y este tipo de políticas publicadas en el Hub permiten reproducir experimentos de manipulación sin entrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de predicción de chunks de acción: en cada paso, el modelo observa el estado y las imágenes y emite una secuencia de acciones futuras (típicamente decenas de pasos), que se ejecutan de forma agregada. Esto mitiga el problema de la acumulación de errores típico de las políticas que predicen una sola acción por paso y permite tasas de éxito altas con datos de teleoperación relativamente escasos. La política recibe `observation.state` de dimensión 7 y tres imágenes RGB de 360x640 (`camera_hand`, `camera_chest`, `camera_top`), y produce una acción de dimensión 7.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_return2`: 96 episodios, 27.257 frames a 15 FPS, con la tarea etiquetada genéricamente como "task". La configuración fue de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Generación de acciones robóticas de dimensión 7 a partir de estado articular y tres cámaras RGB.
- Predicción de chunks de acción (varias acciones futuras por inferencia), lo que reduce la acumulación de errores.
- Control de manipulación para la tarea específica de verter arroz y regresar, sobre robot Piper.
- Integración nativa con LeRobot para rollout en robot real mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión general ni audio; la visión se limita a las tres cámaras de observación.

## Casos de uso

- Automatización de la tarea de verter arroz en un robot Piper: la política ejecuta la secuencia completa de vertido y retorno usando las tres cámaras y el estado articular, con la ventaja de predecir chunks que estabilizan la trayectoria.
- Reproducción de experimentos de imitación en laboratorio: sirve como referencia para comparar configuraciones de ACT (número de cámaras, resolución, pasos de entrenamiento) sobre el mismo dataset de 96 episodios.
- Base para fine-tuning en tareas similares de manipulación de graneles: al estar en formato LeRobot, se puede reentrenar con `lerobot-train` sobre nuevos datasets de vertido o transporte.
- Validación de pipelines de rollout en robot real: útil para probar la integración de `lerobot-rollout`, calibración de cámaras y sincronización a 15 FPS antes de desplegar políticas más complejas.
- Benchmark interno de políticas ACT: al tener configuración de entrenamiento documentada (100k pasos, batch 8, lr 1e-5), permite reproducir el entrenamiento y medir variaciones de éxito.
- Docencia y demostración de clonación de comportamiento: ejemplo autocontenido de 0,2 GB y 51,7 M de parámetros para explicar ACT, chunking de acciones y el flujo de LeRobot sin requerir grandes recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la inferencia cabe holgadamente en GPUs consumer de 4-8 GB, e incluso en CPU para rollout a 15 FPS.
- GPU recomendadas: no se documentan; por tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con 4 GB o más; también es viable en CPU.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=advanced-control/act_piper_pour_rice_return2`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset está grabado a 15 FPS y el rollout se ejecuta con cámaras a 30 FPS, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas ACT comparables ni resultados de evaluación de alternativas.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("verter arroz y regresar") sobre un robot Piper concreto; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay tasas de éxito verificadas en robot real, por lo que no se puede garantizar su rendimiento en producción.
- Dependencia de las cámaras: requiere exactamente las tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) con resolución 360x640; cambios de montaje, iluminación o posición alteran la distribución de observación.
- Dataset pequeño: 96 episodios y 27.257 frames; el riesgo de sobreajuste a posiciones y condiciones concretas es alto.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; la etiqueta de tarea es el literal "task".
- Licencia Apache 2.0: permite uso comercial con atribución; se recomienda citar el artículo de ACT y LeRobot.
- Sesgos conocidos: no documentados; en políticas de imitación los sesgos provienen de la distribución de las demostraciones de teleoperación.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones erróneas fuera de distribución que pueden provocar colisiones o daños en el robot.
- Restricciones de contexto o idioma: no aplica; no hay contexto textual ni idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_return2
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_return2
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_return2
