# autorobo/dit_vials_all_v1_h128_ft

## Resumen

`autorobo/dit_vials_all_v1_h128_ft` es una política de imitación robótica basada en Multi-Task Diffusion Transformer (DiT), publicada por el usuario autorobo y entrenada con la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación: coger un vial y colocarlo en una gradilla ("Pick up the vial and place it in the rack"), a partir de observaciones visuales de dos cámaras y del estado articular del robot.

La arquitectura subyacente es un Diffusion Transformer con condicionamiento conjunto de texto e imagen, que extiende Diffusion Policy con un backbone DiT de mayor escala y soporte para objetivos de difusión y flow-matching. El checkpoint contiene 248.855.302 parámetros, aunque la model card del método original cita aproximadamente 450M de parámetros para la variante completa, lo que sugiere que este checkpoint corresponde a una configuración reducida (sufijo h128, presumiblemente dimensión oculta de 128).

Es relevante como ejemplo práctico de entrenamiento de políticas robóticas multi-tarea con LeRobot 0.6.1 sobre un dataset propio de 621 episodios y 387.069 frames a 30 FPS. No es un modelo de lenguaje: no procesa ni genera texto libre, y su salida es un vector de acción de 6 dimensiones para un robot SO-101 follower.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) con condicionamiento texto + visión |
| Parámetros totales | 248.855.302 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (condicionamiento textual en inglés en la tarea entrenada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,9 GB) |

Otros datos técnicos: tipo de robot `so101_follower`; cámaras `ego` y `external_D455`; entrada `observation.state` (6,), `observation.images.ego` (3, 480, 640), `observation.images.external_D455` (3, 480, 640); salida `action` (6,).

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer aplicado a imitación robótica. Consume dos flujos visuales de 480x640 y el estado articular de 6 dimensiones, y genera acciones de 6 dimensiones mediante un proceso de difusión (o flow-matching, según la configuración del método). El condicionamiento es multimodal: texto de la instrucción de tarea más las observaciones visuales, lo que permite en principio reutilizar el mismo backbone para varias tareas, aunque este checkpoint se ha entrenado sobre una única instrucción.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `autorobo/vials_all_v1`: 621 episodios, 387.069 frames a 30 FPS, una sola tarea ("Pick up the vial and place it in the rack"). Configuración: 20.000 pasos, batch size 64, optimizador Adam, learning rate 2e-05, semilla 1000. No se documentan detalles sobre composición del dataset más allá del conteo, ni sobre uso de RLHF/DPO (no aplica en este dominio). El paper de referencia (arXiv:2507.05331) describe el método Multi-Task DiT, pero la model card no aporta detalles adicionales sobre la innovación concreta de este checkpoint.

## Capacidades

- Generación de acciones de control para robot manipulador SO-101 (6 grados de libertad).
- Percepción visual multi-cámara (ego + externa D455) a 480x640.
- Condicionamiento por instrucción textual de tarea (una tarea entrenada: coger vial y colocarlo en gradilla).
- Ejecución de políticas de imitación en tiempo real con `lerobot-rollout`.
- Soporte de entrenamiento adicional vía `lerobot-train` con `--policy.type=multi_task_dit`.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No es multilingüe en el sentido NLP; el condicionamiento textual es una cadena de tarea en inglés.
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Automatización de manipulación de viales en laboratorio: el modelo ejecuta la secuencia coger-colocar sobre una gradilla, adecuado para entornos controlados con la misma disposición de cámara y robot que en entrenamiento.
- Prototipado de políticas de imitación con LeRobot: sirve como checkpoint de referencia para validar el pipeline `lerobot-rollout` antes de entrenar políticas propias.
- Fine-tuning sobre datasets propios: al estar en formato LeRobot y licencia Apache 2.0, se puede reentrenar con `lerobot-train` sobre nuevos datasets de manipulación.
- Benchmark interno de Diffusion Policy vs. DiT: permite comparar el rendimiento de un backbone DiT de ~249M parámetros frente a políticas de difusión clásicas en la misma tarea.
- Investigación en condicionamiento multimodal texto+visión para robótica: útil para estudiar cómo afecta la instrucción textual a la generalización entre variantes de la tarea.
- Docencia y demostraciones de imitación robótica: ejemplo reproducible de extremo a extremo (grabación, entrenamiento, despliegue) con hardware asequible tipo SO-101.
- Integración en pipelines de evaluación automatizada: al ejecutarse por CLI, se puede orquestar en scripts de test repetidos para medir tasas de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, comparativas con otras políticas ni métricas de latencia o throughput documentadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 248,9M de parámetros en fp32 serían ~1 GB de pesos; en fp16 ~0,5 GB. A ello hay que sumar activaciones y los dos flujos de imagen de 480x640, por lo que en la práctica se recomienda al menos 8-12 GB de VRAM para inferencia cómoda.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060/4060 de 12 GB o superior debería ser suficiente; A100/H100 no son necesarias para inferencia, aunque aceleran el entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`), PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a políticas robóticas).
- Latencia y throughput: no disponibles. La ejecución se realiza a 30 FPS según el dataset, pero no se confirma que la política alcance ese ritmo en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/dit_vials_all_v1_h128_ft | 248,9M | 2 imágenes 480x640 + estado 6D | Pick & place de vial | Apache 2.0 | Hugging Face (0 descargas) |
| Diffusion Policy (original, Chi et al.) | ~10-100M típicamente | 1-2 imágenes + estado | Manipulación diversa | MIT (implementación) | Repos públicos |
| Multi-Task DiT (paper arXiv:2507.05331) | ~450M | Texto + visión | Multi-tarea robótica | no disponible en la información | Paper; checkpoints no confirmados |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Entrenado para una única tarea ("Pick up the vial and place it in the rack") y un único robot (`so101_follower`); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Requiere exactamente las mismas claves de observación y disposición de cámaras (`ego`, `external_D455`) que en entrenamiento; cambios de montaje o iluminación pueden degradar el rendimiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito, por lo que no debe asumirse robustez en producción.
- Riesgo de fallo en posiciones de objetos, distracciones visuales o condiciones de iluminación distintas a las del dataset.
- El condicionamiento textual está en inglés y limitado a la instrucción entrenada; no hay capacidades multilingües.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Repo de 9,9 GB: requiere espacio en disco y ancho de banda considerables para descarga.
- Sin descargas ni likes en el momento de la consulta; modelo de nicho con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_all_v1_h128_ft
- Dataset: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper del método (Multi-Task DiT): https://huggingface.co/papers/2507.05331 (arXiv:2507.05331)
- Guía LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
