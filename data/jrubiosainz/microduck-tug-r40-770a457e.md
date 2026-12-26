# jrubiosainz/microduck-tug-r40-770a457e

## Resumen

`microduck-tug-r40-770a457e` es una política neuronal para robótica simulada, publicada por el usuario de Hugging Face jrubiosainz dentro del ecosistema Microduck. En concreto, es una entrada para la competición Tug of War de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena), un entorno de simulación basado en MuJoCo en el que dos políticas compiten tirando de un objeto. El modelo no es un controlador para un robot real, sino una política entrenada y evaluada íntegramente en simulación.

El repositorio se presenta como un "remix" que fusiona (relación de modelo base `merge`) el trabajo de hasta veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), y añade una búsqueda propia que ajusta unas pocas acciones al final de cada combate. El resultado son cinco combates de rating con una media de 169,006945 cm, ligeramente por encima de las políticas de partida en algunos semillas.

Su relevancia es acotada: se trata de una entrada de competición y un artefacto de investigación sobre optimización de políticas en entornos simulados, distribuido en formato ONNX con una huella SHA-256 verificable y reproducibilidad documentada en dos procesos Linux x86_64 independientes. No es un modelo de lenguaje ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control robótico en simulación; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los orígenes declaran ausencia de licencia; el trabajo de alexhegit es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no indica número de capas, dimensiones ni tipo de capa. Lo que sí especifica es que el artefacto es una política en formato ONNX ejecutada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, y que su SHA-256 es `770a457e8390142b9efcca678936ae76d890cc0a3b41abab21ac01af0c8fd6fb`.

El entrenamiento no se documenta en términos de tokens ni de dataset. Lo que se describe es un proceso de construcción por fusión y búsqueda: cada combate de rating parte del mejor combate publicado para esa semilla, y la búsqueda propia modifica unas pocas acciones cerca del final de cada combate, se reproduce con el código propio de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. Los combates restantes, incluidos todos los de copa, los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio.

## Capacidades

- Generación de acciones de control para el entorno simulado Tug of War de Microduck Arena.
- Ejecución en formato ONNX con ONNX Runtime sobre MuJoCo.
- Optimización de trayectorias de acciones mediante búsqueda local (ajuste de acciones finales de combate).
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control.

## Casos de uso

- Investigación en optimización de políticas en simulación: usar el método de búsqueda local sobre acciones finales como línea base para experimentos de ajuste fino de políticas en MuJoCo.
- Competición en Microduck Arena: presentar la política como entrada en la categoría Tug of War, con cinco combates de rating y combates de copa gestionados por la red de `microduck-tug-cup8-a66-g66-centre`.
- Reproducción de experimentos: validar pipelines de evaluación reproducibles usando el recibo `x86-replay-receipt.json` y la huella SHA-256 de la política.
- Estudio de fusiones de modelos (`merge`) en el ámbito de políticas: analizar cómo la combinación de veinte políticas base más una búsqueda local afecta a la puntuación media (169,006945 cm).
- Benchmarking de entornos de simulación: comparar el rendimiento del runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) frente a otras configuraciones.
- Docencia y divulgación sobre control robótico simulado: ilustrar el ciclo de política, simulación y evaluación con un artefacto pequeño y verificable.
- Auditoría de procedencia de modelos fusionados: el fichero `NOTICE` lista cada fuente con su revisión exacta, útil para trazar el linaje de políticas derivadas.

## Benchmarks y rendimiento

| Combate | Resultado (cm) | Origen |
|---|---|---|
| Seed 1 | 169,05816 | `tug-rating-v35` de alinalabaz (169,05816 cm), sin cambios |
| Seed 2 | 169,12675 | `git-pull-force-v17b-169006` de DenRakEiw (169,12675 cm), 107 valores de acción ajustados |
| Seed 3 | 168,82380 | `tug-rating-v23` de alinalabaz sobre `git-pull-force-v16-169004` de DenRakEiw (168,82331 cm), +0,000489 cm |
| Seed 4 | 169,46828 | `git-pull-force-v17i-169006` de DenRakEiw (169,46826 cm), +0,000018 cm |
| Seed 5 | 168,55773 | `tug-rating-v31` de alinalabaz (168,55773 cm), +0,000006 cm |
| Media | 169,006945 | — |

No se han publicado resultados de benchmarks en la información disponible más allá de estos cinco combates de rating.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, por lo que el artefacto es muy pequeño.
- GPU recomendadas: no disponible; no se especifica hardware de referencia.
- Cabe en GPU de consumo: no disponible como afirmación explícita, aunque el tamaño del repositorio (0,0 GB) y el uso de ONNX Runtime sugieren que puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 (entorno del runner 5 de la Arena, Linux x86_64).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r40-770a457e` | Política ONNX (remix) | 169,006945 (media de 5 combates) | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v35` | Política Microduck | 169,05816 (seed 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Política Microduck | 169,12675 (seed 2) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v31` | Política Microduck | 168,55773 (seed 5) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencias: las fuentes declaran ausencia de licencia; el trabajo de alexhegit es Apache-2.0 y su texto se incluye. La card indica que no se re-licencia el trabajo de terceros y que no se pidió permiso previo a los autores; si algún autor objeta, se solicita abrir una discusión en el repositorio.
- Alucinación: no aplica en el sentido de modelos de lenguaje, pero la card no aporta garantías de generalización a otros entornos o semillas no evaluadas.
- Contexto e idioma: no aplica; no es un modelo lingüístico.
- Reproducibilidad dependiente del entorno: los resultados se validaron en el runner 5 de la Arena con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones podrían diferir.
- Dependencia de artefactos externos: el rendimiento de cupa y de los combates restantes depende de la red de `microduck-tug-cup8-a66-g66-centre`, no de este repositorio.
- Cifras de adopción nulas (0 descargas, 0 likes) en el momento de la consulta; el modelo está orientado a la competición, no a producción.

## Enlaces

- [jrubiosainz/microduck-tug-r40-770a457e en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r40-770a457e)
- [Microduck Arena (Space de pollen-robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- [alinalabaz/microduck-tug-rating-v35](https://huggingface.co/alinalabaz/microduck-tug-rating-v35)
- [DenRakEiw/microduck-git-pull-force-v17b-169006](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
