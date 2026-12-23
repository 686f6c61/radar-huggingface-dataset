# kiteml/close-box-pi05

## Resumen

`kiteml/close-box-pi05` es un checkpoint de política robótica basado en π0.5 (pi05), el modelo de visión-lenguaje-acción (VLA) de Physical Intelligence, ajustado mediante fine-tuning por Kite (kiteml) sobre el dataset `kiteml/dual-openyam-close-box`. La tarea concreta es cerrar una caja utilizando dos brazos robóticos OpenYAM en configuración bimanual. El modelo parte de los pesos base `lerobot/pi05_base` y se distribuye en formato LeRobot, con un total de 4.143.404.816 parámetros y un repositorio de 9,4 GB.

El interés de esta ficha es doble: por un lado, documenta un ejemplo real de fine-tuning de un VLA de última generación para una tarea de manipulación bimanual con hardware de bajo coste (OpenYAM); por otro, ilustra el flujo de trabajo de Kite sobre LeRobot, que permite pasar de un dataset de demostraciones a una política desplegable. El modelo es relevante ahora porque π0.5 representa la línea de modelos fundacionales de robótica que combinan percepción visual multi-cámara, estado propioceptivo y generación de acciones en un único transformer, y porque su ecosistema (LeRobot) está estandarizando el formato de checkpoints y datasets para robótica open source.

Se trata de un checkpoint muy específico, con solo 3 descargas y sin tasa de éxito publicada, por lo que debe evaluarse como un artefacto de investigación o de demostración, no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en π0.5, transformer con codificador visual y cabeza de acciones; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.143.404.816 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles (modelo de robótica; no aplica el concepto de idioma en el sentido habitual) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/pi05_base`, la implementación en LeRobot de π0.5 (paper arXiv:2504.16054). π0.5 es una política de visión-lenguaje-acción que recibe observaciones visuales de varias cámaras junto con el estado propioceptivo del robot y produce un vector de acciones. En este checkpoint concreto, las entradas son tres imágenes RGB de 3×480×640 (`observation.images.left_wrist`, `observation.images.right_wrist` y `observation.images.top`), un vector `observation.state` de dimensión 14 y una salida `action` también de dimensión 14, correspondiente a los dos brazos OpenYAM (7 grados de libertad por brazo).

El entrenamiento se realizó sobre el dataset `kiteml/dual-openyam-close-box` durante 5.000 pasos con un tamaño de lote de 2. No se documenta en la información disponible el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por imitación con objetivos auxiliares. Tampoco se detallan innovaciones técnicas específicas del checkpoint más allá de las propias de π0.5 (que en el paper original incluye entrenamiento multi-tarea y transferencia entre tareas, aunque esos detalles no se reproducen aquí). El autor indica explícitamente que no publica tasa de éxito para este checkpoint, lo que impide valorar la calidad del ajuste.

## Capacidades

- Generación de acciones robóticas continuas de 14 dimensiones para control bimanual de dos brazos OpenYAM.
- Percepción visual multi-cámara: procesa simultáneamente vistas de muñeca izquierda, muñeca derecha y vista cenital a resolución 480×640.
- Fusión de estado propioceptivo (14 dimensiones) con observaciones visuales para producir acciones condicionadas.
- Ejecución de una tarea específica de manipulación: cerrar una caja con dos brazos.
- Integración con el ecosistema LeRobot mediante `get_policy_class("pi05")` y los pre/post-procesadores asociados.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes conversacionales ni procesamiento de lenguaje natural; es un modelo de política, no un modelo de lenguaje de propósito general.
- Capacidades multilingües: no aplicables / no disponibles.

## Casos de uso

- Automatización de empaquetado en línea de montaje: el modelo recibe las tres vistas de cámara y el estado de los brazos y genera las 14 acciones necesarias para cerrar una caja; es adecuado porque está entrenado específicamente sobre demostraciones de esa tarea con el mismo hardware OpenYAM.
- Investigación en manipulación bimanual: sirve como punto de partida para estudiar transferencia de políticas VLA a tareas de coordinación entre dos brazos, dado que parte de `lerobot/pi05_base` y se ajusta con 5.000 pasos sobre un dataset propio.
- Benchmark de fine-tuning en LeRobot: permite reproducir el flujo completo (dataset → entrenamiento con Kite → checkpoint → inferencia con `get_policy_class`) y comparar con el checkpoint hermano `kiteml/dual-openyam-close-box-pi05`, que tiene una model card más extensa.
- Prototipado de células robotizadas de bajo coste: al usar brazos OpenYAM, el modelo encaja en laboratorios o startups que no pueden acceder a brazos industriales, y permite validar la viabilidad de una tarea de cierre de caja antes de escalar.
- Generación de datos sintéticos o aumento de datasets: las trayectorias producidas por la política pueden usarse para comparar con demostraciones humanas y detectar modos de fallo en el cierre de cajas.
- Educación y demostraciones: el checkpoint y su dataset asociado sirven como ejemplo didáctico de cómo se estructura un dataset LeRobot (features de imágenes, estado y acción) y cómo se entrena una política VLA.
- Evaluación de robustez perceptual: al exponer tres cámaras simultáneas, puede emplearse para analizar cómo afectan oclusiones o cambios de iluminación en la vista cenital a la política resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No success rate is published for this checkpoint." No hay datos de MMLU, HumanEval, GSM8K ni métricas de éxito en la tarea de cierre de caja.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño del checkpoint (4.143.404.816 parámetros y 9,4 GB de repositorio), la inferencia en precisión nativa requiere del orden de 8-10 GB de VRAM solo para pesos, más el coste de los tres codificadores visuales y los buffers de activación; esta cifra es una estimación, no un dato publicado.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo, cabría esperar que funcione en GPUs de gama alta de consumo (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100), pero el autor no documenta requisitos.
- ¿Cabe en consumer GPU?: no confirmado. El tamaño de pesos (≈9,4 GB en el repo) sugiere que sí en GPUs con 16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: LeRobot (librería oficial, con `get_policy_class("pi05").from_pretrained(repo_id)` y `make_pre_post_processors`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son el runtime natural para políticas robóticas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/close-box-pi05` | 4.143.404.816 | no disponible | Cerrar caja con dos brazos OpenYAM | no disponible | Hugging Face (3 descargas) |
| `kiteml/dual-openyam-close-box-pi05` | no disponible | no disponible | Misma tarea, checkpoint hermano con model card más extensa | no disponible | Hugging Face |
| `lerobot/pi05_base` | no disponible | no disponible | Política VLA base π0.5 para fine-tuning | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints, ya que ninguno publica tasa de éxito en la información proporcionada.

## Limitaciones y advertencias

- No se publica tasa de éxito ni métricas de evaluación: no hay evidencia cuantitativa de que la política cierre la caja de forma fiable.
- Entrenamiento muy corto (5.000 pasos, batch size 2): el ajuste puede estar infraentrenado o sobreajustado al dataset `kiteml/dual-openyam-close-box`, cuya composición y tamaño no se detallan.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar con el autor antes de cualquier despliegue productivo.
- Especialización extrema: el modelo solo está ajustado para la tarea de cierre de caja con dos brazos OpenYAM y las features exactas documentadas (tres cámaras 480×640, estado y acción de 14 dimensiones); cambiar la configuración de sensores o el hardware invalida su uso.
- Dependencia de LeRobot: la inferencia requiere la librería `lerobot` y los pre/post-procesadores del checkpoint; no hay formatos alternativos documentados.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política aprendida por imitación, puede generar trayectorias plausibles pero inseguras ante distribuciones de entrada fuera del dataset de entrenamiento; no se documentan mecanismos de seguridad ni límites de fuerza.
- Sin información sobre sesgos: no aplica el concepto habitual de sesgo lingüístico, pero sí existe sesgo de dominio (condiciones de iluminación, posiciones de caja y objetos vistas en el dataset).
- Modelo con muy poca tracción (3 descargas, 0 likes): no hay comunidad que haya validado el checkpoint, por lo que conviene tratar los resultados como preliminares.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/close-box-pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/dual-openyam-close-box
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Checkpoint hermano: https://huggingface.co/kiteml/dual-openyam-close-box-pi05
- Paper de π0.5: https://huggingface.co/papers/2504.16054
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de Kite para entrenamiento: https://docs.kiteml.com/platform-api/training-runs
- Sitio de Kite: https://kiteml.com
