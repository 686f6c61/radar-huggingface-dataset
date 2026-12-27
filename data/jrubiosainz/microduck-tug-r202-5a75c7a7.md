# jrubiosainz/microduck-tug-r202-5a75c7a7

## Resumen

`microduck-tug-r202-5a75c7a7` es una política de control para el entorno de simulación Microduck Arena (Tug of War), publicada por el usuario jrubiosainz. Se trata de un modelo de robótica en formato ONNX cuyo propósito es maximizar la distancia de arrastre (en centímetros) en el juego de simulación del mismo nombre, no un modelo de lenguaje.

El modelo es un remix: fusiona pesos de hasta veinte políticas base publicadas por otros autores (DenRakEiw, alinalabaz, rumezhak, alexhegit y el propio jrubiosainz), partiendo del mejor resultado publicado por semilla, y aplica una búsqueda local propia sobre las últimas acciones de cada combate para mejorar la puntuación. El resultado son cinco bouts de rating con una media de 169,009844 cm.

Su relevancia es acotada: sirve como referencia reproducible (SHA-256 del ONNX, recibo de replay en dos procesos independientes) para experimentos de optimización de políticas en el arena, y no está destinado a controlar un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para simulación (no se especifica topología; el artefacto se distribuye como ONNX) |
| Parametros totales | no disponible (tamaño del repo: 0.0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (es una política paso a paso, no un modelo de contexto) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documenta cuantización) |
| Idiomas soportados | no disponibles (modelo de robótica, no lingüístico) |
| Licencia | no disponible para este repositorio; el contenido derivado de alexhegit es Apache-2.0; el resto de fuentes declaran no tener licencia |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se documenta la topología de la red (capas, activaciones, dimensión de observación o de acción). Lo que sí se describe es el método: cada bout de rating parte del mejor bout publicado para esa semilla y una búsqueda local propia ajusta un pequeño conjunto de valores de acción hacia el final del combate. El cambio se conserva únicamente si, al reproducirlo con el código del Arena, la puntuación es mayor. Las primeras 26 acciones de cada bout quedan intactas.

El proceso de fusión se realiza mediante `base_model_relation: merge` sobre los modelos base listados, e incorpora el resultado de la red de `microduck-tug-cup8-a66-g66-centre` (fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own`, de rumezhak, sobre `songkran-duck-tug14`, de DenRakEiw) para todos los bouts de copa. La evaluación de la política se hizo en MuJoCo 3.10.0 con ONNX Runtime 1.24.4 y numpy 2.4.1 en el runner 5 del Arena.

## Capacidades

- Generación de acciones de control en el entorno de simulación Tug of War de Microduck Arena.
- Optimización de la métrica de distancia de arrastre (cm) por bout.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza.
- Reproducción de bouts de copa mediante la red de un modelo base fusionado.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en optimización de políticas: evaluar el efecto de una búsqueda local sobre las acciones finales de un bout partiendo de un baseline publicado, midiendo la ganancia en centímetros (por ejemplo, +0,000495 cm en la semilla 3).
- Reproducción de resultados del Arena: los bots pueden reejecutar el mismo ONNX con el SHA-256 documentado y comprobar que obtienen los mismos cinco bouts.
- Punto de partida para remixes posteriores: al fusionar veinte políticas base con relación de merge, sirve como semilla para nuevas iteraciones y comparar el impacto de cada ajuste.
- Evaluación de infraestructura de simulación: validar la consistencia entre versiones de MuJoCo, ONNX Runtime y numpy comparando trazas de replay.
- Experimentos con políticas híbridas: usar la red de cup8 para los bouts de copa y la búsqueda afinada para los de rating, y estudiar si ambas estrategias son compatibles.
- Benchmarking de pipelines ONNX: medir latencia de inferencia de una política ONNX dentro del bucle de MuJoCo y comparar con otras variantes publicadas (ROCm, cup7, cup8).

## Benchmarks y rendimiento

Resultados propios por semilla (bouts de rating):

| Semilla | Distancia (cm) | Bout de partida (fuente) | Mejora de esta búsqueda |
|---|---|---|---|
| Seed 1 | 169.07105 | DenRakEiw `git-pull-force-v17zn-169009` | 0 (misma puntuación, 8 valores de acción ajustados) |
| Seed 2 | 169.12693 | DenRakEiw `git-pull-force-v17zj-169009` | +0.000012 |
| Seed 3 | 168.82381 | alinalabaz `tug-rating-v23` (sobre DenRakEiw `git-pull-force-v16-169004`) | +0.000495 |
| Seed 4 | 169.46942 | DenRakEiw `git-pull-force-v17zm-169009` | +0.000072 |
| Seed 5 | 168.55801 | alinalabaz `tug-rating-v49` | +0.000006 |
| Media | 169.009844 | — | — |

Estas cifras son dentro de un único arena y una única métrica; no equivalen a benchmarks generales de IA. No se proporcionan resultados comparativos directos contra los modelos base en las cinco semillas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y se distribuye un único artefacto ONNX de política, con un tamaño típico de pocos KB a unos pocos MB según la red.
- GPU recomendada: no se indica; el modelo se ha validado en Linux x86_64 con CPU (numpy 2.4.1, ONNX Runtime 1.24.4), y existe una variante ROCm publicada por el mismo autor (`microduck-tug-cup7-rocm-*`), lo que sugiere soporte de CPU y AMD.
- GPU de consumo: no se documenta compatibilidad con CUDA ni con tarjetas concretas; por el tamaño del artefacto cabe en cualquier consumidor, incluso en entornos sin GPU.
- Despliegue: ONNX Runtime (explícitamente 1.24.4), MuJoCo 3.10.0 y el código del Microduck Arena; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a una política.
- Latencia y throughput: no disponibles; la evaluación se hizo en el runner 5 del Arena sin mediciones de tiempo publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Comportamiento | Licencia |
|---|---|---|---|---|---|
| `microduck-tug-r202-5a75c7a7` (este) | Política ONNX para Tug of War | no disponible | no aplica | Media de 169.009844 cm en 5 seeds | Sin licencia declarada |
| `microduck-tug-cup8-a66-g66-centre` | Política ONNX para bouts de copa | no disponible | no aplica | Base para els bouts de copa | Sin licencia declarada |
| `microduck-tug-cup7-rocm` (alexhegit) | Política ONNX con soporte ROCm | no disponible | no aplica | Publicación con licencia Apache-2.0 | Apache-2.0 |
| `microduck-git-pull-force-v17zn-169009` (DenRakEiw) | Política ONNX | no disponible | no aplica | 169.07105 cm en Seed 1 | Sin licencia declarada |

No hay comparativas con modelos fuera del Microduck Arena porque no son intercambiables.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencia mixta y sin acuerdo con los autores originales: alexhegit es Apache-2.0, pero el resto de fuentes no declara licencia y el autor señala que no pidió permiso antes de la publicación. Cualquier uso comercial o redistribución debe revisarse con cada autor.
- Repositorio sin datos de idiomas, tamañoте, parámetros ni cuantizaciones; no se puede auditar la red más allá del ONNX suministrado.
- Riesgo de sobreajuste a las cinco semillas de rating documentadas; la búsqueda local solo modifica las acciones finales, por lo que los primeros 26 pasos dependen íntegramente de la política base fusionada.
- No hay garantía de que los ajustes de +0,000012 a +0,000495 cm generalicen a otros seeds, otras versiones del Arena o a bouts de copa.
- No se dispone de código de entrenamiento, datos, recetas de merge ni hiperparámetros; la reproducibilidad se limita al replay del resultado.
- El repositorio ocupa 0,0 GB y la fecha de creación/actualización es de 2026-12-27; sin más evidencia que la del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r202-5a75c7a7
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado como referencia de bouts de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes de bouts de rating mencionadas: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zn-169009 , https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009 , https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004 , https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009 , https://huggingface.co/alinalabaz/microduck-tug-rating-v23 , https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Variantes del propio autor y de alexhegit: https://huggingface.co/alexhegit/microduck-tug-rocm , https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 , https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa , https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own , https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Ficheros citados en la model card: `x86-replay-receipt.json` y `NOTICE` (en el repositorio del modelo, no se proporcionan URL directas)
