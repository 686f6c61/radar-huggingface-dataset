# advanced-control/act_piper_pick_sinkcup_205

## Resumen

`advanced-control/act_piper_pick_sinkcup_205` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. Lo publica el usuario `advanced-control` dentro del ecosistema LeRobot de Hugging Face, y está entrenada específicamente para una tarea de manipulación con un robot Piper: recoger un objeto del fregadero (sink cup) a partir de 205 episodios de datos teleoperados.

El modelo consume el estado articular del robot (vector de 7 dimensiones) junto con tres cámaras RGB de 360x640 píxeles (`camera_hand`, `camera_chest`, `camera_top`) y produce un vector de acción de 7 dimensiones. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es una política compacta pensada para ejecutarse en hardware de consumo junto al robot, no para despliegue en servidores de gran escala.

Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de imitación en robótica (dataset, entrenamiento con LeRobot 0.6.1, checkpoint y script de rollout) y como punto de partida para quien quiera adaptar ACT a una tarea de pick-and-place con un robot de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no maneja contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un backbone transformer con un codificador de observaciones visuales (tres cámaras RGB) y un decodificador que genera un *chunk* de acciones futuras en cada paso de inferencia. Predecir varios pasos de acción de una vez reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación fina.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pick_sinkcup_205`: 205 episodios, 112.369 frames a 15 FPS, con la tarea etiquetada genéricamente como "task". La configuración registrada es de 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el número total de tokens ni si hubo etapas de RLHF o DPO (en ACT no es habitual; el entrenamiento es supervisado sobre demostraciones).

## Capacidades

- Control robótico de manipulación por imitación: genera comandos de acción de 7 dimensiones (típicamente posición/orientación del efector y estado de la pinza) a partir de observaciones.
- Percepción visual multimodal: procesa tres vistas RGB simultáneas (`camera_hand`, `camera_chest`, `camera_top`) de 360x640.
- Fusión estado-visión: incorpora el estado articular del robot (vector de 7) junto a las imágenes.
- Predicción de chunks de acción: emite secuencias cortas de acciones por inferencia, lo que reduce la frecuencia de replanificación.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con la estrategia `base`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Recogida de objetos en fregadero (tarea objetivo): el modelo está entrenado exactamente para "pick sink cup" con el robot Piper; se ejecuta con `lerobot-rollout --policy.path=advanced-control/act_piper_pick_sinkcup_205` y las cámaras configuradas con los mismos nombres de observación.
- Base para fine-tuning en tareas de pick-and-place: al estar en LeRobot y con licencia Apache 2.0, se puede reentrenar con `lerobot-train --policy.type=act` sobre un dataset propio y usar este checkpoint como inicialización.
- Prototipado de pipelines de imitación en laboratorio: sirve como referencia reproducible de configuración de entrenamiento (100k pasos, batch 8, lr 1e-5) para comparar hiperparámetros en nuevas tareas.
- Validación de hardware y calibración: al requerir tres cámaras con nombres y resoluciones concretos, el modelo obliga a verificar el pipeline de captura (OpenCV, 640x480 en el ejemplo de rollout) antes de desplegar cualquier política.
- Demostraciones educativas de robótica de bajo coste: con 51,67 M de parámetros y 0,2 GB de pesos, es viable ejecutarlo en un PC con GPU de consumo junto al robot para docencia o talleres.
- Benchmark interno de éxito en manipulación: aunque el autor no publica tasa de éxito, el checkpoint permite montar evaluaciones propias (N ensayos, conteo de éxitos) para medir la transferencia del método ACT a un robot Piper concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,67 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que el cuello de botella real son las tres cámaras RGB y el preprocesado, no el modelo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en GTX/RTX de gama media y en GPUs integradas con soporte CUDA o CPU; no hay cifras oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento), con backend PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de robótica).
- Latencia y throughput estimados: no disponible; el dataset se grabó a 15 FPS, lo que da una referencia de la frecuencia de control esperada, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_pick_sinkcup_205 | 51,67 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face (LeRobot) |
| Otros checkpoints ACT en LeRobot Hub | variable | no aplica | variable, generalmente sin evaluación publicada | habitualmente Apache 2.0 | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | variable | habitualmente Apache 2.0 | Hugging Face |
| Políticas SmolVLA (LeRobot) | cientos de millones | no aplica | variable | según checkpoint | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Tarea muy específica: entrenada para "pick sink cup" con el robot Piper y un montaje de cámaras concreto; no se espera generalización a otros objetos, posiciones o robots sin reentrenamiento.
- Dependencia de las cámaras: los nombres de observación (`camera_hand`, `camera_chest`, `camera_top`) y la resolución 360x640 deben respetarse; un montaje distinto degradará el rendimiento.
- Dataset pequeño: 205 episodios y una única tarea etiquetada como "task" limitan la diversidad de escenarios cubiertos.
- Sesgos de datos: al provenir de teleoperación humana, hereda los sesgos de las demostraciones (posiciones, velocidades y trayectorias del operador).
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede producir comandos fuera de distribución ante observaciones no vistas; se recomienda supervisión y límites de seguridad en el robot.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no hay garantía del autor ni soporte; el aviso de la model card recuerda que el contenido citado son datos del autor.
- Idiomas: no aplica; el modelo no procesa ni genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/advanced-control/act_piper_pick_sinkcup_205
- Dataset: https://huggingface.co/datasets/advanced-control/piper_pick_sinkcup_205
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pick_sinkcup_205
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
