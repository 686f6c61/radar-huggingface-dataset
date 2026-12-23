# kiteml/v1-tray-pick-place-pi05

## Resumen

`kiteml/v1-tray-pick-place-pi05` es un checkpoint de política robótica basado en π0.5 (pi05), el modelo vision-language-action (VLA) de Physical Intelligence, afinado por Kite sobre el conjunto de datos `kiteml2/so101-pickup-tray`. El modelo está especializado en la tarea de recoger y colocar una bandeja (pick and place) con un brazo robótico SO-101, y se distribuye en formato LeRobot para su uso directo con la librería homónima.

Se trata de un fine-tuning del modelo base `lerobot/pi05_base`, entrenado durante 5.000 pasos con tamaño de lote 2. A diferencia de los LLM de texto, su entrada combina estado propioceptivo del robot (6 dimensiones) con dos cámaras RGB de 480×640 (vista superior y de la pinza), y su salida es una acción de 6 dimensiones. Es relevante porque ejemplifica el flujo actual de políticas robóticas de código abierto: partir de un VLA preentrenado y adaptarlo a un robot concreto y una tarea concreta con un dataset pequeño.

El checkpoint ocupa 9,4 GB en el Hub y declara 4.143.404.816 parámetros en los metadatos. No publica tasa de éxito ni licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action, pi05) sobre base `lerobot/pi05_base` |
| Parametros totales | 4.143.404.816 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no es un modelo de texto general) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de π0.5, una política vision-language-action que combina un backbone de visión-lenguaje con un cabezal de acciones para control robótico. La model card no detalla la arquitectura interna del checkpoint; únicamente indica que parte de `lerobot/pi05_base` y que se entrenó con la librería LeRobot.

El entrenamiento se realizó sobre el dataset `kiteml2/so101-pickup-tray` durante 5.000 pasos con batch size 2, mediante la plataforma Kite. Las entradas declaradas son `observation.state` (vector de 6), `observation.images.top` (3×480×640) y `observation.images.gripper` (3×480×640); la salida es `action` (vector de 6). No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones para control de un brazo SO-101.
- Percepción visual a partir de dos cámaras RGB (vista superior y vista de pinza) a resolución 480×640.
- Condicionamiento en el estado propioceptivo del robot (6 dimensiones).
- Ejecución de la tarea específica de pick and place de una bandeja.
- Integración nativa con LeRobot mediante `get_policy_class("pi05")` y los pre/post-procesadores de la librería.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo se usa como política de control para que un SO-101 recoja una bandeja y la deposite en una posición objetivo, aprovechando las dos vistas de cámara para localizar el objeto y la pinza.
- Prototipado rápido de tareas con LeRobot: al cargarse con `get_policy_class("pi05").from_pretrained(repo_id)`, sirve como punto de partida para validar el pipeline de inferencia y los pre/post-procesadores antes de entrenar políticas propias.
- Base para fine-tuning adicional: el checkpoint puede usarse como inicialización para nuevas tareas del mismo robot, reduciendo el número de pasos necesarios frente a entrenar desde `lerobot/pi05_base`.
- Evaluación de datasets robóticos: permite reproducir el entrenamiento sobre `kiteml2/so101-pickup-tray` y comprobar la calidad de las demostraciones registradas.
- Demostraciones educativas de VLA: ilustra cómo un modelo vision-language-action recibe observaciones multimodales y emite acciones continuas, útil en cursos de robótica y aprendizaje por imitación.
- Integración en bancos de pruebas de manipulación: el modelo puede ejecutarse en un entorno simulado o real para medir tiempos de inferencia y comportamiento de la política en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 9,4 GB en safetensors, lo que da una referencia del orden de magnitud en precisión completa.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (librería oficial); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/v1-tray-pick-place-pi05` | 4.143.404.816 | no disponible | no disponible | no disponible | Hugging Face (7 descargas) |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint especializado en una única tarea (pick and place de bandeja) y un único robot (SO-101); no es un modelo generalista.
- No se publica tasa de éxito, por lo que no hay evidencia cuantitativa de su fiabilidad en producción.
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial.
- El entrenamiento es muy corto (5.000 pasos, batch size 2), lo que puede limitar la generalización a variaciones de posición, iluminación o tipo de bandeja.
- Requiere LeRobot y los pre/post-procesadores asociados; no es un modelo de texto que pueda desplegarse con servidores de inferencia estándar de LLM.
- Riesgo de alucinación en el sentido de acciones incorrectas o inseguras: al ser una política robótica, conviene validar en entorno simulado antes de operar hardware real.
- No se declaran sesgos ni idiomas; el modelo no procesa texto libre como un LLM convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v1-tray-pick-place-pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper de π0.5: https://huggingface.co/papers/2504.16054
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Kite: https://kiteml.com
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
