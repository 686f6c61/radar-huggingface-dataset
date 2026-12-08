# autorobo/dit_vials_camdrop_lowlight_ft

## Resumen

`autorobo/dit_vials_camdrop_lowlight_ft` es una política de robótica basada en Multi-Task Diffusion Transformer (DiT), entrenada con la librería LeRobot de Hugging Face para la manipulación de viales en un entorno de laboratorio. El modelo resuelve una tarea concreta de imitación: recoger un vial y colocarlo en una gradilla, a partir de observaciones visuales de dos cámaras y del estado articular del robot. Lo desarrolla el usuario `autorobo` y se publica bajo licencia Apache 2.0.

La arquitectura es un Diffusion Transformer con condicionamiento conjunto de texto e imagen, que extiende Diffusion Policy sustituyendo el backbone convolucional por un transformer de difusión de gran tamaño. El modelo tiene 248.855.302 parámetros reales en sus pesos safetensors, aunque la model card del método original cita aproximadamente 450M para la variante completa. Soporta objetivos de difusión y de flow-matching, y está pensado para aprendizaje multi-tarea con instrucciones en lenguaje natural.

Es relevante porque ejemplifica el flujo actual de políticas robóticas de código abierto: entrenamiento con datos teleoperados en LeRobot, despliegue directo con `lerobot-rollout` y pesos listos para evaluar en un robot SO-101. El sufijo del nombre (`camdrop_lowlight_ft`) sugiere un ajuste fino orientado a robustez ante caída de cámara e iluminación baja, aunque la model card no detalla esa configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) con condicionamiento texto + visión |
| Parametros totales | 248.855.302 (pesos safetensors publicados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual en inglés en la tarea entrenada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer que actúa como política de imitación. Consume `observation.state` de dimensión 6 (estado articular del robot SO-101 follower), dos flujos visuales de 3×480×640 píxeles procedentes de las cámaras `ego` y `external_D455`, y una instrucción textual. Produce acciones de dimensión 6. La formulación sigue el paper Multi-Task Diffusion Transformer (arXiv:2507.05331), que combina un backbone DiT grande con condicionamiento multimodal y admite tanto objetivos de difusión como de flow-matching.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `autorobo/vials_all_v1`: 621 episodios, 387.069 frames a 30 FPS, con la tarea "Pick up the vial and place it in the rack". La configuración fue de 6.000 pasos, batch de 64, optimizador Adam, learning rate 1e-5 y semilla 1000. No se especifica en la model card si hubo RLHF, DPO ni el desglose exacto del dataset más allá de la tarea única. El nombre del checkpoint indica un ajuste fino específico para robustez ante caída de cámara e iluminación baja, pero no se documentan los detalles de ese proceso.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción de 6 dimensiones para un robot SO-101 follower.
- Percepción visual multi-cámara: procesa simultáneamente una vista egocéntrica y una cámara externa RealSense D455.
- Condicionamiento por lenguaje natural: acepta una instrucción textual de tarea ("Pick up the vial and place it in the rack").
- Aprendizaje multi-tarea: la arquitectura DiT está diseñada para reutilizar un mismo modelo en varias tareas con condicionamiento textual.
- Política de imitación con difusión y flow-matching: soporta ambos objetivos de entrenamiento según la configuración.
- Robustez declarada ante caída de cámara e iluminación baja (según el sufijo del checkpoint; no cuantificada en la model card).
- No soporta tool calling, agentes multi-paso ni generación de texto libre: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de laboratorio: el modelo puede ejecutar la tarea de recoger viales y colocarlos en gradillas en entornos con iluminación variable, aprovechando el ajuste fino `lowlight` para condiciones de baja luminosidad.
- Prototipado de políticas de imitación: sirve como referencia para entrenar y desplegar políticas DiT con LeRobot en un robot SO-101, usando el comando `lerobot-train` documentado.
- Investigación en manipulación diestra: al ser un checkpoint de 249M parámetros con dos cámaras, es útil para comparar variantes de condicionamiento visual y textual en tareas de pick-and-place.
- Validación de robustez ante fallos de sensor: el sufijo `camdrop` sugiere entrenamiento para tolerar la pérdida de una cámara, lo que permite probar degradación controlada en pipelines de evaluación.
- Benchmark de referencia para fine-tuning: se puede reentrenar sobre datasets propios de manipulación de objetos pequeños y comparar tasas de éxito frente a este checkpoint base.
- Despliegue en hardware de bajo coste: con 249M parámetros y formato safetensors, es viable ejecutarlo en una GPU de consumo para inferencia en tiempo real a 30 FPS, integrándolo en un bucle de control con `lerobot-rollout`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 248,8M parámetros en fp32, los pesos ocupan aproximadamente 1 GB; en fp16, unos 0,5 GB. El cuello de botella real son las dos imágenes de 480×640 y el bucle de difusión.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3090, RTX 4090, A100 o H100 son suficientes; una GPU de consumo con al menos 8 GB de VRAM debería cubrir la inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 y superiores, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput: no disponibles. El dataset está a 30 FPS, lo que marca el objetivo de frecuencia de control, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `autorobo/dit_vials_camdrop_lowlight_ft` | 248,8M | no aplica | Manipulación de viales (SO-101) | Apache 2.0 | Hugging Face |
| Diffusion Policy (original) | ~ tens of M | no aplica | Imitación visual | MIT (repositorio original) | Código abierto |
| Multi-Task DiT (paper, ~450M) | ~450M | no aplica | Multi-tarea con texto + visión | según paper | Referencia metodológica |
| Otras políticas LeRobot (`act`, `pi0`) | variable | no aplica | Imitación robótica | Apache 2.0 / MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política.
- Entrenada para una única tarea y un único tipo de robot (`so101_follower`); no es generalista.
- Requiere que los nombres e índices de cámara coincidan exactamente con las claves de observación (`ego`, `external_D455`); un montaje distinto invalida la política.
- El condicionamiento textual está en inglés y limitado a la instrucción de entrenamiento.
- Riesgo de sobreajuste al dataset `vials_all_v1` (621 episodios, 387k frames) y a las condiciones de captura originales.
- El ajuste fino `camdrop_lowlight_ft` no está documentado en detalle; no se puede verificar su robustez declarada.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte del autor.
- No debe usarse como modelo de lenguaje ni para tareas fuera de la manipulación robótica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_camdrop_lowlight_ft
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper Multi-Task Diffusion Transformer: https://huggingface.co/papers/2507.05331
- Guía LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
