# Layton42/act_policy2

## Resumen

`Layton42/act_policy2` es una política de imitación robótica basada en Action Chunking with Transformers (ACT), publicada en Hugging Face Hub por el usuario Layton42 y entrenada con el framework LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visuomotor que, a partir de tres cámaras y del estado articular de un robot bimanual, predice comandos de acción de 14 dimensiones para ejecutar la tarea "pick a pen and place it in the box".

El modelo resuelve el problema clásico de la manipulación robótica por imitación: aprender una política que traduzca observaciones visuales y propioceptivas en acciones motoras, sin necesidad de un modelo analítico del entorno. ACT aborda este problema prediciendo *chunks* de acciones (varios pasos futuros de golpe) en lugar de un único paso, lo que reduce el error acumulado y mejora la estabilidad de la ejecución.

Con 51.685.006 parámetros (aproximadamente 52 millones), un repositorio de 0,2 GB y licencia Apache 2.0, es un modelo ligero y desplegable en hardware modesto. Su relevancia es acotada: se trata de una política específica para un robot concreto (`dual_so102_client`) y una única tarea, entrenada con 41 episodios y 102.502 fotogramas a 30 FPS. No dispone de evaluación publicada ni de descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; LeRobot no documenta cuantizaciones en la model card) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `dual_so102_client` |
| Camaras | `cam_top`, `cam_wrist_left`, `cam_wrist_right` |
| Entrada de estado | `observation.state` de forma `(14,)` |
| Entrada visual | 3 imágenes de `(3, 480, 640)` |
| Salida de accion | `action` de forma `(14,)` |
| Dataset de entrenamiento | `Layton42/pick_and_place-box` (41 episodios, 102.502 fotogramas, 30 FPS) |
| Tarea | "pick a pen and place it in the box" |
| Pasos de entrenamiento | 50.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.0 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un encoder visual (procesa las tres cámaras de 480x640) con un transformer que genera *chunks* de acciones, es decir, secuencias cortas de comandos futuros en lugar de un único paso. Esta predicción por bloques mitiga el problema de acumulación de errores típico de las políticas paso a paso y suaviza la ejecución motora. El modelo consume un vector de estado de 14 dimensiones (probablemente articulaciones de un robot bimanual SO-102) y produce un vector de acción también de 14 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `Layton42/pick_and_place-box`, compuesto por 41 episodios teleoperados y 102.502 fotogramas a 30 FPS, para una única tarea de pick-and-place. Se ejecutaron 50.000 pasos con batch size 16, optimizador AdamW y learning rate 1e-05, con semilla 1000. La model card no documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; se trata de imitación supervisada pura. No se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control visuomotor bimanual: genera comandos de 14 dimensiones para un robot `dual_so102_client` a partir de tres cámaras y del estado articular.
- Ejecución de la tarea específica "pick a pen and place it in the box" mediante imitación.
- Predicción de *chunks* de acciones que estabilizan la trayectoria motora.
- Fusión de tres vistas (cámara superior y dos cámaras de muñeca) para percepción espacial.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso simbólico ni planificación de agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades cognitivas.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un bolígrafo y depositarlo en una caja sobre un robot dual SO-102, adecuado para prototipos de manipulación bimanual.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ACT con hiperparámetros documentados (50.000 pasos, lr 1e-05, batch 16) para comparar variantes.
- Base para *fine-tuning* en tareas similares: al ser Apache 2.0 y ligero (52M parámetros), puede reentrenarse con nuevos datasets de pick-and-place sobre el mismo robot.
- Docencia y formación en robótica: permite demostrar el flujo completo de LeRobot (grabación, entrenamiento y despliegue) con un caso concreto y un comando `lerobot-rollout` documentado.
- Pruebas de integración de pipelines LeRobot: útil para validar versiones de la librería y la CLI en entornos con robot `dual_so102_client`.
- Evaluación de robustez visual: al usar tres cámaras, permite estudiar cómo afectan cambios de iluminación o posiciones de objeto a una política entrenada con 41 episodios.
- Benchmark interno de manipulación bimanual: punto de partida para medir tasas de éxito antes de introducir mejoras (más datos, aumentación, otras arquitecturas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7M parámetros; en precisión completa (FP32) ocupa aproximadamente 207 MB de pesos, y en FP16 unos 103 MB. Con activaciones y tres cámaras de 480x640, el consumo total es moderado, del orden de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha entrenado con `--policy.device=cuda`, por lo que se espera una GPU NVIDIA. Una RTX 3060, RTX 4060 o superior es adecuada.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas (GTX 1660, RTX 20xx/30xx/40xx).
- Opciones de despliegue: LeRobot con `lerobot-rollout` (documentado en la model card); el entrenamiento usa `lerobot-train`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La política se ejecuta a 30 FPS según la tasa del dataset, pero no se publican mediciones reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Layton42/act_policy2 | 51,7M | 3 camaras 480x640 + estado (14,) | Pick-and-place bimanual | Apache 2.0 | Hugging Face Hub |
| Políticas ACT de LeRobot (genericas) | ~50M tipico | Configurable por robot | Imitacion general | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | variable, mayor | Configurable | Imitacion visuomotora | MIT / Apache 2.0 | Repos publicos |
| VQ-BeT / otras politicas LeRobot | variable | Configurable | Imitacion visuomotora | Apache 2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea ("pick a pen and place it in the box") y un único tipo de robot (`dual_so102_client`); no generaliza a otras tareas ni robots sin reentrenamiento.
- Dataset pequeño: 41 episodios y 102.502 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación o distractores.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real documentada; el rendimiento en producción es desconocido.
- Dependencia de hardware concreto: requiere el robot `dual_so102_client` y tres cámaras con nombres e índices que coincidan con las claves de observación (`cam_top`, `cam_wrist_left`, `cam_wrist_right`).
- Riesgo de sobreajuste al entorno de grabación: cambios en la disposición de cámaras o en el fondo pueden degradar la política.
- Sin capacidades lingüísticas ni de razonamiento: no debe emplearse para tareas de texto, código o agentes.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene citar el paper de ACT y LeRobot según la model card.
- Sin cuantizaciones documentadas: el despliegue se limita al formato safetensors original salvo conversión manual no soportada oficialmente.
- Fecha de creación futura en los metadatos (2026-12-12): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Layton42/act_policy2
- Dataset de entrenamiento: https://huggingface.co/datasets/Layton42/pick_and_place-box
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Layton42/pick_and_place-box
