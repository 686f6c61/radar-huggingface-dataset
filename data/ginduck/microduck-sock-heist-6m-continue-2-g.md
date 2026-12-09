# GinDuck/microduck-sock-heist-6m-continue-2-g

## Resumen

`microduck-sock-heist-6m-continue-2-g` es un checkpoint de política de refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de manipulación y navegación denominada "sock heist": el robot debe esquivar guardias y recoger un calcetín sin ser detectado, completando cada episodio en menos de 10 segundos. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino una política de control continuo que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz.

El artefacto se distribuye como `policy.onnx`, un grafo ONNX con el normalizador de observaciones integrado, y un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. La política es de tipo "perpetual": se ejecuta de forma continua hasta que el daemon la detiene, comportándose como una marcha o gait cargada en una ranura de política del robot.

Es relevante en el contexto de la robótica open source de bajo coste y del entrenamiento de políticas con simulación masiva (4096 entornos paralelos en mjlab), ya que documenta de forma reproducible el pipeline completo de entrenamiento, incluyendo commit, semilla y comando exactos, y demuestra el despliegue de políticas RL directamente en hardware real mediante `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para control robótico (red neuronal exportada a ONNX); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso, control a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de politica | perpetua (se ejecuta hasta que se detiene) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de activaciones). Se sabe que es una política de control entrenada con reinforcement learning en el entorno `Mjlab-SockHeist6m-MicroDuck`, sobre la base `mjlab-microduck 0.1.0` en el commit `1efd853be`, dentro del repositorio `pollen-robotics/microduck-challenges` (rama `sock-continue-2`, commit `10ba3a426`). El entrenamiento se realizó con 4096 entornos paralelos, un máximo de 1000 iteraciones, semilla 1 y registro en TensorBoard, partiendo del checkpoint 100.

El modelo se exporta a ONNX con el normalizador de observaciones embebido en el grafo, de modo que el consumidor debe alimentar observaciones en crudo. El autor advierte explícitamente que el entrenamiento RL en GPU no es reproducible bit a bit entre máquinas: repetir el pipeline con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no idéntica. No se documentan detalles sobre composición del dataset (al ser RL en simulación, la "data" proviene de la interacción con el simulador) ni sobre fases de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control locomotor y de manipulación del robot microduck: ejecuta una política perpetua que mapea 61 observaciones a 14 acciones a 50 Hz.
- Ejecución de la tarea "sock heist": esquivar guardias y recoger un calcetín sin ser detectado.
- Completar episodios en menos de 10 segundos de forma consistente según el autor.
- Despliegue directo en hardware mediante el comando `robotctl policy load <slot> <repo>`.
- Integración con el daemon de microduck a través del manifiesto de políticas (esquema 2).
- Inferencia ONNX autocontenida: el normalizador de observaciones va incluido en el grafo.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Investigación en RL para robótica de bajo coste: servir como referencia reproducible para estudiar cómo una política entrenada en 4096 entornos simulados se transfiere a un cuadrúpedo real, usando el comando de reproducción documentado.
- Benchmark de tareas de evasión y recogida: emplear la tarea "sock heist" como entorno de evaluación comparativa entre algoritmos de RL, ya que el modelo fija una línea base con semilla y commit conocidos.
- Demostración educativa de despliegue sim-to-real: cargar la política en un microduck físico mediante `robotctl` para ilustrar el ciclo completo simulación-entrenamiento-despliegue en talleres y cursos.
- Desarrollo de políticas derivadas: usar este checkpoint como punto de partida (fine-tuning o continuación) para variantes de la tarea, como el propio autor hizo con la rama `sock-continue-2`.
- Pruebas de integración del daemon microduck: validar el cargador de políticas, el esquema 2 del manifiesto y la inferencia ONNX en el robot antes de desplegar políticas propias.
- Competición y leaderboards: participar en la Microduck Arena, donde la política puede evaluarse frente a otras mediante repeticiones 3D y clasificaciones públicas en QuackPack.
- Análisis de robustez de políticas perpetuas: estudiar el comportamiento de una política que se ejecuta indefinidamente (sin condición de parada aprendida) y su estabilidad a largo plazo en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente afirma que la política completa cada episodio en menos de 10 segundos y que evade a los guardias sin ser detectada; no se proporcionan tasas de éxito, recompensas medias ni comparaciones numéricas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el artefacto es un único `policy.onnx`, por lo que la huella es muy reducida (probablemente unos pocos MB), pero no se confirma.
- GPU recomendadas: no aplica para inferencia; el modelo está pensado para ejecutarse en la CPU del propio robot microduck a 50 Hz.
- Cabe en cualquier GPU consumer e incluso en hardware embebido; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto) y el daemon microduck mediante `robotctl policy load`.
- Latencia y throughput: no disponibles; el único dato de temporización es la frecuencia de control de 50 Hz (periodo de 20 ms) y la duración de episodio inferior a 10 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-continue-2-g | Política RL (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face (26 descargas) |
| Otros checkpoints de la rama sock-continue-2 | Política RL (ONNX) | 61 / 14 (presumible) | 50 Hz | no disponible | Repositorio microduck-challenges |
| Políticas de referencia de microduck | Política RL | no disponible | no disponible | no disponible | Repositorio pollen-robotics/microduck |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo altamente específico: solo resuelve la tarea "sock heist" en el robot microduck; no es reutilizable para otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta herramientas ni agentes; cualquier expectativa en ese sentido es errónea.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento RL en GPU no es bit a bit reproducible; los pesos exactos no pueden regenerarse.
- Política perpetua: se ejecuta hasta que se detiene explícitamente, sin condición de parada aprendida, lo que exige supervisión externa en el robot.
- Riesgo de fallo sim-to-real: no se documentan métricas de robustez ante cambios de iluminación, fricción, terreno o desgaste del hardware; el rendimiento en el mundo real puede diferir del simulado.
- Documentación escasa: sin arquitectura interna, número de parámetros, datos de entrenamiento ni benchmarks públicos; difícil de auditar técnicamente.
- Advertencia de seguridad física: una política de control en un robot real puede provocar movimientos no deseados; deben aplicarse límites de par, paradas de emergencia y pruebas en entorno controlado.
- Sin información sobre sesgos en el sentido de modelos de lenguaje; no aplica, pero tampoco hay evaluación de sesgos de comportamiento (por ejemplo, estrategias de evasión que puedan ser inseguras).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-g
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
