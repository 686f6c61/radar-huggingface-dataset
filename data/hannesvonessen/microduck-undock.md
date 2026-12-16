# HannesVonEssen/microduck-undock

## Resumen

microduck-undock es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot Microduck, un pequeño robot con capacidad de desplazamiento. La política resuelve una tarea concreta: lograr que el robot, sentado en la base de carga MicroDock v3, se desenganche del imán que sujeta el conector USB-C y se desplace hacia delante de forma fiable. Sustituye a la política anterior (`scoot_undock.onnx`), que aplicaba empuje suave y podía quedarse atascada contra el imán.

El modelo se ha desarrollado con mjlab (entorno de simulación MuJoCo para aprendizaje por refuerzo) y se distribuye en formato ONNX para su ejecución en el runtime robótico. La política recibe 61 observaciones y produce 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el artefacto. Es relevante porque demuestra un caso de uso muy específico de RL aplicado a robótica de bajo coste, con métricas de éxito en simulación muy superiores a la política anterior (200/200 frente a 134-163/200 según la fuerza del imán).

La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB, lo que indica un artefacto de pesos muy ligero, coherente con una política de red neuronal pequeña para control de bajo nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control robótico (entrenada con RL en mjlab/MuJoCo); arquitectura interna no especificada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control en tiempo real a 50 Hz) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red neuronal de control entrenada con aprendizaje por refuerzo en mjlab, un entorno de simulación basado en MuJoCo. El entrenamiento parte de la política v2 (`scoot_undock`) y se afina en una simulación del capó (hood) de la MicroDock v3, incluyendo el capó sobre sus muelles, el imán que atrae la punta del conector en cada paso de física y estados iniciales acoplados obtenidos de acoplamientos simulados. El checkpoint de entrenamiento corresponde a la iteración 2300 del entorno `Mjlab-UndockHood-Flat-MicroDuck`, cuyo entorno de entrenamiento no está publicado.

La política opera con 61 observaciones de entrada y 14 acciones de salida a 50 Hz. El normalizador de observaciones está integrado en el artefacto, y el archivo `config.json` contiene el orden de articulaciones y los offsets a los que se suman las acciones. Fue entrenada con las reglas de objetivo del runtime tal como robotd las aplica por defecto: acciones escaladas por 7.4 V dividido por el voltaje de la batería y un filtro paso bajo sobre los objetivos (cabeza 0.5, patas 0.7). Cualquier otro runtime debe replicar estas reglas para obtener el comportamiento esperado.

## Capacidades

- Control robótico de desacoplamiento: ejecuta un movimiento decisivo hacia delante para salir del imán de la MicroDock v3 en una fracción de segundo.
- Desplazamiento a velocidad controlada: avanza a 5 cm/s durante 4 s y devuelve el robot a la posición de sentado.
- Robustez frente a variaciones del entorno: mantiene el éxito con fricción del asiento de 0.25 y 0.7, batería entre 7.0 y 8.2 V, holgura de engranajes y un imán que se desvanece rápidamente.
- Integración con el runtime robotd mediante el comando `robotctl policy add undock`.
- Ejecución en tiempo real a 50 Hz con observaciones normalizadas integradas.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión, tool calling ni razonamiento multilingüe.

## Casos de uso

- Desacoplamiento automático de la base de carga: la política se ejecuta al inicio de una rutina de operación para que el robot salga del imán de la MicroDock v3 y quede libre para desplazarse. Es adecuada porque su primer movimiento es una sacudida decisiva que supera la fuerza del imán (4.1 N del par de imanes v3) en una fracción de segundo.
- Rutinas de carga y descarga en flotas de robots de bajo coste: integrada en el runtime robotd, permite ciclos repetidos de acoplamiento y desacoplamiento sin intervención humana, con una tasa de éxito de 200/200 en simulación frente a 134-163/200 de la política anterior.
- Validación de políticas en simulación antes de despliegue real: dado que el modelo se ha probado en MuJoCo con variaciones de fricción, voltaje y holgura de engranajes, sirve como referencia para comparar políticas candidatas en el mismo entorno simulado.
- Investigación en RL aplicado a robótica de bajo coste: el artefacto y su procedimiento de entrenamiento (fine-tuning desde v2 en mjlab) son un ejemplo reproducible de cómo una política pequeña resuelve una tarea de contacto físico con un imán.
- Desarrollo de hardware de bases de carga: los resultados frente a imanes de 4.1 N, 6 N y 8 N permiten dimensionar el imán de una nueva base de carga sabiendo a partir de qué fuerza la política deja de ser fiable.
- Integración en pipelines de prueba de robots: el formato ONNX y la interfaz de 61 observaciones / 14 acciones a 50 Hz permiten ejecutar la política en bancos de pruebas con el runtime robotd antes de pasar a hardware real.

## Benchmarks y rendimiento

Resultados en simulación (MuJoCo) desde 200 estados acoplados de la MicroDock v3, bajo las reglas del runtime: número de episodios en los que el robot se desengancha del imán, se levanta y se marcha.

| Imán | v2 `scoot_undock` | `microduck-undock` |
|---|---|---|
| 4.1 N (par de imanes de la v3) | 163/200 | 200/200 |
| 6 N, atracción que se desvanece lentamente | 138/200 | 200/200 |
| 8 N | 134/200 | 200/200 |

También mantuvo el rendimiento con fricción del asiento de 0.25 y 0.7, batería a 7.0 y 8.2 V, holgura de engranajes y un imán que se desvanece rápidamente. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política es una red neuronal pequeña en ONNX, por lo que se espera un consumo mínimo de memoria.
- GPU recomendadas: no disponible; al ser una política de control a 50 Hz con 61 observaciones y 14 acciones, es previsible que pueda ejecutarse en CPU o en hardware embebido del robot.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: runtime robotd con `robotctl policy add undock HannesVonEssen/microduck-undock --command 0.05,0,0`; ejecución del artefacto ONNX en cualquier runtime compatible con ONNX que replique las reglas de objetivo del runtime (escalado por 7.4 V / voltaje de batería y filtro paso bajo con cabeza 0.5 y patas 0.7).
- Latencia y throughput estimados: no disponible; la política está diseñada para ejecutarse a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad | Rendimiento en desacoplamiento |
|---|---|---|---|---|---|
| microduck-undock | Política RL (ONNX) | 61 obs / 14 acciones a 50 Hz | Apache 2.0 | Hugging Face | 200/200 en los tres escenarios de imán |
| v2 `scoot_undock` | Política RL (ONNX) | no disponible | no disponible | Repositorio microduck-playground | 163/200 (4.1 N), 138/200 (6 N), 134/200 (8 N) |
| `microduck-backwards-scoot` | Política RL | no disponible | no disponible | Hugging Face | no disponible (tarea complementaria: retroceso hacia la base) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en simulación (MuJoCo); no ha funcionado todavía en un Microduck real.
- Requiere que el robot parta acoplado y sentado en la posición que deja la política oficial `alpha_sitstand`.
- Depende de las reglas de objetivo del runtime robotd: escalado de acciones por 7.4 V / voltaje de batería y filtro paso bajo (cabeza 0.5, patas 0.7). Otro runtime debe replicar exactamente estas reglas o el comportamiento puede degradarse.
- El entorno de entrenamiento (`Mjlab-UndockHood-Flat-MicroDuck`) no está publicado, lo que dificulta la reproducibilidad completa del entrenamiento.
- No se han publicado datos sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el autor solicita que se comparta la experiencia si se prueba en una base de carga real a través de la pestaña Community.
- El repositorio tiene 29 descargas y 0 likes, por lo que la validación por parte de la comunidad es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/HannesVonEssen/microduck-undock
- Repositorio microduck-playground: https://github.com/Vottivott/microduck-playground
- Hardware MicroDock v3: https://github.com/Vottivott/microduck-playground/tree/main/hardware/microdock-v3
- Política v2 `scoot_undock.onnx`: https://github.com/Vottivott/microduck-playground/blob/main/hardware/microdock-v2/policy/scoot_undock.onnx
- Política complementaria `microduck-backwards-scoot`: https://huggingface.co/HannesVonEssen/microduck-backwards-scoot
- Vídeo de previsualización: https://huggingface.co/HannesVonEssen/microduck-undock/resolve/main/media/preview.mp4
