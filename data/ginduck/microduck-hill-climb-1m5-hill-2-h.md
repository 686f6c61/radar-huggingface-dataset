# GinDuck/microduck-hill-climb-1m5-hill-2-h

## Resumen

microduck-hill-climb-1m5-hill-2-h es un checkpoint de política de refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo microduck de Pollen Robotics. Lo desarrolla el usuario GinDuck y se publica en Hugging Face como parte de la iniciativa microduck-challenges, un conjunto de retos de locomoción y control para este robot de bajo coste. El modelo resuelve una tarea concreta: subir una rampa de 1,5 metros de altura (identificador de tarea Mjlab-HillClimb1m5-MicroDuck) manteniendo una marcha perpetua hasta que se le indique lo contrario.

Se trata de una política neuronal empaquetada en formato ONNX que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador de locomoción entrenado mediante simulación con mjlab (entorno de RL basado en MuJoCo) y transferido después al robot físico. El checkpoint corresponde a la iteración 1000 de la segunda ejecución de escalada del autor, con semilla 1, y según la model card completó la subida en las cinco pruebas realizadas.

Su relevancia es acotada pero clara para la comunidad de robótica open source: demuestra un flujo completo de entrenamiento reproducible (código, lockfile, semilla y comando documentados) y un mecanismo de despliegue estandarizado mediante el daemon robotctl, que carga la política en un slot del robot. El repositorio ocupa 0,0 GB, lo que sugiere un modelo muy pequeño, coherente con una política de control en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal de control) exportada a ONNX; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye como policy.onnx |
| Idiomas soportados | no aplica (modelo de control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política se entrena con mjlab, un entorno de reinforcement learning sobre MuJoCo, en la tarea Mjlab-HillClimb1m5-MicroDuck del repositorio microduck-challenges (rama race-2, commit b44f7ffc9). El entrenamiento se ejecutó con 4096 entornos en paralelo, un máximo de 3000 iteraciones, semilla 1 y registro en TensorBoard bajo el nombre de ejecución hill-2. El checkpoint publicado corresponde a la iteración 1000, es decir, una fase intermedia del entrenamiento de esa segunda ejecución de escalada, según indica el propio autor.

El modelo opera como una política perpetua: recibe observaciones de 61 dimensiones (estado del robot y del entorno) y emite 14 acciones a 50 Hz de forma continua hasta que se le ordena detenerse. Un detalle técnico relevante es que el normalizador de observaciones está integrado dentro de policy.onnx, de modo que el robot puede alimentar observaciones en bruto sin preprocesado externo. El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: misma configuración y semilla producen una política comparable, no idéntica.

## Capacidades

- Locomoción cuadrúpeda: ejecuta una marcha perpetua sobre el microduck a 50 Hz.
- Escalada de rampa: sube una rampa de 1,5 metros según la tarea HillClimb1m5; el autor reporta éxito en las cinco pruebas realizadas.
- Control reactivo: consume observaciones de 61 dimensiones y genera 14 acciones de forma continua.
- Normalización integrada: acepta observaciones en bruto gracias al normalizador embebido en el ONNX.
- Despliegue estandarizado: se carga en un slot de política del daemon mediante robotctl.
- Sin capacidades de texto, visión, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción con refuerzo: servir como punto de partida o referencia para experimentos de escalada en el robot microduck, dado que el pipeline de entrenamiento es reproducible con código, lockfile y semilla documentados.
- Demostración de transferencia sim-to-real: validar el flujo completo de mjlab a robot físico mediante robotctl, útil para equipos que quieran replicar el proceso con otras tareas.
- Benchmarking de políticas en la Microduck Arena: comparar esta política con otros checkpoints del reto de escalada usando los leaderboards y replays 3D de QuackPack.
- Educación y robótica de bajo coste: usar el modelo en talleres o cursos donde se necesite una política de marcha funcional sin entrenar desde cero.
- Pruebas de integración del daemon: verificar el funcionamiento del cargador de políticas y del esquema 2 de manifest.json en entornos de desarrollo.
- Base para fine-tuning o destilación: al ser un checkpoint intermedio (iteración 1000), puede servir para estudiar la evolución del aprendizaje o como inicialización en entrenamientos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es cualitativa: la política alcanzó la cima de la rampa en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que indica un modelo muy pequeño que probablemente cabe en cualquier GPU e incluso en CPU.
- GPU recomendadas: no disponible. Para el entrenamiento se usaron 4096 entornos paralelos en GPU (modelo no especificado); para inferencia no se documentan requisitos.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del artefacto, aunque no hay confirmación explícita.
- Opciones de despliegue: ONNX Runtime sobre el robot mediante el daemon robotctl (comando robotctl policy load); el entrenamiento se reproduce con uv y mjlab.
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz en el robot.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros checkpoints comparables de la misma tarea con los que contrastar parámetros, contexto o rendimiento. Como referencia contextual, el autor menciona que la receta de escalada es compartida por TheSauceman, pero no se aportan datos de su política.

## Limitaciones y advertencias

- Especialización extrema: la política solo está entrenada para la tarea HillClimb1m5 sobre el robot microduck; no es generalizable a otros robots, tareas o terrenos sin reentrenamiento.
- Checkpoint intermedio: corresponde a la iteración 1000 de 3000 máximas, por lo que puede ser menos robusta que el checkpoint final de la ejecución.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento en GPU no es reproducible bit a bit entre máquinas; los pesos exactos no se pueden regenerar.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Idiomas y sesgos: no aplica en el sentido habitual, pero no hay documentación sobre sesgos de comportamiento (por ejemplo, sensibilidad a condiciones iniciales o variaciones del terreno).
- Validación limitada: solo se reportan cinco pruebas de éxito; no hay evaluación estadística ni datos de robustez ante perturbaciones.
- Dependencia del ecosistema microduck: el despliegue requiere el daemon y el robot correspondientes; fuera de ese entorno el artefacto ONNX necesita adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-h
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada en la model card): docs/policy-manifest.md en el repositorio del daemon
- Microduck Arena / QuackPack (leaderboards y replays): https://www.imundo.ch/quackpack/
