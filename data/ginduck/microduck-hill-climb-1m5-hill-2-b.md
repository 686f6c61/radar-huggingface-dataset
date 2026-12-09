# GinDuck/microduck-hill-climb-1m5-hill-2-b

## Resumen

microduck-hill-climb-1m5-hill-2-b es una política de refuerzo (reinforcement learning) entrenada para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador neuronal que mapea observaciones del robot (61 dimensiones) a acciones de sus motores (14 dimensiones) a 50 Hz, con el objetivo de subir una rampa o pendiente ("hill climb") a máxima velocidad y manteniendo la trayectoria. Es la segunda iteración de la receta de escalada del autor, entrenada desde cero con la misma configuración y semilla.

El modelo se distribuye como un fichero ONNX con el normalizador de observaciones embebido, de modo que el robot puede consumir observaciones en crudo. Está diseñado como política "perpetua": se ejecuta de forma continua hasta que se le indica lo contrario, comportándose como una marcha (gait) cargada en una ranura de política del demonio de control del microduck.

Su relevancia es acotada pero específica: sirve como ejemplo reproducible de entrenamiento RL en robótica con el stack mjlab y microduck-challenges, y permite a desarrolladores e investigadores desplegar una política de locomoción concreta en hardware real mediante un único comando. El repositorio es de tamaño mínimo (0,0 GB reportados) y tiene un uso muy reducido (18 descargas), lo que refleja su carácter experimental y de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal para control robótico); arquitectura interna no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible (se distribuye como ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrena con un pipeline de reinforcement learning sobre el entorno `Mjlab-HillClimb1m5-MicroDuck`, definido en el repositorio `pollen-robotics/microduck-challenges` (rama `race-2`, commit `b44f7ffc9`). La base es `mjlab-microduck 0.1.0` en el commit `1efd853be`. El entrenamiento se ejecutó con 4096 entornos paralelos, un máximo de 3000 iteraciones del agente, semilla 1 y registro en TensorBoard, partiendo del checkpoint 2500. La tarea consiste en escalar una pendiente de 1,5 metros ("1m5") priorizando la velocidad bruta y la estabilidad de la línea de avance.

El modelo consume una observación de 61 dimensiones y emite 14 acciones a 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, por lo que la política acepta observaciones sin preprocesar. El autor advierte que el entrenamiento RL con GPU no es reproducible bit a bit: repetir el comando con la misma semilla produce una política comparable, no idéntica. La política es de tipo perpetuo y se ejecuta de forma continua hasta recibir una orden de parada.

## Capacidades

- Locomoción de escalada: sube una rampa de 1,5 metros manteniendo la línea y priorizando la velocidad.
- Control a 50 Hz con 61 entradas de observación y 14 salidas de acción.
- Comportamiento perpetuo: funciona como marcha continua cargada en una ranura de política.
- Normalización integrada: acepta observaciones en crudo sin preprocesado externo.
- Despliegue directo en hardware mediante el comando `robotctl policy load <slot> GinDuck/microduck-hill-climb-1m5-hill-2-b`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Demostración de escalada en el robot microduck: cargar la política en una ranura y ejecutar la subida de una rampa de 1,5 m para validar el comportamiento en hardware real, con un tiempo de recorrido de aproximadamente 1,3 segundos por intento.
- Benchmark de referencia en la Microduck Arena: usar esta política como baseline de velocidad en la tarea de escalada y comparar tiempos y estabilidad frente a otras políticas del leaderboard.
- Reproducción de experimentos de RL: clonar el repositorio de retos, hacer checkout del commit indicado y relanzar el entrenamiento con la misma semilla para estudiar la variabilidad entre ejecuciones.
- Investigación en control de locomoción: analizar cómo una política entrenada con 4096 entornos paralelos resuelve la escalada priorizando velocidad, y transferir hallazgos a otras tareas del mismo robot.
- Integración en pipelines de evaluación automatizada: cargar la política vía `robotctl` y registrar tiempos de recorrido y desviaciones de línea para comparar recetas de entrenamiento.
- Base para fine-tuning o currículos de dificultad: partir de esta receta (checkpoint 2500, semilla 1) para entrenar variantes con pendientes mayores o requisitos de estabilidad distintos.
- Visualización y análisis de runs: usar QuackPack para revisar la ejecución en 3D y comparar con otras políticas de la arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es que la política completa cada recorrido en aproximadamente 1,3 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0,0 GB y el modelo se ejecuta como política ONNX en el propio robot, no como modelo de gran tamaño.
- GPU recomendadas para entrenamiento: no especificadas; el autor menciona entrenamiento RL con GPU y 4096 entornos paralelos, lo que habitualmente requiere GPU de datacenter (A100, H100 o similar), aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: no disponible (la inferencia se realiza en el robot, no en una GPU de consumo).
- Opciones de despliegue: `robotctl policy load` sobre el demonio de microduck; el formato ONNX permite ejecución con runtimes ONNX estándar.
- Latencia y throughput: control a 50 Hz; tiempo de recorrido de la tarea de aproximadamente 1,3 segundos. No se proporcionan más métricas.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hill-climb-1m5-hill-2-b | Política RL (ONNX) | 61-D / 14 acciones a 50 Hz | Escalada de rampa 1,5 m | no disponible | Hugging Face (18 descargas) |
| Otras políticas de microduck-challenges | Políticas RL | Depende de la tarea | Varias tareas del reto | no disponible | Repositorio de retos y arena |
| Políticas de locomotion de cuadrúpedos (genéricas) | Políticas RL | Variable | Locomoción | Variable | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Es una política específica para una tarea (escalada de rampa de 1,5 m) y un robot concreto (microduck); no es un modelo general.
- El entrenamiento RL con GPU no es reproducible bit a bit: repetir la receta produce pesos distintos, aunque comparables.
- No se especifica la licencia, por lo que el uso comercial queda sin aclarar y requiere consulta al autor.
- No hay información sobre sesgos, robustez ante perturbaciones, terreno distinto al entrenado ni comportamiento ante fallos.
- El número de descargas (18) y la ausencia de likes sugieren poca validación comunitaria; conviene probar en simulación antes de desplegar en hardware.
- La política es perpetua y se ejecuta hasta recibir orden de parada; requiere supervisión del operador en pruebas reales.
- No dispone de benchmarks publicados que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-b
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos: https://github.com/pollen-robotics/microduck-challenges
- QuackPack (arena y replays): https://www.imundo.ch/quackpack/
