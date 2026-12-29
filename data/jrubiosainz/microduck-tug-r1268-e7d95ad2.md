# jrubiosainz/microduck-tug-r1268-e7d95ad2

## Resumen

`jrubiosainz/microduck-tug-r1268-e7d95ad2` es una politica de control para robótica simulada, publicada por el usuario jrubiosainz, que compite en la prueba de Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje sino una red neuronal exportada a ONNX que genera acciones de control dentro de un entorno de simulación física en MuJoCo; su única finalidad es tirar de la cuerda durante el mayor recorrido posible en una partida simulada.

El modelo es un «remix» construido como fusión (merge) de veinte modelos base de la misma familia Microduck publicados por varios autores (alinalabaz, DenRakEiw, jrubiosainz, rumezhak y alexhegit). La model card documenta que cada «bout» de la categoría rating parte de la mejor política publicada para esa semilla y que la búsqueda propia del autor modifica unas pocas acciones cerca del final de la partida, que se reproduce con el propio código de la Arena y se conserva solo si mejora la puntuación. Las cinco partidas rating reportan una media de 169,727073 cm.

Es relevante ahora porque ejemplifica un flujo de trabajo de mejora iterativa sobre políticas de robótica en simulación con verificación reproducible (dos procesos independientes en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 obtienen los mismos resultados), y porque la comunidad Microduck mantiene un ranking abierto de políticas en la Arena. El repositorio no contiene parámetros de un modelo de lenguaje ni información de arquitectura, tamaño o contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para simulación robótica; red neuronal exportada a ONNX, estructura interna no detallada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (los modelos base no declaran licencia; alexhegit publica su trabajo bajo Apache-2.0, texto incluido en el repositorio) |
| Formato de pesos | ONNX (biblioteca `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna de la red. Por los metadatos (biblioteca `microduck`, pipeline `robotics`, tags `microduck-policy`, `microduck-arena` y `onnx`) se trata de una política de control exportada a ONNX, ejecutada dentro del entorno MuJoCo de la Microduck Arena. El repositorio tiene un tamaño de 0,0 GB, lo que sugiere un artefacto muy pequeño, pero el número de parámetros y capas no está publicado.

El entrenamiento no se describe en detalle. La model card indica que este modelo es un merge de veinte políticas base de la familia Microduck (entre ellas `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e`, `alinalabaz/microduck-tug-rating-v176`, `alinalabaz/microduck-tug-rating-v157` y `alarinalabaz/microduck-tug-rating-v187`) y que las partidas cup usan la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que proviene de un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`. La innovación técnica es la búsqueda local sobre las acciones finales de cada bout, con criterio de aceptación basado en la puntuación en centímetros obtenida en la Arena. La model card no menciona RLHF ni DPO (no aplican a este tipo de modelo).

## Capacidades

- Control de un robot simulado que tira de una cuerda en la prueba Tug of War de la Microduck Arena.
- Generación de acciones de control en el entorno MuJoCo (las primeras 26 acciones de cada bout no se modifican por la búsqueda).
- Reproducibilidad determinista en el runner de la Arena: mismos resultados y misma traza en dos procesos Linux x86_64 independientes.
- Cambios localizados de acción al final del bout, aceptados solo si la puntuación mejora.
- Reutilización de la red de `microduck-tug-cup8-a66-g66-centre` para las partidas cup.
- No ofrece generación de texto, razonamiento simbólico, código, visión, tool calling ni capacidades multilingües: es una política de control específica.

## Casos de uso

- Evaluación de políticas de control en simulación: se puede cargar como participante en la Microduck Arena y comparar su puntuación (media de 169,727073 cm en las cinco partidas rating) frente a otras entradas del ranking.
- Búsqueda local de acciones: la metodología descrita (modificar acciones finales, reproducir en simulate y conservar solo mejoras) sirve como plantilla para optimizar otras políticas dentro del mismo entorno.
- Reproducibilidad de resultados de competición: permite verificar con dos ejecuciones independientes que las puntuaciones publicadas y la traza son deterministas.
- Línea base para fine-tuning: al ser un merge de veinte políticas, puede usarse como punto de partida para nuevas iteraciones de rating en la familia Microduck.
- Estudio de la dinámica de la Tug of War simulada: la traza y la política permiten analizar qué acciones produce la red en cada fase del bout.
- Benchmarking interno de herramientas de inferencia ONNX: al usar ONNX Runtime 1.24.4, sirve como prueba ligera para validar infraestructura de ejecución de ONNX en CPU x86_64.
- Material educativo sobre «remixes» de modelos: documenta con créditos explícitos (NOTICE con jerarquías de fuentes y licencias) cómo se compone una política derivada.

## Benchmarks y rendimiento

La model card reporta resultados de la propia Arena (partidas rating, unidades en centímetros):

| Partida | Resultado (cm) | Origen del bout |
|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/`tug-rating-v123` (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | jrubiosainz/`tug-r806-21fea38e` (169,23400 cm); sin cambios |
| Seed 3 | 170,02007 | alinalabaz/`tug-rating-v176` (170,02007 cm); sin cambios |
| Seed 4 | 170,34014 | alinalabaz/`tug-rating-v157` (170,31189 cm); la búsqueda añade 0,028247 cm |
| Seed 5 | 169,32185 | alinalabaz/`tug-rating-v187` (169,32185 cm); sin cambios |
| Media | 169,727073 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque el modelo no es de lenguaje. No hay comparativa numérica publicada en esta ficha contra otros modelos más allá de los valores de origen citados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no declara los pesos por separado; el tamaño del repo es de 0,0 GB y el formato es ONNX).
- GPU recomendadas: no disponible; la model card solo documenta ejecución en CPU x86_64 con ONNX Runtime 1.24.4 (numpy 2.4.1, MuJoCo 3.10.0) en el runner de la Arena.
- Cabe en GPU de consumo: probablemente sí por el tamaño del artefacto, pero no se publica memoria ni cuantización.
- Opciones de despliegue: ONNX Runtime (versión citada 1.24.4) y las herramientas de la Microduck Arena/Pollen Robotics; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Política | Resultado en su partida | Relación con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v123` | 169,71912 cm (seed 1) | Fuente del bout de seed 1 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | 169,23400 cm (seed 2) | Fuente del bout de seed 2 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v176` | 170,02007 cm (seed 3) | Fuente del bout de seed 3 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | 170,31189 cm (seed 4) | Fuente del bout de seed 4; este modelo aporta 0,028247 cm | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v187` | 169,32185 cm (seed 5) | Fuente del bout de seed 5 | No disponible | Hugging Face |

Como referencia, el propio modelo reporta los resultados con los que parte y los incrementos de búsqueda; no hay una tabla comparativa adicional con otras políticas en la información disponible.

## Limitaciones y advertencias

- Es un modelo solo de simulación: la model card advierte explícitamente que no es un controlador para un robot real.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento ni multilingüismo; cualquier uso fuera del entorno Microduck Arena no está soportado.
- Riesgo de sobreajuste a las semillas y al runner: los resultados son específicos de semillas concretas y del entorno MuJoCo 3.10.0 / ONNX Runtime 1.24.4; no hay garantía fuera de ese entorno.
- Los cambios de búsqueda se limitan a acciones al final de la partida (las primeras 26 no se tocan), por lo que la mejora es marginal (del orden de 0,000197 a 0,028247 cm).
- Sesgos conocidos: no disponibles en la model card; no se documenta análisis de sesgos (no aplica habitualmente a políticas de control).
- Licencia: los modelos base no declaran licencia y este modelo tampoco la declara; el trabajo de alexhegit es Apache-2.0 y su texto se incluye. La model card señala que no se re-licencia el trabajo ajeno y que no se pidió permiso a los autores; si algún autor objeta, se pide abrir una discusión en el repositorio. Para uso comercial conviene contactar con los autores.
- Créditos: el repositorio depende de un NOTICE con las revisiones exactas de cada fuente; el SHA-256 de la política es `e7d95ad23d4bd3cb2dad97c7e594c18a9078adfc340c9a0fe2e7179fd85f4cb6`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1268-e7d95ad2
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v176
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v187
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
