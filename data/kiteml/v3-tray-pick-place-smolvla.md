# kiteml/V3-tray-pick-place-smolvla

## Resumen

`kiteml/V3-tray-pick-place-smolvla` es una política robótica de tipo VLA (Vision-Language-Action) obtenida mediante ajuste fino de `lerobot/smolvla_base` sobre el dataset propio `kiteml/so101-v3-tray-pick-place`. La entrena el usuario `kiteml` con su plataforma Kite y está pensada para una tarea concreta de *pick and place* de bandejas con un brazo robótico SO-101. No es un modelo de lenguaje general: es un checkpoint de control que recibe observaciones (estado articular de 6 dimensiones y dos cámaras de 480×640) y emite una acción de 6 dimensiones.

El modelo parte de la arquitectura SmolVLA descrita en el paper arXiv:2506.01844 y se distribuye en formato `safetensors` con la librería LeRobot. Los metadatos del Hub indican 450.046.176 parámetros y un tamaño de repositorio de 1,2 GB. Es relevante para desarrolladores de robótica que quieran reproducir o adaptar políticas VLA ligeras sobre hardware de bajo coste como el SO-101, aunque su alcance es muy específico y no publica métricas de éxito.

La ficha se basa únicamente en la información disponible del Hub y la model card; no hay datos de licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política VLA basada en modelo de visión-lenguaje-acción, paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | kiteml/so101-v3-tray-pick-place |
| Pasos de entrenamiento | 20.000 |
| Batch size | 64 |
| Entradas | observation.state (6), observation.images.top (3×480×640), observation.images.gripper (3×480×640) |
| Salida | action (6) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura SmolVLA del modelo base `lerobot/smolvla_base`, una política VLA diseñada para control robótico que combina percepción visual, comprensión de instrucciones en lenguaje y generación de acciones. La model card no detalla la configuración interna (número de capas, dimensión del transformer, tamaño del codificador visual ni si emplea componentes congelados), por lo que esos datos quedan como no disponibles.

El ajuste fino se realizó con la plataforma Kite sobre el dataset `kiteml/so101-v3-tray-pick-place`, durante 20.000 pasos con batch size 64. No se especifican hiperparámetros de optimización, composición del dataset, número de episodios ni si hubo etapas de RLHF o DPO. Tampoco se publica tasa de éxito del checkpoint, lo que impide evaluar su rendimiento real en la tarea.

## Capacidades

- Control robótico de tipo *pick and place* de bandejas con un brazo SO-101.
- Procesamiento de dos flujos visuales simultáneos: cámara cenital (`observation.images.top`) y cámara de pinza (`observation.images.gripper`), ambas a 480×640.
- Consumo de estado articular de 6 dimensiones y emisión de acciones de 6 dimensiones.
- Integración con el ecosistema LeRobot mediante `get_policy_class("smolvla")` y pre/postprocesadores.
- Capacidad de ser reentrenado o ajustado sobre nuevos datasets de LeRobot.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generación de texto libre ni multilingüismo; el modelo está orientado exclusivamente a la política de control.

## Casos de uso

- Automatización de una celda de laboratorio: el modelo puede ejecutar la tarea de recoger y colocar bandejas en un brazo SO-101, integrándose en un flujo de trabajo automatizado descrito en el repositorio `kite-ml/open-source-bio-lab`.
- Reproducción de experimentos de robótica: al estar basado en `lerobot/smolvla_base` y publicarse el dataset y el código, sirve como referencia para replicar el pipeline de entrenamiento con Kite o LeRobot.
- Punto de partida para ajuste fino en tareas similares: un equipo puede partir de este checkpoint y reentrenarlo con su propio dataset de manipulación de bandejas, reduciendo el coste frente a entrenar desde cero.
- Prototipado de políticas VLA en hardware de bajo coste: el tamaño de 450 M de parámetros y el formato safetensors permiten cargar el modelo en equipos modestos para pruebas de inferencia con LeRobot.
- Validación de pipelines de datos robóticos: el modelo permite comprobar que las observaciones (estado y dos cámaras) y las acciones del dataset se procesan correctamente de extremo a extremo.
- Educación e investigación en robótica: sirve como ejemplo didáctico de cómo se estructura una política VLA entrenada con LeRobot, incluyendo la definición de features de entrada y salida.
- Integración en sistemas de control con supervisión humana: el checkpoint puede desplegarse en un bucle de control donde un operador supervise las acciones emitidas antes de ejecutarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 450 M de parámetros en precisión completa (fp32) ocuparía aproximadamente 1,8 GB solo en pesos; en fp16/bf16, alrededor de 0,9 GB. Estas cifras son estimaciones generales y no proceden de la model card.
- GPU recomendadas: no disponible. El tamaño del checkpoint (1,2 GB en el repositorio) sugiere que puede ejecutarse en GPU de gama media o incluso en consumer GPU, pero no hay confirmación oficial.
- Cabe en consumer GPU: no disponible de forma explícita; por tamaño de parámetros, es plausible en tarjetas con 4-8 GB de VRAM, pero no está verificado.
- Opciones de despliegue: LeRobot (librería oficial indicada en la model card). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno natural de una política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/V3-tray-pick-place-smolvla | 450.046.176 | no disponible | Política VLA (pick and place, SO-101) | no disponible | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible | no disponible | Política VLA base | no disponible | Hugging Face (LeRobot) |
| Otros checkpoints SmolVLA de LeRobot | no disponible | no disponible | Política VLA | no disponible | Hugging Face (LeRobot) |

La comparación se limita al modelo base y a otros checkpoints de la familia SmolVLA, ya que no se dispone de datos de alternativas concretas en la información proporcionada. No hay cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo está entrenado para una tarea concreta (pick and place de bandejas con SO-101) y no es un modelo generalista.
- No se publica tasa de éxito ni métricas de evaluación, por lo que no hay evidencia cuantitativa de su fiabilidad en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en entornos productivos.
- Idiomas no disponibles: no aplica como modelo de lenguaje, pero no se documenta el formato de las instrucciones de tarea que acepta.
- Riesgo de alucinación en el sentido de acciones erróneas: como política de control, puede emitir acciones incorrectas ante observaciones fuera de distribución; se recomienda supervisión y límites de seguridad en el robot.
- Dependencia de LeRobot: la carga y el uso requieren la librería LeRobot y sus pre/postprocesadores; no es un checkpoint autónomo fuera de ese ecosistema.
- Dataset y hardware vinculados: el rendimiento depende de que las condiciones de cámara, iluminación y brazo coincidan con las del dataset `kiteml/so101-v3-tray-pick-place`.
- Sin datos de cuantización: no se documentan versiones GGUF ni cuantizadas, lo que limita opciones de despliegue en hardware muy restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/V3-tray-pick-place-smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/so101-v3-tray-pick-place
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Repositorio del proyecto: https://github.com/kite-ml/open-source-bio-lab
- Documentación de entrenamiento con Kite: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
