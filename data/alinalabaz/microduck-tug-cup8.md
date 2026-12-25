# alinalabaz/microduck-tug-cup8

## Resumen

`alinalabaz/microduck-tug-cup8` es una política de control para robótica publicada como un único fichero ONNX que mapea 61 observaciones a 14 acciones. Forma parte de la arena de simulación Microduck Arena (Pollen Robotics), en la prueba Tug of War, y está pensado exclusivamente para simulación: no es un controlador válido para un robot físico. El modelo combina dos comportamientos en un mismo fichero: cinco cintas de acciones en lazo abierto para los combates de clasificación (rating) y una red neuronal afinada para el resto de combates, incluidos los de copa.

El desarrollo es un remix colaborativo encadenado: las cintas de rating provienen de entradas publicadas por DenRakEiw (`git-pull-force-rating-v4-169004`), con mejoras sucesivas de búsqueda local por parte de varios autores, y la red de copa parte de `rumezhak/microduck-tug-cup7-tug14-search-own`, afinada por el autor con siete rondas de aprendizaje por refuerzo (PPO) contra el campo de la copa. Su relevancia es acotada pero concreta: es un ejemplo de política ligera (repo de 0.0 GB, licencia no declarada) para un benchmark competitivo de control en simulación, con trazabilidad explícita de qué parte procede de cada autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas exportada a ONNX (61 observaciones de entrada, 14 acciones de salida); sin tipo de red detallado en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: no es un modelo de lenguaje; la política actúa paso a paso sobre observaciones del entorno |
| Tipos de cuantizacion | no disponible (único formato publicado: ONNX) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política es un fichero ONNX con 61 observaciones de entrada y 14 salidas de acción. Para los cinco combates de rating funciona como un reproductor de cintas en lazo abierto: reconoce el inicio del combate a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente a esa semilla, indexándose por la acción emitida en el paso anterior. Para cualquier otro combate (todos los de copa) actúa la red neuronal, activa desde el primer paso. La red tiene la forma de su punto de partida, `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), cuyas capas ocultas y escala de observaciones proceden a su vez de `DenRakEiw/microduck-songkran-duck-tug14`.

El entrenamiento combina dos métodos. Las cintas de rating se obtienen con búsqueda local estocástica sobre cintas grabadas: se modifican unas pocas acciones cerca del final del combate, se reproduce en el evaluador de la Arena y se conserva el cambio si la puntuación mejora (la puntuación es un entero de 32 bits, con pasos de 0.000006 cm). La red de copa se afina con aprendizaje por refuerzo (PPO) en el entorno de entrenamiento `microduck_challenges.tug_of_war` de los organizadores, en siete ejecuciones consecutivas; el cambio máximo en cualquier peso fue de 0.088 (típicamente 0.01) y el normalizador de observaciones quedó intacto. Las cintas de rating se comparten con las entradas `git-pull-force` de DenRakEiw, pero la red de dichas entradas es propia de DenRakEiw y no forma parte de este fichero.

## Capacidades

- Control de política en simulación para la prueba Tug of War de Microduck Arena: 61 observaciones de entrada, 14 acciones de salida.
- Reproducción en lazo abierto de cinco cintas de acciones para combates de rating, activada por reconocimiento de la pose inicial y de la acción previa.
- Control reactivo mediante red neuronal en el resto de combates, incluidos todos los de copa, que arrancan desde una semilla aleatoria secreta y por tanto nunca activan cintas.
- Aprendizaje por refuerzo con PPO aplicado sobre el entorno de entrenamiento oficial del reto.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe: es una política de control numérica.

## Casos de uso

- Competición en Microduck Arena: el fichero sirve como entrada directamente evaluable en el Space de la Arena, donde se puntúan los cinco combates de rating y el campo de copa.
- Investigación en control robótico simulado: sirve como punto de partida para estudiar cómo el ajuste fino con PPO (siete ejecuciones, cambios de peso por debajo de 0.088) mejora una política base ya entrenada.
- Búsqueda local de políticas: las cintas de rating ilustran una técnica reutilizable de optimización de trayectorias en lazo abierto con recompensa evaluable, útil para problemas con evaluador determinista.
- Experimentos de agregación de políticas: el fichero documenta cómo combinar cintas de distintos autores con una red afinada propia, útil para diseñar protocolos de atribución en trabajo colaborativo.
- Evaluación comparativa de controladores: permite reproducir los combates de rating (puntuaciones entre 168.55677 y 169.46381 cm) y compararlas con entradas rivales de la misma categoría.
- Enseñanza de RL aplicado: un entorno con política minúscula en ONNX y evaluación numérica de 32 bits es un caso práctico de ciclo entrenamiento-evaluación sin infraestructura pesada.
- Investigación sobre robustez a semilla: los combates de copa arrancan de semillas aleatorias secretas, lo que permite medir la generalización de la red neuronal frente a la rigidez de las cintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Los únicos datos de rendimiento son las puntuaciones de los cinco combates de rating, en centímetros de posición del marcador cuando el pato de referencia cae al pozo:

| Combate | Puntuacion (cm) | Origen de la cinta |
|---|---|---|
| Semilla 1 | 169.05119 | Cinta de DenRakEiw v4, sin cambios |
| Semilla 2 | 169.12581 | Cinta de DenRakEiw v4, sin cambios |
| Semilla 3 | 168.82221 | `tug-rating-v19` del autor + 0.00020 cm de búsqueda local |
| Semilla 4 | 169.46381 | `tug-rating-v19` del autor + 0.00007 cm de búsqueda local |
| Semilla 5 | 168.55677 | `tug-rating-v19` del autor + 0.00002 cm de búsqueda local |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la política es un único fichero ONNX de 61 entradas y 14 salidas, por lo que la demanda de memoria es mínima.
- GPU recomendadas: no disponibles; dado el tamaño descrito, cualquier GPU consumer moderna o incluso CPU debería ejecutar la inferencia del fichero ONNX. No se especifica en la model card.
- Cabe en GPU consumer: no hay datos explícitos, pero por la forma del modelo y el tamaño del repo la inferencia ONNX es trivial; no se indican modelos concretos.
- Opciones de despliegue: ejecución mediante ONNX o librerías que carguen ONNX, y a través del evaluador del Space `pollen-robotics/microduck-arena`; también el entorno `microduck_challenges.tug_of_war`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-cup8` | Política ONNX + cintas | no disponible | no aplica | Rating: 168.55677–169.46381 cm | no disponible | Hugging Face, 0 descargas, 0 likes |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política (punto de partida de la red de copa) | no disponible | no aplica | no disponible | no disponible | Hugging Face (revisión `916771bd`) |
| `DenRakEiw/microduck-git-pull-force-rating-v4-169004` | Política (origen de las cintas de semillas 1 y 2) | no disponible | no aplica | no disponible | no disponible | Hugging Face (revisión `274e3b75`) |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Política (origen remoto de varias cintas) | no disponible | no aplica | Score en los cinco combates de rating igual al de "Tug Norris" de GinDuck, con cinco decimales | no disponible | Hugging Face |

No se dispone de datos de parámetros, licencia ni puntuaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la propia model card indica explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no se indica licencia en la model card ni en los metadatos, por lo que el uso comercial queda sin definir.
- Las cintas de rating solo funcionan en los cinco combates de rating con sus semillas correspondientes; en los combates de copa, que arrancan de una semilla aleatoria secreta, nunca se activan.
- El rendimiento de las semillas 1 y 2 depende íntegramente de cintas ajenas (DenRakEiw, revisión `274e3b75`), sin cambios propios; la contribución del autor en esos combates es nula.
- Las ganancias de búsqueda local en las semillas 3, 4 y 5 son mínimas (0.00002 a 0.00020 cm) sobre cintas heredadas de `tug-rating-v19`, que a su vez derivan de cintas de terceros; la puntuación es un entero de 32 bits con pasos de 0.000006 cm, por lo que estas diferencias son de una a treinta y tres unidades de puntuación.
- No es un modelo de lenguaje: no soporta texto, idiomas, tool calling ni razonamiento; cualquier expectativa de ese tipo es inaplicable.
- La red de copa se afinó con PPO en siete ejecuciones consecutivas, pero no se publican métricas de rendimiento en combates de copa, solo la descripción del proceso.
- Sin datos de sesgos, tasa de alucinación ni comportamiento fuera de distribución, más allá de la advertencia de que la normalización de observaciones no se modificó durante el ajuste fino.
- Se documenta una ambigüedad de autoría no resuelta: la entrada "Tug Norris" de GinDuck (2026-12-13) puntúa los cinco combates de rating igual que `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` con cinco decimales, y el autor declara no saber cuál de las dos apareció primero.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelos base de rating: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v3-169003, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v4-169004
- Modelos base de cup7: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Sin paper, blog, repositorio adicional ni demo en la información proporcionada.
