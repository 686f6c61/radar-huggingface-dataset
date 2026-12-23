# kiteml/close-box-pi0

## Resumen

`kiteml/close-box-pi0` es un checkpoint de política robótica basado en π0 (pi-zero), el modelo de visión-lenguaje-acción (VLA) desarrollado por Physical Intelligence y publicado en el paper arXiv:2410.24164. Lo publica el usuario `kiteml` como un fine-tuning de `lerobot/pi0_base` sobre el dataset propio `kiteml/dual-openyam-close-box`, orientado a la tarea concreta de cerrar una caja con dos brazos OpenYAM.

El modelo no es un modelo de lenguaje general, sino una política de control robótico que consume observaciones multimodales (tres cámaras RGB de 480×640 y un vector de estado de 14 dimensiones) y produce un vector de acción de 14 dimensiones. Se distribuye en formato safetensors con 4.028.019.472 parámetros y un tamaño de repositorio de 8,9 GB, y requiere la librería LeRobot para su carga y ejecución.

Su relevancia es acotada: es un checkpoint de nicho, con solo 5 descargas y sin tasa de éxito publicada, útil como ejemplo reproducible de fine-tuning de π0 con LeRobot y como referencia para quien quiera replicar el pipeline de entrenamiento sobre un dataset propio de manipulación bimanual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0 (VLA basada en flow matching, según el paper arXiv:2410.24164); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 4.028.019.472 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/pi0_base |
| Dataset de entrenamiento | kiteml/dual-openyam-close-box |
| Tamaño del repositorio | 8,9 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `lerobot/pi0_base`, la implementación de π0 en LeRobot. π0 es una política de visión-lenguaje-acción que combina un backbone de visión-lenguaje preentrenado con un módulo de acción entrenado mediante flow matching, lo que permite generar trayectorias de acción continuas de alta frecuencia. La información proporcionada no detalla la composición interna del backbone ni el número de capas o cabezas.

El fine-tuning se realizó durante 20.000 pasos con un batch size de 2 sobre el dataset `kiteml/dual-openyam-close-box`, usando la plataforma Kite. Las entradas del modelo son tres imágenes RGB (`observation.images.left_wrist`, `observation.images.right_wrist` y `observation.images.top`), cada una de 3×480×640, más un vector `observation.state` de 14 dimensiones; la salida es un vector `action` de 14 dimensiones, coherente con el control de dos brazos de 7 grados de libertad cada uno. No se indica en la información disponible si hubo fases adicionales de RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generación de acciones robóticas continuas de 14 dimensiones para control bimanual (dos brazos OpenYAM).
- Percepción multimodal basada en tres cámaras simultáneas: muñeca izquierda, muñeca derecha y vista cenital.
- Condicionamiento por estado propioceptivo de 14 dimensiones (`observation.state`).
- Ejecución de una tarea específica de manipulación: cerrar una caja.
- Integración nativa con el ecosistema LeRobot mediante `get_policy_class("pi0")` y los pre/postprocesadores asociados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento, por tratarse de una política robótica y no de un modelo conversacional.

## Casos de uso

- Automatización de empaquetado en línea de producción: el modelo recibe las tres vistas de cámara y el estado de los brazos y emite las 14 componentes de acción para cerrar una caja; su ventana de observación multimodal permite corregir la trayectoria en función de la posición real de las solapas.
- Punto de partida para fine-tuning en tareas bimanuales similares: al estar construido sobre `lerobot/pi0_base` y documentarse el pipeline con Kite y LeRobot, sirve como plantilla para entrenar políticas propias sobre datasets de manipulación con dos brazos.
- Evaluación comparativa de checkpoints π0: el autor referencia otro checkpoint (`kiteml/dual-openyam-close-box-pi0`) para la misma tarea, lo que permite comparar configuraciones de entrenamiento sobre el mismo dataset.
- Investigación en aprendizaje por imitación con LeRobot: el modelo se carga con la API estándar de políticas de LeRobot, lo que facilita reproducir experimentos y medir la influencia del número de pasos o del batch size.
- Teleoperación asistida y recogida de datos: puede integrarse en un bucle de control para ejecutar la tarea mientras se registran nuevas demostraciones que alimenten futuros fine-tunings.
- Docencia y prototipado en robótica: con 4.028 millones de parámetros y pesos en safetensors, es un ejemplo concreto de política VLA entrenada sobre un dataset pequeño, útil para ilustrar el flujo completo de datos, entrenamiento y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4.028 millones de parámetros en safetensors de precisión completa o media implica varios gigabytes de pesos (el repositorio ocupa 8,9 GB), a los que se suman las activaciones de las tres cámaras de 480×640; no se especifica la precisión de los pesos.
- GPU recomendadas: no disponibles. No se indica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: LeRobot (carga mediante `lerobot.policies.factory.get_policy_class("pi0")`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/close-box-pi0` | 4.028.019.472 | no disponible | sin tasa de éxito publicada | no disponible | Hugging Face, 5 descargas |
| `kiteml/dual-openyam-close-box-pi0` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor, misma tarea, model card más extensa) |
| `lerobot/pi0_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

Los tres modelos pertenecen a la misma familia π0 y comparten el mismo pipeline de LeRobot; la diferencia principal documentada es que `close-box-pi0` y `dual-openyam-close-box-pi0` están fine-tuneados sobre el dataset `kiteml/dual-openyam-close-box`, mientras que `lerobot/pi0_base` es el punto de partida genérico.

## Limitaciones y advertencias

- No se publica tasa de éxito ni métrica de evaluación alguna, por lo que no hay evidencia cuantitativa de que la política complete la tarea de forma fiable.
- La licencia no está disponible en la información proporcionada; no puede asumirse uso comercial sin verificarla en el repositorio.
- El modelo está especializado en una única tarea (cerrar una caja) con una configuración concreta de hardware (dos brazos OpenYAM y tres cámaras en posiciones específicas); no se documenta generalización a otras tareas, objetos o montajes.
- El entrenamiento se realizó con 20.000 pasos y batch size de 2, lo que sugiere un ajuste ligero sobre el modelo base; no se indica el tamaño del dataset ni su diversidad.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución; en robótica, la ausencia de evaluación de robustez implica riesgo de acciones erráticas ante variaciones de iluminación, posición de la caja o fallos de cámara.
- No hay información sobre idiomas ni sobre capacidades de lenguaje, ya que no es un modelo conversacional.
- El número de descargas (5) y de likes (0) indica que es un checkpoint poco validado por la comunidad.
- La fecha de creación indicada en los metadatos (2026-09-28) es posterior a la fecha de actualización (2026-12-23) en el orden mostrado; conviene verificar los metadatos en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/close-box-pi0
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/dual-openyam-close-box
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Paper de π0: https://huggingface.co/papers/2410.24164 (arXiv:2410.24164)
- Checkpoint alternativo del mismo autor: https://huggingface.co/kiteml/dual-openyam-close-box-pi0
- LeRobot: https://github.com/huggingface/lerobot
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
