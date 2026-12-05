# drdonv/act_so101_saronic_wristcam_50_eps

## Resumen

El modelo `act_so101_saronic_wristcam_50_eps` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705. Lo desarrolla el usuario drdonv y está empaquetado con la librería LeRobot de Hugging Face, que estandariza el entrenamiento, la serialización y el despliegue de políticas robóticas en PyTorch. No es un modelo de lenguaje: es un controlador visomotor que mapea observaciones (estado articular de 6 dimensiones más dos cámaras RGB de 480x640) a acciones de 6 dimensiones para un robot seguidor SO-101.

El modelo resuelve una tarea concreta de manipulación: recoger un objeto y colocarlo en una zona objetivo. Se entrenó sobre 50 episodios teleoperados (19.318 fotogramas a 30 FPS) y consta de 51.668.614 parámetros, un tamaño típico para políticas ACT que permite inferencia en tiempo real en GPU de consumo. Su relevancia radica en que sirve como ejemplo reproducible y ligero del flujo completo de LeRobot (grabación de datos, entrenamiento y rollout), útil para quien quiera validar hardware SO-101 o experimentar con imitación visomotora sin grandes presupuestos de cómputo.

La licencia Apache 2.0 facilita su reutilización y adaptación, aunque el modelo está especializado en un único robot, una única tarea y un montaje de cámaras concreto (`top` y `wrist`), por lo que su generalización fuera de ese entorno es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), política de imitación visomotora |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política ACT, no documentada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la instrucción de tarea es una cadena fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer que predice trozos (chunks) de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y suaviza el control. La política consume `observation.state` (6 dimensiones), `observation.images.top` (3x480x640) y `observation.images.wrist` (3x480x640), y produce `action` (6 dimensiones). El entrenamiento se realizó con LeRobot 0.6.1 durante 40.000 pasos, batch de 8, optimizador AdamW y learning rate 1e-5, con semilla 1000. El dataset contiene 50 episodios y 19.318 fotogramas a 30 FPS de la tarea "Pick up the object and place it in the target zone", capturados con un robot `so_follower` y dos cámaras.

No se documentan en la model card detalles sobre composición del dataset más allá del número de episodios y fotogramas, ni sobre aumentos de datos, regularización o técnicas adicionales de RLHF/DPO (no aplicables a imitación supervisada). Tampoco se especifica la configuración interna del transformer (número de capas, dimensión oculta, número de cabezas, tamaño del chunk de acciones), por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Control visomotor para manipulación robótica: genera comandos de 6 dimensiones a partir de estado articular y dos vistas RGB.
- Ejecución de una tarea específica de pick-and-place ("Pick up the object and place it in the target zone") sobre el robot SO-101.
- Predicción de chunks de acciones, lo que aporta estabilidad temporal en el control.
- Integración nativa con LeRobot: `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- Entrada multimodal (estado + dos cámaras), lo que permite condicionar la política a la posición del objeto y a la vista de muñeca.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Validación de hardware SO-101: usar la política como referencia para comprobar que el robot, las cámaras y la calibración funcionan antes de grabar datos propios.
- Reproducción de un pipeline de imitación completo: entrenar y desplegar con LeRobot siguiendo la model card, útil en docencia o formación de equipos de robótica.
- Base para fine-tuning en tareas similares: partir de estos pesos y reentrenar con un dataset propio de pick-and-place para acelerar la convergencia.
- Benchmark interno de latencia y throughput: al tener 51,7 M de parámetros y dos cámaras de 480x640, sirve para medir tiempos de inferencia en GPU de consumo antes de escalar a políticas mayores.
- Demostraciones en ferias o laboratorio: ejecutar la tarea de recogida y colocación en bucle con `lerobot-rollout --duration` como muestra reproducible.
- Estudio de robustez ante cambios de iluminación, posición de objetos o distractores: comparar tasas de éxito variando condiciones controladas, ya que el autor no publicó evaluación.
- Integración en investigación sobre chunking de acciones: comparar ACT con políticas más recientes (p. ej. Diffusion Policy) usando el mismo dataset y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni métricas de latencia medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7 M de parámetros en fp32, los pesos ocupan aproximadamente 0,2 GB; sumando activaciones de dos imágenes 3x480x640 y buffers, el consumo cabe holgadamente en GPUs con 4-6 GB. En fp16 el peso se reduce a ~0,1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 6 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100). También puede ejecutarse en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y similares; también en placas integradas con suficiente memoria si se acepta latencia mayor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; no se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada. A 30 FPS la política debe inferir en menos de 33 ms por paso; con 51,7 M de parámetros es plausible en GPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_saronic_wristcam_50_eps (este) | 51,7 M | estado 6 + 2 cámaras 480x640 | Pick-and-place SO-101 | Apache 2.0 | Hugging Face, 36 descargas |
| Otras políticas ACT en LeRobot Hub | Variable (típicamente decenas de millones) | Depende del dataset | Tareas diversas por robot | Variable | Hugging Face |
| Diffusion Policy (referencia metodológica) | No disponible | Estado + imágenes | Manipulación visomotora | Código abierto (según implementación) | Repos de investigación |
| Políticas VLA tipo OpenVLA | Miles de millones | Instrucciones en lenguaje + imágenes | Manipulación generalista | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para este modelo, por lo que la comparativa se limita a parámetros, entradas y licencia.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea y un único robot (`so_follower`); no generaliza a otras tareas ni a otros brazos sin reentrenamiento.
- Dependencia del montaje de cámaras: requiere cámaras `top` y `wrist` con los nombres exactos y resolución 480x640; un cambio de calibración o de posición puede degradar el comportamiento.
- Sin evaluación publicada: no hay tasa de éxito ni número de ensayos, por lo que no se puede afirmar su fiabilidad en producción.
- Dataset pequeño: 50 episodios y 19.318 fotogramas son insuficientes para cubrir variaciones amplias de iluminación, posiciones o distractores.
- Riesgo de sobreajuste al entorno de grabación y de fallos silenciosos ante objetos novedosos.
- No es un modelo de lenguaje: no procesa instrucciones libres, no razona textualmente y no soporta tool calling.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de LeRobot y del dataset asociado.
- No se documentan sesgos de género, raza o idioma porque el modelo no opera sobre texto; los sesgos relevantes serían de tipo perceptivo (color, textura, iluminación del objeto).
- No hay cuantizaciones publicadas ni soporte documentado para despliegue fuera de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdonv/act_so101_saronic_wristcam_50_eps
- Dataset de entrenamiento: https://huggingface.co/datasets/drdonv/so101_saronic_wristcam_50_eps
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=drdonv/so101_saronic_wristcam_50_eps
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv 2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
