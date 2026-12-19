# advanced-control/act_piper_pour_rice_return_205

## Resumen

`advanced-control/act_piper_pour_rice_return_205` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), el método presentado en el artículo arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice "chunks" de acciones cortas, lo que reduce el error de composición y mejora la estabilidad en tareas de manipulación aprendidas a partir de datos de teleoperación. El repositorio pertenece al usuario `advanced-control` y está empaquetado con la librería LeRobot de Hugging Face.

El modelo tiene 51.670.663 parámetros y ocupa 0,2 GB en el Hub. Consume el estado del robot (vector de 7 dimensiones) y tres cámaras RGB de 360x640 (`camera_hand`, `camera_chest`, `camera_top`), y produce un vector de acción de 7 dimensiones. Se entrenó sobre el dataset `advanced-control/piper_pour_rice_return_205`, con 205 episodios, 68.536 fotogramas a 15 FPS y la tarea etiquetada genéricamente como "task".

Su relevancia es acotada: es una política concreta para un robot y una tarea específicos (aparentemente verter arroz y volver, según el nombre del dataset), no un modelo de propósito general. Resulta útil como referencia reproducible de entrenamiento ACT con LeRobot y como punto de partida para fine-tuning en tareas similares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de chunks de acciones |
| Parámetros totales | 51.670.663 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por observación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes por cámara) con un transformer que fusiona las observaciones visuales y el estado proprioceptivo para predecir un chunk de acciones futuras. La innovación clave del método es predecir varios pasos de acción de forma conjunta y agregarlos temporalmente (temporal ensembling), lo que suaviza la trayectoria y mitiga el problema de acumulación de errores típico de las políticas de imitación paso a paso.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. Los datos provienen de 205 episodios teleoperados (68.536 fotogramas a 15 FPS) sobre la tarea "task". No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos; es imitación supervisada pura.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 7 dimensiones a partir de estado y tres vistas de cámara.
- Percepción visual multi-cámara: procesa simultáneamente `camera_hand`, `camera_chest` y `camera_top` a 360x640.
- Predicción de chunks de acción con ensamblado temporal, orientada a trayectorias suaves.
- Ejecución autónoma en bucle mediante `lerobot-rollout` con estrategia `base`.
- Reentrenamiento y fine-tuning con `lerobot-train` sobre nuevos datasets en formato LeRobot.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de una tarea de manipulación concreta: verter arroz y volver a la posición inicial en un robot Piper, ejecutando la política con `lerobot-rollout` y las tres cámaras calibradas.
- Base para fine-tuning en tareas análogas: reentrenar con `lerobot-train` sobre nuevos datasets de 100-300 episodios para tareas de vertido o transporte con el mismo robot.
- Referencia reproducible de ACT: replicar la configuración (100.000 pasos, batch 8, lr 1e-5) para comparar hiperparámetros en experimentos de imitación.
- Evaluación de pipelines de datos LeRobot: usar el dataset de 205 episodios y 68.536 fotogramas como banco de pruebas para validar conversión, visualización y entrenamiento.
- Investigación en ensamblado temporal de acciones: comparar el rendimiento de chunks frente a políticas paso a paso en el mismo entorno físico.
- Docencia y prototipado en robótica: ejemplo completo y ligero (0,2 GB) para enseñar el flujo teleoperación-dataset-entrenamiento-despliegue con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,7 M de parámetros y tres imágenes de 360x640, el uso esperado es de pocos GB, pero no hay cifra oficial.
- GPU recomendadas: no disponible. El entrenamiento se configuró con `--policy.device=cuda`, sin especificar modelo de GPU.
- GPU de consumo: no confirmado; por tamaño de pesos (0,2 GB) es plausible que quepa en GPUs de consumo, pero no hay datos publicados.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, estrategia `base`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La captura de datos se hizo a 15 FPS, pero no se reporta la frecuencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas ACT comparables ni resultados de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: entrenada para una única tarea ("task") y un robot concreto; no se espera generalización fuera de ese dominio.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de calibración: requiere que los nombres e índices de cámara coincidan exactamente con las claves de observación (`camera_hand`, `camera_chest`, `camera_top`) y que el robot esté calibrado.
- Riesgo de alucinación en el sentido de acciones erróneas: como toda política de imitación, puede degradarse ante cambios de iluminación, posiciones de objetos o distracciones no vistas en entrenamiento.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje ni de propósito general.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset y del robot asociados.
- Metadatos incompletos: no se documentan cuantizaciones, requisitos de hardware ni límites de contexto (no aplicables).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_return_205
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_return_205
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_return_205
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
