# maximellerbach/ora_omx_multicubes

## Resumen

`maximellerbach/ora_omx_multicubes` es un adaptador (policy) de robótica entrenado con LeRobot sobre el modelo base `lerobot/ora`, un modelo visión-lenguaje-acción (VLA) de Amazon FAR construido sobre un backbone Qwen3.5-9B. El modelo resuelve el problema de control robótico de extremo a extremo: recibe observaciones del robot (estado articular y dos cámaras) y emite comandos de acción de 6 dimensiones, ejecutando un episodio como una conversación multi-turno en la que alterna razonamiento en texto y acción mediante tokens decodificados por un códec aprendido.

Este adaptador concreto está especializado en una única tarea de manipulación: recoger cubos y colocarlos uno a uno en una zona azul, sobre un robot `omx_follower` con cámaras `wrist` y `top`. Se entrenó con 176 episodios y 137.392 fotogramas a 30 FPS del dataset `maximellerbach/omx_multicubes`, durante 10.000 pasos con batch size 4 y learning rate 1e-05.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de fine-tuning de un VLA de 9B parámetros para una tarea de imitación concreta, con licencia Apache 2.0 y un flujo de despliegue directo mediante la CLI de LeRobot. No es un modelo de propósito general, sino una policy de tarea específica lista para ejecutarse en hardware `omx_follower`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) sobre backbone Qwen3.5-9B; salida de acciones mediante códec aprendido |
| Parametros totales | No disponible (el backbone base es Qwen3.5-9B; el adaptador no declara recuento propio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (el modelo opera sobre instrucciones de tarea en inglés, p. ej. "pick all the cubes and place them one by one in the blue square") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,8 GB) |
| Tipo de robot | `omx_follower` |
| Cámaras | `wrist`, `top` |
| Entrada `observation.state` | STATE, forma `(6,)` |
| Entrada `observation.images.wrist` | VISUAL, forma `(3, 480, 640)` |
| Entrada `observation.images.top` | VISUAL, forma `(3, 480, 640)` |
| Salida `action` | ACTION, forma `(6,)` |
| Librería | lerobot (versión 0.7.2) |
| Modelo base | `lerobot/ora` (relación: adapter) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo base Ora es un VLA de Amazon FAR que utiliza un backbone Qwen3.5-9B y plantea la ejecución de un episodio como una conversación multi-turno: en cada paso el modelo elige entre razonar en texto o actuar emitiendo tokens de acción que un códec aprendido traduce a comandos continuos. Este repositorio es un adaptador fine-tuneado de ese base para una tarea concreta, por lo que hereda la arquitectura del backbone y añade la cabeza de acción específica del robot.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `maximellerbach/omx_multicubes`: 176 episodios, 137.392 fotogramas, 30 FPS, con la tarea "pick all the cubes and place them one by one in the blue square". La configuración declarada es de 10.000 pasos, batch size 4, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documentan detalles sobre datos de preentrenamiento del backbone, composición del dataset ni uso de RLHF o DPO en este adaptador.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones a partir de estado articular y dos vistas de cámara (muñeca y superior) a 480x640 y 30 FPS.
- Ejecución de instrucciones en lenguaje natural: la tarea se especifica como texto ("pick all the cubes and place them one by one in the blue square").
- Razonamiento intercalado con acción: el modelo base alterna razonamiento en texto y emisión de tokens de acción, lo que permite decisiones multi-paso dentro de un episodio.
- Política de imitación: entrenado por aprendizaje por imitación sobre demostraciones teleoperadas.
- Integración con LeRobot: compatible con `lerobot-rollout` para ejecución en robot y `lerobot-train` para fine-tuning adicional.
- No se documentan capacidades de visión general, tool calling, agentes de software, matemáticas ni multilingüismo más allá de la instrucción de tarea.

## Casos de uso

- Recogida y clasificación de cubos en un robot `omx_follower`: es el caso exacto para el que se entrenó; se ejecuta con `lerobot-rollout --policy.path=maximellerbach/ora_omx_multicubes` y la tarea textual, durante la duración deseada.
- Banco de pruebas para fine-tuning de VLA: sirve como referencia reproducible de un adaptador de Ora sobre un dataset pequeño (176 episodios) para validar pipelines de entrenamiento con LeRobot antes de escalar a tareas propias.
- Evaluación de generalización de políticas de imitación: al estar entrenado en una sola tarea, permite medir cuánto degrada el rendimiento al variar posiciones de cubos, iluminación o distractores.
- Prototipado de células de pick-and-place en laboratorio: útil para demostrar un flujo completo de captura de datos, entrenamiento y despliegue en un robot de bajo coste antes de invertir en datos a mayor escala.
- Integración en pipelines de investigación en robótica: el formato safetensors y la librería LeRobot facilitan cargar la policy en scripts propios de evaluación o en simuladores compatibles con las observaciones declaradas.
- Docencia y formación en VLA: ejemplo mínimo y bien documentado de cómo se define una policy (entradas, salidas, tarea, dataset) y cómo se lanza en hardware real con la CLI de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo pesa 5,8 GB en safetensors, lo que da una cota inferior aproximada para cargar los pesos; el backbone base es Qwen3.5-9B, por lo que se espera un consumo sensiblemente mayor en precisión completa.
- GPU recomendadas: no disponibles en la documentación. El comando de entrenamiento de ejemplo usa `--policy.device=cuda`.
- Cabe en GPU de consumo: no confirmado; depende del backbone de 9B y de la precisión usada, dato no documentado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta policy.
- Latencia y throughput: no disponibles. La policy está pensada para operar a 30 FPS según la tasa del dataset, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maximellerbach/ora_omx_multicubes` | No disponible (backbone Qwen3.5-9B) | No disponible | Manipulación pick-and-place en `omx_follower` | Apache 2.0 | Hugging Face, vía LeRobot |
| `lerobot/ora` (base) | Backbone Qwen3.5-9B | No disponible | VLA general de Amazon FAR | No disponible en la información | Hugging Face |
| Otras policies de LeRobot (p. ej. ACT, Diffusion Policy) | No disponible en la información | No disponible | Imitación robótica en tareas específicas | No disponible en la información | Hugging Face, vía LeRobot |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea ("pick all the cubes and place them one by one in the blue square") y un único tipo de robot (`omx_follower`); no se espera generalización a otras tareas sin fine-tuning.
- Sin evaluación publicada: no hay resultados de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de hardware y calibración: requiere el robot `omx_follower` con cámaras `wrist` y `top` en las resoluciones y nombres de observación exactos; cualquier cambio en montaje o calibración puede degradar el comportamiento.
- Dataset pequeño: 176 episodios y 137.392 fotogramas; es probable que la política sea sensible a variaciones de posición, iluminación o distractores no cubiertos en las demostraciones.
- Riesgo de alucinación en el razonamiento textual: el backbone es un modelo de lenguaje y puede generar razonamiento incorrecto antes de actuar; no hay mecanismos de verificación documentados.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `lerobot/ora` y el backbone Qwen3.5-9B pueden tener condiciones propias que conviene revisar antes de desplegar en producción.
- Tamaño del repo (5,8 GB) y backbone de 9B: el despliegue en hardware de consumo no está confirmado y puede requerir GPU dedicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maximellerbach/ora_omx_multicubes
- Modelo base: https://huggingface.co/lerobot/ora
- Dataset de entrenamiento: https://huggingface.co/datasets/maximellerbach/omx_multicubes
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=maximellerbach/omx_multicubes
- Proyecto Ora: https://ora-omni.github.io
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de Ora en LeRobot: https://huggingface.co/docs/lerobot/main/en/ora
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de policies: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
