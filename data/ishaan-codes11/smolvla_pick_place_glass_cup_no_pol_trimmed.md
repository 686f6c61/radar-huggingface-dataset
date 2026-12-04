# Ishaan-codes11/smolvla_pick_place_glass_cup_no_pol_trimmed

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante aprendizaje por imitación. Este repositorio concreto es un fine-tuning de `lerobot/smolvla_base` realizado por el usuario Ishaan-codes11 para una tarea específica de pick-and-place: coger una taza de cristal y colocarla en una zona roja. El modelo consume observaciones multimodales (estado del robot de 6 dimensiones y dos cámaras a 480x640) y produce acciones de 6 dimensiones para un robot tipo `so_follower` (SO-100/SO-101 de LeRobot).

La relevancia de SmolVLA radica en que demuestra que un VLA de apenas 450 millones de parámetros puede ejecutarse en hardware de consumo, algo inusual en la categoría de modelos VLA, donde predominan arquitecturas de miles de millones de parámetros. Este checkpoint particular es un ejemplo de fine-tuning de política para una única tarea, con 30.000 pasos de entrenamiento sobre un dataset de 50 episodios (11.973 frames a 30 FPS).

No obstante, conviene subrayar que se trata de un artefacto experimental de autor individual, sin evaluación publicada, con cero descargas y cero likes en el momento de redactar esta ficha. Su interés es principalmente como referencia de flujo de trabajo LeRobot más que como política lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-acción, transformer compacto con flow matching) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en inglés en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base (fine-tuning) |
| Tipo de robot | so_follower |
| Cámaras de entrada | front, wrist (3x480x640 cada una) |
| Dimensión de estado | 6 |
| Dimensión de acción | 6 |
| Tamaño del repositorio | 1,2 GB |
| Librería | LeRobot 0.6.2 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones en un transformer compacto. La arquitectura sigue el diseño presentado en el paper arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de gran escala manteniendo un rendimiento competitivo en manipulación robótica. El modelo procesa dos flujos de imagen (cámara frontal y de muñeca) junto con el estado propioceptivo del robot y una instrucción en lenguaje natural, y emite directamente un vector de acción de 6 grados de libertad.

Este checkpoint concreto se ha obtenido por fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed`, compuesto por 50 episodios y 11.973 frames grabados a 30 FPS con una única instrucción de tarea. La configuración de entrenamiento fue de 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000, ejecutado con LeRobot 0.6.2. No se documenta en la model card el uso de RLHF, DPO ni ninguna fase de alineación posterior; se trata de aprendizaje por imitación supervisado puro sobre demostraciones.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y propioceptivas.
- Seguimiento de instrucciones de tarea en lenguaje natural: acepta una descripción textual de la tarea ("Pick up the glass cup and place it in the red area.") como condicionamiento.
- Percepción multimodal: integra dos cámaras RGB (frontal y de muñeca) de 480x640 píxeles a 30 FPS.
- Ejecución de políticas en tiempo real: el flujo `lerobot-rollout` permite desplegar el modelo directamente sobre hardware LeRobot.
- Fine-tuning sobre nuevos datasets: puede reentrenarse con `lerobot-train` para otras tareas o robots del mismo tipo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes conversacionales ni generación de texto libre; es un modelo puramente orientado a acción.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia de coger una taza de cristal y depositarla en una zona marcada, útil como demostración reproducible de un pipeline de imitación con LeRobot.
- Base para transferencia a nuevas tareas de manipulación: partiendo de `lerobot/smolvla_base` y de este checkpoint como referencia, un equipo puede grabar 50 episodios de otra tarea y reentrenar con `lerobot-train` en pocas horas de GPU.
- Prototipado rápido en robótica educativa: al caber en hardware de consumo, permite que estudiantes de robótica experimenten con VLA sin acceso a clústeres de GPU.
- Validación de pipelines de datos LeRobot: sirve como caso de prueba para verificar que un dataset con dos cámaras y estado de 6 dimensiones se procesa correctamente de extremo a extremo.
- Investigación en aprendizaje por imitación: útil para estudiar cómo varía el rendimiento de SmolVLA según el número de episodios, la posición de las cámaras o la variabilidad de las demostraciones.
- Benchmark interno de latencia en SO-100/SO-101: permite medir el throughput de inferencia de un VLA de 450M parámetros en GPUs de consumo antes de escalar a tareas más complejas.
- Demostración de despliegue con `lerobot-rollout`: ejemplo canónico de cómo lanzar una política desde el Hub sobre un robot físico con dos cámaras OpenCV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks ni de evaluación en robot real en la información disponible. La model card incluye explícitamente la frase "No evaluation results have been provided for this policy yet." y deja la tabla de evaluación vacía. No se dispone de tasas de éxito, MMLU, HumanEval ni métricas equivalentes para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,9 GB en FP32 o 0,45 GB en FP16; el pico de memoria durante la inferencia con dos cámaras de 480x640 y batch 1 se estima en torno a 2-4 GB, aunque no se documenta oficialmente.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente; se espera compatibilidad con RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del modelo.
- Opciones de despliegue: `lerobot-rollout` (flujo oficial documentado), con soporte de PyTorch y CUDA; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La frecuencia de control vendrá limitada por el bucle de inferencia y por el robot; el dataset está grabado a 30 FPS, lo que sugiere que el sistema debe sostener ese régimen para reproducir las demostraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_pick_place_glass_cup_no_pol_trimmed (este) | 450 M | no disponible | Pick-and-place de taza de cristal en SO-100/SO-101 | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA base para fine-tuning en manipulación | Apache 2.0 | Hugging Face (modelo base oficial) |
| OpenVLA | ~7 B (referencia externa, no verificada aquí) | no disponible | Manipulación generalista | no disponible | no disponible |
| π0 (pi-zero) | no disponible | no disponible | Manipulación generalista | no disponible | no disponible |

La comparación con OpenVLA y π0 se incluye únicamente como referencia de categoría; no se dispone de datos verificados en la información proporcionada para establecer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real, por lo que no puede recomendarse para producción sin una evaluación propia.
- Tarea única y altamente especializada: el modelo solo ha sido entrenado para "Pick up the glass cup and place it in the red area."; no generaliza a otras instrucciones ni objetos sin reentrenamiento.
- Dataset pequeño: 50 episodios y 11.973 frames son una base limitada; es probable que el modelo sea sensible a cambios de iluminación, posición de la taza, fondo o disposición de las cámaras.
- Dependencia de hardware específico: requiere un robot `so_follower` y dos cámaras con los nombres `front` y `wrist` exactamente como se registraron; cualquier cambio en la configuración invalida la política.
- Riesgo de sobreajuste al entorno de grabación: al no haber variabilidad documentada en el dataset, el comportamiento fuera de las condiciones de entrenamiento es incierto.
- Sin datos sobre sesgos, alucinación o comportamiento en entornos adversos; al ser un modelo de acción, el fallo se manifiesta como movimientos incorrectos o bloqueos, no como texto alucinado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el usuario.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de que el checkpoint funcione correctamente en hardware distinto al del autor.
- No se documentan los idiomas soportados para la instrucción de tarea; la model card solo muestra la instrucción en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/smolvla_pick_place_glass_cup_no_pol_trimmed
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed
