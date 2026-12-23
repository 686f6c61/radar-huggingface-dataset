# kiteml/v2-tray-pick-place-pi0_fast

## Resumen

`kiteml/v2-tray-pick-place-pi0_fast` es una política robótica de tipo vision-language-action (VLA) derivada de π0-FAST y ajustada mediante fine-tuning supervisado sobre el conjunto de datos `kiteml2/so101-pickup-tray`. La desarrolla el usuario `kiteml` (plataforma Kite) y está pensada para ejecutar tareas de pick-and-place de bandejas con un brazo robótico SO-101, tomando como entrada el estado articular y dos cámaras (vista superior y pinza) y produciendo comandos de acción de 6 dimensiones.

El modelo parte del checkpoint base `lerobot/pi0fast-base` y se entrena durante 5.000 pasos con tamaño de lote 1. Con 3.449.982.704 parámetros y un repositorio de 7,7 GB en formato safetensors, se integra en el ecosistema LeRobot de Hugging Face para inferencia y despliegue en robots reales.

Su relevancia es acotada: no es un modelo de propósito general, sino un checkpoint especializado y de bajo uso (6 descargas, 0 likes) que sirve como ejemplo reproducible de fine-tuning de π0-FAST con Kite y como punto de partida para políticas de manipulación con el brazo SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0-FAST (política vision-language-action; detalles internos no disponibles) |
| Parametros totales | 3.449.982.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería: lerobot) |
| Pipeline | robotics |
| Modelo base | lerobot/pi0fast-base |
| Dataset de entrenamiento | kiteml2/so101-pickup-tray |
| Pasos de entrenamiento | 5.000 |
| Tamaño de lote | 1 |
| Entrada `observation.state` | vector de dimensión 6 |
| Entrada `observation.images.top` | imagen 3×480×640 |
| Entrada `observation.images.gripper` | imagen 3×480×640 |
| Salida `action` | vector de dimensión 6 |
| Tamaño del repositorio | 7,7 GB |

## Arquitectura y entrenamiento

El modelo se basa en π0-FAST, una política de visión-lenguaje-acción presentada en el artículo arXiv:2501.09747. La model card no detalla la arquitectura interna (número de capas, tipo de atención, mecanismo de tokenización de acciones), por lo que esos datos se consideran no disponibles. Lo que sí se documenta es el esquema de entradas y salidas: el modelo consume el estado articular del robot (6 valores) junto con dos imágenes RGB de 480×640 píxeles (cámara superior y cámara de la pinza) y emite un vector de acción de 6 dimensiones.

El entrenamiento consiste en un fine-tuning desde `lerobot/pi0fast-base` sobre el dataset `kiteml2/so101-pickup-tray`, con 5.000 pasos y batch size 1. No se indica en la información disponible si hubo fases de RLHF, DPO u otro ajuste posterior, ni la composición del dataset (número de episodios, duración, distribución de tareas). Tampoco se publica tasa de éxito del checkpoint.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo SO-101 a partir de observaciones visuales y propioceptivas.
- Percepción visual dual: procesa simultáneamente una cámara cenital (`observation.images.top`) y una cámara en la pinza (`observation.images.gripper`), ambas a 480×640.
- Condicionamiento por estado articular: incorpora el vector `observation.state` de 6 valores como entrada.
- Tarea especializada: pick-and-place de bandejas, según el nombre del checkpoint y el dataset asociado.
- Integración con LeRobot: se carga mediante `get_policy_class("pi0_fast").from_pretrained(...)` y `make_pre_post_processors`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento; no disponibles.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo puede ejecutar la recogida y colocación de bandejas con un brazo SO-101 usando las dos cámaras como entrada, lo que permite montar una celda de manipulación reproducible con hardware de bajo coste.
- Banco de pruebas para fine-tuning de políticas VLA: al estar entrenado con Kite sobre un dataset público, sirve como referencia para validar pipelines de entrenamiento de π0-FAST antes de escalar a tareas propias.
- Investigación en imitación visual-motora: el checkpoint permite estudiar cómo una política VLA generalista se adapta a una tarea concreta con solo 5.000 pasos y batch size 1.
- Prototipado de clasificación y manipulación de objetos en bandeja: útil para experimentos académicos donde se necesita una política funcional sin entrenar desde cero.
- Evaluación de despliegue en LeRobot: permite probar el flujo completo de carga, preprocesado y postprocesado de políticas `pi0_fast` en un entorno controlado.
- Docencia y demostraciones de robótica: ejemplo práctico de cómo un modelo base de robótica se especializa en una tarea concreta y se publica en Hugging Face.
- Integración en cadenas de montaje sencillas: con la debida validación, podría emplearse como componente de una celda que recoja piezas de una bandeja y las coloque en otra posición fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 3,45 mil millones de parámetros en safetensors y un repositorio de 7,7 GB, la inferencia en precisión completa requeriría del orden de 7 GB solo para pesos, más memoria para las dos imágenes de entrada y el estado; no se confirma el dato.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; no disponible.
- Opciones de despliegue: LeRobot (librería oficial de carga e inferencia). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/v2-tray-pick-place-pi0_fast | 3.449.982.704 | no disponible | sin tasa de éxito publicada | no disponible | Hugging Face (LeRobot) |
| lerobot/pi0fast-base | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otras políticas VLA de robótica (p. ej. π0, π0-FAST originales) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con su modelo base `lerobot/pi0fast-base`, del que este checkpoint es un fine-tuning. No se dispone de datos de benchmarks ni de licencias para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para una única tarea (pick-and-place de bandejas con SO-101) y no se garantiza su generalización a otros objetos, configuraciones de cámara o brazos.
- Sin métricas de éxito: la model card no publica tasa de éxito, por lo que no hay evidencia cuantitativa de fiabilidad en producción.
- Licencia no disponible: no se especifica la licencia del checkpoint, lo que impide confirmar si el uso comercial está permitido. Debe verificarse antes de cualquier despliegue productivo.
- Dataset de entrenamiento pequeño en pasos: 5.000 pasos con batch size 1 es un ajuste ligero; puede haber sobreajuste o falta de robustez ante variaciones de iluminación, posición o tipo de bandeja.
- Riesgo de alucinación motora: como toda política VLA, puede generar acciones incorrectas o inseguras ante entradas fuera de distribución; requiere supervisión y límites de seguridad en el robot.
- Dependencia de LeRobot: la carga y el preprocesado dependen de la librería LeRobot y de la API `get_policy_class("pi0_fast")`; cambios de versión pueden romper la compatibilidad.
- Idiomas y contexto: no disponibles; no se documenta comportamiento multilingüe ni ventana de contexto textual.
- Uso muy limitado en la comunidad: 6 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- Sin información sobre cuantización: no se documentan versiones GGUF ni cuantizadas, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v2-tray-pick-place-pi0_fast
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Artículo π0-FAST: https://huggingface.co/papers/2501.09747
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de Kite para fine-tuning: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
