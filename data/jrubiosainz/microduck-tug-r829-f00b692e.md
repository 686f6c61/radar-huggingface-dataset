# jrubiosainz/microduck-tug-r829-f00b692e

## Resumen

`microduck-tug-r829-f00b692e` es una política neuronal experimental publicada por el usuario `jrubiosainz` para la prueba de Tug of War de la Microduck Arena, un espacio de simulación de robótica cooperativa de Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot físico: es un artefacto de política en formato ONNX, etiquetado con `pipeline_tag: robotics` y `library_name: microduck`, que emite acciones de control dentro de un entorno simulado en MuJoCo.

El modelo es un *remix* por fusión (*merge*) de veinte políticas previas de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz), sobre las que se ha aplicado una búsqueda local de acciones: se modifican unas pocas acciones cerca del final de cada combate y se acepta el cambio si mejora la puntuación al reproducirlo en el código de la Arena. La model card reporta una media de 169,475375 cm en cinco combates de rating, con mejoras marginales sobre las políticas base en tres de ellos y cambios nulos en dos.

Su relevancia es acotada y de nicho: sirve como evidencia reproducible (SHA-256 de la política y trazabilidad con dos procesos Linux x86_64 sobre el runner 5 de la Arena) de una técnica de ajuste por búsqueda sobre políticas ya entrenadas, pero no está pensado para producción, no tiene licencia declarada y el repositorio ocupa 0,0 GB, lo que impide verificar los pesos desde los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica simulada; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (política de control por pasos, no modelo de contexto) |
| Tipos de cuantizacion | no disponible; artefacto en ONNX |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible para este modelo; la fuente de alexhegit es Apache-2.0, el resto de fuentes no declara licencia |
| Formato de pesos | ONNX (según tags y runtime declarado: ONNX Runtime 1.24.4) |

Otros metadatos: identificador `jrubiosainz/microduck-tug-r829-f00b692e`, librería `microduck`, `pipeline_tag: robotics`, etiquetas `microduck-policy`, `microduck-arena`, `region:us`. Descargas 0, likes 0, creado y actualizado el 2026-12-28. SHA-256 de la política: `f00b692ee9fc4490e340589c081412e4606f50d6979f5234f7f42a8d06e3ee17`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red (capas, dimensión de observación o de acción, función de recompensa). Lo que sí documenta es el procedimiento de construcción: el modelo es una fusión (*merge*) de veinte políticas publicadas, entre ellas `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v88`, `v123`, `v126` y `v129`; `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `v16-169004` y `v17-169005`; `DenRakEiw/microduck-songkran-duck-tug14`; `rumezhak/microduck-tug-cup7-tug14-search-own`; `alexhegit/microduck-tug-rocm`; `alinalabaz/microduck-tug-cup8`; `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `acf0caaa`; y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. La relación declarada es `base_model_relation: merge`.

Sobre esa base, el entrenamiento consiste en una búsqueda de acciones: cada combate de rating parte del mejor combate publicado para esa semilla, se ajustan algunos valores de acción cerca del final del episodio, se reproduce en el código propio de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. Los combates de copa los juega la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido sobre `songkran-duck-tug14` de DenRakEiw. Se reporta verificación de reproducibilidad con dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con resultados y traza idénticos y recibo en `x86-replay-receipt.json`.

## Capacidades

- Control de política para la prueba de Tug of War en la Microduck Arena (entorno simulado en MuJoCo).
- Ejecución de inferencia en ONNX Runtime, con artefacto compatible con el runtime de la Arena.
- Reproducibilidad verificada: mismos cinco resultados y misma traza en dos procesos independientes.
- Ajuste fino por búsqueda local de acciones en el tramo final de cada combate.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No es un controlador válido para un robot real, según la propia model card.

## Casos de uso

- Evaluación en la Microduck Arena: inscribir la política en la prueba de Tug of War y comparar su puntuación media (169,475375 cm en cinco combates de rating) frente a otras entradas del espacio.
- Reproducción de experimentos de fusión de políticas: usar el SHA-256 y el recibo `x86-replay-receipt.json` para validar que la política produce los mismos resultados en un entorno controlado (MuJoCo 3.10.0, numpy 2.4.1, ONNX Runtime 1.24.4).
- Estudio de búsqueda local de acciones: analizar cómo cambios en unas pocas acciones del tramo final de un episodio producen mejoras de entre 0,000191 cm y 0,688899 cm sobre las políticas base, sin tocar las primeras 26 acciones.
- Línea base para experimentos de *policy merging*: partir de esta fusión de veinte políticas para probar otras combinaciones o métodos de agregación de pesos.
- Docencia en robótica simulada: ilustrar el ciclo completo de política neuronal, entorno de simulación y evaluación reproducible sin necesidad de hardware físico.
- Trazabilidad de autoría en *remixes*: la tabla de la model card atribuye cada combate a su autor original y cuantifica la aportación propia, lo que sirve como plantilla de documentación para trabajos derivados.

## Benchmarks y rendimiento

La model card reporta resultados de la prueba de rating en la Microduck Arena (distancia en centímetros), no benchmarks estándar de NLP.

| Combate (semilla) | Resultado (cm) | Política de partida | Aportación de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm) | +0,000191 |
| Seed 2 | 169,23400 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,101489 |
| Seed 3 | 169,62664 | `alinalabaz/microduck-tug-rating-v88` (168,93774 cm) | +0,688899 |
| Seed 4 | 169,47539 | `alinalabaz/microduck-tug-rating-v126` (169,47539 cm) | 0 (sin cambios) |
| Seed 5 | 169,32154 | `alinalabaz/microduck-tug-rating-v129` (169,32154 cm) | 0 (misma puntuación, 5 valores de acción ajustados) |
| Media | 169,475375 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se indican parámetros ni tamaño del archivo ONNX.
- GPU recomendadas: no disponible. La ejecución verificada se realizó en CPU sobre Linux x86_64 (runner 5 de la Arena).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, que es el stack del runner de la Arena; otros runtimes ONNX no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r829-f00b692e` | Política ONNX (fusión de 20 políticas + búsqueda) | No aplica | Media 169,475375 cm en 5 combates de rating | No disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Política base de rating | No aplica | 169,71912 cm (seed 1) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Política base de rating | No aplica | 168,93774 cm (seed 3) | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base para combates de copa | No aplica | No disponible | No disponible | Hugging Face |

Los modelos comparables pertenecen a la misma familia de políticas de la Microduck Arena. No se dispone de parámetros, arquitectura detallada ni ventanas de contexto para ninguno de ellos, por lo que la comparación se limita a la puntuación de la Arena y a la licencia.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible para este modelo; las fuentes de las que deriva (salvo la de alexhegit, Apache-2.0) no declaran licencia, por lo que el uso comercial no está autorizado de forma clara y los autores originales no fueron consultados antes de publicar la entrada.
- La mejora sobre las políticas base es marginal en dos de los cinco combates (0,000191 cm y 0,101489 cm) y nula en dos, lo que limita su interés práctico frente a las políticas de partida.
- Los combates de copa no usan esta red, sino la de `microduck-tug-cup8-a66-g66-centre`, por lo que el alcance real de la política es más limitado de lo que sugiere el nombre del repositorio.
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes, lo que impide confirmar la integridad y utilidad del artefacto desde los metadatos.
- No hay información sobre sesgos, alucinación, idiomas ni límites de contexto porque el modelo no es lingüístico; estas categorías no son aplicables.
- Riesgo de dependencia de versión: los resultados se verificaron con versiones concretas de MuJoCo, numpy y ONNX Runtime; otras versiones podrían alterar las puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r829-f00b692e
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de rating (seed 1): https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base de rating (seed 2): https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política base de rating (seed 3): https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Política base de rating (seed 4): https://huggingface.co/alinalabaz/microduck-tug-rating-v126
- Política base de rating (seed 5): https://huggingface.co/alinalabaz/microduck-tug-rating-v129
- Fuente de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Fuente de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
