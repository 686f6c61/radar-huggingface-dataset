# eetudigi/so101_sim_lift_fbc_r1

## Resumen

`eetudigi/so101_sim_lift_fbc_r1` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario eetudigi en Hugging Face Hub y entrenada con la librería LeRobot. El modelo resuelve una tarea concreta de manipulación —recoger un cubo ("Pick up the cube")— sobre un robot de tipo `so101`, tomando como entrada el estado articular (6 dimensiones) y dos cámaras (muñeca y frontal, 240x320 píxeles cada una) y produciendo una acción de 6 dimensiones.

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele lograr tasas de éxito altas con datos de teleoperación. El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo hace ligero para inferencia en hardware modesto.

Su relevancia es limitada y experimental: se trata de un checkpoint entrenado sobre un dataset pequeño (111 episodios, 18.563 fotogramas a 30 FPS) para una única tarea, sin resultados de evaluación publicados y sin licencia especificada. Es útil como ejemplo reproducible del flujo de entrenamiento de LeRobot y como base para experimentos de imitación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con transformer y codificador visual |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación por fotograma, 240x320 x 2 cámaras) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo implementa ACT, un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política consume observaciones multimodales —estado articular de 6 dimensiones y dos imágenes RGB de 240x320 (cámaras `wrist` y `front`)— y predice chunks de acciones de 6 dimensiones. La arquitectura combina un backbone transformer con codificación visual (típicamente ResNet) y un decodificador que genera secuencias de acciones; el chunking mitiga el problema de compounding error típico de las políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `eetudigi/so101_sim_lift_fbc_r1`: 111 episodios, 18.563 fotogramas a 30 FPS, tarea "Pick up the cube". La configuración fue de 5.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta composición del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables a una política de imitación).

## Capacidades

- Control robótico por imitación: genera acciones de 6 dimensiones para el robot `so101` a partir de estado articular y dos vistas de cámara.
- Predicción por chunks de acciones, lo que reduce la acumulación de errores en tareas de manipulación.
- Fusión de información visual (cámara de muñeca y frontal) con propriocepción (estado articular).
- Ejecución de una tarea específica: recoger un cubo.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión generalista, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Recogida de cubos en simulación: el modelo ejecuta la tarea "Pick up the cube" sobre el robot `so101` mediante `lerobot-rollout`, sirviendo como referencia reproducible del pipeline de imitación.
- Base para fine-tuning en nuevas tareas de manipulación: al estar entrenado con LeRobot, puede reentrenarse con `lerobot-train` sobre datasets propios del mismo robot y cámaras.
- Validación de infraestructura de robótica: útil para probar la cadena completa (calibración de robot, cámaras OpenCV a 30 FPS, rollout) antes de entrenar políticas propias.
- Benchmark interno de políticas ACT: compara tu implementación o dataset contra este checkpoint de referencia en la misma tarea.
- Docencia y experimentación en aprendizaje por imitación: ejemplo pequeño (0,2 GB, 51,7 M de parámetros) para estudiar action chunking y su efecto en la tasa de éxito.
- Prototipado de control visual: permite evaluar el uso conjunto de cámara de muñeca y frontal en tareas de agarre antes de escalar a robots o tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo) la inferencia cabe holgadamente en GPUs consumer de gama media.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM es suficiente. El entrenamiento se realizó con `--policy.device=cuda`.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay datos oficiales de consumo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con robot `so101` y cámaras OpenCV a 30 FPS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones. El dataset se grabó a 30 FPS, lo que sugiere que la política debe ejecutarse al menos a esa frecuencia para control en tiempo real.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Tarea única: entrenado exclusivamente para "Pick up the cube"; no generaliza a otras tareas sin reentrenamiento.
- Dataset pequeño: 111 episodios y 18.563 fotogramas; riesgo de sobreajuste y baja robustez ante cambios de posición, iluminación o distractores.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real ni en simulación.
- Licencia no disponible: no se puede asumir uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Dependencia del hardware: requiere robot `so101` y dos cámaras con los nombres de observación `wrist` y `front`; cambios de cámara o calibración pueden degradar el rendimiento.
- Sin soporte de lenguaje ni razonamiento: no es adecuado para tareas de texto, código o agentes conversacionales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni mantenimiento.
- Fecha de creación en 2026-12-17 según metadatos del Hub; verificar la vigencia y posibles actualizaciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eetudigi/so101_sim_lift_fbc_r1
- Dataset de entrenamiento: https://huggingface.co/datasets/eetudigi/so101_sim_lift_fbc_r1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=eetudigi/so101_sim_lift_fbc_r1
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
