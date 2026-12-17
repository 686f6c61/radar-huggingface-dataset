# leeNakyeong/act_pickandplace

## Resumen

`leeNakyeong/act_pickandplace` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real, y está asociado al dataset `leeNakyeong/pick_and_place`.

La política está especializada en una única tarea: "pick and place" (coger y colocar). Consume el estado del robot (vector de 9 dimensiones) y dos cámaras (`front` y `wrist`, 480x640 RGB) y produce un vector de acción de 9 dimensiones. El entrenamiento se realizó sobre 40 episodios y 13.678 fotogramas a 30 FPS, con 50.000 pasos de entrenamiento, batch size 8, optimizador AdamW y learning rate 1e-5.

Con 51.674.761 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a control robótico en tiempo real, no a generación de texto ni a tareas de lenguaje. Su relevancia radica en que ejemplifica el flujo completo de LeRobot: grabar datos de teleoperación, entrenar una política ACT y desplegarla con `lerobot-rollout` en un robot `lekiwi_client`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), transformer de imitación para robótica |
| Parametros totales | 51.674.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | lekiwi_client |
| Camaras | front, wrist (3, 480, 640) |
| Entrada de estado | observation.state, shape (9,) |
| Salida de accion | action, shape (9,) |
| Tamano del repositorio | 0.2 GB |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers), presentado en el paper arXiv:2304.13705. ACT es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras a partir de la observación actual (estado proprioceptivo más imágenes de las cámaras). Esta formulación reduce el error de composición acumulado y suele mejorar las tasas de éxito en tareas de manipulación respecto a políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `leeNakyeong/pick_and_place`, compuesto por 40 episodios, 13.678 fotogramas a 30 FPS y la tarea "pick and place". La configuración registrada es: 50.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la información disponible si hubo aumento de datos, regularización específica ni fases de refinamiento posteriores. Tampoco se detalla la composición exacta de la arquitectura interna (número de capas, dimensión de embeddings, tamaño del chunk de acciones).

## Capacidades

- Control robótico por imitación para la tarea "pick and place" sobre un robot de tipo `lekiwi_client`.
- Consumo de observaciones multimodales: estado del robot (vector de 9 dimensiones) y dos flujos de imagen RGB de 480x640 (`front` y `wrist`).
- Predicción de chunks de acciones de 9 dimensiones para control de bajo nivel.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia `base`, sin grabación de episodios.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de visión generalistas más allá de la percepción necesaria para la tarea.

## Casos de uso

- Automatización de una celda de pick and place: desplegar la política con `lerobot-rollout` sobre un robot `lekiwi_client` para ejecutar la tarea de coger y colocar objetos en un entorno controlado, aprovechando que el modelo fue entrenado específicamente para esa tarea.
- Prototipado rápido de flujos de aprendizaje por imitación: usar este repositorio como referencia de un pipeline LeRobot completo (dataset, entrenamiento ACT, rollout) para validar la instalación y la configuración de hardware antes de entrenar políticas propias.
- Reentrenamiento con datos propios: partir de la configuración de entrenamiento documentada (50.000 pasos, batch 8, AdamW, lr 1e-5) y sustituir el dataset por grabaciones propias para adaptar la política a una tarea o robot similar.
- Investigación en aprendizaje por imitación: emplear la política como línea base para comparar ACT frente a otros métodos de imitación en tareas de manipulación con dos cámaras.
- Integración en bancos de pruebas de robótica: usar el modelo para evaluar latencia, estabilidad y tasa de éxito de ACT en un robot físico con cámara frontal y de muñeca.
- Docencia y formación: ilustrar el ciclo completo de teleoperación, grabación de datos, entrenamiento y despliegue con LeRobot en un caso real y de tamaño reducido (0,2 GB de repositorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y pesos en safetensors, la huella en memoria es reducida (del orden de cientos de MB en precisión completa), pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, lo que indica soporte para GPU NVIDIA, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=leeNakyeong/act_pickandplace`; entrenamiento con `lerobot-train` y `--policy.type=act`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La política está pensada para ejecutarse a la frecuencia de control del robot (el dataset se grabó a 30 FPS), pero no se publican mediciones de latencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de políticas ACT comparables en la información proporcionada. La comparación se limita a características estructurales conocidas por la documentación de LeRobot.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leeNakyeong/act_pickandplace | 51.674.761 | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face Hub |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | habitualmente apache-2.0 | Hugging Face Hub |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea "pick and place" sobre un robot `lekiwi_client`; no se espera que generalice a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin evaluación publicada: la model card indica que no hay resultados de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dataset pequeño: 40 episodios y 13.678 fotogramas son una base reducida, lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y objetos concretos del entorno de grabación.
- Dependencia de las cámaras: las observaciones deben respetar exactamente los nombres y formas esperados (`observation.images.front` y `observation.images.wrist`, 3x480x640); un cambio de cámara o resolución invalida la política.
- Dependencia del estado proprioceptivo: la entrada `observation.state` debe tener shape (9,); variaciones en la definición del estado del robot rompen la inferencia.
- Sin datos de sesgo, alucinación o multilingüismo: no aplican en el sentido habitual de modelos de lenguaje, pero tampoco se documentan análisis de robustez frente a distracciones, cambios de iluminación o posiciones nuevas.
- Licencia apache-2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.
- Fecha de creación y actualización registradas en 2026-12-17: conviene verificar la vigencia y posibles actualizaciones del repositorio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/leeNakyeong/act_pickandplace
- Dataset: https://huggingface.co/datasets/leeNakyeong/pick_and_place
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=leeNakyeong/pick_and_place
