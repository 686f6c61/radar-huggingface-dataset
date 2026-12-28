# jrubiosainz/microduck-tug-r966-1cd33507

## Resumen

`jrubiosainz/microduck-tug-r966-1cd33507` es una política de control para el juego de simulación Tug of War de la Microduck Arena, un espacio de Hugging Face mantenido por Pollen Robotics para evaluar controladores de robots simulados. El modelo no es un modelo de lenguaje: es una política neuronal (exportada en ONNX) que genera acciones de control para el robot Microduck dentro de un entorno físico simulado en MuJoCo. Lo publica el usuario jrubiosainz con fecha del 28 de diciembre de 2026.

El repositorio es un "remix" construido mediante fusión de pesos (*merge*) de hasta 20 políticas base de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), combinando búsqueda propia sobre los últimos pasos de cada *bout* de rating. El autor reporta una media de 169,719691 cm entre cinco semillas, con ganancias locales de hasta 0,833040 cm respecto a las políticas fuente. Todos los *bouts* de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que no es este modelo.

La relevancia es acotada: es un artefacto de competición en simulación que documenta de forma reproducible cómo la búsqueda local sobre las acciones finales de un *bout* mejora la métrica del *scoring* de la arena. El autor indica explícitamente que no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada en ONNX para control robótico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acciones por *bout*, sin especificar) |
| Tipos de cuantizacion | no disponible (formato ONNX; se ejecuta con ONNX Runtime 1.24.4) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (declara ausencia de licencia en las fuentes; incluye texto Apache-2.0 de alexhegit) |
| Formato de pesos | ONNX (librería `microduck`) |

Otros datos proporcionados: SHA-256 de la política `1cd33507243dabd6ac8b0ae3be91cf3e3e67b02603705dfb1a3c33e5a4cd1910`; tamaño del repositorio 0.0 GB; pipeline `robotics`; *tag* `microduck-arena`, `microduck-policy`, `onnx`, `robotics`.

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la política en la información disponible. El repositorio se etiqueta como `merge` (`base_model_relation: merge`) sobre 20 modelos padre, entre ellos `alinalabaz/microduck-tug-rating-v123`, `v66`, `v116`, `v145`, `v22`, `v21`, `v20`, `v19`, `v7`, `microduck-tug-cup8`, `alinalabaz/microduck-tug-rating-v123`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `v16-169004`, `rating-v2-169002`, `DenRakEiw/microduck-songkran-duck-tug14` y `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `acf0caaa`, `microduck-tug-cup8-a66-g66-centre`, `microduck-tug-r959-f6191dde`, `alexhegit/microduck-tug-rocm` y `rumezhak/microduck-tug-cup7-tug14-search-own`.

El método de construcción descrito es de búsqueda local sobre acciones: cada *bout* de rating parte del mejor *bout* publicado para esa semilla y el autor ajusta unas pocas acciones cerca del final, reproducidas con el código de la Arena y conservadas solo cuando la puntuación mejora. Las primeras 26 acciones de cada *bout* permanecen sin tocar. Los *bouts* de copa utilisent la red de `microduck-tug-cup8-a66-g66-centre` (afinado por alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/songkran-duck-tug14`, con un pequeño ajuste del autor). No se detalla composición de dataset, número de tokens de entrenamiento ni si hubo RLHF/DPO, porque no es un modelo de lenguaje.

## Capacidades

- Control robótico simulado: genera acciones de control para el robot Microduck en el entorno MuJoCo 3.10.0 dentro de la Microduck Arena (Tug of War).
- *Scoring* de arena: produce un valor de distancia (cm) por *bout*; el autor reporta una media de 169,719691 cm entre cinco semillas.
- Reproducibilidad: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- Búsqueda local sobre acciones finales: el propio método de generación es una capacidad reproducible documentada (0,000197 cm, 0,101489 cm, 0 cm, 0,833040 cm y 25 ajustes de acción según semilla).
- No contempla generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control, no un LLM.

## Casos de uso

- Competición en Microduck Arena (Tug of War): se envía la política al espacio de Pollen Robotics para competir por puntuación media en el ranking de *rating* de la arena.
- Reproducción de resultados de investigación en simulación: el SHA-256 y el recibo de replay permiten verificar que dos ejecuciones independientes en el runner 5 obtienen las mismas cinco puntuaciones y trazas.
- Punto de partida para búsqueda local de acciones: otros autores pueden tomar este modelo como base *merge* y aplicar la misma técnica de ajuste de las últimas acciones para superar la puntuación de las semillas publicadas.
- Validación de entornos homogéneos (MuJoCo + ONNX Runtime): sirve para probar que un pipeline de inferencia ONNX sobre MuJoCo es determinista entre procesos y máquinas x86_64.
- Estudio de fusiones de políticas (*model merging*) en robótica simulada: el repositorio documenta una cadena de 20 modelos padre y sus relaciones de *merge*, útil para analizar cómo se propagan las mejoras en cadenas de afinado.
- Evaluación comparativa de políticas de control en la arena: permite comparar puntuaciones (cm) de políticas derivadas de alinalabaz, DenRakEiw y rumezhak bajo un mismo protocolo de *rating*.

## Benchmarks y rendimiento

El autor reporta las puntuaciones por semilla (en cm) del *bout* de rating, frente al *bout* fuente con el mismo *seed*:

| Semilla | Puntuación (cm) | Fuente | Ganancia del *search* (cm) |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/`tug-rating-v123` (169,71912 cm) | 0,000197 |
| Seed 2 | 169,23400 | alinalabaz/`tug-rating-v66` (169,13251 cm) | 0,101489 |
| Seed 3 | 170,01580 | jrubiosainz/`tug-r959-f6191dde` (170,01580 cm) | 0 (sin cambios) |
| Seed 4 | 170,30759 | alinalabaz/`tug-rating-v116` (169,47455 cm) | 0,833040 |
| Seed 5 | 169,32176 | alinalabaz/`tug-rating-v145` (169,32176 cm) | 0 cm (25 valores de acción ajustados) |
| **Media** | **169,719691** | — | — |

No se han publicado resultados del tipo MMLU, HumanEval o GSM8K porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y no se informa de forma del peso ni cuantización.
- GPU recomendadas: no disponibles. La evidencia de reproducción se ejecutó en Linux x86_64 sobre el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin especificar atención de GPU.
- Cabe en GPU consumer: no confirmado; al ser un artefacto ONNX de tamaño despreciable por la ficha (0.0 GB), es probable, pero no se documenta.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 (entorno de la Arena). El *tag* `onnx` es el único formato declarado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | Rendimiento (media rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r966-1cd33507` | política ONNX (Tug of War) | no disponible | no disponible | 169,719691 cm | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-r123` | política (fuente del mejor *bout* de Seed 1) | no disponible | no disponible | 169,71912 cm (Seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-r66` | política (fuente de Seed 2) | no disponible | no disponible | 169,13251 cm (Seed 2) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-r116` | política (fuente de Seed 4) | no disponible | no disponible | 169,47455 cm (Seed 4) | no disponible | Hugging Face |

Los valores de los modelos fuente corresponden a la columna "Source" de la tabla del autor; no se dispone de comparativas con rendimiento independiente.

## Limitaciones y advertencias

- Solo simulación: la model card avisa explícitamente de que no es un controlador para un robot real ("Simulation only", "Not a controller for a real robot").
- Reputación de licencias: las fuentes declaran que no tienen licencia; el autor indica que no relicencia su trabajo, que solo la de alexhegit es Apache-2.0 (con texto de licencia incluido) y que no consultó a los demás autores antes de publicar. Si algún autor se opone, pide abrir una discusión en el repositorio.
- Riesgo de sobreajuste a la métrica: la ganancia procede de ajustar unas pocas acciones cerca del final del *bout*; el Seed 3 no mejora nada y el Seed 5 no mejora puntuación pese a ajustar 25 valores de acción.
- Relevancia y uso limitado: no es un modelo de lenguaje, por lo que no tiene sesgos textuales, alucinaciones ni cobertura multilingüe aplicables; sus límites son los del propio entorno MuJoCo y del evaluador de la Arena.
- Procedencia y trazabilidad: la calidad de la fusión depende de la cadena de 20 modelos padre; el autor recomienda consultar `NOTICE` para revisiones exactas.
- Cero tracción pública: 0 descargas y 0 likes en el momento de la ficha, lo que limita la validación comunitaria independiente.
- Compatibilidad: la evidencia se limita a Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no se reporta comportamiento en otras plataformas o versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r966-1cd33507
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes base citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/alinalabaz/microduck-tug-rating-v116, https://huggingface.co/alinalabaz/microduck-tug-rating-v145, https://huggingface.co/jrubiosainz/microduck-tug-r959-f6191dde, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm, https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Artefacto de evidencia citado en la model card: `x86-replay-receipt.json` (en el repositorio del modelo)
