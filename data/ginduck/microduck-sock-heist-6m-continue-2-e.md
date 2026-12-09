# GinDuck/microduck-sock-heist-6m-continue-2-e

## Resumen

microduck-sock-heist-6m-continue-2-e es un checkpoint de política de refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo de bajo coste microduck, desarrollado por el ecosistema de Pollen Robotics. No es un modelo de lenguaje: es una política de control motor que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, empaquetada en ONNX y consumida por el daemon `robotctl` del robot. El autor del checkpoint es el usuario GinDuck y la tarea concreta es "sock heist", un escenario de manipulación/desplazamiento en el que el robot debe esquivar guardias y coger un calcetín sin ser detectado.

El modelo se presenta como una política "perpetua": se ejecuta de forma continua hasta que se le indica lo contrario, funcionando como una marcha (gait) cargada en una ranura de política del robot. Según la model card, completa cada episodio en menos de 10 segundos. El repositorio ocupa 0.0 GB, lo que es coherente con una política pequeña basada en red neuronal compacta típica de control robótico en simulación (mjlab).

Es relevante en el contexto de la robótica de bajo coste y el aprendizaje por refuerzo aplicado a robots de sobremesa: demuestra un flujo completo de entrenamiento en simulación (mjlab, 4096 entornos paralelos, 1000 iteraciones) y despliegue en hardware real mediante un manifiesto de política versionado y un fichero ONNX con normalizador de observaciones incorporado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL empaquetada en ONNX; el autor no detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye directamente en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

Otros datos operativos: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, política perpetua (sin condición de terminación propia).

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna de la red (número de capas, anchura, tipo de capa). Lo que sí se documenta es el marco de entrenamiento: se usa mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`), un entorno de simulación física para el microduck, dentro del repositorio `pollen-robotics/microduck-challenges`. La tarea es `Mjlab-SockHeist6m-MicroDuck`, entrenada con 4096 entornos paralelos, un máximo de 1000 iteraciones del agente, semilla 1 y registro en TensorBoard. El checkpoint cargado corresponde a la iteración 600, en la rama `sock-continue-2` (commit `10ba3a426`), iniciado el 2026-11-01.

El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no pesos idénticos. El normalizador de observaciones está integrado dentro del fichero `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. No se documenta si hubo fases de RLHF, DPO ni ajuste fino supervisado; se trata de RL puro en simulación orientado a una tarea concreta.

## Capacidades

- Control motor continuo del microduck: convierte observaciones de 61 dimensiones en 14 acciones a 50 Hz.
- Ejecución de una política perpetua: mantiene la marcha/comportamiento hasta que el daemon la descarga o la sustituye.
- Resolución de la tarea "sock heist": esquivar guardias y recoger el calcetín sin ser detectado, completando cada episodio en menos de 10 segundos según el autor.
- Despliegue directo en hardware real mediante `robotctl policy load <slot> <repo>`.
- Autocontenida en inferencia: normalizador de observaciones embebido en el ONNX, sin preprocesado externo.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión, audio ni capacidades multilingües: no es un modelo fundacional.

## Casos de uso

- Demostración de aprendizaje por refuerzo en robótica de bajo coste: servir como ejemplo reproducible de un pipeline sim-a-real con mjlab y microduck, útil en docencia e investigación.
- Benchmark de políticas en la Microduck Arena: el checkpoint puede compararse con otras políticas del mismo reto mediante el leaderboard y las repeticiones 3D de QuackPack.
- Base para continuación de entrenamiento (continual learning): al ser un checkpoint intermedio (`continue-2`, iteración 600), sirve como punto de partida para nuevas fases de RL sobre la misma tarea.
- Pruebas de integración del daemon `robotctl`: validar la carga de políticas, el esquema 2 de manifiestos y el flujo ONNX en un robot físico o simulado.
- Investigación en comportamientos evasivos y navegación reactiva: el escenario "esquivar guardias" es un banco de pruebas para políticas que combinan locomoción y evasión.
- Evaluación de robustez sim-a-real: comprobar cómo se comporta una política entrenada con 4096 entornos paralelos al transferirse a hardware real con ruido y latencia.
- Generación de datos de referencia para comparativas: usar los episodios de menos de 10 segundos como línea base de velocidad de resolución de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es cualitativo y específico de la tarea: cada episodio se completa en menos de 10 segundos y la política evita ser detectada por los guardias. No hay métricas numéricas de recompensa, tasa de éxito ni comparación cuantitativa con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y la naturaleza de política de control, la huella es mínima y cabe en CPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento documentado usa GPU (4096 entornos paralelos, RL no bit-reproducible entre máquinas), pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño del artefacto; no se documenta un mínimo concreto.
- Opciones de despliegue: daemon `robotctl` del microduck cargando `policy.onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se publican latencias medidas ni throughput de entrenamiento.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas comparables en la documentación proporcionada. La referencia natural es el resto de políticas del reto `microduck-challenges` y del leaderboard de la Microduck Arena, pero no se ofrecen sus especificaciones ni resultados. Comparativa cuantitativa: no disponible.

## Limitaciones y advertencias

- Ámbito muy restringido: es una política para una tarea y un robot concretos; no generaliza a otras tareas, morfologías ni dominios.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo en producción.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento no es bit-reproducible; los pesos no se pueden regenerar de forma idéntica.
- Sin métricas formales: no hay tasas de éxito, curvas de recompensa ni evaluación estadística publicada, solo una descripción cualitativa.
- Riesgo de brecha sim-a-real: no se documenta validación en hardware físico más allá de la afirmación de que "funciona en un robot".
- Dependencia del ecosistema microduck: requiere el daemon `robotctl`, el esquema 2 de manifiestos y la convención de observaciones de 61 dimensiones; fuera de ese stack no es directamente utilizable.
- Sin información sobre sesgos, alucinación o multilingüismo: no aplican a un modelo de control, pero tampoco hay análisis de fallos o modos de error.
- Popularidad muy baja (19 descargas, 0 likes): poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Retos de entrenamiento microduck: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
