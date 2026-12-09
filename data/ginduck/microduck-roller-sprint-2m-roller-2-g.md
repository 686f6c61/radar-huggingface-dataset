# GinDuck/microduck-roller-sprint-2m-roller-2-g

## Resumen

roller-sprint-2m-roller-2-g es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje ni un transformer generativo: es un checkpoint de política neuronal que produce acciones motoras a partir de observaciones del robot, empaquetado en formato ONNX para su despliegue directo en hardware. Lo publica el usuario GinDuck como parte de su segunda tanda de experimentos con el robot sobre ruedas (rollers).

La política resuelve una tarea concreta de locomoción: sprint sobre rollers, es decir, desplazamiento rápido sobre ruedas en lugar de marcha tipo patinaje. Según la model card, completa cada carrera en aproximadamente 1,5 segundos y está diseñada como política perpetua, que se ejecuta de forma continua hasta recibir una orden de parada. Se integra en el daemon del robot como un slot de política cargable mediante el comando `robotctl policy load`.

El interés del checkpoint es principalmente práctico y de investigación en robótica: demuestra un flujo completo de entrenamiento con mjlab (entorno de RL basado en MuJoCo), 2048 entornos paralelos y 6000 iteraciones máximas, exportado a ONNX con el normalizador de observaciones embebido. El repositorio es de tamaño 0.0 GB, lo que indica pesos muy ligeros, coherentes con una política de control de dimensión reducida (61 observaciones, 14 acciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control entrenada con RL (sin arquitectura detallada en la model card) |
| Parametros totales | no disponible (repo de 0.0 GB, pesos ligeros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no aplica (modelo robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal de la política; solo se indica que se entrena con mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`), un stack de RL para robótica sobre MuJoCo. La política opera a 50 Hz, consume observaciones de 61 dimensiones y emite 14 acciones, y se ejecuta sobre rollers. El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto directamente.

El entrenamiento se realizó con la tarea `Mjlab-RollerSprint2m-MicroDuck` del repositorio `microduck-challenges` (rama `race-2`, commit `b44f7ffc9`), con 2048 entornos paralelos, hasta 6000 iteraciones, semilla 1 y checkpoint 5750. El autor advierte explícitamente que el proceso no es bit-reproducible entre máquinas: repetir el entrenamiento con el mismo comando, código, `uv.lock` y semilla produce una política comparable, pero no idéntica. La receta de entrenamiento es compartida por TheSauceman.

## Capacidades

- Locomoción de sprint sobre rollers: desplazamiento rápido sobre ruedas, completando cada carrera en aproximadamente 1,5 segundos.
- Política perpetua: se ejecuta de forma continua hasta que se le indica lo contrario, sin horizonte de episodio fijo.
- Control reactivo a 50 Hz a partir de observaciones de 61 dimensiones y salida de 14 acciones.
- Integración con el daemon del robot microduck mediante slots de política (`robotctl policy load`).
- Inferencia en formato ONNX con normalización de observaciones incluida en el propio grafo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Demostración de locomoción rápida sobre rollers: cargar la política en un microduck físico para mostrar un sprint de aproximadamente 1,5 segundos por carrera, útil en demos de robótica y eventos.
- Investigación en aprendizaje por refuerzo: usar el checkpoint como referencia o punto de partida para comparar recetas de entrenamiento (la del autor frente a la de TheSauceman) sobre la misma tarea.
- Reproducción de experimentos: clonar `microduck-challenges`, hacer checkout del commit `b44f7ffc9` y reentrenar con la misma semilla para estudiar la variabilidad entre ejecuciones de RL.
- Base para ajuste fino de políticas de velocidad: partir de esta política perpetua y adaptarla a variantes de la tarea (distintas superficies, cargas o velocidades objetivo).
- Pruebas de integración del daemon: validar el flujo de carga de políticas vía `robotctl` y el esquema 2 de `manifest.json` en un entorno de desarrollo antes de desplegar otras políticas.
- Replays y análisis en la Microduck Arena: visualizar las carreras como replays 3D en la aplicación QuackPack y comparar tiempos con otras políticas del leaderboard.
- Evaluación de despliegue ONNX en hardware embebido: medir latencia y comportamiento de una política ligera exportada a ONNX en la electrónica del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es cualitativo y declarado por el autor: cada carrera se completa en aproximadamente 1,5 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere un modelo de muy pocos parámetros que cabe en cualquier GPU e incluso en CPU.
- GPU recomendadas: no disponibles; para una política de este tamaño no se requiere aceleración dedicada.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU de consumo, e incluso en CPU, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon del robot microduck mediante `robotctl policy load <slot>`.
- Latencia y throughput: no disponibles; la política está diseñada para ejecutarse a 50 Hz en el robot.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Formato | Licencia |
|---|---|---|---|---|---|
| roller-sprint-2m-roller-2-g | Política RL para microduck sobre rollers | 61 / 14 | 50 Hz | ONNX | no disponible |
| Otros checkpoints de la misma tanda (run roller-2) | Políticas RL para microduck | 61 / 14 (según la tarea) | 50 Hz | ONNX | no disponible |
| Políticas de la rama `race-2` en microduck-challenges | Políticas RL para microduck | no disponible | 50 Hz | no disponible | según repositorio |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural; cualquier expectativa de ese tipo es un error de uso.
- La licencia no está indicada en la información disponible, lo que impide confirmar si el uso comercial está permitido.
- El entrenamiento no es bit-reproducible: los pesos no pueden regenerarse de forma idéntica, solo obtenerse políticas comparables.
- La política está especializada en una tarea concreta (sprint sobre rollers) y no se documenta su robustez ante cambios de superficie, cargas o condiciones distintas a las del entrenamiento.
- Comportamiento perpetuo: al ejecutarse hasta recibir una orden de parada, requiere supervisión y un mecanismo fiable de interrupción en el robot físico.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque el modelo no procesa lenguaje.
- Solo 30 descargas y 0 likes en el momento de la consulta: validación externa muy limitada.
- El tamaño del repo (0.0 GB) y la falta de documentación sobre la arquitectura impiden estimar con precisión los requisitos de cómputo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-g
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
