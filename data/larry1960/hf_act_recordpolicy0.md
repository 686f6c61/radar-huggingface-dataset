# Larry1960/hf_act_recordpolicy0

## Resumen

`hf_act_recordpolicy0` es una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers), publicada en Hugging Face por el usuario Larry1960 mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador robótico que consume observaciones (estado articular de 6 dimensiones y dos cámaras RGB de 480x640) y emite comandos de acción de 6 dimensiones. Está entrenada para una única tarea concreta: "put the sharpener in the blue square" (colocar el sacapuntas en el cuadrado azul).

El modelo tiene 51.668.614 parámetros (unos 51,7 millones), un tamaño muy reducido en comparación con los transformers de lenguaje, y ocupa 0,4 GB en el repositorio. Se entrenó con 40 episodios y 13.594 fotogramas a 30 FPS procedentes del dataset `larry1960/test_number_1_20261008_161128`, durante 20.000 pasos con batch size de 8 y optimizador AdamW con learning rate de 1e-05, usando LeRobot 0.7.1.

Su relevancia es acotada: sirve como ejemplo reproducible de un pipeline completo de imitación en robot real con el robot `so_follower` (SO-100/SO-101 de LeRobot), pero no es un modelo general ni reutilizable fuera de su tarea y configuración de hardware. No hay resultados de evaluación publicados ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación definida por el chunking de acciones, no documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors (librería lerobot) |
| Tipo de robot | `so_follower` |
| Cámaras de entrada | `front`, `follower` (3, 480, 640) |
| Entrada de estado | `observation.state` de forma (6,) |
| Salida de acción | `action` de forma (6,) |
| Dataset de entrenamiento | larry1960/test_number_1_20261008_161128 (40 episodios, 13.594 fotogramas, 30 FPS) |
| Tarea entrenada | "put the sharpener in the blue square" |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | AdamW, lr 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.1 |
| Descargas | 63 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso de tiempo, el modelo predice un chunk (bloque) de acciones futuras de forma conjunta, lo que reduce el error de compounding y suaviza el comportamiento del robot. La arquitectura combina un encoder visual (procesa las dos cámaras de 480x640) con un transformer que fusiona la representación visual, el estado articular de 6 dimensiones y el chunk de acciones, y un decodificador que emite la secuencia de acciones de 6 dimensiones. La model card no detalla el número de capas, dimensión oculta ni longitud exacta del chunk.

El entrenamiento es puramente supervisado sobre datos de teleoperación: 40 episodios, 13.594 fotogramas a 30 FPS, una sola tarea. No hay indicios de RLHF, DPO ni fine-tuning por refuerzo; es imitación pura (behavior cloning) con el pipeline estándar de LeRobot (`lerobot-train --policy.type=act`). No se documenta composición del dataset más allá de la tarea, ni aumentos de datos, ni innovaciones adicionales como decodificación especulativa (no aplica en robótica de control).

## Capacidades

- Control robótico por imitación para el robot `so_follower` con dos cámaras RGB y estado articular de 6 dimensiones.
- Predicción de chunks de acciones (no de pasos individuales), lo que aporta suavidad y robustez frente a errores acumulados.
- Ejecución de una única tarea entrenada: colocar el sacapuntas en el cuadrado azul.
- Integración con el CLI de LeRobot (`lerobot-rollout`) para despliegue en robot real.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo thinking, visión general, audio ni generación de texto.
- No es un modelo de propósito general: no generaliza a tareas distintas de la entrenada sin reentrenamiento.

## Casos de uso

- Reproducción de un pipeline de imitación completo: sirve como referencia para entender el flujo `lerobot-train` → `lerobot-rollout` con un robot SO-100/SO-101 y dos cámaras, útil para desarrolladores que se inician en LeRobot.
- Pick-and-place de un objeto concreto en una zona delimitada: el modelo ejecuta la tarea "put the sharpener in the blue square" sobre el robot `so_follower`, adecuado para validar hardware y calibración antes de escalar a tareas más complejas.
- Prueba de concepto de control por visión: al consumir dos cámaras de 480x640, permite evaluar la sensibilidad del pipeline a cambios de iluminación, posición de cámara y distractores en el entorno.
- Benchmark interno de latencia y throughput: con 51,7 M de parámetros y pesos safetensors, es un candidato ligero para medir el rendimiento de inferencia en GPU de consumo y en CPU dentro de LeRobot.
- Base para fine-tuning con datos propios: el mismo script de entrenamiento (`--policy.type=act`) permite reentrenar sobre un dataset nuevo manteniendo la arquitectura y el flujo de despliegue.
- Docencia y talleres de robótica de imitación: el tamaño reducido (0,4 GB) y el número de pasos (20.000) hacen viable entrenar y desplegar en una sesión práctica con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet." No hay tasas de éxito, ni comparaciones con otras políticas, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,7 M de parámetros (los pesos en safetensors ocupan una fracción de los 0,4 GB del repo, que incluye también otros artefactos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para entrenamiento con batch size 8 y dos cámaras de 480x640, se recomienda al menos 8 GB de VRAM (RTX 3070/4070 o superior).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también es viable en CPU para inferencia, aunque con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles en la información proporcionada. El control se ejecuta a 30 FPS según el dataset de entrenamiento, pero no se publica la latencia real del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Larry1960/hf_act_recordpolicy0` (ACT) | 51,7 M | Estado (6,) + 2 cámaras 480x640 | Tarea única "put the sharpener in the blue square" | no disponible | Hugging Face, LeRobot |
| Políticas ACT genéricas de LeRobot | variable (decenas de millones) | Estado + cámaras configurables | Tareas diversas según dataset | según repo (habitualmente Apache-2.0 en LeRobot) | Hugging Face, LeRobot |
| Políticas Diffusion Policy (LeRobot) | variable (mayor que ACT típicamente) | Estado + cámaras | Tareas diversas | según repo | Hugging Face, LeRobot |
| Políticas π0 / VLA de gran escala | miles de millones | Visión + lenguaje + estado | Multi-tarea generalista | según modelo | Hugging Face, repos de investigación |

No se dispone de datos de rendimiento comparativo (tasas de éxito) para este modelo concreto, por lo que la comparación se limita a parámetros, entradas y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 40 episodios de una única tarea y un único operador, la política hereda los sesgos de posición, iluminación y estilo de teleoperación del dataset; es probable que falle ante cambios de disposición de objetos o de entorno.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento (por ejemplo, si el sacapuntas no está presente o está en otra posición).
- Limitaciones de contexto o idioma: no aplica idioma; la ventana de observación y el chunk de acciones no están documentados en la model card.
- Restricciones de licencia: la licencia no está declarada ("[More Information Needed]"), por lo que no se puede asumir uso comercial sin contactar con el autor.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real documentadas; no debe considerarse validado para producción.
- Dependencia fuerte del hardware: requiere robot `so_follower`, dos cámaras con nombres `front` y `follower`, y calibración específica; cualquier cambio de montaje o de índices de cámara invalida el modelo.
- Mantenimiento: 0 likes y 63 descargas indican un artefacto de uso personal, sin garantía de soporte ni actualizaciones.
- Fecha de creación anómala (2026-11-20) en los metadatos, lo que sugiere que los campos de fecha del repo no son fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Larry1960/hf_act_recordpolicy0
- Dataset de entrenamiento: https://huggingface.co/datasets/larry1960/test_number_1_20261008_161128
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=larry1960/test_number_1_20261008_161128
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
