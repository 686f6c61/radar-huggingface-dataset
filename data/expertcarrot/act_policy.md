# Expertcarrot/act_policy

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación robótica. Este repositorio concreto, `Expertcarrot/act_policy`, es una política entrenada con la librería LeRobot de Hugging Face sobre un robot de tipo `dual_so102_client` equipado con tres cámaras (superior y dos muñecas).

El modelo resuelve una tarea específica de manipulación: "chungpodo satang surab notki", aprendida a partir de 35 episodios teleoperados (31.731 frames a 30 FPS). Con 51,7 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware modesto, no a razonamiento general.

Es relevante como ejemplo práctico del flujo de trabajo LeRobot 0.6.0 para políticas de imitación en robótica de bajo coste (brazos SO-102), y sirve como referencia para quien quiera replicar el pipeline de entrenamiento o desplegar una política ACT en un robot dual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (procesa tres cámaras a 480x640) con un transformer que predice chunks de acciones de dimensión 14 (correspondiente a un robot dual SO-102, 7 grados de libertad por brazo). La entrada de estado es un vector de 14 dimensiones (`observation.state`) y la salida es un vector de acción de 14 dimensiones. El método se describe en el paper arXiv:2304.13705 y se implementa en LeRobot.

El entrenamiento se realizó durante 30.000 pasos con batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `Expertcarrot/mockgumoengichungpodo` (35 episodios, 31.731 frames, 30 FPS). No se documenta composición del dataset más allá de la tarea única, ni uso de RLHF/DPO (no aplica a imitación supervisada). No se reportan innovaciones adicionales más allá del chunking de acciones propio de ACT.

## Capacidades

- Control robótico de manipulación bimanual: genera acciones de 14 dimensiones para un robot dual SO-102.
- Percepción visual multi-cámara: procesa simultáneamente `cam_top`, `cam_wrist_left` y `cam_wrist_right` a 480x640.
- Aprendizaje por imitación: reproduce la tarea "chungpodo satang surab notki" a partir de demostraciones teleoperadas.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos individuales, reduciendo el error acumulado.
- Inferencia en tiempo real a 30 FPS (frecuencia del dataset de entrenamiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de una tarea de pick-and-place concreta: desplegar la política con `lerobot-rollout` sobre el robot dual SO-102 para ejecutar la tarea "chungpodo satang surab notki" de forma autónoma durante sesiones de 60 segundos.
- Prototipado de pipelines de imitación: usar el repositorio como plantilla para entrenar políticas ACT propias con `lerobot-train` sobre nuevos datasets teleoperados.
- Investigación en manipulación bimanual de bajo coste: evaluar el rendimiento de ACT en brazos SO-102 con tres cámaras, un setup económico frente a plataformas industriales.
- Benchmark de referencia para comparar variantes de ACT: servir como baseline reproducible (semilla 1000, 30k pasos) frente a otras políticas entrenadas con LeRobot.
- Docencia y formación en robótica: ilustrar el ciclo completo grabación de datos, entrenamiento y despliegue con la CLI de LeRobot.
- Integración en laboratorios de robótica: adaptar la política a un robot del mismo tipo para tareas de recogida y colocación en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (ni tasa de éxito ni número de ensayos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y pesos en safetensors, el modelo ocupa del orden de cientos de MB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con suficiente VRAM para el modelo y los buffers de las tres cámaras.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch/CUDA según la configuración de `--policy.device`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles; el dataset y el control operan a 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Expertcarrot/act_policy | 51,7 M | no aplica | Manipulación bimanual (tarea única) | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | variable | no aplica | Imitación robótica | Apache 2.0 | Hugging Face / GitHub |
| Diffusion Policy (referencia) | variable | no aplica | Imitación robótica | según implementación | Repos académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenada para una única tarea ("chungpodo satang surab notki"); no generaliza a otras tareas sin reentrenamiento.
- Dataset muy reducido (35 episodios, 31.731 frames), lo que limita la robustez ante variaciones de posición, iluminación o distractores.
- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Depende de un robot concreto (`dual_so102_client`) y de tres cámaras con nombres y resoluciones específicas; cualquier cambio en la configuración invalida la política.
- Riesgo de sobreajuste a las condiciones exactas de grabación (posiciones, objetos, entorno).
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; la "tarea" es una etiqueta fija.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y la especificidad de la tarea desaconsejan su uso en producción sin validación previa.
- No se documentan sesgos, pero al ser un modelo visual puede heredar sesgos de los datos de demostración (entorno, objetos y operador concretos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Expertcarrot/act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Expertcarrot/mockgumoengichungpodo
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Expertcarrot/mockgumoengichungpodo
