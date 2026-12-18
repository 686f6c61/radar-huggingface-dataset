# Bekhzod/TASK_01_bimanual_cube_transfer_real_sim_merged_pi05

## Resumen

`Bekhzod/TASK_01_bimanual_cube_transfer_real_sim_merged_pi05` es un policy de robótica (Vision-Language-Action) obtenido por fine-tuning del modelo base `lerobot/pi05_base`, la implementación en LeRobot del modelo π₀.₅ (Pi05) de Physical Intelligence. Está especializado en una única tarea bimanual: coger un cubo con el brazo izquierdo, depositarlo en el centro y colocarlo en una caja con el brazo derecho, sobre un robot Fairino con tres cámaras (`top`, `left`, `right`).

El modelo consume observaciones multimodales (estado de 14 dimensiones y tres imágenes RGB de 480x640) y produce un vector de acción de 14 dimensiones a 30 FPS. Se entrenó durante 20.000 pasos con un dataset de 575 episodios y 383.027 frames que mezcla datos reales y simulados. Su relevancia es acotada: no es un modelo de propósito general, sino un ejemplo reproducible de flujo de trabajo de imitación extremo a extremo con LeRobot, útil para validar pipelines bimanuales y como punto de partida para adaptar π₀.₅ a nuevas tareas.

Los pesos ocupan 9,4 GB en el Hub y suman 4.143.404.816 parámetros según los metadatos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ / Pi05, implementación LeRobot de OpenPI |
| Parametros totales | 4.143.404.816 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación por paso, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | Fairino |
| Cámaras de entrada | top, left, right (3 x 480 x 640) |
| Entrada de estado | observation.state, shape (14,) |
| Salida de acción | action, shape (14,) |
| Dataset de entrenamiento | Bekhzod/TASK_01_bimanual_cube_transfer_real_sim_merged_train (575 episodios, 383.027 frames, 30 FPS) |
| Tamaño del repo | 9,4 GB |

## Arquitectura y entrenamiento

El modelo es un policy de tipo Vision-Language-Action derivado de π₀.₅ (Pi05), el modelo de Physical Intelligence diseñado para generalización en entornos abiertos y adaptado en el repositorio OpenPI. La implementación aquí es la de LeRobot, que expone el policy como un pipeline de robótica que mapea observaciones (estado articular de 14 dimensiones más tres vistas de cámara) a acciones continuas de 14 dimensiones.

El fine-tuning se realizó sobre `lerobot/pi05_base` con los siguientes hiperparámetros declarados en la model card: 20.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.6.1. El dataset combina datos reales y simulados ("real_sim_merged") con 575 episodios y 383.027 frames a 30 FPS, todos correspondientes a la instrucción "pick up the cube with the left arm, place it in the middle, then put it in the box with the right arm". No se detalla en la información disponible la composición exacta del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de post-entrenamiento.

## Capacidades

- Control robótico bimanual de una tarea concreta: transferencia de un cubo entre dos brazos y colocación en una caja.
- Política de imitación por paso (visuomotor policy): recibe estado y tres imágenes y emite acciones continuas de 14 dimensiones.
- Fusión de observaciones multimodales: integra estado articular y tres vistas de cámara sincronizadas.
- Entrenamiento sobre datos mixtos reales y simulados, lo que permite reutilizar el modelo en configuraciones próximas al entorno de entrenamiento.
- Ejecución en bucle a 30 FPS mediante `lerobot-rollout` con `--strategy.type=base`.
- No dispone de tool calling, agentes multi-paso, razonamiento textual, visión general fuera del dominio de control ni capacidades multilingües documentadas.

## Casos de uso

- Validación de pipelines bimanuales en laboratorio: ejecutar el policy con `lerobot-rollout --strategy.type=base` sobre un robot Fairino con tres cámaras para comprobar la cadena completa de observación, inferencia y acción antes de escalar a tareas más complejas.
- Punto de partida para fine-tuning de nuevas tareas: usar este checkpoint o el base `lerobot/pi05_base` con `lerobot-train` sobre un dataset propio y comparar curvas de aprendizaje frente a este resultado de referencia.
- Reproducción de experimentos de mezcla real/sim: el dataset "real_sim_merged" permite estudiar cómo afecta la proporción de datos simulados al rendimiento en la tarea de transferencia de cubo.
- Benchmark interno de infraestructura de inferencia robótica: al ser un policy de 4.143 millones de parámetros y 9,4 GB de pesos, sirve para medir latencia y throughput de despliegue en GPU antes de pasar a modelos mayores.
- Docencia y formación en imitation learning: el flujo completo (grabación con LeRobot, entrenamiento, rollout) está documentado y el modelo sirve como ejemplo ejecutable de una tarea bimanual real.
- Integración en celdas de pick-and-place con objetos ligeros: en entornos controlados con iluminación y posiciones similares a las de entrenamiento, el policy puede ejecutar la secuencia de recogida y depósito sin planificación explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.143 millones de parámetros y pesos en safetensors de 9,4 GB, se requiere al menos una GPU con capacidad para cargar el checkpoint completo en precisión nativa (del orden de 10 GB o más), aunque no se documenta la precisión exacta.
- GPU recomendadas: no disponible; por tamaño de modelo, cabría esperar GPU de gama alta (A100, H100, RTX 4090 o similares), pero no hay confirmación en la información.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput estimados: no disponible; la ejecución está pensada para 30 FPS según la tasa del dataset, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bekhzod/TASK_01_bimanual_cube_transfer_real_sim_merged_pi05 | 4.143.404.816 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| π₀.₅ (Pi05) de Physical Intelligence | no disponible | no disponible | no disponible | no disponible en la información | blog y OpenPI |

No se dispone de datos suficientes para comparar métricas de rendimiento con alternativas; la única comparación fiable es que este checkpoint es un fine-tuning de `lerobot/pi05_base` sobre un dataset específico de 575 episodios.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado con un único dataset y una única instrucción, el modelo está fuertemente sesgado hacia esa tarea y ese robot (Fairino).
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de generalización pobre fuera de las condiciones de entrenamiento (posiciones, iluminación, objetos distintos).
- Limitaciones de contexto o idioma: no disponible; el modelo no procesa lenguaje natural libre, solo la instrucción de tarea asociada al dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el modelo base `lerobot/pi05_base` y π₀.₅ original pueden tener condiciones propias que conviene revisar antes de producción.
- Caveats para producción: no hay resultados de evaluación en robot real; el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; el tamaño de 9,4 GB y 4.143 millones de parámetros exige hardware de GPU dedicado; la ejecución requiere que los nombres de cámara coincidan exactamente con los de entrenamiento (`top`, `left`, `right`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bekhzod/TASK_01_bimanual_cube_transfer_real_sim_merged_pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Bekhzod/TASK_01_bimanual_cube_transfer_real_sim_merged_train
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Bekhzod/TASK_01_bimanual_cube_transfer_real_sim_merged_train
- Blog de π₀.₅ (Pi05): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
