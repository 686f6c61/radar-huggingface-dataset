# advanced-control/act_piper_pour_rice_return_1218

## Resumen

`advanced-control/act_piper_pour_rice_return_1218` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario `advanced-control` en Hugging Face mediante la librería LeRobot, y está entrenada sobre un conjunto de datos propio de 59 episodios y 27 889 fotogramas a 15 FPS para una tarea concreta de manipulación con un robot Piper (verter arroz y volver).

El modelo consume el estado articular de 7 dimensiones y tres cámaras RGB de 360x640 (`camera_hand`, `camera_chest`, `camera_top`) y produce una acción de 7 dimensiones. Con 51 670 663 parámetros totales y un repositorio de 0,2 GB, es una política compacta orientada a inferencia en tiempo real sobre hardware de consumo, no un modelo de lenguaje.

Su relevancia es práctica: sirve como ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot 0.6.1 y como base para replicar el pipeline en robots de bajo coste, aunque carece de resultados de evaluación publicados y está limitada a la tarea y morfología exactas con las que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51 670 663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación definida por la configuración de ACT, no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (7,), `observation.images.camera_hand` (3, 360, 640), `observation.images.camera_chest` (3, 360, 640), `observation.images.camera_top` (3, 360, 640) |
| Salidas | `action` (7,) |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador de imágenes con un transformer y un decodificador que emite un chunk de acciones futuras, lo que reduce el error de acumulación típico de las políticas que predicen un único paso. El modelo aprende de datos de teleoperación y, según el paper original, suele alcanzar tasas de éxito altas en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_return_1218`: 59 episodios, 27 889 fotogramas a 15 FPS, tarea etiquetada como "task". Configuración: 100 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documentan detalles sobre aumento de datos, número de tokens de entrenamiento (no aplica) ni técnicas de RLHF/DPO.

## Capacidades

- Generación de comandos de acción de 7 dimensiones a partir de observaciones multimodales (estado + tres vistas de cámara).
- Aprendizaje por imitación de una tarea específica de manipulación: verter arroz y volver.
- Predicción de chunks de acciones, lo que aporta suavidad y robustez frente a políticas paso a paso.
- Fusión de tres cámaras RGB (mano, pecho y vista superior) con estado articular.
- Ejecución en bucle cerrado en tiempo real mediante `lerobot-rollout`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Reproducción de la tarea de vertido de arroz: ejecutar la política con `lerobot-rollout` sobre un robot Piper calibrado para validar el pipeline completo de imitación antes de escalar a otras tareas.
- Base para fine-tuning en tareas de manipulación similares: partir de este checkpoint y reentrenar con nuevos episodios propios para tareas de pick-and-place o vertido con objetos distintos.
- Benchmark interno de políticas de imitación: comparar tasas de éxito de ACT frente a otras políticas de LeRobot (diffusion policy, etc.) en el mismo robot y dataset.
- Prototipado de robótica de bajo coste: inferencia sobre GPU de consumo (por el tamaño de 0,2 GB) para demostraciones en laboratorio o aula sin infraestructura dedicada.
- Generación de datos sintéticos de evaluación: usar el modelo como referencia para comparar trayectorias grabadas por teleoperación.
- Integración en pipelines de investigación de aprendizaje por imitación: servir como ejemplo reproducible de configuración de entrenamiento (100k pasos, batch 8, lr 1e-5) para calibrar experimentos propios.
- Validación de calibración de cámaras: comprobar que las vistas `camera_hand`, `camera_chest` y `camera_top` cumplen las dimensiones esperadas (360x640) antes de desplegar otras políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,7 M de parámetros y pesos en safetensors (repositorio de 0,2 GB), la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento usó `--policy.device=cuda`, por lo que se asume una GPU CUDA de gama media como suficiente.
- Compatibilidad con GPU de consumo: sí, por tamaño de modelo; no se documenta el modelo concreto.
- Opciones de despliegue: `lerobot-rollout` (script oficial de LeRobot) con `--policy.path=advanced-control/act_piper_pour_rice_return_1218`; el ecosistema LeRobot soporta además entrenamiento con `lerobot-train`.
- Latencia y throughput estimados: no disponibles; el entrenamiento se hizo a 15 FPS sobre el dataset, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT compite con otras políticas de imitación del ecosistema LeRobot (por ejemplo, diffusion policy), pero no se aportan datos de parámetros, contexto ni rendimiento de esas alternativas en la información disponible.

## Limitaciones y advertencias

- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Entrenada para una única tarea ("task") y una morfología concreta (robot Piper); no generaliza a otras tareas ni robots sin reentrenamiento.
- Requiere que las cámaras de entrada coincidan exactamente con los nombres y dimensiones de entrenamiento (360x640 en tres vistas) y que el estado tenga 7 dimensiones.
- Dataset pequeño (59 episodios, 27 889 fotogramas): riesgo de sobreajuste y baja robustez ante cambios de iluminación, posiciones de objetos o distractores.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no incluye garantías de seguridad para operación real.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; cualquier expectativa de ese tipo es inaplicable.
- Los datos de la búsqueda web no son relevantes para este modelo (corresponden a un producto de limpieza de PC).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_return_1218
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_return_1218
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_return_1218
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
