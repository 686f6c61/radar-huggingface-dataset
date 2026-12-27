# jrubiosainz/microduck-tug-r406-eb429a59

## Resumen

`jrubiosainz/microduck-tug-r406-eb429a59` es una política de control para robótica simulada, publicada por el usuario jrubiosainz en Hugging Face, que compite en la categoría Tug of War de la Microduck Arena (un espacio de competición de políticas robóticas sobre el simulador MuJoCo). No es un modelo de lenguaje: es un modelo de política (policy) que genera acciones motoras en un entorno de simulación, y la model card advierte de forma explícita que no debe usarse como controlador de un robot real.

El repositorio se presenta como un "search remix" híbrido: por un lado, fusiona y ajusta mediante búsqueda local trabajos publicados de otros autores (procedentes de alinalabaz, DenRakEiw, rumezhak y alexhegit) para construir una política base; por otro, introduce modificaciones puntuales en las acciones finales de cinco episodios de la competición de rating. El resultado declarado por el autor es una puntuación media de 169.022462 cm en los cinco seeds evaluados.

La relevancia del modelo es acotada a la disciplina de políticas compactas para robótica simulada y a las metodologías de competición reproducible. La librería declarada es `microduck`, el pipeline es `robotics`, los tags incluyen `onnx`, `microduck-policy` y `microduck-arena`, y el tamaño del repositorio es de 0.0 GB según la ficha de Hugging Face. Los datos de arquitectura, parámetros, contexto o entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control robótico; librería declarada `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, sin capacidades lingüísticas declaradas) |
| Licencia | no disponible (el autor declara que las fuentes de terceros no tienen licencia y que él no relicencia su trabajo; Apache-2.0 solo aplica al código incluido de alexhegit) |
| Formato de pesos | ONNX (tag `onnx`; la model card cita ONNX Runtime 1.24.4 en el runner de evaluación) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, dimensión de embeddings, número de parámetros ni mecanismo de atención). Lo que sí se documenta es el proceso de construcción: el modelo es un merge de políticas base publicadas en el repositorio, con identificadores de revisión registrados en el archivo `NOTICE`. Las fuentes declaradas incluyen trabajos de `DenRakEiw`, `alinalabaz`, `rumezhak`, `GinDuck` y `alexhegit`, entre ellos `git-pull-force-v17zs-169009`, `tug-rating-v66`, `tug-rating-v69`, `tug-cup7-tug14-search-own` y `microduck-tug-cup8-a66-g66-centre`.

El ajuste propio consiste en una búsqueda local sobre las acciones finales de cada episodio: se modifican unas pocas acciones cerca del final del episodio, se reejecuta la simulación con el código de la Arena y se conserva el cambio solo si la puntuación resultante es mayor. Las primeras 26 acciones de cada episodio se mantienen sin tocar. En los episodios de "cup", el comportamiento lo genera la red de `microduck-tug-cup8-a66-g66-centre` (un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own`, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw), con un pequeño ajuste propio. No se mencionan datos de entrenamiento, número de tokens, RLHF, DPO ni innovaciones de arquitectura.

## Capacidades

- Control de una política robótica en el entorno simulado de Tug of War de la Microduck Arena.
- Generación de acciones motoras en el simulador (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1, según el entorno de evaluación del autor).
- Ejecución exportada en formato ONNX.
- Reproducibilidad: la política tiene un SHA-256 documentado (`eb429a594ccaeccddc186edd8686cf346468ff43dba5353c696acc125e5418bf`) y una evidencia de replay en `x86-replay-receipt.json` con dos procesos Linux x86_64 separados que obtienen los mismos resultados y trazas.
- No se declaran capacidades de procesamiento de lenguaje natural, generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- Competición en la Microduck Arena: el modelo se sube como entrada a la categoría Tug of War y compite con políticas del resto de participantes; su idoneidad se mide por la puntuación obtenida en los cinco seeds.
- Investigación en optimización de políticas por búsqueda local: el método (modificar unas pocas acciones finales, reejecutar y conservar si mejora) sirve como banco de pruebas de técnicas de refinamiento de políticas sin reentrenar la red.
- Reproducción de resultados de competición: el SHA-256 de la política y el recibo de replay permiten verificar de forma independiente las puntuaciones declaradas en un entorno idéntico (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1).
- Estudios de fusión de modelos ("merge"): el repo documenta la genealogía común de veinte políticas base, lo que lo convierte en un caso de estudio de cómo combinar pesos y revisiones de distintos autores.
- Evaluación de infraestructura de inferencia ONNX en robótica simulada: mide la compatibilidad y el comportamiento de un export ONNX bajo soportes como ROCm (varios de los modelos base llevan sufijo `rocm`).
- Análisis de reproducibilidad entre plataformas: la comparación de trazas entre procesos distintos documenta el grado de determinismo del entorno de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí reporta puntuaciones de competición en la Microduck Arena, que se transcriben a continuación porque son el único dato cuantitativo disponible:

| Rating bout | Puntuación (cm) | Fuente de partida | Mejora del autor (cm) |
|---|---|---|---|
| Seed 1 | 169.07288 | DenRakEiw `git-pull-force-v17zs-169009` (169.07144 cm) | 0.001448 |
| Seed 2 | 169.18733 | alinalabaz `tug-rating-v66` (169.13251 cm) | 0.054824 |
| Seed 3 | 168.82403 | alinalabaz `tug-rating-v69` (168.82384 cm) | 0.000185 |
| Seed 4 | 169.47002 | DenRakEiw `git-pull-force-v17zm-169009` (169.46935 cm) | 0.000674 |
| Seed 5 | 168.55804 | DenRakEiw `git-pull-force-v17zt-169011` (168.55804 cm) | 0 (25 valores de acción ajustados) |
| Media | 169.022462 | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio figure como 0.0 GB y no se publican los parámetros del modelo, por lo que no puede calcularse una cifra fiable.
- GPU recomendadas: no disponibles. Los modelos base incluyen variantes con sufijo `rocm`, lo que indica ejecuciones en GPU AMD, pero no se especifica cuál.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 es el soporte documentado en el entorno de evaluación; también se cita MuJoCo 3.10.0 y numpy 2.4.1. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación declarada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r406-eb429a59` | Política robótica (merge + búsqueda) | Media 169.022462 cm en 5 seeds | no disponible | no disponible | Pública en HF (0 descargas, 0 likes) |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política robótica (fuente de partida) | 169.07144 cm (segun la model card del autor) | no disponible | no disponible | Pública en HF |
| `alinalabaz/microduck-tug-rating-v66` | Política robótica (fuente de partida) | 169.13251 cm (segun la model card del autor) | no disponible | no disponible | Pública en HF |
| `alinalabaz/microduck-tug-rating-v69` | Política robótica (fuente de partida) | 168.82384 cm (segun la model card del autor) | no disponible | no disponible | Pública en HF |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política robótica (fuente de partida) | 169.46935 cm (segun la model card del autor) | no disponible | no disponible | Pública en HF |
| `DenRakEiw/microduck-git-pull-force-v17zt-169011` | Política robótica (fuente de partida) | 168.55804 cm (segun la model card del autor) | no disponible | no disponible | Pública en HF |

No se dispone de información sobre otros modelos comparables fuera de esta familia de políticas de la Microduck Arena.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: el autor declara que las fuentes de terceros no tienen licencia, que no se ha preguntado a los autores antes de la publicación y que él no relicencia su trabajo. Solo el trabajo de alexhegit era Apache-2.0 y su texto se incluye. Estatus legal del uso comercial: no determinado, con riesgo apreciable.
- Mejoras marginales y no generales: las ganancias sobre las fuentes son de entre 0.000185 y 0.054824 cm en cuatro de los cinco seeds, y nula en el quinto. El ajuste se limita a acciones finales de episodios concretos y no evidencia mejor capacidad general de política.
- Sobreajuste al entorno de evaluation: las puntuaciones se han obtenido con el código de la Arena y una versión concreta de MuJoCo y ONNX Runtime; otros entornos pueden dar resultados distintos.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje), pero sí existe riesgo de sobreinterpretar sus resultados como mejoras reales de control.
- Sesgos conocidos: no disponibles.
- Idiomas: no aplicable.
- Repositorio vacío en apariencia: tamaño de 0.0 GB y 0 descargas y 0 likes en el momento de la captura, por lo que la disponibilidad real de pesos ONNX no puede confirmarse.
- Autoría y créditos: el propio autor pide que cualquier autor de los modelos fuente que se oponga abra una discusión en el repositorio, lo que refleja una situación de crédito no consensuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r406-eb429a59
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
