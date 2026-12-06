# esijnja/policy_test

## Resumen

`esijnja/policy_test` es una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers), publicada por el usuario esijnja en Hugging Face Hub y entrenada con la librería LeRobot. No es un modelo de lenguaje: es un modelo robótico que mapea observaciones (estado articular de 6 dimensiones y dos cámaras RGB) a comandos de acción de 6 dimensiones para un robot tipo `so_follower` (SO-100/SO-101 de bajo coste). Resuelve una tarea única: "put the orange brick in a yellow form".

El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,4 GB en formato safetensors. Sigue el enfoque ACT del paper de Zhao et al. (2023), que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que mejora la estabilidad y la tasa de éxito en tareas de manipulación teleoperadas.

Es relevante como ejemplo de política entrenada de extremo a extremo en un contexto de hackatón (dataset `hackaton26_test_20261109_213455`, 15 episodios, 26.815 frames a 30 FPS), útil para evaluar el flujo completo de LeRobot: grabación de datos, entrenamiento, publicación y despliegue en robot real. No dispone de resultados de evaluación publicados ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal definida por la configuración de ACT, no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |
| Tipo de robot | `so_follower` |
| Cámaras de entrada | `top` (3, 360, 640) y `wrist` (3, 480, 640) |
| Entrada de estado | `observation.state` (6,) |
| Salida de acción | `action` (6,) |
| Dataset de entrenamiento | `esijnja/hackaton26_test_20261109_213455` |
| Episodios / frames | 15 episodios / 26.815 frames |
| Frecuencia de datos | 30 FPS |
| Tarea | "put the orange brick in a yellow form" |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Seed | 1000 |
| Versión de LeRobot | 0.7.1 |
| Descargas | 82 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con un backbone visual (ResNet) que procesa las dos cámaras (`top` y `wrist`), fusiona las características visuales con el estado articular de 6 dimensiones y genera un chunk de acciones de 6 dimensiones mediante un decodificador autorregresivo con queries aprendidas. La innovación principal del método es predecir secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de compounding y estabiliza el control. Se entrena con pérdida L1 sobre las acciones teleoperadas, sin RLHF ni DPO.

El entrenamiento se realizó con LeRobot 0.7.1 durante 20.000 pasos, batch size 8, AdamW con learning rate 1e-05 y seed 1000, sobre un dataset de 15 episodios y 26.815 frames a 30 FPS de una única tarea. No se especifica el número de tokens ni la composición del dataset más allá de la tarea. No hay innovaciones adicionales declaradas (ni decodificación especulativa ni atención lineal).

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower`.
- Percepción visual multi-cámara: procesa simultáneamente vistas `top` (360x640) y `wrist` (480x640).
- Aprendizaje por imitación de una tarea específica: "put the orange brick in a yellow form".
- Predicción de chunks de acción para control estable.
- Integración con el ecosistema LeRobot: rollout mediante `lerobot-rollout` y reentrenamiento con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, thinking mode, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de una tarea de pick-and-place concreta: colocar un ladrillo naranja en una forma amarilla; el modelo está entrenado específicamente para esta tarea y puede desplegarse con `lerobot-rollout` en un robot `so_follower` calibrado.
- Prototipado rápido en robótica de bajo coste: sirve como punto de partida para validar el pipeline completo de LeRobot (grabación, entrenamiento, publicación, despliegue) en hardware asequible tipo SO-100/SO-101.
- Docencia y experimentación en aprendizaje por imitación: ejemplo reproducible de ACT con configuración documentada (20.000 pasos, batch 8, lr 1e-05) para comparar hiperparámetros.
- Base para fine-tuning en tareas similares: al estar en formato safetensors y ser compatible con `lerobot-train`, puede reentrenarse con un dataset propio de manipulación.
- Evaluación de robustez visual: al usar dos cámaras, permite estudiar el impacto de oclusiones o cambios de iluminación en la política.
- Benchmark interno de políticas ACT: útil como referencia de una política entrenada con pocos episodios (15) para medir la relación entre cantidad de datos y tasa de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el peso ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, por el tamaño del modelo (51,7 M de parámetros).
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) con `--policy.path=esijnja/policy_test`; requiere robot `so_follower` y dos cámaras OpenCV a 640x480 y 30 FPS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `esijnja/policy_test` (ACT) | 51,7 M | no disponible | sin evaluación publicada | no disponible | Hugging Face Hub |
| Políticas ACT de referencia en LeRobot | variable | no disponible | tasas de éxito reportadas en el paper original (no comparables directamente) | según repo | Hugging Face / GitHub |
| Diffusion Policy (alternativa de imitación) | variable | no disponible | no disponible | según implementación | repos públicos |
| VLA generalistas (p. ej. OpenVLA) | miles de millones | no disponible | no disponible | según modelo | Hugging Face |

No se dispone de datos comparativos directos publicados para esta política concreta; la comparación con ACT de referencia, Diffusion Policy u OpenVLA es cualitativa y no debe interpretarse como benchmark.

## Limitaciones y advertencias

- Entrenada para una única tarea ("put the orange brick in a yellow form"); no generaliza a otras tareas sin reentrenamiento.
- Dataset muy pequeño (15 episodios, 26.815 frames); riesgo alto de sobreajuste y baja robustez ante cambios de posición, iluminación o distractores.
- Sin resultados de evaluación publicados: no se conoce la tasa de éxito real.
- Licencia no declarada: riesgo legal para uso comercial; conviene contactar con el autor antes de desplegar en producción.
- Dependencia de hardware específico: robot `so_follower` y cámaras con nombres `top` y `wrist`; cambios en la configuración de cámaras o calibración pueden degradar el rendimiento.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier uso fuera de robótica de manipulación no aplica.
- Sesgos conocidos: no documentados; en robótica, los sesgos provienen de la distribución de datos de teleoperación (posiciones, objetos y entorno del hackatón).
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí riesgo de acciones erráticas fuera de distribución.
- Versión de LeRobot 0.7.1: posibles incompatibilidades con versiones futuras de la librería.

## Enlaces

- Hugging Face: https://huggingface.co/esijnja/policy_test
- Dataset de entrenamiento: https://huggingface.co/datasets/esijnja/hackaton26_test_20261109_213455
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=esijnja/hackaton26_test_20261109_213455
