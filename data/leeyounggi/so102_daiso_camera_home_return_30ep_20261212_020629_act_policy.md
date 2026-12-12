# Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629_act_policy

## Resumen

Este repositorio contiene una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. No es un modelo de lenguaje: es una política visomotora para control robótico de manipulación bimanual, entrenada con LeRobot 0.6.0 sobre un robot de tipo `dual_so102_sim_mirror` (dos brazos SO-102 en entorno simulado con espejo). El modelo consume el estado de las articulaciones (14 dimensiones) y tres cámaras RGB de 480x640 (`cam_top`, `cam_wrist_left`, `cam_wrist_right`), y produce un vector de acción de 14 dimensiones.

La tarea aprendida es concreta: colocar con ambos brazos simultáneamente los pegamentos rojo y negro en sus cestas correspondientes y, después, hacer lo mismo con pares de gomas apiladas. El entrenamiento se realizó sobre un dataset de 30 episodios y 40.110 fotogramas a 30 FPS, con 20.000 pasos, batch de 16, optimizador AdamW y learning rate de 1e-5.

Su relevancia es acotada pero clara para quien trabaja en imitación robótica: es un ejemplo reproducible de pipeline completo LeRobot (grabación, entrenamiento, rollout) con licencia Apache 2.0, pesos en safetensors y un tamaño de solo 51,7 millones de parámetros, lo que permite ejecutarlo en hardware modesto. No hay métricas de éxito publicadas ni demo, así que debe tratarse como un artefacto de referencia, no como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parámetros totales | 51.685.006 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política, no documentada) |
| Tipos de cuantización | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las instrucciones de tarea son texto fijo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Tipo de robot | `dual_so102_sim_mirror` |
| Cámaras de entrada | `cam_top`, `cam_wrist_left`, `cam_wrist_right` (3, 480, 640) |
| Entrada de estado | `observation.state` (14,) |
| Salida de acción | `action` (14,) |
| Tamaño del repositorio | 0,2 GB |
| Versión de LeRobot | 0.6.0 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones cortos en lugar de pasos individuales, lo que reduce el error de acumulación típico de las políticas paso a paso y suaviza la ejecución. La arquitectura combina un codificador de imágenes (típicamente ResNet) con un transformer que atiende conjuntamente a las tres vistas de cámara y al estado propioceptivo de 14 dimensiones, y un decodificador que emite el chunk de acciones de 14 dimensiones. El modelo tiene 51,7 millones de parámetros, coherente con una política ACT de tamaño pequeño-medio para manipulación bimanual.

El entrenamiento se hizo con LeRobot 0.6.0 sobre el dataset `Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629`: 30 episodios, 40.110 fotogramas a 30 FPS, con una única instrucción de tarea en inglés. La configuración fue de 20.000 pasos, batch de 16, AdamW con learning rate 1e-5 y semilla 1000. No se documenta en la model card si hubo aumento de datos, RLHF/DPO (no aplica en imitación) ni ninguna innovación adicional más allá del propio ACT. Tampoco se especifica la composición exacta del dataset más allá de la tarea y el número de episodios.

## Capacidades

- Control visomotor bimanual: genera comandos de 14 dimensiones para dos brazos SO-102 a partir de tres vistas de cámara y del estado articular.
- Ejecución de una tarea de pick-and-place específica: colocar pegamentos rojo y negro en sus cestas y pares de gomas apiladas en las suyas.
- Predicción por chunks de acción, lo que produce trayectorias más suaves que políticas paso a paso.
- Fusión de múltiples cámaras: vista cenital y dos vistas de muñeca, cada una a 480x640.
- Condicionamiento por instrucción de tarea en texto (una única frase en inglés, fija en el entrenamiento).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del pipeline robótico.

## Casos de uso

- Reproducción de la tarea de laboratorio: ejecutar el rollout con `lerobot-rollout` sobre un robot `dual_so102_sim_mirror` para validar el pipeline completo de LeRobot antes de entrenar políticas propias.
- Base para fine-tuning en manipulación bimanual: partir de estos pesos y reentrenar con un dataset propio del mismo tipo de robot para tareas de clasificación de objetos pequeños en cestas.
- Docencia y formación en imitación robótica: usar el repositorio como ejemplo mínimo (51,7 M de parámetros, 0,2 GB) para explicar ACT, el formato de observaciones y el flujo de entrenamiento con LeRobot.
- Pruebas de integración de hardware: verificar la calibración de las tres cámaras y del estado articular contrastando la política con el dataset original de 30 episodios.
- Benchmark interno de pipelines de inferencia: comparar latencia y throughput de `lerobot-rollout` en distintas GPUs con una política de tamaño conocido.
- Generación de datos sintéticos o aumentados: usar la política como referencia para etiquetar o filtrar nuevos episodios en el simulador con espejo.
- Prototipado de sistemas de manipulación en entornos simulados: evaluar la viabilidad de tareas pick-and-place con dos brazos antes de invertir en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política, y no incluye tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que la VRAM vendrá dominada por las activaciones de las tres cámaras a 480x640 y el batch de inferencia.
- GPU recomendadas: cualquier GPU con soporte CUDA moderna es suficiente; una RTX 3060 o superior debería bastar para inferencia en tiempo real a 30 FPS.
- Cabe en GPU de consumo: sí, con margen amplio, incluidas GTX 1660 o RTX 3050 en fp16.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con LeRobot 0.6.0; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen del robot, del número de cámaras y del hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (ACT, dual_so102_sim_mirror) | 51,7 M | 3 cámaras 480x640 + estado (14,) | Apache 2.0 | Hugging Face, LeRobot 0.6.0 |
| Políticas ACT genéricas de LeRobot | variable | variable según dataset | Apache 2.0 | Hub de Hugging Face |
| Diffusion Policy (referencia habitual en imitación) | no disponible | imágenes + estado | variable | implementaciones en LeRobot y otros repos |
| VQ-BeT / otras políticas de imitación | no disponible | imágenes + estado | variable | Hub de Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, entradas y licencia.

## Limitaciones y advertencias

- No hay evaluación publicada: se desconoce la tasa de éxito real de la política, incluso en el entorno para el que fue entrenada.
- Entrenada con solo 30 episodios y una única instrucción de tarea; la generalización a posiciones nuevas de objetos, iluminación distinta o distractores es previsiblemente limitada.
- Específica del robot `dual_so102_sim_mirror` y de las tres cámaras concretas; no es portable a otras configuraciones sin reentrenamiento.
- La instrucción de tarea está en inglés y es fija; no hay soporte multilingüe ni de instrucciones variables.
- Riesgo de sobreajuste al dataset y de fallos ante cambios en la escena o en la calibración de las cámaras.
- No se documentan sesgos, pero al ser una política entrenada con datos de teleoperación, hereda los sesgos de las trayectorias humanas registradas.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluación ni garantías de robustez, no es recomendable para producción sin validación propia.
- El repositorio no incluye demo ni vídeo de ejecución, lo que dificulta verificar el comportamiento antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629_act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
