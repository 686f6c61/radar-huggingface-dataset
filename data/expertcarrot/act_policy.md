# Expertcarrot/act_policy

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y permite ejecutar tareas de manipulación robótica con alta tasa de éxito. Este repositorio concreto, `Expertcarrot/act_policy`, es una política entrenada con LeRobot sobre un robot SO-102 follower con una única cámara de muñeca, para la tarea "pick up cube and place it on the plate".

El modelo tiene 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras aptas para inferencia en tiempo real sobre hardware de consumo. Consume un vector de estado de 7 dimensiones y una imagen RGB de 480x640, y produce un vector de acción de 7 dimensiones a 30 FPS.

Es relevante como ejemplo reproducible de un pipeline completo de imitación robótica: dataset público de 20 episodios y 10.786 frames, configuración de entrenamiento documentada (30.000 pasos, batch 16, AdamW, lr 1e-5) y comandos de despliegue con `lerobot-rollout`. No es un modelo de lenguaje ni un modelo fundacional generalista; su ámbito es exclusivamente el control de un brazo robótico en una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (7,), `observation.images.cam_wrist` (3, 480, 640) |
| Salidas | `action` (7,) |
| Tipo de robot | `so102_follower` |
| Cámaras | `cam_wrist` |
| Frecuencia de control | 30 FPS |
| Librería | lerobot |
| Versión de LeRobot | 0.6.0 |
| Descargas | 53 |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras. Esto mitiga el problema de compounding error típico de las políticas paso a paso y permite un control más suave. La política combina un encoder visual (procesa la imagen de la cámara de muñeca a 480x640) con el vector de estado propioceptivo de 7 dimensiones, y un decoder que emite las acciones de 7 grados de libertad. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `Expertcarrot/yellow_cubereally_20261121_165513`: 20 episodios teleoperados, 10.786 frames a 30 FPS, una única tarea ("pick up cube and place it on the plate"). La configuración fue de 30.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta número de tokens ni composición del dataset más allá de los episodios indicados; tampoco se especifica si hubo RLHF/DPO (no aplica en este paradigma, que es imitación supervisada).

## Capacidades

- Control robótico de manipulación: predice acciones de 7 dimensiones para un brazo SO-102 follower.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones para reducir el error acumulado.
- Percepción visual mediante una cámara de muñeca (`cam_wrist`).
- Fusión de estado propioceptivo (7 dimensiones) e imagen RGB.
- Ejecución a 30 FPS compatible con despliegue en tiempo real vía `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo thinking.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea "pick up cube and place it on the plate" sobre un SO-102 follower, adecuada para prototipos de investigación en manipulación.
- Replicación de experimentos de imitación: sirve como referencia reproducible para validar el pipeline de LeRobot (grabación, entrenamiento y rollout) con un dataset pequeño.
- Base para fine-tuning en tareas similares: al ser una política ligera (51,7 M parámetros) y con licencia Apache-2.0, puede adaptarse a nuevas tareas de recogida y colocación con datos propios.
- Evaluación de hardware de bajo coste: su tamaño permite inferencia en GPU de consumo, útil para probar brazos SO-102 en entornos con recursos limitados.
- Docencia y formación en robótica: ejemplo completo y documentado de un flujo de aprendizaje por imitación de extremo a extremo.
- Benchmark interno de políticas: punto de comparación para medir mejoras de nuevas políticas ACT o alternativas (Diffusion Policy, VQ-BeT) en la misma tarea.
- Pruebas de robustez visual: permite estudiar cómo afectan cambios de iluminación, posición del cubo o distracciones a una política entrenada con 20 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (51,7 M parámetros, repo de 0,2 GB) es previsible que quepa en GPUs de consumo con varios GB libres, aunque no se confirma en la información.
- GPU recomendadas: no especificadas por el autor. El comando de entrenamiento usa `--policy.device=cuda`, lo que implica soporte CUDA.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño, pero no hay confirmación oficial.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) y el ecosistema LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: control a 30 FPS según el dataset de entrenamiento; no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Expertcarrot/act_policy | 51,7 M | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| VQ-BeT | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos comparativos verificables en la información proporcionada; las alternativas citadas son referencias de categoría (políticas de imitación), no comparaciones medidas.

## Limitaciones y advertencias

- Entrenada para una única tarea y un único robot (`so102_follower`); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Dataset muy reducido (20 episodios, 10.786 frames), lo que limita la robustez ante variaciones de posición, iluminación o distractores.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Depende de una sola cámara de muñeca; la oclusión o un montaje distinto pueden degradar el rendimiento.
- Riesgo de sobreajuste a las condiciones exactas de recogida de datos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No es un modelo de lenguaje: no debe usarse para texto, código ni tareas cognitivas; las secciones de idiomas y contexto no aplican.
- Para producción, validar en el robot objetivo y con condiciones representativas antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Expertcarrot/act_policy
- Dataset: https://huggingface.co/datasets/Expertcarrot/yellow_cubereally_20261121_165513
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Expertcarrot/yellow_cubereally_20261121_165513
