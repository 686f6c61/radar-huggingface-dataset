# advanced-control/act_piper_hang_cup_1227_n80

## Resumen

`act_piper_hang_cup_1227_n80` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y distribuida a través de la librería LeRobot de Hugging Face. La desarrolla el usuario `advanced-control` y está pensada para controlar un robot tipo Piper en tareas de manipulación, en concreto la recogida de una taza y su colocación en una bandeja (dataset `piper_pickup_mug_to_tray`).

El modelo consume el estado articular de 7 dimensiones del robot y tres cámaras RGB (mano, pecho y vista superior, todas a 360x640) y produce un vector de acción de 7 dimensiones. ACT predice "chunks" de acciones cortas en lugar de pasos individuales, lo que reduce el error de composición y mejora la estabilidad en tareas de manipulación aprendidas por demostración.

Es relevante porque ejemplifica el flujo actual de robótica open source: pocas horas de datos teleoperados (100 episodios, 56.845 frames a 15 FPS) son suficientes para entrenar una política con ~51,7 millones de parámetros, licencia Apache 2.0 y despliegue directo en hardware real mediante `lerobot-rollout`. El repositorio ocupa 0,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como LLM; ventana de observación por chunk de acciones (no disponible el tamaño exacto de chunk) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes por cámara) con un transformer encoder-decoder que procesa la observación conjunta (estado + tres imágenes) y genera una secuencia de acciones (action chunk) en lugar de una acción aislada. Este diseño, propuesto en el paper arXiv:2304.13705, mitiga el problema de acumulación de errores en políticas de imitación y permite control a mayor frecuencia efectiva mediante temporal ensembling de chunks solapados.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pickup_mug_to_tray`: 100 episodios, 56.845 frames a 15 FPS, tarea etiquetada como `task`. La configuración fue 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. Las observaciones incluyen estado de 7 dimensiones y tres cámaras (`camera_hand`, `camera_chest`, `camera_top`) a resolución 360x640; la salida es una acción de 7 dimensiones.

## Capacidades

- Generación de acciones de control robótico en espacio articular (vector de 7 dimensiones).
- Política de imitación entrenada para la tarea "pick up mug to tray" con un robot Piper.
- Fusión multimodal de estado propioceptivo y tres vistas RGB simultáneas.
- Predicción por chunks de acciones para mayor suavidad y robustez frente a errores compuestos.
- Ejecución en bucle cerrado sobre hardware real vía `lerobot-rollout`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni capacidades multilingües; es una política específica de tarea.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: la política puede ejecutar la recogida de una taza y su depósito en bandeja de forma autónoma tras calibrar cámaras y robot, aprovechando la fusión de tres vistas para localizar el objeto.
- Base para fine-tuning en tareas similares: investigadores pueden partir de estos pesos y reentrenar con su propio dataset LeRobot para nuevas variantes de manipulación, reduciendo pasos de entrenamiento.
- Validación de pipelines de imitación en laboratorio: sirve como referencia reproducible (seed, hiperparámetros y dataset públicos) para comparar configuraciones de ACT.
- Integración en celdas de robótica colaborativa: el modelo puede desplegarse en un puesto de trabajo con robot Piper para tareas repetitivas de trasvase de objetos.
- Benchmark interno de hardware y cámaras: permite evaluar latencia de inferencia y estabilidad de control en distintos GPUs y configuraciones de sensores.
- Educación y formación en robótica: ejemplo didáctico completo del flujo LeRobot (grabación, entrenamiento, rollout) con un caso real y datos públicos.
- Pruebas de robustez ante cambios de iluminación o posición: al ser una política entrenada con 100 episodios, permite estudiar la degradación de éxito fuera de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han aportado resultados de evaluación en robot real (ni tasas de éxito por tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con ~51,7 millones de parámetros en fp32 serían ~207 MB de pesos y en fp16 ~103 MB, más overhead de activaciones de tres cámaras 360x640 (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; el entrenamiento se configuró con `--policy.device=cuda`, lo que sugiere cualquier GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con varios GB de VRAM (p. ej. RTX 3060 o superior), aunque no hay cifras publicadas.
- Opciones de despliegue: `lerobot-rollout` (flujo oficial), integración con la librería LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a políticas robóticas).
- Latencia y throughput: no disponibles; dependen del robot, las tres cámaras y la GPU empleada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este modelo) | Política de imitación robótica | 51,7 M | Estado 7D + 3 cámaras 360x640 | Apache 2.0 | Hugging Face / LeRobot |
| Políticas ACT genéricas en LeRobot Hub | Política de imitación robótica | variable (decenas de M) | Estado + cámaras | habitualmente Apache 2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | Política de imitación por difusión | variable | Estado + cámaras | según repo | Hugging Face / LeRobot |
| SmolVLA (LeRobot) | VLA ligero | cientos de M | Estado + cámaras + instrucción textual | según repo | Hugging Face / LeRobot |

Nota: no hay datos comparativos de rendimiento publicados para este modelo concreto; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Política específica de tarea: entrenada únicamente para "pick up mug to tray" con un robot Piper; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no se conoce la tasa de éxito real ni la robustez ante cambios de iluminación, posición de objetos o distractores.
- Dataset pequeño: 100 episodios y una sola tarea etiquetada como "task", lo que aumenta el riesgo de sobreajuste al entorno de captura.
- Dependencia fuerte de las cámaras: los nombres (`camera_hand`, `camera_chest`, `camera_top`) y resoluciones 360x640 deben coincidir exactamente en el despliegue; discrepancias rompen la inferencia.
- Sin capacidades lingüísticas ni de razonamiento general: no es un LLM ni un VLA; no acepta instrucciones en texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el uso en producción exige validar seguridad física del robot de forma independiente.
- Sin cuantizaciones publicadas: no hay variantes GGUF ni optimizaciones de despliegue documentadas.
- Metadatos incompletos: sin idiomas, sin tamaño de chunk de acciones y sin información de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n80
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pickup_mug_to_tray
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pickup_mug_to_tray
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot ACT: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
