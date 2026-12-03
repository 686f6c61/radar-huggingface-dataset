# autorobo/act_vials_sim_v1_t4

## Resumen

`autorobo/act_vials_sim_v1_t4` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado por Zhao et al. en 2023 (arXiv:2304.13705). El modelo lo desarrolla el usuario autorobo y se distribuye a través de LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. La política resuelve una tarea concreta de manipulación: coger un vial y colocarlo en una gradilla ("Pick up the vial and place it in the rack").

La arquitectura es un transformer ACT con 51.668.614 parámetros (unos 51,7 millones), que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación fina. Consume dos cámaras RGB de 480x640 (una ego y una externa D455) más el estado del robot de 6 dimensiones, y produce una acción de 6 dimensiones.

Es relevante porque ejemplifica el flujo actual de políticas robóticas de código abierto: entrenamiento sobre datos teleoperados (191 episodios, 67.357 frames a 30 FPS), pesos en safetensors, licencia Apache 2.0 y despliegue directo con la CLI de LeRobot sobre un robot SO-101 follower. Su tamaño reducido permite inferencia en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), `observation.images.ego` (3, 480, 640), `observation.images.external_D455` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tipo de robot | `so101_follower` |
| Camaras | `ego`, `external_D455` |
| Libreria | LeRobot 0.6.1 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de chunking de acciones. En lugar de predecir una acción por paso de control, el modelo emite un chunk de acciones futuras, lo que mitiga el error compounding típico de las políticas paso a paso y permite control a mayor frecuencia efectiva. La entrada incluye el estado propioceptivo de 6 dimensiones y dos flujos visuales de 480x640 píxeles; la salida es un vector de acción de 6 dimensiones.

El entrenamiento se realizó sobre el dataset `autorobo/vials_sim_v1`, compuesto por 191 episodios y 67.357 frames a 30 FPS de teleoperación sobre la tarea de recoger un vial y colocarlo en la gradilla. La configuración reportada es de 100.000 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000, ejecutado con LeRobot 0.6.1. No se documenta el uso de RLHF, DPO ni fases de refinamiento posteriores; es aprendizaje supervisado puro sobre demostraciones. No se especifica el número total de tokens ni la composición detallada del dataset más allá de la tarea y el recuento de episodios.

## Capacidades

- Manipulación robótica de precisión: agarre y colocación de objetos pequeños (viales) en una gradilla, con control de 6 grados de libertad.
- Política visomotora: fusiona dos cámaras RGB con el estado propioceptivo para generar acciones.
- Predicción por chunks de acciones, que aporta suavidad y estabilidad en la ejecución.
- Aprendizaje por imitación a partir de datos teleoperados, sin necesidad de recompensas ni entorno simulado explícito.
- Integración nativa con LeRobot: rollout, entrenamiento y evaluación mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Automatización de laboratorio: la política puede ejecutar la tarea de recogida y colocación de viales en una gradilla, adecuada para entornos de laboratorio con posiciones de objeto relativamente estables y un robot SO-101.
- Prototipado de pipelines de imitación: sirve como referencia para validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Base para fine-tuning: al ser una política ACT de 51,7 M de parámetros con licencia Apache 2.0, se puede reentrenar sobre datasets propios de manipulación con objetos similares.
- Investigación en manipulación fina: útil para estudiar la estabilidad del chunking de acciones en tareas de precisión con objetos pequeños.
- Docencia y demostraciones: su tamaño reducido y su despliegue sencillo lo hacen apropiado para cursos de robótica de imitación y talleres prácticos.
- Benchmark interno de hardware: permite medir latencia y throughput de políticas ACT en distintas GPU de consumo antes de invertir en tareas más pesadas.
- Replicación de experimentos: al publicarse pesos, dataset y configuración de entrenamiento, facilita la reproducción de resultados en laboratorios con el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se reportan tasas de éxito, número de ensayos ni condiciones de evaluación en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 51,7 M de parámetros en safetensors (aproximadamente 0,2 GB en fp32), la inferencia cabe holgadamente en cualquier GPU con 4 GB o más, incluyendo GPUs integradas y de gama baja.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100). Para entrenamiento, se recomienda al menos 8-12 GB de VRAM por el batch de imágenes de 480x640 y el batch size 16.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna; incluso en CPU es viable para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch/CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La política opera a 30 FPS según la tasa del dataset, pero no se reporta latencia real medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/act_vials_sim_v1_t4 | 51,7 M | 2 imagenes 480x640 + estado (6,) | Pick and place de vial | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT genericas de LeRobot | variable (tipicamente 50-80 M) | variable segun dataset | Manipulacion diversa | Apache 2.0 | Hugging Face |
| Diffusion Policy (referencia metodologica) | variable | variable | Manipulacion visomotora | MIT/Apache segun implementacion | Repos publicos |
| VQ-BeT (referencia metodologica) | variable | variable | Manipulacion visomotora | MIT | Repos publicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada únicamente para la tarea "Pick up the vial and place it in the rack" sobre un robot SO-101; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni condiciones de evaluación, por lo que el rendimiento real en producción es desconocido.
- Dependencia del hardware: requiere las cámaras `ego` y `external_D455` con los nombres e índices exactos del entrenamiento; cambios de calibración, iluminación o posición de cámara pueden degradar el comportamiento.
- Riesgo de sobreajuste al dataset: 191 episodios y 67.357 frames son un volumen modesto; la variabilidad de posiciones y condiciones puede ser limitada.
- Sin capacidades de lenguaje: no procesa instrucciones en lenguaje natural más allá de la etiqueta de tarea fija.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el uso en producción es responsabilidad del integrador.
- Sesgos conocidos: no documentados; en robótica, los sesgos se manifiestan como preferencias por posiciones, colores u objetos presentes en el dataset de entrenamiento.
- Sin datos de cuantización ni formatos alternativos: solo safetensors, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/act_vials_sim_v1_t4
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_sim_v1
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_sim_v1
