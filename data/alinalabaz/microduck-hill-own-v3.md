# alinalabaz/microduck-hill-own-v3

## Resumen

`alinalabaz/microduck-hill-own-v3` (también referido como hill-own-v3) es una entrada para la competición Microduck Arena 1.5 m Hill Climb, una prueba de robótica simulada de escalada en rampa. Lo publica el usuario `alinalabaz` como un fine-tuning del modelo `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, del que solo reutiliza la red neuronal (normalizador, cuatro capas y reloj), sin aprovechar sus carreras grabadas.

El artefacto no contiene la red entrenada: es un único fichero ONNX de 61 observaciones de entrada y 14 acciones de salida que almacena cinco cintas de acciones en lazo abierto, una por cada semilla oficial. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. El resultado es un tiempo medio de 0,720 s (media de las cinco semillas redondeada al paso de 5 ms).

Su relevancia es acotada: es una entrada de competición, no un modelo de propósito general. Solo es válido en simulación y con las cinco semillas oficiales, por lo que no debe interpretarse como una política de locomoción reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinta de acciones en lazo abierto (61 observaciones de entrada, 14 acciones de salida) sobre un único fichero ONNX; no contiene red neuronal en el fichero |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; no es un modelo de lenguaje |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Modelo base | dafrost22/microduck-rosscomp-sprint-get-your-own-policy@b6f930cf (fine-tuning) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB (según la ficha de Hugging Face) |
| Simulador objetivo | Microduck Arena, prueba 1.5 m Hill Climb |

## Arquitectura y entrenamiento

El entrenamiento se realizó en tres fases. Primero, la red del modelo base Sprint se reentrenó para Hill Climb con PPO sobre los cinco arranques oficiales y sus retardos de servo oficiales, durante unas 9.800 iteraciones de 4.096 patos simulados, empleando una réplica propia en GPU del bucle de carrera de la Arena (modelo compilado de la Arena y modelo de servo sobre MuJoCo Warp). La recompensa es distancia ascendida en la rampa menos tiempo; el ruido de exploración se redujo escalonadamente, se elevó una vez cuando el progreso se estancó y se volvió a reducir. La política recibe como observaciones su progreso, altura, velocidad, número de paso y cuál de los cinco arranques utiliza.

Después, sobre una réplica exacta en CPU del evaluador de la Arena, la política entrenada se ejecutó en lazo cerrado en cada semilla oficial mientras una estrategia evolutiva aprendía una pequeña corrección suave añadida a las acciones; se conservó la carrera más rápida por semilla. Finalmente, cada carrera conservada se reprodujo, se recortó en la meta y se almacenó como cinta de acciones. Los tiempos de la ficha se midieron en la réplica exacta y con el evaluador oficial al construir el fichero.

| Semilla | Tiempo (s) | Fin exacto (s) | Longitud de cinta (pasos de control, 25 antes de iniciar el reloj) |
|---|---:|---:|---:|
| 1 | 0.725 | 0.721567 | 62 |
| 2 | 0.720 | 0.715154 | 61 |
| 3 | 0.720 | 0.716710 | 61 |
| 4 | 0.715 | 0.713623 | 61 |
| 5 | 0.720 | 0.717356 | 61 |

Puntuación oficial: 0,720 s (media de los cinco tiempos, cada uno redondeado hacia arriba al paso de 5 ms).

## Capacidades

- Generación de acciones de control articular (14 dimensiones) para el pato simulado en la prueba 1.5 m Hill Climb de Microduck Arena.
- Identificación de la semilla oficial a partir de los ángulos articulares de la pose inicial (cinco semillas: 1 a 5).
- Reproducción en lazo abierto: selecciona la cinta de la semilla detectada y la indexa por la acción previa.
- Reconocimiento de arranque, altura, progreso, velocidad y número de paso como parte de las 61 observaciones de entrada.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No es un controlador de robot real: la propia model card indica que es solo para simulación.

## Casos de uso

- Evaluación de entradas en Microduck Arena: el fichero puede enviarse al evaluador oficial de la arena (1.5 m Hill Climb) para obtener una clasificación con tiempo medio de 0,720 s.
- Análisis de políticas de referencia en competiciones simuladas: sirve como línea base de cintas de acciones por semilla para comparar nuevas políticas entrenadas con PPO.
- Estudio de estrategias evolutivas sobre réplicas de evaluador: el procedimiento descrito (búsqueda por semilla sobre la réplica en CPU) puede reproducirse para otras pruebas de la arena.
- Benchmarking de simuladores: las cintas permiten contrastar la fidelidad de réplicas propias (CPU o GPU) frente al evaluador oficial mediante la comparación de tiempos exactos por semilla.
- Investigación sobre políticas en lazo abierto frente a lazo cerrado: la model card indica que la red entrenada sola, sin búsqueda por semilla, promedia unos 0,720 s en la réplica exacta, lo que permite comparar ambas aproximaciones.
- Docencia y experimentación con PPO aplicado a robótica simulada: sirve como ejemplo reproducible de flujo completo (entrenamiento, búsqueda por semilla, grabación y validación con evaluador oficial).
- Referencia técnica sobre el formato ONNX de políticas microduck: 61 entradas, 14 salidas y una tabla de acción por semilla, útil para implementar cargadores compatibles en la librería `microduck`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales en la información disponible. Los únicos resultados reportados son los tiempos de la competición en el evaluador oficial de Microduck Arena para la prueba 1.5 m Hill Climb:

| Semilla | Tiempo redondeado (s) | Fin exacto (s) |
|---|---:|---:|
| 1 | 0.725 | 0.721567 |
| 2 | 0.720 | 0.715154 |
| 3 | 0.720 | 0.716710 |
| 4 | 0.715 | 0.713623 |
| 5 | 0.720 | 0.717356 |
| **Media (puntuación)** | **0.720** | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB según la ficha de Hugging Face y el artefacto es un único fichero ONNX de cintas de acciones, de tamaño muy reducido.
- GPU recomendadas: no disponible. La inferencia de un fichero ONNX con 61 entradas y 14 salidas puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU que soporte ONNX Runtime o en CPU, aunque no se publican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime y la librería `microduck` (libreria declarada en la ficha). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de robótica.
- Latencia y throughput estimados: no disponible. La ejecución en el evaluador oficial completa cada semilla en 0,713623 a 0,721567 s; no se reportan tiempos de carga ni de inferencia aislados.
- Herramientas de entrenamiento empleadas (no de despliegue): MuJoCo Warp (réplica GPU del bucle de carrera) y réplica exacta en CPU del evaluador de la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alinalabaz/microduck-hill-own-v3 | Entrada de Microduck Arena (Hill Climb), cintas ONNX | No disponible | No aplica | 0,720 s de media en las cinco semillas oficiales | No disponible | Hugging Face (0 descargas, 0 likes) |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Entrada de Microduck Arena (Sprint), modelo base | No disponible | No aplica | No disponible | No disponible (la card autoriza continuar entrenando a partir de la política) | Hugging Face |
| dafrost22 (entradas de Hill Climb y Roller) | Entradas de Microduck Arena | No disponible | No aplica | No disponible | No disponible | Hugging Face, según se cita en la model card |

La model card indica que no se usó nada de las entradas Hill Climb ni Roller de dafrost22, y no se aportan resultados de terceros con los que comparar tiempos.

## Limitaciones y advertencias

- Atada a las cinco semillas oficiales: en cualquier otro arranque no es una política de locomoción.
- No contiene red neuronal en el fichero: las cintas en lazo abierto se generaron con la red entrenada, pero su comportamiento fuera de las condiciones registradas no está definido.
- Solo simulación: nunca se ha ejecutado sobre un robot real y la model card señala explícitamente que no debe hacerse.
- Sin red sola, sin búsqueda por semilla, la media en la réplica exacta es de unos 0,720 s, lo que sugiere que la ganancia de la búsqueda evolutiva es marginal.
- Los tiempos fueron medidos por el autor en su réplica exacta en CPU y con el evaluador oficial al construir el fichero; no hay verificación independiente reportada.
- Licencia no disponible: no se autoriza explícitamente el uso comercial.
- Idiomas y cuantización no aplican ni están disponibles.
- Sin métricas de sesgo ni de alucinación por tratarse de una política de control, no un modelo generativo.
- Repositorio sin descargas ni likes: fiabilidad y soporte de mantenimiento no demostrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-own-v3
- Modelo base (Sprint de dafrost22): https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy (revisión `b6f930cf` citada en la model card)
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada.
