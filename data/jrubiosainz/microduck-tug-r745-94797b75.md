# jrubiosainz/microduck-tug-r745-94797b75

## Resumen
Este repositorio contiene `microduck-tug-r745-94797b75`, una política neuronal en formato ONNX destilada para la tarea de "tug of war" de la Microduck Arena, un entorno de simulación robótica publicado por Pollen Robotics en Hugging Face Spaces. Es un modelo de tipo policy (no un LLM): recibe el estado de la simulación y emite acciones de control para un robot simulado. Se trata de un *remix* de fusión (merge) que combina el trabajo de al menos diez autores distintos, incorporando una búsqueda propia del autor sobre las acciones finales de cada combate.

La relevancia radica en su resultado cuantitativo: el autor reporta una media de 169,196221 cm en las cinco semillas de evaluación de la Arena, partiendo de los mejores modelos publicados de cada semilla (v88, v66 y v116 de alinalabaz) y mejorándolos marginalmente mediante una búsqueda que modifica unas pocas acciones al final de cada combate, dejando intactas las primeras 26 acciones. La mejora más significativa corresponde a la semilla 1 (+0,528175 cm sobre los 169,19082 cm de `tug-rating-v88`).

El modelo no tiene pesos de lenguaje ni capacidades cognitivas generales: su pipeline declarado es `robotics`, su librería es `microduck` y su uso previsto es exclusivamente la simulación en la Microduck Arena. No es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) exportada a ONNX; arquitectura interna no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (los modelos base declaran en su mayoría ausencia de licencia; `alexhegit/microduck-tug-rocm` es Apache-2.0) |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4); tamaño del repo 0,0 GB según Hugging Face |
| Pipeline | robotics |
| Librería | microduck |
| SHA-256 de la política | `94797b7582463043a2bd112bd57bc5287170ab2a5f8e81cecbdbd9137e868bfe` |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red (número de capas, dimensiones, tipo de capas ni función de pérdida). Se trata de una política de control recursiva, típica de las entradas de la Microduck Arena, que opera paso a paso produciendo acciones a partir del estado de la simulación. El modelo resultante se obtiene por *merge* de 18 modelos base listados en el campo `base_model`, procedentes de autores como alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz. Los pesos están en ONNX, ejecutándose con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64.

El entrenamiento reportado es un procedimiento de búsqueda y validación (*search and replay*), no un entrenamiento de red desde cero: para cada semilla se parte del mejor combate publicado por otros autores, se prueban variaciones en unas pocas acciones cerca del final del combate, se reproduce en el propio código de la Arena y se conserva la variante solo si la puntuación mejora. Las primeras 26 acciones de cada combate permanecen inalteradas. Los combates que no son de "rating" (por ejemplo los de copa) se juegan con la red del modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que desciende a su vez de `rumezhak/microduck-tug-cup7-tug14-search-own` (construido sobre `DenRakEiw/microduck-songkran-duck-tug14`), refinado por alinalabaz.

El autor aporta una prueba de reproducibilidad (`x86-replay-receipt.json`) con dos procesos independientes en el runner 5 de la Arena que obtuvieron los mismos cinco resultados y la misma traza.

## Capacidades
- Control de política en la tarea "tug of war" de la Microduck Arena, en entorno simulado.
- Generación de trayectorias de acciones paso a paso para el robot simulado.
- Fusión de políticas de múltiples autores mediante *merge* (18 modelos base).
- Mejora localizada de resultados mediante búsqueda sobre acciones finales de combate.
- Reproducibilidad verificada mediante hash SHA-256 de la política y recibos de replay.
- No dispone de capacidades de lenguaje natural, visión, razonamiento simbólico, tool calling ni agentes multi-paso.

## Casos de uso
- Benchmark de políticas en la Microduck Arena: se usa como entrada competitiva para la tarea "tug of war", comparando su media de 169,196221 cm con el resto de políticas publicadas.
- Investigación en búsqueda de acciones (*action search*): sirve como estudio de caso de cómo una búsqueda localizada sobre unas pocas acciones al final de un combate mejora el resultado de una política ya entrenada.
- Reproducibilidad de experimentos de robótica simulada: la política y su recibo de replay permiten a otros investigadores verificar resultados en MuJoCo 3.10.0 con ONNX Runtime 1.24.4.
- Análisis de fusiones de modelos (*model merging*) en políticas de control: al combinar 18 modelos base, permite estudiar cómo interactúan los linajes de autores distintos.
- Evaluación de entornos de infraestructura de despliegue (ONNX Runtime, numpy, MuJoCo en Linux x86_64) para políticas compactas en producción simulada.
- Base de partida para nuevas iteraciones: sirve como *baseline* que otros autores pueden batir, continuando el flujo publicado entre la comunidad.
- Estudio de licencias y atribución en modelos derivados: el repositorio documenta explícitamente las fuentes de cada política base (aunque varias no declaran licencia).

## Benchmarks y rendimiento

El autor publica resultados de la tarea "tug of war" de la Microduck Arena (medidos en cm, mayor es mejor) por semilla, con su mejora sobre los modelos base:

| Semilla | Resultado (cm) | Modelo base de partida | Mejora aportada |
|---|---|---|---|
| Semilla 1 | 169,71900 | alinalabaz/microduck-tug-rating-v88 (169,19082 cm) | +0,528175 cm |
| Semilla 2 | 169,23399 | alinalabaz/microduck-tug-rating-v66 (169,13251 cm) | +0,101483 cm |
| Semilla 3 | 168,93792 | alinalabaz/microduck-tug-rating-v88 (168,93774 cm) | +0,000179 cm |
| Semilla 4 | 169,47465 | alinalabaz/microduck-tug-rating-v116 (169,47455 cm) | +0,000101 cm |
| Semilla 5 | 168,61554 | alinalabaz/microduck-tug-rating-v116 (168,61554 cm) | sin cambios |
| **Media** | **169,196221** | — | — |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla de puntuaciones de la Arena.

## Requisitos de hardware
- VRAM estimada: no disponible. El tamaño del repo es 0,0 GB en Hugging Face (probablemente por el redondeo del portal), por lo que la memoria necesaria es mínima; se trata de una política compacta de inferencia paso a paso.
- GPU recomendadas: no disponibles. El modelo puede ejecutarse en CPU con ONNX Runtime 1.24.4 y numpy 2.4.1, como demuestra el recibo de replay generado en Linux x86_64.
- Compatibilidad con GPU de consumo: muy probable en cualquier GPU con soporte de ONNX Runtime (no se publican requisitos específicos).
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4) sobre Python con numpy 2.4.1; el entorno de simulación requiere MuJoCo 3.10.0.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Autor | Tarea / pipeline | Resultado (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-r745-94797b75 (este) | jrubiosainz | robotics | Media 169,196221 | no disponible | Hugging Face |
| microduck-tug-rating-v88 | alinalabaz | robotics | Semilla 1: 169,19082; Semilla 3: 168,93774 | no disponible | Hugging Face |
| microduck-tug-rating-v66 | alinalabaz | robotics | Semilla 2: 169,13251 | no disponible | Hugging Face |
| microduck-tug-rating-v116 | alinalabaz | robotics | Semilla 4: 169,47455; Semilla 5: 168,61554 | no disponible | Hugging Face |
| microduck-tug-cup8-a66-g66-centre | jrubiosainz | robotics | no disponible (no aplica a rating) | no disponible | Hugging Face |

La mejora de este modelo sobre los tres modelos base principales es marginal (entre 0,000101 y 0,528175 cm por semilla), y proviene de una búsqueda localizada al final de cada combate. No se proporcionan resultados para los otros 15 modelos base listados.

## Limitaciones y advertencias
- Uso exclusivamente en simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Mejoras muy reducidas: tres de las cinco semillas apenas superan el modelo base (incrementos del orden de 10⁻⁴ cm), y una semilla queda sin cambios. La ganancia práctica es atribuible casi por completo a la semilla 1.
- Estrategia dependiente del entorno: la búsqueda de acciones se validó sobre el código de la Arena y el runner 5; cambios en el entorno de simulación pueden invalidar los resultados.
- Efecto de inicialización: las primeras 26 acciones de cada combate no se modifican, por lo que el modelo hereda la mayor parte del comportamiento de los modelos base.
- Ambigüedad de licencias: la model card reconoce que, salvo `alexhegit/microduck-tug-rocm` (Apache-2.0), el resto de fuentes no declaran licencia y no se han relicenciado; el autor no pidió permiso a los otros autores antes de publicar. Uso comercial no garantizado.
- Riesgo de alucinación: no aplica en el sentido de LLM, aunque sí existe riesgo de sobreajuste a los parámetros del entorno de evaluación (semillas específicas y runner concreto).
- Sesgos conocidos: no disponibles.
- Idiomas: no aplica; no es un modelo de lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r745-94797b75
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
