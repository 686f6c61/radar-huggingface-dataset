# alinalabaz/microduck-tug-rating-v13

## Resumen

`alinalabaz/microduck-tug-rating-v13` es una política de control para robótica simulada publicada en Hugging Face dentro del ecosistema Microduck, un entorno de competición de robótica (Microduck Arena) impulsado por Pollen Robotics. El modelo resuelve una tarea muy concreta: el juego "Tug of War" (tirar de la cuerda) entre patos simulados, donde cada agente debe aprender a arrastrar al rival hacia una zona de caída. No es un modelo de lenguaje ni un controlador para un robot físico: el propio autor advierte explícitamente que es solo para simulación.

Técnicamente es una red neuronal pequeña exportada en formato ONNX con 61 observaciones de entrada y 14 acciones de salida, entrenada mediante refuerzo (PPO) en el entorno `microduck_challenges.tug_of_war`. La versión v13 es una actualización menor de la v12: la red subyacente es idéntica y solo cambian las "cintas de rating" (secuencias de acciones grabadas para los cinco combates de clasificación), mejoradas ligeramente mediante búsqueda local estocástica.

Es relevante ahora porque forma parte de un ecosistema emergente de benchmarks de robótica simulada donde los modelos compiten entre sí mediante remezclas y ajustes finos sucesivos, un patrón de desarrollo colaborativo que recuerda a los primeros rankings de modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (capas ocultas + capa de salida), exportada a ONNX; arquitectura exacta no disponible |
| Parametros totales | No disponible (el autor menciona "cuatro capas" y cambios máximos de peso de 0.014, pero no el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada fija de 61 observaciones) |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red neuronal de cuatro capas (según la descripción del autor) que mapea 61 observaciones del estado del entorno a 14 acciones de control. Incluye un normalizador de observaciones que, en esta versión, se mantiene sin tocar respecto al punto de partida. El archivo ONNX contiene dos mecanismos: cinco "cintas de rating" en lazo abierto (secuencias de acciones pregrabadas que se reproducen cuando el modelo detecta una pose inicial concreta de combate de clasificación) y la red neuronal entrenada, que actúa desde el primer paso en el resto de combates (incluidos todos los de copa).

El entrenamiento se realizó con PPO en el entorno oficial `microduck_challenges.tug_of_war`, con una modificación: en lugar de combatir contra el pato de referencia, cada uno de los 4096 combates simulados en paralelo se enfrentaba a una entrada publicada de la copa, congelada y redibujada en cada reinicio. La distribución de oponentes ponderaba con peso 3 a `rumezhak/tug-cup7-tug14-search-own`, `jrubiosainz/tug-c7-lastre008-14745683` y `DenRakEiw/songkran-duck-tug14`; con peso 1 a otras seis entradas; y con peso 0.5 a dos más y al pato de referencia. El aprendiz partió de la red de rumezhak, las primeras 40 iteraciones solo entrenó el crítico y la recompensa combinaba ganar/perder el combate con términos de estilo del entorno a 0.3 de su peso, sin penalización por caída ni aleatorización del robot. El resultado es la iteración 575 (56 millones de pasos de control, 26 minutos en una GPU), seleccionada entre 25 checkpoints evaluando cada uno en el combate propio de la Arena.

La búsqueda local sobre las cintas de rating parte de las grabaciones publicadas por jrubiosainz y modifica unas pocas acciones cerca del final del combate, reproduciendo el combate en el evaluador de la Arena y conservando los cambios que mejoran la puntuación. Las ganancias son mínimas (entre 0.00004 y 0.0055 cm sobre puntuaciones de ~169 cm).

## Capacidades

- Control de política en robótica simulada para la tarea Tug of War de Microduck Arena.
- Reproducción de cinco cintas de rating en lazo abierto cuando detecta la pose inicial correspondiente (clasificación por ángulos articulares y por la acción previa).
- Ejecución de la red neuronal entrenada en cualquier otro combate, incluidos los de copa con semilla aleatoria secreta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo de pensamiento, visión ni audio.
- Inferencia en formato ONNX, integrable en el evaluador de la Arena.

## Casos de uso

- Competición en Microduck Arena: el modelo se sube como entrada al espacio de la Arena y compite en combates de Tug of War contra otras políticas publicadas, con evaluación automática mediante `arena.tug.run_bout`.
- Investigación en aprendizaje por refuerzo multiagente: sirve como ejemplo reproducible de entrenamiento PPO con población de oponentes congelados y ponderados, útil para estudiar currículos de oponentes y selección de checkpoints.
- Benchmark de políticas de robótica simulada: las 40 partidas por emparejamiento con semillas nuevas y lados intercambiados ofrecen un protocolo de evaluación estandarizado para comparar políticas.
- Estudio de remezclas y ajustes finos sucesivos: el modelo documenta con precisión qué parte procede de cada autor (cintas de jrubiosainz, red de rumezhak/DenRakEiw, ajuste propio), lo que lo convierte en un caso de trazabilidad de linaje de modelos.
- Búsqueda local sobre trayectorias: el método de mejora de cintas mediante búsqueda estocástica sobre el evaluador oficial es reutilizable para optimizar políticas en lazo abierto en otros entornos de control.
- Docencia en control y RL: el modelo es pequeño (un archivo ONNX), entrenable en 26 minutos en una GPU y evaluable en el entorno oficial, lo que lo hace adecuado para prácticas de PPO y evaluación de políticas.

## Benchmarks y rendimiento

Resultados medidos en combates estilo copa con `arena.tug.run_bout`, semillas aleatorias nuevas no usadas en entrenamiento ni en la selección de checkpoint, 40 combates por emparejamiento con lados intercambiados (victorias-derrotas; el resto terminó en reinicio del solver):

| Oponente | Pato de copa de esta entrada | Punto de partida (rumezhak) |
|---|---|---|
| rumezhak `tug-cup7-tug14-search-own` | 22-8 | no disponible |
| jrubiosainz `tug-c7-lastre008` | 32-4 | 19-12 |
| DenRakEiw `songkran-duck-tug14` | 31-4 | 14-12 |
| Nueve entradas de copa juntas (360 combates) | 318-12 | 301-26 |

Puntuaciones de las cinco cintas de rating (posición del marcador en cm cuando el pato de referencia cae al foso): seed 1: 169.04800; seed 2: 169.12532; seed 3: 168.81889; seed 4: 169.46285; seed 5: 168.55413. La puntuación agregada de rating es 169.001839 cm (frente a 169.001836 cm en la v12).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (archivo ONNX de red pequeña de cuatro capas; el tamaño del repo figura como 0.0 GB en Hugging Face).
- GPU recomendadas: cualquier GPU moderna sirve para inferencia; el entrenamiento se completó en 26 minutos en una sola GPU (modelo no especificado).
- Cabe en cualquier GPU consumer, e incluso en CPU para inferencia.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) o el evaluador propio de Microduck Arena (`arena.tug.run_bout`); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento de 56 millones de pasos de control en 26 minutos en una GPU da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (copa, 360 combates) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v13` | no disponible (red de 4 capas) | no aplica (61 obs.) | 318-12 | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | 301-26 (como punto de partida de esta entrada) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | no disponible | no aplica | fuente de las cintas de rating; empata con "Tug Norris" a cinco decimales | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | no aplica | 14-12 contra el punto de partida de rumezhak | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que no es un controlador para un robot real.
- La red subyacente es idéntica a la de las entradas `tug-rating-v7` y `-v8`; la v13 solo actualiza las cintas de rating con mejoras mínimas (hasta 0.0055 cm), por lo que en combates de copa se comporta exactamente igual que la v12.
- Las cintas de rating dependen de la detección de la pose inicial y de la acción previa; en combates de copa con semilla aleatoria nunca se activan.
- El autor no conoce el orden de precedencia entre su grabación y la entrada "Tug Norris" de GinDuck, que puntúa igual a cinco decimales.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Riesgo de sobreajuste a la población de oponentes de entrenamiento: el ajuste fino se hizo contra entradas publicadas concretas, y el rendimiento frente a políticas nuevas no está garantizado.
- El resto de combates no decididos terminó en reinicio del solver, lo que introduce incertidumbre en las métricas de victoria-derrota.
- No hay información sobre sesgos, idiomas ni alucinación porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v13
- Microduck Arena (espacio de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de las cintas de rating: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base de las cintas de rating (segundo): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base de la red original: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
