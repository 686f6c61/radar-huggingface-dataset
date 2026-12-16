# advanced-control/act_piper_pour_rice_return_merged

## Resumen

`act_piper_pour_rice_return_merged` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705 (Zhao et al., 2023). El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de robótica de Hugging Face, por el usuario `advanced-control`. Su propósito es controlar un robot tipo Piper en una tarea concreta de manipulación: verter arroz y volver a la posición inicial (según el nombre del dataset asociado, `piper_pour_rice_return_merged`).

La política consume el estado articular del robot (vector de 7 dimensiones) y tres cámaras RGB de 360x640 (`camera_hand`, `camera_chest` y `camera_top`), y produce un chunk de acciones de 7 dimensiones. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robot, no a despliegue en servidores de gran escala.

Su relevancia radica en que ejemplifica el flujo actual de aprendizaje por imitación reproducible: dataset público en el Hub, configuración de entrenamiento documentada (100.000 pasos, batch 8, AdamW, LR 1e-5) y comandos de rollout directos con `lerobot-rollout`. No obstante, es un modelo de nicho, sin métricas de evaluación publicadas y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras de forma conjunta. La arquitectura combina un backbone visual (codificador de imágenes de las tres cámaras) con un transformer que fusiona las observaciones visuales y el estado articular para generar el chunk de acciones. Este diseño reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación fina.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_return_merged`, compuesto por 146 episodios y 40.647 frames a 15 FPS, con la tarea etiquetada genéricamente como "task". La configuración documentada es de 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni datos sintéticos; se trata de aprendizaje por imitación puro a partir de datos de teleoperación.

## Capacidades

- Generación de chunks de acción de 7 dimensiones a partir de observaciones multimodales (estado articular + 3 cámaras RGB).
- Aprendizaje por imitación de tareas de manipulación robótica (en este caso, verter arroz y retornar).
- Fusión de tres vistas visuales simultáneas (`camera_hand`, `camera_chest`, `camera_top`) para percepción espacial.
- Inferencia en tiempo real mediante `lerobot-rollout` con estrategia `base`.
- Integración con el ecosistema LeRobot (entrenamiento, rollout, visualización de datasets).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control motor, no un modelo de lenguaje.

## Casos de uso

- Control de robot Piper en tarea de vertido de arroz: el modelo ejecuta la política entrenada directamente con `lerobot-rollout`, reproduciendo la trayectoria aprendida de teleoperación con chunks de acción que reducen el jitter.
- Base para fine-tuning en tareas de manipulación similares: al estar entrenado con 146 episodios y 40.647 frames, puede servir como punto de partida para reentrenar con `lerobot-train` en tareas de pick-and-place o vertido con el mismo robot.
- Investigación en aprendizaje por imitación: permite reproducir el flujo completo de ACT (dataset, configuración, rollout) y comparar variantes de chunk size o backbone visual.
- Evaluación de pipelines de robótica en simulación o laboratorio: útil como política de referencia para medir tasas de éxito en tareas de vertido antes de escalar a modelos mayores.
- Demostración de despliegue en hardware de bajo coste: con 51,67 M de parámetros y 0,2 GB de pesos, cabe en GPUs de consumo y en ordenadores embebidos con GPU integrada.
- Benchmark interno de LeRobot: sirve para validar versiones de la librería (0.6.1) y comandos CLI en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasa de éxito en robot real, ni comparación con otras políticas ACT o Diffusion Policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 M de parámetros en fp32 serían ~207 MB de pesos, más activaciones de las tres cámaras 360x640. En la práctica, cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4090, A100, H100). Para entrenamiento, se recomienda CUDA según la configuración (`--policy.device=cuda`).
- Cabe en consumer GPU: sí, previsiblemente en RTX 3060 o superiores; no se documenta requisito mínimo oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a políticas de robótica).
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y la GPU. El dataset está a 15 FPS, lo que sugiere que la inferencia debe sostener al menos esa frecuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_return_merged | 51,67 M | No aplica | Sin evaluación publicada | Apache 2.0 | Hugging Face Hub (0 descargas) |
| ACT original (Zhao et al., 2023) | No disponible en la info | No aplica | Tasas de éxito reportadas en el paper (no disponibles aquí) | No disponible | Paper arXiv:2304.13705 |
| Diffusion Policy (referencia habitual en manipulación) | No disponible en la info | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Sin métricas de evaluación: no hay tasa de éxito en robot real, por lo que no se puede garantizar el rendimiento en producción.
- Especialización extrema: entrenado para una única tarea ("task") y un robot concreto (Piper); no generaliza a otras tareas sin reentrenamiento.
- Dependencia de las cámaras: requiere exactamente las tres vistas (`camera_hand`, `camera_chest`, `camera_top`) con resolución 360x640; cambios de calibración o iluminación pueden degradar el rendimiento.
- Dataset pequeño: 146 episodios y 40.647 frames; riesgo de sobreajuste y baja robustez ante variaciones de posición de objetos.
- Sin datos de sesgos: no aplica en el sentido de sesgos lingüísticos, pero sí puede heredar sesgos de la teleoperación (trayectorias, velocidades, posiciones).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes en el Hub: modelo sin validación comunitaria; se recomienda probar en laboratorio antes de cualquier despliegue.
- No soporta cuantización documentada ni despliegue en servidores de inferencia estándar (vLLM, TGI); el flujo es exclusivamente LeRobot.

## Enlaces

- Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_return_merged
- Dataset: https://huggingface.co/datasets/advanced-control/piper_pour_rice_return_merged
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_return_merged
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
