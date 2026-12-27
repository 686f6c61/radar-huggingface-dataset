# jrubiosainz/microduck-tug-r383-f241cdd1

## Resumen

`microduck-tug-r383-f241cdd1` es una política de control entrenada para la prueba de "tug of war" (tirar de la cuerda) de Microduck Arena, un espacio de simulación publicado en Hugging Face Spaces por Pollen Robotics. Lo desarrolla el usuario `jrubiosainz` y es una entrada de competición: no es un modelo de lenguaje, sino una política de robótica exportada en ONNX que controla un robot simulado dentro del entorno de MuJoCo de la Arena.

El modelo es un *remix* o fusión (`base_model_relation: merge`) de 20 políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor). Su interés radica en que documenta de forma trazable cada mejora: parte de la mejor puntuación publicada para cada una de las cinco semillas de puntuación ("rating bouts") y aplica una búsqueda propia que retoca unas pocas acciones cerca del final de cada episodio, conservando el cambio solo si mejora la puntuación al reproducirlo con el código oficial de la Arena.

La puntuación media documentada es de 169,018621 cm, con un rango por semilla que va de 168,55804 cm (semilla 5) a 169,47002 cm (semilla 4). El repositorio declara una licencia no disponible y no detalla arquitectura de red, número de parámetros ni longitud de contexto, por lo que la ficha se limita a los datos verificables de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control neuronal; tipo de red no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (episodios de control con al menos 26 acciones iniciales intactas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; los componentes de terceros no declaran licencia, salvo el trabajo de alexhegit bajo Apache-2.0 |
| Formato de pesos | ONNX (exportación de política inferida con ONNX Runtime 1.24.4) |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea | microduck-policy / microduck-arena / tug of war |
| Tamano del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| SHA-256 de la política | `f241cdd1034a996d24d9eb211625158e5adb76103a27d9ac161d57006c3f8c14` |

## Arquitectura y entrenamiento

La model card no describe la topología de la red: no se indica número de capas, dimensión de las capas ocultas, tipo de capas ni función de activación. Lo que sí consta es que el artefacto es una política exportada a ONNX y que se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en el runner 5 de la Arena.

El proceso de construcción combina fusión de modelos con búsqueda local sobre trayectorias. Para cada una de las cinco semillas de puntuación, el episodio ("bout") arranca de la mejor política publicada para esa semilla: la semilla 1 desde `git-pull-force-v17zs-169009` de DenRakEiw (169,07144 cm), la semilla 2 desde `tug-rating-v66` de alinalabaz (169,13251 cm), la semilla 3 desde `tug-rating-v69` de alinalabaz (168,82384 cm), la semilla 4 desde `git-pull-force-v17zm-169009` de DenRakEiw (169,46935 cm) y la semilla 5 desde `git-pull-force-v17zt-169011` de DenRakEiw (168,55804 cm). La búsqueda altera unas pocas acciones al final del episodio, las reproduce con el código de la Arena y conserva la variante solo si la puntuación sube. Las primeras 26 acciones de cada episodio nunca se modifican. Los restantes episodios de la política, incluidos los episodios de copa ("cup bouts"), los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez derivado de `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste del autor.

La reproducibilidad está documentada con dos procesos Linux x86_64 independientes que obtuvieron los mismos cinco resultados y la misma traza; el fichero de evidencia citado es `x86-replay-receipt.json`.

## Capacidades

- Control de política para la prueba de tug of war del entorno simulado Microduck Arena.
- Producción de secuencias de acciones evaluables mediante el código de la Arena y MuJoCo.
- Fusión de 20 políticas base con relación de `merge`, lo que permite heredar el comportamiento de las mejores políticas por semilla.
- Búsqueda local de acciones: ajusta pocas acciones al final de cada episodio y valida la mejora mediante repetición en el simulador.
- Reproducibilidad verificable mediante SHA-256 de la política y recibo de repetición en x86_64.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling ni agentes.
- No hay soporte multilingüe declarado porque no se trata de un modelo de lenguaje.

## Casos de uso

- Investigación en optimización de políticas: el modelo sirve como referencia de cómo una búsqueda local sobre unas pocas acciones finales puede mejorar marginalmente las puntuaciones de otros participantes. Las ganancias documentadas son de 0,001311 cm (semilla 1), 0,035882 cm (semilla 2) y 0,000066 cm (semilla 3), lo que permite estudiar el retorno decreciente del refinamiento.
- Benchmarking frente a políticas rivales: la tabla de puntuaciones por semilla permite comparar directamente el rendimiento de esta política con las de alinalabaz, DenRakEiw, rumezhak y alexhegit.
- Reproducción de evidencia en infraestructura propia: los dos procesos Linux x86_64 del runner 5 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 permiten replicar los resultados y auditar la reproducibilidad del pipeline.
- Análisis de robustez semilla a semilla: la dispersión entre la semilla más favorable (169,47002 cm) y la menos favorable (168,55804 cm) permite estudiar la varianza por semilla, del orden de 0,9 cm en el rango observado.
- Composición de políticas en pruebas de Arena: los episodios de copa son ejecutados por la red de `microduck-tug-cup8-a66-g66-centre`, lo que permite analizar la interacción entre la política de puntuación y la de copa dentro del mismo remix.
- Estudio de licencias y trazabilidad de obras derivadas: el repositorio es un caso práctico de agregación de 20 políticas con licencias mayoritariamente no declaradas, útil para debates sobre licencias en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos resultados son las puntuaciones de la prueba de tug of war dentro de Microduck Arena:

| Semilla | Puntuación (cm) | Política de partida | Puntuación de partida (cm) | Mejora añadida (cm) |
|---|---|---|---|---|
| Seed 1 | 169,07275 | DenRakEiw/`git-pull-force-v17zs-169009` | 169,07144 | 0,001311 |
| Seed 2 | 169,16839 | alinalabaz/`tug-rating-v66` | 169,13251 | 0,035882 |
| Seed 3 | 168,82391 | alinalabaz/`tug-rating-v69` | 168,82384 | 0,000066 |
| Seed 4 | 169,47002 | DenRakEiw/`git-pull-force-v17zm-169009` | 169,46935 | 0,000668 |
| Seed 5 | 168,55804 | DenRakEiw/`git-pull-force-v17zt-169011` | 168,55804 | 0 (25 valores de acción ajustados) |
| Media | 169,018621 | — | — | — |

## Requisitos de hardware

- En la model card no se publica ningún requisito de VRAM ni GPU de referencia.
- Según los metadatos de Hugging Face, el repositorio ocupa 0.0 GB, lo que indica una política de tamaño muy reducido; el servicio de metadatos no especifica el número exacto de parámetros ni el tamaño del fichero ONNX.
- El único entorno de ejecución documentado es Linux x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0 (runner 5 de la Arena), lo que indica ejecución en CPU y no requiere GPU.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es ONNX y la librería declarada es `microduck`, por lo que la ejecución se realiza con ONNX Runtime dentro del entorno de la Arena.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Puntuación media o de semilla | Origen | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r383-f241cdd1` | Media 169,018621 cm (5 semillas, 168,55804 a 169,47002 cm) | Remix de 20 políticas con búsqueda local propia | No disponible | Pública en Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v66` | 169,13251 cm (semilla 2, punto de partida de esta política) | Política de alinalabaz | No disponible | Pública en Hugging Face, citada como base |
| `alinalabaz/microduck-tug-rating-v69` | 168,82384 cm (semilla 3, punto de partida de esta política) | Política de alinalabaz | No disponible | Pública en Hugging Face, citada como base |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | 169,46935 cm (semilla 4, punto de partida de esta política) | Política de DenRakEiw | No disponible | Pública en Hugging Face, citada como base |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | No especificada; ejecuta los episodios de copa de este remix | Ajuste fino propio sobre rumezhak | No disponible | Pública en Hugging Face, citada como base |
| `alexhegit/microduck-tug-rocm` | No especificada | Política de alexhegit | Apache-2.0 | Pública en Hugging Face, citada como base |

No se dispone de datos de parámetros, longitud de contexto ni cuantizaciones de estas políticas, porque ninguno de los modelos comparados es un modelo de lenguaje.

## Limitaciones y advertencias

- Simulación únicamente: la propia model card advierte de que no es un controlador para un robot real y que todas las puntuaciones proceden de Microduck Arena.
- Licencias no resueltas: salvo el trabajo de alexhegit, bajo Apache-2.0, los demás componentes declaran no tener licencia y no se han relicenciado; el autor indica que no pidió permiso previo a los demás autores y que abrirá discusión si alguno objetara.
- Uso comercial: al no existir licencia declarada para el modelo ni para la mayoría de sus bases, no se puede asumir permiso de uso comercial.
- Mejoras marginales: las ganancias respecto a las políticas de partida son pequeñas (de 0,000066 cm a 0,035882 cm) y, en la semilla 5, nulas en puntuación pese a ajustar 25 valores de acción; la robustez de esas ganancias fuera del runner 5 no está verificada.
- Dependencia de una infraestructura concreta: la reproducibilidad documentada se limita a Linux x86_64 con ONNX Runtime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1; no hay evidencia publicada en ARM, macOS ni Windows.
- Sin datos de arquitectura ni de entrenamiento: no se puede evaluar el sobreajuste semilla a semilla ni la generalización a otras condiciones de la Arena.
- Sesgos y riesgo de alucinación: no aplica en estos términos a una política de robótica; no obstante, no existe ningún análisis de sesgos ni de comportamiento fuera de la distribución de la Arena.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, lo que implica que la política no ha sido validada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r383-f241cdd1
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de episodios de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de la semilla 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Política base de la semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política base de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Política base de la semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Política base de la semilla 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Política bajo Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
