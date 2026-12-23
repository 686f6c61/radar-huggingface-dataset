# kiteml/V3-tray-pick-place-pi0_fast

## Resumen

kiteml/V3-tray-pick-place-pi0_fast es una política robótica de tipo vision-language-action (VLA) obtenida mediante ajuste fino de π0-FAST (lerobot/pi0fast-base) sobre el conjunto de datos kiteml/so101-v3-tray-pick-place. Está desarrollada por kiteml y se distribuye en la biblioteca LeRobot de Hugging Face con el pipeline `robotics`. El modelo resuelve una tarea concreta de manipulación: recoger y colocar objetos en una bandeja (tray pick and place) con un brazo robótico SO-101.

La relevancia práctica reside en que ejemplifica el flujo actual de políticas robóticas de código abierto: un modelo base preentrenado de π0-FAST, ajustado con 5.000 pasos y batch size 1 sobre un dataset propio, y publicado con los artefactos necesarios para ejecutarlo con LeRobot. El checkpoint tiene 3.449.982.704 parámetros según los metadatos del Hub y un tamaño de repositorio de 7,7 GB en formato safetensors.

Al tratarse de un ajuste fino de una tarea muy específica y con solo 5 descargas y 0 likes en el momento de la consulta, debe entenderse como un checkpoint experimental o de referencia, no como un modelo generalista de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0-FAST (política vision-language-action, familia Pi0; detalles internos no disponibles en la model card) |
| Parametros totales | 3.449.982.704 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 7,7 GB) |
| Entradas | observation.state (6), observation.images.top (3×480×640), observation.images.gripper (3×480×640) |
| Salidas | action (6) |
| Biblioteca | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/pi0fast-base |
| Dataset de entrenamiento | kiteml/so101-v3-tray-pick-place |
| Pasos de entrenamiento | 5.000 |
| Batch size | 1 |

## Arquitectura y entrenamiento

El modelo pertenece a la familia π0-FAST, referenciada en el paper arXiv:2501.09747. Se trata de una política vision-language-action que recibe observaciones multimodales (dos cámaras de 480×640 píxeles, una superior y otra en el gripper, más un vector de estado de 6 dimensiones) y produce un vector de acción de 6 dimensiones. La model card no detalla la arquitectura interna del backbone ni el mecanismo exacto de tokenización de acciones de π0-FAST, por lo que esos datos figuran como no disponibles.

El entrenamiento consistió en un ajuste fino supervisado desde lerobot/pi0fast-base sobre el dataset kiteml/so101-v3-tray-pick-place, con 5.000 pasos y batch size 1, gestionado mediante la plataforma Kite. No se documenta en la información disponible si hubo fases de RLHF, DPO u otro tipo de optimización posterior, ni la composición del dataset (número de episodios, horas de demostración o diversidad de escenarios).

## Capacidades

- Generación de acciones de manipulación robótica de 6 grados de libertad a partir de observaciones visuales y de estado.
- Política condicionada por dos vistas de cámara simultáneas (vista superior y vista del gripper).
- Ejecución de la tarea específica de recoger y colocar en bandeja (tray pick and place) con un brazo SO-101.
- Integración nativa con LeRobot mediante `get_policy_class("pi0_fast")` y los pre/post-procesadores del paquete.
- Capacidad de reentrenamiento: el checkpoint puede servir como punto de partida para nuevos ajustes finos sobre otros datasets de LeRobot.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Automatización de laboratorio con brazo SO-101: el modelo puede controlar el brazo para trasladar muestras o tubos de una posición a una bandeja, aprovechando las dos vistas de cámara para localizar el objeto y el gripper.
- Reproducción de experimentos de robótica de código abierto: sirve como referencia ejecutable del flujo completo (dataset, entrenamiento con Kite, evaluación con LeRobot) para investigadores que quieran replicar el pipeline.
- Punto de partida para ajuste fino en tareas análogas: al estar basado en lerobot/pi0fast-base, puede reentrenarse con un dataset propio de pick and place para adaptar la política a otra bandeja, otro objeto o distinta iluminación.
- Docencia y prototipado en robótica: permite demostrar una política VLA funcional con hardware de bajo coste (SO-101) y sin infraestructura de entrenamiento propia.
- Integración en pipelines de evaluación de LeRobot: el checkpoint puede cargarse con los pre/post-procesadores estándar para medir tasas de éxito en entornos simulados o reales.
- Base para comparativas de políticas: al compartir modelo base con otros checkpoints de la familia π0-FAST, permite comparar el efecto de distintos datasets y presupuestos de entrenamiento (aquí, 5.000 pasos con batch size 1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 3.449.982.704 parámetros en safetensors (7,7 GB de repo), una carga en precisión completa requeriría del orden de 7 GB solo de pesos, más el overhead de las dos imágenes de entrada; los requisitos exactos de memoria no están documentados.
- GPU recomendadas: no disponible. Por tamaño de pesos, cabría esperar viabilidad en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100), pero el autor no publica requisitos.
- Cabe en GPU consumer: no confirmado; el tamaño de pesos (7,7 GB) es compatible con GPUs de 12-16 GB o superiores si se dispone de cuantización o carga en menor precisión, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: LeRobot (requisito explícito de la model card). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que además no son el entorno habitual para políticas robóticas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/V3-tray-pick-place-pi0_fast | 3.449.982.704 | no disponible | Tray pick and place con SO-101 | no disponible | Hugging Face (5 descargas) |
| lerobot/pi0fast-base | no disponible | no disponible | Política base π0-FAST | no disponible | Hugging Face (modelo base) |
| Otros checkpoints de la familia π0-FAST | no disponible | no disponible | Tareas específicas de manipulación | no disponible | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: no se han publicado tasas de éxito ni benchmarks para este checkpoint, y la información proporcionada no incluye métricas de los modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay análisis de sesgos en la documentación.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de acciones erróneas o inseguras en el robot, especialmente fuera de la distribución del dataset de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan; el modelo no es de propósito lingüístico.
- Restricciones de licencia: la licencia figura como no disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Tasa de éxito no publicada: la model card indica explícitamente que no se publica tasa de éxito, lo que impide valorar su fiabilidad en producción.
- Entrenamiento muy corto: 5.000 pasos con batch size 1 es un presupuesto reducido, lo que sugiere un ajuste fino limitado y posible sobreajuste al dataset concreto.
- Especificidad de hardware: la política está entrenada para un brazo SO-101 y un montaje de cámaras concreto (top y gripper a 480×640); no es transferible sin reentrenamiento.
- Adopción mínima: 5 descargas y 0 likes en el Hub; no hay evidencia comunitaria de validación independiente.
- Datos incompletos: arquitectura interna, cuantizaciones, contexto y licencia no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/V3-tray-pick-place-pi0_fast
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/so101-v3-tray-pick-place
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Paper π0-FAST: https://huggingface.co/papers/2501.09747
- LeRobot (biblioteca): https://github.com/huggingface/lerobot
- Repositorio del proyecto: https://github.com/kite-ml/open-source-bio-lab
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
