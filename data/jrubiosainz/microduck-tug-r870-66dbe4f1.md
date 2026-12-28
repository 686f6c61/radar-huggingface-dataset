# jrubiosainz/microduck-tug-r870-66dbe4f1

## Resumen

microduck-tug-r870-66dbe4f1 es una política de control entrenada para la competición Tug of War de Microduck Arena, un entorno de simulación robótica alojado en Hugging Face Spaces por Pollen Robotics. El modelo lo publica el usuario jrubiosainz y se distribuye como un "remix" que fusiona (merge) veinte políticas base de distintos autores —alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz— para construir una política única orientada a maximizar la distancia recorrida (en centímetros) en cinco semillas de "rating bout".

No es un modelo de lenguaje ni un controlador para un robot real: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot". Su relevancia radica en que documenta de forma reproducible una mejora marginal sobre los mejores resultados publicados (media de 169,639022 cm en las cinco semillas), con huella SHA-256 del policy y verificación en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

La información disponible no incluye arquitectura de red, número de parámetros, contexto ni idiomas; el repositorio ocupa 0,0 GB según el listado de Hugging Face y la librería declarada es `microduck`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control serializada en ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de acciones por paso, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card no declara licencia propia; alexhegit/microduck-tug-rocm es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX (tag `onnx`; SHA-256 del policy: `66dbe4f192d2e3008807e52cfa0c64423142056c113e6fd8950c17f8ee00fd1a`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, dimensiones, tipo de transformer o MLP). Lo que sí documenta es el procedimiento de construcción: se trata de un merge de veinte políticas base (`base_model_relation: merge`), entre ellas `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alinalabaz/microduck-tug-rating-v123`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `DenRakEiw/microduck-songkran-duck-tug14`. Cada "rating bout" parte del mejor resultado publicado para esa semilla y la búsqueda del autor añade mejoras puntuales.

El entrenamiento no es por descenso de gradiente: es una búsqueda local sobre acciones. La model card precisa que "our search changes a few actions near the end of a bout, replays it on the Arena's own code and keeps the change when it scores higher"; las primeras 26 acciones de cada bout quedan intactas. Los "cup bouts" se juegan con la red de `microduck-tug-cup8-a66-g66-centre` (fine-tuning de alinalabaz sobre rumezhak, construido a su vez sobre DenRakEiw) con un pequeño ajuste del autor.

## Capacidades

- Generación de acciones de control en el entorno simulado Tug of War de Microduck Arena.
- Optimización de la distancia recorrida (cm) en cinco semillas de rating bout.
- Replay verificable: resultados idénticos en dos procesos Linux x86_64 separados, con traza replicada.
- Trazabilidad de procedencia: `NOTICE` lista cada fuente con su revisión exacta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un LLM).
- No soporta visión, audio ni modo "thinking".

## Casos de uso

- Competición en Microduck Arena: enviar la política como entry para la prueba Tug of War y competir en el ranking de rating bouts con una media de 169,639022 cm.
- Reproducción de resultados: reejecutar los cinco bouts sobre el runner 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, comparando la traza con `x86-replay-receipt.json`.
- Verificación de integridad de políticas: comprobar el SHA-256 `66dbe4f192d2e3008807e52cfa0c64423142056c113e6fd8950c17f8ee00fd1a` antes de desplegar en la Arena.
- Línea base para búsqueda local: usar los bouts de las semillas 1 a 5 como punto de partida para nuevas rondas de búsqueda sobre las acciones finales.
- Estudio de fusiones de políticas: analizar cómo un merge de veinte modelos con `base_model_relation: merge` mantiene o mejora el rendimiento por semilla.
- Auditoría de licencias en cadenas de modelos derivados: con `NOTICE` y el texto Apache-2.0 de alexhegit, revisar la procedencia de cada artefacto antes de redistribuirlo.

## Benchmarks y rendimiento

| Rating bout | Distancia (cm) | Fuente del punto de partida |
|---|---|---|
| Seed 1 | 169.71931 | alinalabaz `tug-rating-v123` (169.71912 cm); la búsqueda añade 0.000197 cm |
| Seed 2 | 169.23400 | alinalabaz `tug-rating-v66` (169.13251 cm); la búsqueda añade 0.101489 cm |
| Seed 3 | 169.62672 | jrubiosainz `tug-r852-8e6db28c`; sin cambios |
| Seed 4 | 170.29338 | jrubiosainz `tug-r854-9de8fd35`; sin cambios |
| Seed 5 | 169.32170 | alinalabaz `tug-rating-v134`; sin cambios |
| **Media** | **169.639022** | — |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes).

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0,0 GB según el listado de Hugging Face, lo que sugiere un artefacto muy pequeño, pero no se publica el número de parámetros).
- GPU recomendadas: no disponibles; la evidencia de la model card procede de ejecución en CPU Linux x86_64 (runner 5 de la Arena).
- Cabe en GPU consumer: no se especifica, aunque el tamaño de repo de 0,0 GB y el uso de ONNX Runtime indican que no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, sobre Linux x86_64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating bout | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r870-66dbe4f1` | Política Microduck Arena (merge de 20 bases) | Media 169.639022 cm en 5 semillas | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v123` | Política base | 169.71912 cm (seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base | 169.13251 cm (seed 2) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r852-8e6db28c` | Política base | 169.62672 cm (seed 3) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r854-9de8fd35` | Política base | 170.29338 cm (seed 4) | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica "Simulation only" y "Not a controller for a real robot"; no debe desplegarse en hardware físico.
- Licencias sin declarar en la mayoría de las fuentes: solo alexhegit declara Apache-2.0. La model card advierte de que las demás fuentes no declaran licencia, no se relicensian y no se pidió permiso a los autores antes de publicar; si algún autor objeta, se debe abrir una discusión en el repositorio.
- Mejora marginal: la búsqueda solo añade 0.000197 cm en seed 1 y 0.101489 cm en seed 2; las semillas 3, 4 y 5 quedan sin cambios respecto a las fuentes.
- Solo se modifican acciones cercanas al final del bout; las primeras 26 acciones permanecen iguales, por lo que el margen de mejora es estructuralmente limitado.
- Sin datos de arquitectura, parámetros ni contexto: no es posible estimar costes de inferencia ni ajustar hiperparámetros.
- Sin benchmarks estándar publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación por parte de la comunidad.
- Procedencia compleja: veinte modelos base encadenados; las restricciones de cada eslabón pueden propagarse a este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r870-66dbe4f1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Fuente de cup bouts: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de cup bouts: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
