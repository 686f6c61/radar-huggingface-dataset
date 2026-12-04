# akshitgupta9162/smolvla-smoke

## Resumen

SmolVLA-smoke es un modelo de vision-lenguaje-accion (VLA) de tipo policy para robótica, desarrollado por el usuario akshitgupta9162 como un fine-tuning del modelo base `lerobot/smolvla_base` de Hugging Face. Se trata de un ajuste de muy pocos pasos (200 iteraciones) sobre el dataset `lerobot/libero`, por lo que su nombre ("smoke") sugiere que se trata de una prueba de humo o validación del pipeline de entrenamiento más que de un modelo destinado a producción. El modelo resuelve el problema de mapear observaciones visuales y de estado del robot a acciones motoras de 7 dimensiones para un brazo robótico Franka Panda.

El modelo se enmarca en la familia SmolVLA, presentada en el paper arXiv:2506.01844, que propone modelos VLA compactos y eficientes capaces de ejecutarse en hardware de consumo. Con 450 millones de parámetros y un tamaño de repositorio de 1,8 GB, SmolVLA-smoke hereda la arquitectura del modelo base pero con un entrenamiento mínimo sobre tareas de manipulación del benchmark LIBERO.

Es relevante ahora porque ejemplifica el flujo de trabajo de LeRobot para el ajuste de políticas robóticas de imitación, y porque permite evaluar rápidamente la integración de un pipeline de entrenamiento con el ecosistema LeRobot 0.7.1. No obstante, al tratarse de un smoke test con solo 200 pasos, sus capacidades reales de manipulación son muy limitadas y no debe confundirse con el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | panda (Franka Panda) |
| Camaras de entrada | image, image2 (3, 256, 256) |
| Estado de entrada | observation.state (8,) |
| Salida de accion | action (7,) |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | lerobot/libero (1693 episodios, 273465 frames, 10 FPS) |
| Pasos de entrenamiento | 200 |
| Batch size | 64 |
| Optimizador | adamw |
| Learning rate | 0.0001 |
| Seed | 1000 |
| Version de LeRobot | 0.7.1 |
| Tamano del repo | 1,8 GB |

## Arquitectura y entrenamiento

SmolVLA-smoke hereda la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un modelo de vision-lenguaje-accion compacto que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para producir comandos motores a partir de observaciones multimodales. El modelo consume dos flujos de imagen de 256x256 píxeles y un vector de estado de 8 dimensiones, y produce un vector de acción de 7 dimensiones, típico de un efector final de brazo robótico (posición y orientación más apertura de pinza).

El entrenamiento se realizó mediante imitación supervisada sobre el dataset `lerobot/libero`, que contiene 1693 episodios y 273465 frames a 10 FPS, cubriendo 40 tareas de manipulación como colocar tazas, abrir cajones, apilar objetos o encender la cocina. La configuración es extremadamente corta: 200 pasos con batch de 64, optimizador AdamW y learning rate 1e-4, lo que corresponde a un ajuste de validación más que a un entrenamiento convergido. No se dispone de información sobre la composición exacta del dataset más allá de las tareas listadas, ni sobre si hubo RLHF o DPO (en robótica de imitación no es lo habitual).

## Capacidades

- Generación de acciones motoras de 7 dimensiones para un brazo Franka Panda a partir de observaciones visuales y de estado.
- Procesamiento multimodal: dos cámaras RGB de 256x256 y un vector de estado de 8 dimensiones.
- Ejecución de tareas de manipulación del benchmark LIBERO, como colocar objetos en cestas, abrir cajones o apilar recipientes.
- Integración con el ecosistema LeRobot para rollout y entrenamiento mediante CLI (`lerobot-rollout`).
- Capacidad de fine-tuning adicional sobre nuevos datasets de imitación.
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües ni modo de razonamiento explícito; es un modelo puramente de política robótica.

## Casos de uso

- Validación de pipelines de entrenamiento: sirve como prueba de humo para verificar que la instalación de LeRobot 0.7.1, la carga del dataset LIBERO y el bucle de entrenamiento funcionan correctamente antes de lanzar entrenamientos largos.
- Pruebas de integración con robot Franka Panda: permite comprobar la comunicación entre el modelo, las cámaras y el controlador del robot en un entorno de laboratorio sin invertir en un entrenamiento completo.
- Docencia y formación: útil para demostrar el flujo completo de imitación en robótica (grabación de datos, entrenamiento, rollout) con un coste computacional mínimo.
- Benchmarking de infraestructura: al tener solo 450M de parámetros, permite medir latencia y throughput de inferencia en distintas GPUs y configuraciones de despliegue.
- Desarrollo de herramientas de visualización: sirve para probar visores de políticas y depuradores de acciones en el ecosistema LeRobot.
- Base para experimentos de fine-tuning: punto de partida para ajustes posteriores con más pasos sobre tareas específicas, aunque se recomienda partir del modelo base original `lerobot/smolvla_base`.
- Reproducción de experimentos: permite reproducir la configuración exacta (seed 1000, lr 1e-4, batch 64) para comparar resultados entre versiones de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito en tareas LIBERO ni comparaciones con otros modelos, y dado que el entrenamiento es de solo 200 pasos, no es esperable un rendimiento competitivo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 450M de parámetros, en fp32 ocuparía aproximadamente 1,8 GB de pesos; en fp16 unos 0,9 GB; en cuantización de 8 bits unos 0,45 GB. A esto hay que sumar el coste de los dos codificadores visuales y el estado de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, como RTX 3060, RTX 4060, RTX 4090; en el ámbito profesional, A100 o H100 no son necesarias pero funcionarían.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: LeRobot con `lerobot-rollout` para ejecución sobre robot; el formato safetensors es compatible con PyTorch estándar. No se ha documentado soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje, no a políticas VLA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akshitgupta9162/smolvla-smoke | 450M | no disponible | no disponible (smoke test, 200 pasos) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible en la informacion | apache-2.0 (segun repo base) | Hugging Face |
| SmolVLA (paper arXiv:2506.01844) | compacto (familia) | no disponible | competitivo segun paper | no disponible en la informacion | paper |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas como OpenVLA o RT-2, ya que no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento de solo 200 pasos: el modelo no ha convergido y su rendimiento en tareas reales será muy bajo; no debe usarse en producción.
- Sesgos conocidos: no documentados, pero al entrenarse sobre LIBERO hereda los sesgos de ese dataset (entorno de cocina simulado, objetos específicos).
- Riesgo de alucinación: en el contexto de políticas robóticas, se traduce en acciones erráticas o inseguras; no debe ejecutarse en robots reales sin supervisión.
- Limitaciones de contexto o idioma: no aplica directamente, pero el modelo no procesa instrucciones en lenguaje natural de forma explícita en esta configuración; las tareas están codificadas en el dataset.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones; verificar antes de uso comercial.
- Caveat importante: el nombre "smoke" indica que es una prueba de humo; para uso real se recomienda el modelo base `lerobot/smolvla_base` o un fine-tuning con muchos más pasos.
- Sin métricas de evaluación publicadas: imposible verificar su calidad objetivamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshitgupta9162/smolvla-smoke
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset LIBERO: https://huggingface.co/datasets/lerobot/libero
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/libero
