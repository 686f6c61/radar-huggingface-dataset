# jrubiosainz/microduck-tug-r1192-f4c72342

## Resumen

`microduck-tug-r1192-f4c72342` es una política de control para robótica (pipeline `robotics`) publicada por el usuario jrubiosainz dentro del ecosistema Microduck, orientado a la competición de simulación Microduck Arena, concretamente a la prueba Tug of War. No es un modelo de lenguaje: es una política entrenada para producir acciones de control en un entorno simulado con MuJoCo, exportada en formato ONNX y cargada mediante la librería `microduck`.

El modelo es un remix construido por fusión (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Su especialidad son las rondas de rating de Tug of War, donde alcanza una media de 169,724666 cm sobre cinco semillas, partiendo de las mejores rondas publicadas para cada semilla y aplicando una búsqueda propia que modifica unas pocas acciones al final de cada combate.

Su relevancia es acotada: sirve como referencia de ingeniería de políticas para entornos simulados y como ejemplo de composición de modelos mediante merge y búsqueda local verificada con trazas reproducibles. El propio autor advierte explícitamente de que es solo para simulación y no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (los modelos base declaran mayoritariamente ninguna licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red. El repositorio se etiqueta con `microduck-policy`, `microduck-arena` y `onnx`, y la política se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64. El SHA-256 de la política es `f4c723428c037b2aa664f192c1e0a541e1004183a034ef479e280a53c9a13252`.

El entrenamiento no es convencional: el modelo resulta de un merge de veinte políticas base y de un proceso de búsqueda local. Para cada ronda de rating se parte de la mejor ronda publicada para esa semilla (por ejemplo, `tug-rating-v123` de alinalabaz para la semilla 1, o `tug-r806-21fea38e` de jrubiosainz para la semilla 2). La búsqueda altera unas pocas acciones cerca del final de la ronda, la reproduce con el código propio de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada ronda no se tocan. Las rondas de copa, en cambio, las juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construido sobre `songkran-duck-tug14` de DenRakEiw.

## Capacidades

- Generación de acciones de control para la prueba Tug of War en el simulador Microduck Arena.
- Ejecución de rondas de rating sobre cinco semillas con resultados reproducibles.
- Ejecución de rondas de copa mediante la red de la política base `microduck-tug-cup8-a66-g66-centre`.
- Inferencia en ONNX Runtime sobre CPU x86_64 (verificada en dos procesos independientes con resultados y trazas idénticas).
- Reproducibilidad verificable mediante `x86-replay-receipt.json` y hash SHA-256 publicado.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de políticas en Microduck Arena: el modelo se presenta como entrada para las rondas de rating de Tug of War, con una media documentada de 169,724666 cm sobre cinco semillas, lo que permite comparar políticas candidatas contra una referencia concreta.
- Reproducción de experimentos de simulación: gracias al hash SHA-256 y al recibo de replay en x86_64, un investigador puede verificar que obtiene las mismas cinco puntuaciones y la misma traza que el autor.
- Estudio de técnicas de merge de políticas: el repositorio documenta la cadena de veinte modelos base con sus revisiones exactas en `NOTICE`, lo que lo convierte en un caso práctico para analizar cómo se compone una política a partir de linajes heterogéneos.
- Búsqueda local sobre trayectorias: el método descrito (modificar pocas acciones al final de la ronda y conservar solo si mejora) es replicable como técnica de optimización sobre rollouts en MuJoCo.
- Benchmark de infraestructura de inferencia ONNX: el modelo sirve para validar versiones de ONNX Runtime, numpy y MuJoCo en un pipeline de robótica simulado, comprobando consistencia entre procesos.
- Docencia y divulgación sobre competiciones de robótica simulada: el caso ilustra el ciclo completo de publicar, fusionar y verificar políticas en un espacio de la comunidad, con advertencias explícitas sobre licencias y uso.

## Benchmarks y rendimiento

Resultados de las rondas de rating publicados por el autor:

| Ronda | Semilla | Resultado (cm) | Origen de la ronda | Aportación de la búsqueda propia |
|---|---|---|---|---|
| Rating bout | 1 | 169,71931 | `tug-rating-v123` de alinalabaz (169,71912 cm) | +0,000197 cm |
| Rating bout | 2 | 169,23400 | `tug-r806-21fea38e` de jrubiosainz (169,23400 cm) | sin cambios |
| Rating bout | 3 | 170,02007 | `tug-rating-v176` de alinalabaz (170,02007 cm) | sin cambios |
| Rating bout | 4 | 170,32819 | `tug-rating-v157` de alinalabaz (170,31189 cm) | +0,016296 cm |
| Rating bout | 5 | 169,32176 | `tug-rating-v150` de alinalabaz (169,32176 cm) | sin cambios |

Media: 169,724666 cm. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la inferencia se ha verificado en CPU x86_64 con ONNX Runtime, sin mención de GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre Linux x86_64, con numpy 2.4.1 y MuJoCo 3.10.0, según el entorno del runner 5 de la Arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r1192-f4c72342` (este) | Política ONNX para Tug of War | Media 169,724666 cm en 5 semillas | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v176` | Política base | 170,02007 cm en semilla 3 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política base | 170,31189 cm en semilla 4 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política base | 169,23400 cm en semilla 2 | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | Apache-2.0 | Hugging Face |

Las políticas base son el origen de las rondas de este modelo; en tres de las cinco semillas el resultado no cambia respecto a la fuente, y en las dos restantes la mejora es de 0,000197 cm y 0,016296 cm respectivamente.

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencias: la mayoría de las políticas base no declaran licencia y el autor señala que no se ha relicensado su trabajo ni se ha pedido permiso previo a los autores; si algún autor objeta, pide abrir una discusión en el repositorio. Solo el trabajo de alexhegit es Apache-2.0.
- Licencia del propio modelo: no disponible.
- Mejora marginal: en dos de las cinco semillas la búsqueda no cambia nada, y en las otras dos la ganancia es inferior a 0,02 cm.
- Alcance restringido: las rondas de copa no las juega esta red, sino la de `microduck-tug-cup8-a66-g66-centre`.
- Sin datos de arquitectura, parámetros, cuantización ni requisitos de hardware publicados.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación externa.
- No aplica evaluación de sesgos ni de alucinación por no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1192-f4c72342
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
