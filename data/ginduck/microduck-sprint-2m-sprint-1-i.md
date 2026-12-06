# GinDuck/microduck-sprint-2m-sprint-1-i

## Resumen

microduck-sprint-2m-sprint-1-i es un checkpoint de política de control para el robot cuadrúpedo microduck de Pollen Robotics, entrenado mediante aprendizaje por refuerzo en simulación con el framework mjlab. Lo publica el usuario GinDuck en Hugging Face como parte de su primera ejecución de entrenamiento (sprint) sobre la receta estándar de Pollen, sin ajustes posteriores. No es un modelo de lenguaje: es una política de locomoción que produce 14 acciones de control a partir de 61 dimensiones de observación, ejecutándose a 50 Hz.

El modelo se distribuye como un artefacto ONNX autocontenido (`policy.onnx`) con el normalizador de observaciones integrado, junto con un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck. Se carga en el robot mediante el comando `robotctl policy load` del daemon, ocupando una ranura de política. La política es perpetua: una vez cargada, ejecuta la marcha de forma continua hasta que se le indique lo contrario.

Su relevancia es acotada pero clara para la comunidad de robótica open source: documenta de forma reproducible (commit, seed, comando exacto) un entrenamiento de referencia sobre el robot microduck, sirviendo como línea base para comparar futuras políticas y como ejemplo del flujo completo simulación-a-robot que propone Pollen Robotics. El autor indica que no busca récords de velocidad, sino una marcha estable que completó las cinco pruebas de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con RL (red neuronal, detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de politica | perpetua (ejecucion continua hasta recibir orden de parada) |
| Framework de entrenamiento | mjlab-microduck 0.1.0 (commit 1efd853be) |
| Checkpoint | 2250 |
| Seed | 1 |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, función de activación ni tipo de política, p. ej. MLP o red recurrente). Lo que sí se documenta es el pipeline de entrenamiento: aprendizaje por refuerzo con mjlab sobre la tarea `Mjlab-Sprint2m-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `dc73b9237`). El entrenamiento se lanzó el 2026-11-01 con 4096 entornos paralelos, un máximo de 3000 iteraciones y seed 1, registrando métricas en TensorBoard bajo el nombre de ejecución `sprint-1`. El checkpoint publicado corresponde a la iteración 2250.

El artefacto exportado integra el normalizador de observaciones dentro del propio grafo ONNX, de modo que el consumidor debe alimentar observaciones en crudo (sin normalizar). El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock`, seed y configuración produce una política comparable, pero no idéntica en pesos. No se documentan detalles sobre composición del dataset (al ser RL en simulación, la "experiencia" proviene del propio simulador), uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Locomoción cuadrúpeda: genera una marcha estable que, según el autor, mantiene el robot erguido durante todo el recorrido y superó las cinco pruebas de validación realizadas.
- Control reactivo a partir de 61 observaciones (estado del robot y del entorno, composición exacta no disponible) a 50 Hz.
- Ejecución perpetua: la política corre de forma continua hasta que se le indique lo contrario, encajada en una ranura de política del daemon `robotctl`.
- Integración con el stack de microduck: se carga con un único comando (`robotctl policy load`) y respeta el esquema 2 del manifiesto de políticas.
- Autocontención: el normalizador de observaciones va embebido en el ONNX, lo que simplifica el despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento; es exclusivamente una política de control motor.

## Casos de uso

- Línea base para investigación en RL aplicado a robótica: sirve como referencia reproducible (commit, seed y comando documentados) contra la que comparar nuevas políticas entrenadas sobre microduck, midiendo mejoras en velocidad, estabilidad o robustez.
- Validación del pipeline simulación-a-realidad de Pollen: permite comprobar de extremo a extremo el flujo de entrenamiento con mjlab, exportación a ONNX, publicación en Hugging Face y carga en el robot mediante `robotctl`, antes de invertir esfuerzo en optimizar una política propia.
- Demostraciones y docencia: al ser una marcha que se mantiene erguida y supera las pruebas de validación, resulta adecuada para exhibir el funcionamiento del microduck en talleres, ferias o clases sin necesidad de entrenar nada.
- Pruebas de integración del daemon: útil para verificar el esquema 2 del manifiesto de políticas y el mecanismo de ranuras de política en entornos de desarrollo del daemon, con un artefacto real y ligero (repo de 0.0 GB).
- Punto de partida para ajuste fino: aunque el autor no lo documenta, el checkpoint puede servir como inicialización para entrenamientos posteriores sobre la misma tarea, reduciendo iteraciones frente a partir de cero.
- Competiciones y eventos tipo Arena: el autor menciona seguir las carreras y copas en la app QuackPack, por lo que la política es apta como participante de referencia en eventos de locomoción con microduck, sin pretensión de récord de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente indica de forma cualitativa que la política "camina erguida todo el recorrido" y "completó las cinco pruebas de validación", sin cifras de velocidad, consumo, tasa de éxito numérica ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y la naturaleza de la tarea (61 observaciones, 14 acciones), el modelo es presumiblemente muy pequeño y cabría en cualquier GPU consumer, pero no se documentan cifras.
- GPU recomendadas: no disponibles. La inferencia se ejecuta en el propio robot a través del daemon `robotctl`, no en un servidor.
- ¿Cabe en GPU consumer? Con alta probabilidad sí, dado el reducido tamaño del artefacto, aunque no se confirma en la información disponible.
- Opciones de despliegue: el soportado oficialmente es el daemon de microduck (`robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-1-i`). Al ser ONNX, es técnicamente ejecutable con ONNX Runtime, pero no se documenta ese uso.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso de control); no se publican latencias medidas ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para microduck ni sobre sus métricas, por lo que no es posible establecer una comparativa cuantitativa fiable. Cualitativamente, la referencia más directa sería la receta estándar de Pollen Robotics sobre la que se entrenó este checkpoint, de la que este modelo es precisamente una instancia sin ajustes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-2m-sprint-1-i | no disponible | no aplica | cualitativo: marcha estable, 5/5 pruebas | no disponible | Hugging Face |
| Otras políticas de microduck | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política de control motor, no un modelo de lenguaje: no genera texto, no razona y no procesa lenguaje natural.
- El autor la describe como su primera ejecución de entrenamiento, sin ajustes: no busca récords de velocidad y su rendimiento es el de una línea base.
- No es bit-reproducible: repetir el entrenamiento con el mismo código y seed produce pesos distintos, lo que complica la auditoría exacta del resultado.
- Licencia no disponible: no se especifican términos de uso, lo que impide confirmar si el uso comercial está permitido. Conviene contactar con el autor antes de emplearla en producción.
- No se documentan sesgos, riesgos de alucinación (no aplica) ni limitaciones de idioma (no aplica).
- La composición exacta de las 61 observaciones y la arquitectura interna de la red no se detallan, lo que limita el análisis técnico y la depuración.
- Depende del stack de microduck (daemon `robotctl`, esquema 2 del manifiesto): no es portable a otros robots sin reentrenamiento o adaptación.
- Sin métricas cuantitativas publicadas de velocidad, estabilidad o tasa de éxito, la evaluación del rendimiento queda en lo cualitativo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-1-i
- Repositorio de retos y entrenamiento de microduck: https://github.com/pollen-robotics/microduck-challenges
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- App QuackPack (seguimiento de carreras y copas): https://www.imundo.ch/quackpack/
