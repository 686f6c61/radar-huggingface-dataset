# fabono/act_check_board

## Resumen

`fabono/act_check_board` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice trozos de acciones (action chunks) en lugar de pasos individuales. El modelo lo publica el usuario fabono en Hugging Face y se ha entrenado con la librería LeRobot de Hugging Face, que también proporciona el marco de ejecución y entrenamiento. Con 51.668.614 parámetros (aproximadamente 51,7 millones), es un modelo compacto orientado a control robótico en tiempo real, no a generación de lenguaje.

La tarea concreta que resuelve es "put the cube on the check board." (colocar el cubo sobre el tablero de ajedrez), ejecutada por un robot de tipo `so_follower` (un seguidor tipo SO-100/SO-101 de bajo coste) equipado con dos cámaras: `wrist` (muñeca) y `top` (cenital). El modelo consume el estado de las articulaciones (vector de 6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones.

Es relevante como ejemplo práctico y reproducible de entrenamiento de políticas de imitación con LeRobot: el dataset, la configuración de entrenamiento y los comandos de ejecución están documentados, lo que permite replicar el flujo completo en hardware de bajo coste. No es un modelo de lenguaje ni un modelo multimodal general; es una política robótica específica de una sola tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje natural, solo una instrucción de tarea fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (procesa las imágenes de las cámaras `wrist` y `top`), un codificador del estado de las articulaciones y un transformer que predice un chunk de acciones futuras en lugar de una sola acción por paso. Esta predicción por chunks reduce el error de acumulación y mejora la estabilidad del control, y es la razón por la que ACT suele alcanzar tasas de éxito altas con relativamente pocos datos de teleoperación.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `fabono/check_board_20261209_130608`, compuesto por 30 episodios y 25.316 fotogramas a 30 FPS. La configuración documentada es: 40.000 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el número total de tokens (no aplica) ni la composición detallada del dataset más allá de la tarea y el número de episodios. No se indica si hubo RLHF/DPO (no aplica en aprendizaje por imitación). No se documentan innovaciones técnicas adicionales más allá del propio método ACT.

## Capacidades

- Control robótico de una tarea específica: colocar un cubo sobre el tablero de ajedrez ("put the cube on the check board.").
- Entrada multimodal: estado de articulaciones (6 dimensiones) más dos imágenes RGB de 480x640 (cámaras `wrist` y `top`).
- Salida de acciones de 6 dimensiones (vector de control del robot `so_follower`).
- Predicción de chunks de acciones (action chunking) para control más estable.
- Aprendizaje por imitación a partir de datos de teleoperación.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- No tiene capacidades multilingües (no procesa lenguaje natural).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales fuera del control robótico.

## Casos de uso

- Automatización de una tarea de pick-and-place concreta: el modelo ejecuta la secuencia de colocar un cubo sobre el tablero de ajedrez en un robot `so_follower`, usando las cámaras de muñeca y cenital para localizar el objeto y el destino.
- Reproducción de un flujo de aprendizaje por imitación de extremo a extremo: sirve como referencia para grabar datos con LeRobot, entrenar una política ACT y desplegarla con `lerobot-rollout`, documentando cada paso.
- Base para fine-tuning en tareas similares: al ser una política compacta (51,7 M de parámetros) y con licencia Apache 2.0, se puede reentrenar con nuevos datasets de tareas de manipulación parecidas.
- Docencia y formación en robótica de bajo coste: el hardware `so_follower` y las dos cámaras son asequibles, lo que permite montar un laboratorio de imitación con presupuesto reducido.
- Validación de pipelines de entrenamiento con LeRobot 0.6.1: el modelo y su configuración (40.000 pasos, batch 16, AdamW, lr 1e-05) sirven como caso de prueba reproducible para verificar instalaciones y entornos.
- Benchmark interno de políticas ACT: al tener una tarea acotada y un dataset pequeño (30 episodios, 25.316 fotogramas), es útil como punto de partida para comparar variantes de ACT o de aumentación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política (_No evaluation results have been provided for this policy yet._). No se dispone de tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y pesos en precisión completa (FP32), el modelo ocupa del orden de 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se documentan requisitos oficiales. Una RTX 4090, A100 o H100 son sobredimensionadas para este modelo, pero válidas.
- Cabe en GPU consumer: sí, con cualquier GPU moderna (incluso integradas con suficiente memoria compartida, aunque no se documenta).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=fabono/act_check_board`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles. La ejecución se realiza a 30 FPS según el dataset, pero no se publican medidas de latencia del modelo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Las políticas ACT de LeRobot publicadas en el Hub son numerosas, pero no se han facilitado datos de otras políticas para comparar parámetros, contexto, rendimiento, licencia y disponibilidad. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Modelo específico de una única tarea ("put the cube on the check board."); no generaliza a otras tareas sin reentrenamiento.
- Entrenado con solo 30 episodios y 25.316 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación o distractores no representados en el dataset.
- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real en el robot.
- Depende del hardware concreto: robot `so_follower` y cámaras `wrist` y `top` con las mismas claves de observación y resolución (480x640). Cambiar la configuración de cámaras o el robot puede invalidar la política.
- Riesgo de sobreajuste al entorno de grabación (posiciones de objetos, fondo, iluminación).
- No procesa lenguaje natural: la instrucción de tarea es fija y no se puede variar dinámicamente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo de despliegue.
- No se documentan sesgos (no aplica en el sentido habitual de LLM), pero sí existe el riesgo de fallos de control en producción por cambios de entorno.
- La fecha de creación del repositorio (2026-12-09) y la ausencia de descargas o likes indican que es un modelo reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabono/act_check_board
- Dataset de entrenamiento: https://huggingface.co/datasets/fabono/check_board_20261209_130608
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=fabono/check_board_20261209_130608
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
