# juby0223/act_cupstacking_v2

## Resumen

`act_cupstacking_v2` es una política de imitación (imitation learning) para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente en el paper arXiv 2304.13705. El modelo lo desarrolla el usuario `juby0223` y se ha entrenado y subido a Hugging Face mediante el framework LeRobot de Hugging Face. Su tarea concreta es el apilado de vasos (cup stacking), a partir de un dataset propio de demostraciones teleoperadas (`juby0223/cupstacking_sm_v2`).

A diferencia de un modelo de lenguaje, este artefacto no genera texto ni razona: es un controlador neuronal que, dada una observación visual y el estado del robot, predice secuencias cortas de acciones (action chunks) para ejecutar sobre un brazo robótico. Con 51.673.736 parámetros (~51,7 M) y un repositorio de 0,2 GB, es un modelo pequeño y ligero, pensado para inferencia en tiempo real sobre hardware de consumo.

Es relevante ahora porque ejemplifica el flujo actual de robótica open source: entrenar políticas de imitación con LeRobot, publicarlas en el Hub y desplegarlas sobre robots de bajo coste tipo SO-100/SO-101. No obstante, al ser un modelo de autor individual, sin descargas ni validación externa, debe tratarse como un experimento reproducible más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT), política de imitación |
| Parametros totales | 51.673.736 (~51,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre observaciones por paso) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación que, en lugar de predecir una única acción por paso, predice un chunk de varias acciones futuras. Internamente combina un codificador visual (típicamente ResNet) con un transformer que modela la secuencia de observaciones y acciones, y emplea una cabeza de estilo CVAE para capturar la multimodalidad de las demostraciones humanas. Esta formulación reduce el error de compounding y suaviza el control, lo que se traduce en tasas de éxito altas en tareas de manipulación fina.

El entrenamiento se realizó con LeRobot sobre el dataset `juby0223/cupstacking_sm_v2`, compuesto por demostraciones teleoperadas de la tarea de apilado de vasos. No se documentan en la información disponible el número de episodios, la composición exacta del dataset, ni si hubo aumentos de datos o ajustes de hiperparámetros más allá de los valores por defecto del pipeline `lerobot-train`. Tampoco se indica el robot objetivo exacto, aunque el ejemplo de evaluación de la model card referencia `so100_follower`.

## Capacidades

- Control robótico de manipulación: predice chunks de acciones para ejecutar la tarea de apilado de vasos.
- Imitación a partir de demostraciones teleoperadas (behavior cloning con ACT).
- Procesamiento de observaciones visuales y estado del robot como entrada.
- Ejecución en tiempo real sobre robots de bajo coste (SO-100 y compatibles con LeRobot).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de apilado de vasos en laboratorio: el modelo ejecuta la política entrenada sobre un brazo SO-100 para reproducir la tarea de forma autónoma tras la fase de teleoperación.
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline `lerobot-train` y `lerobot-record` con un dataset propio.
- Base para fine-tuning en tareas similares: al ser una política ACT pequeña (~51,7 M de parámetros), puede reentrenarse con nuevos datasets de manipulación de objetos.
- Docencia y prototipado en robótica: permite demostrar el ciclo completo teleoperación → entrenamiento → despliegue en hardware asequible.
- Evaluación comparativa de métodos de imitación: útil como línea base ACT frente a otras políticas (Diffusion Policy, VQ-BeT) en tareas de pick-and-place.
- Investigación en control visual: permite estudiar el efecto del chunking de acciones y del codificador visual en tareas de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~51,7 M de parámetros, los pesos en FP32 ocupan aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); también es viable en CPU para inferencia puntual, aunque con mayor latencia.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cupstacking_v2 | ~51,7 M | ACT (imitación) | No aplica | Apache 2.0 | Hugging Face (0 descargas) |
| Políticas ACT de referencia LeRobot | ~51 M (típico) | ACT (imitación) | No aplica | Apache 2.0 | Hugging Face / GitHub LeRobot |
| Diffusion Policy | No disponible | Política de difusión | No aplica | No disponible | Repos académicos |
| VQ-BeT | No disponible | Behavior transformer | No aplica | No disponible | Repos académicos |

La comparación se limita a la categoría (políticas de imitación para robótica); no se dispone de métricas de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada únicamente para la tarea de apilado de vasos del dataset `cupstacking_sm_v2`; no generaliza a otras tareas sin reentrenamiento.
- Sin validación externa: 0 descargas y 0 likes; no hay evidencia pública de éxito en despliegues distintos del autor.
- Dependencia del entorno: el rendimiento depende de la cámara, la iluminación, la posición del robot y las condiciones del dataset de entrenamiento.
- Riesgo de sobreajuste al dataset: al no documentarse el tamaño ni la diversidad de las demostraciones, es probable que la política falle ante variaciones de objetos o posiciones.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin información sobre sesgos, alucinación o idiomas: no aplica en el sentido habitual, pero conviene señalar la ausencia de documentación sobre robustez y seguridad física del robot.
- Caveat de producción: no debe desplegarse en entornos reales sin supervisión y sin una evaluación propia de la tasa de éxito y de los modos de fallo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juby0223/act_cupstacking_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/juby0223/cupstacking_sm_v2
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv 2304.13705)
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
