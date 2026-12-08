# GinDuck/microduck-sock-heist-6m-run-1031-1310-c

## Resumen

microduck-sock-heist-6m-run-1031-1310-c es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es un checkpoint de una política de locomoción y manipulación motora que se ejecuta en el propio robot para llevar a cabo una tarea concreta, en este caso "sock heist" (sustraer un calcetín). El autor, GinDuck, lo describe como su primer intento de este tipo de tarea, entrenado con la receta estándar de Pollen.

El modelo se distribuye como un fichero ONNX (`policy.onnx`) con el normalizador de observaciones integrado, junto con un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck. Se trata de una política perpetua: una vez cargada en una ranura del robot, ejecuta la marcha de forma continua hasta que se le indique lo contrario, a 50 Hz.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de entrenamiento de políticas con mjlab sobre el microduck, y como política funcional para la tarea de sock heist. No hay información sobre tamaño de parámetros, contexto ni idiomas, porque no aplican a este tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (checkpoint de entrenamiento), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2) |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Espacio de observación | 61 dimensiones |
| Espacio de acciones | 14 acciones |
| Frecuencia de control | 50 Hz |
| Tipo de política | perpetua (ejecución continua hasta parada) |
| Tarea | `Mjlab-SockHeist6m-MicroDuck` |
| Checkpoint | 800 |
| Semilla | 1 |
| Base de entrenamiento | mjlab-microduck 0.1.0 @ 1efd853be |
| Repositorio de entrenamiento | pollen-robotics/microduck-challenges, commit a9cdfdd03 |
| Fecha de inicio de entrenamiento | 2026-10-31T12:15:21Z |
| Tamaño del repo | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La política se entrena con refuerzo (reinforcement learning) sobre el simulador mjlab, en el entorno `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`. El entrenamiento usa 4096 entornos paralelos, un máximo de 1000 iteraciones del agente, semilla 1 y registro en TensorBoard, según el comando de reproducción documentado. El checkpoint publicado corresponde a la iteración 800.

El resultado se exporta a ONNX con el normalizador de observaciones integrado, de modo que el robot recibe observaciones en crudo. La política es de tipo perpetuo: una vez cargada en una ranura, mantiene la marcha de forma continua. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, pero no idéntica. No se aportan datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO, porque no aplican a este tipo de modelo.

## Capacidades

- Control de locomoción del robot cuadrúpedo microduck a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución de la tarea sock heist: aproximación, agarre del calcetín y retirada sin ser detectado, según las pruebas del autor.
- Política perpetua: mantiene la marcha hasta que se le ordena parar, pensada para cargarse en una ranura de política del robot.
- Integración directa en el stack de microduck mediante `robotctl policy load`.
- Normalización de observaciones incluida en el ONNX, sin preprocesado externo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Demostración de la tarea sock heist en el microduck: cargar la política en una ranura con `robotctl policy load` y ejecutar la marcha para mostrar el comportamiento entrenado en pruebas de laboratorio o divulgación.
- Base de comparación para nuevas políticas: usar este checkpoint (800 iteraciones, semilla 1) como referencia al entrenar variantes con la misma receta y evaluar diferencias de comportamiento.
- Reproducción de experimentos de RL: seguir el comando documentado con el commit a9cdfdd03 y el mismo `uv.lock` para obtener una política comparable y estudiar la variabilidad entre ejecuciones.
- Pruebas de integración del stack microduck: validar la carga de manifiestos de esquema 2 y la ejecución de políticas ONNX perpetuas en el daemon del robot.
- Evaluación de robustez en simulador: ejecutar la política en el entorno `Mjlab-SockHeist6m-MicroDuck` para medir el éxito del agarre bajo distintas condiciones iniciales.
- Material docente sobre RL aplicado a robótica: ilustrar el ciclo completo de entrenamiento con mjlab, exportación a ONNX y despliegue en un robot real de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica que la política agarró el calcetín sin ser detectada en las cinco pruebas realizadas, sin métricas cuantitativas de éxito, latencia ni comparación con otras políticas.

## Requisitos de hardware

- El modelo se ejecuta en el propio robot microduck, no en GPU de servidor; los requisitos de cómputo de inferencia no se detallan en la información disponible.
- El entrenamiento documentado requiere GPU (4096 entornos paralelos en mjlab), pero no se especifica el modelo de GPU utilizado.
- No se indica si la política cabe en GPU de consumo para inferencia; al ser un ONNX de política de control, el despliegue previsto es en el robot.
- Opciones de despliegue: daemon de microduck mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-run-1031-1310-c`.
- Latencia y throughput: control a 50 Hz por diseño; no se publican cifras adicionales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El autor describe la marcha como "un poco lenta"; el comportamiento puede no ser óptimo en velocidad.
- La validación se limita a cinco pruebas del propio autor; no hay evidencia de robustez a gran escala ni en condiciones variables.
- El entrenamiento no es bit-reproducible: los pesos no pueden regenerarse de forma idéntica, solo obtener una política comparable.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial ni la redistribución.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; esos riesgos no aplican.
- Al ser una política perpetua, requiere una orden explícita de parada; un despliegue sin supervisión debe contemplar mecanismos de seguridad.
- El repositorio figura con tamaño 0.0 GB y cero descargas, lo que sugiere un artefacto recién publicado y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-run-1031-1310-c
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Enlace del autor (QuackPack): https://www.imundo.ch/quackpack/
