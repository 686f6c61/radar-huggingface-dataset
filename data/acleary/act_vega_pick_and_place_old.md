# acleary/act_vega_pick_and_place_old

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice trozos cortos de acciones ("action chunks") en lugar de pasos individuales, lo que reduce el error de acumulación y suele lograr tasas de éxito altas en manipulación robótica. Este repositorio concreto, `acleary/act_vega_pick_and_place_old`, es una política ACT entrenada con LeRobot para la tarea "pick_and_place" sobre un robot de tipo `vega_1p_follower`, con cinco cámaras y datos de IMU como entrada.

El modelo tiene 51.704.471 parámetros en formato safetensors y un tamaño de repositorio de 0,2 GB. Se entrenó durante 100.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-05 sobre un dataset de 80 episodios y 79.540 frames a 20 FPS. Está publicado bajo licencia Apache 2.0 y se distribuye a través de la librería LeRobot.

Es relevante para quienes trabajan en robótica de manipulación con aprendizaje por imitación y quieren reutilizar o comparar una política ACT ya entrenada para una tarea de pick and place con configuración multi-cámara (RGB estéreo, profundidad y cámaras de base). El sufijo "old" en el nombre sugiere que es una versión previa o descartada de un experimento posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parametros totales | 51.704.471 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que, a partir de observaciones visuales y de estado, predice un chunk de acciones futuras en lugar de una sola acción. La entrada combina `observation.state` de 24 dimensiones, cuatro cámaras RGB (dos de cabeza a 600x960 y dos de base a 480x640), una cámara de profundidad de un canal a 600x960 y `observation.head_imu` de 10 dimensiones. La salida es un vector de acción de 23 dimensiones. El entrenamiento se realizó con LeRobot 0.6.2 durante 100.000 pasos, batch size 8, AdamW y learning rate 1e-05, con semilla 1000.

El dataset de entrenamiento (`acleary/vega_pick_and_place`) contiene 80 episodios y 79.540 frames grabados a 20 FPS para la única tarea "pick_and_place". No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos; se trata de aprendizaje por imitación supervisado a partir de teleoperación. No se especifica la composición detallada del dataset ni el número total de tokens, ya que no es un modelo de lenguaje.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 23 dimensiones para un robot `vega_1p_follower`.
- Percepción multi-cámara: procesa simultáneamente cinco flujos visuales (dos RGB de cabeza, una profundidad, dos RGB de base).
- Fusión de estado propioceptivo: incorpora `observation.state` (24 dimensiones) e IMU de cabeza (10 dimensiones).
- Predicción por chunks de acción: reduce el error de acumulación frente a políticas paso a paso.
- Ejecución de una tarea concreta: "pick_and_place" sobre los objetos y el entorno del dataset de entrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: es una política de robótica, no un modelo generativo de texto.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Replicación de experimentos de imitación: sirve como referencia para comparar una política ACT entrenada con LeRobot frente a nuevas políticas sobre el mismo robot y dataset.
- Automatización de pick and place en laboratorio: el modelo ejecuta la tarea entrenada sobre el robot `vega_1p_follower` con las cinco cámaras configuradas, útil para pruebas de manipulación controladas.
- Base para fine-tuning: al estar en formato LeRobot y licencia Apache 2.0, puede reentrenarse con `lerobot-train` sobre nuevos datasets de la misma tarea o robot.
- Evaluación de pipelines multi-cámara: permite medir el impacto de usar RGB estéreo, profundidad e IMU en una política de manipulación.
- Docencia y prototipado en robótica: ejemplo completo de flujo LeRobot (grabación, entrenamiento, rollout) con configuración documentada.
- Benchmark interno de infraestructura: al tener 51,7 M de parámetros y 0,2 GB, es ligero para probar despliegues de inferencia en tiempo real a 20 FPS.
- Validación de calibración de hardware: el script de rollout documentado ayuda a verificar puertos, índices de cámara y nombres de observaciones antes de entrenar políticas nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el peso ronda los 0,2 GB, por lo que la VRAM vendrá dominada por los buffers de las cinco cámaras (dos a 600x960, una de profundidad a 600x960 y dos a 480x640) y no por el modelo.
- GPU recomendadas: no disponibles en la documentación; el comando de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se espera una GPU NVIDIA con CUDA.
- GPU de consumo: previsiblemente cabe en GPUs consumer modernas (por ejemplo, RTX 3060 o superiores) dado el reducido tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: el dataset se grabó a 20 FPS, lo que sugiere que la política debe operar en ese régimen, pero no se publican medidas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acleary/act_vega_pick_and_place_old | 51,7 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face (34 descargas) |
| Otros modelos ACT en LeRobot Hub | variable | no aplica | variable, según model card | habitualmente Apache 2.0 | Hugging Face |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | variable | no aplica | no disponible | variable | Hugging Face / repos académicos |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas; la comparativa anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real: se desconoce la tasa de éxito de la política.
- Específica de un robot y una tarea: solo funciona con la configuración `vega_1p_follower`, las cinco cámaras indicadas y la tarea "pick_and_place".
- Dataset pequeño: 80 episodios y 79.540 frames limitan la generalización a nuevas posiciones de objetos, iluminación o distractores.
- Sesgos de datos: al ser aprendizaje por imitación de teleoperación, hereda los sesgos y la distribución del operador y del entorno de grabación.
- Riesgo de fallo silencioso: una política de control puede generar acciones incorrectas sin señal de error explícita; requiere supervisión y paradas de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía ni soporte; el autor no documenta limitaciones adicionales.
- El sufijo "old" sugiere que puede haber una versión más reciente o que el modelo fue descartado; conviene verificar antes de usarlo en producción.
- No aplica a tareas de lenguaje, visión general o generación de texto: es exclusivamente una política de robótica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acleary/act_vega_pick_and_place_old
- Dataset de entrenamiento: https://huggingface.co/datasets/acleary/vega_pick_and_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de datasets de LeRobot: https://huggingface.co/spaces/lerobot/visualize_dataset?path=acleary/vega_pick_and_place
