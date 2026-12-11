# jrubiosainz/microduck-tug-cup7-d53m3-bd1c0e87

## Resumen

Microduck-tug-cup7-d53m3-bd1c0e87 es una entrada de competición para Microduck Arena Tug of War, un entorno de simulación de robótica en el que dos políticas compiten por arrastrar un objeto. Lo publica el usuario jrubiosainz como artefacto de participación en dicha arena, no como modelo de lenguaje: la etiqueta de pipeline es `robotics`, la librería es `microduck` y los pesos se distribuyen en formato ONNX. El repositorio ocupa 0.0 GB y la política tiene un tamano exacto de 1 852 297 bytes, identificada por el SHA-256 `bd1c0e8774c9c43abf865133837b5e931e7ac883a77ea01dfa1a602d443d3544`.

Técnicamente es un merge construido sobre la entrada previa del mismo autor `jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0` (denominada r13), a la que se anade una capa de búsqueda exacta por observación de 34 filas (observación, acción) extraídas de cintas de semillas de rating. Cuando ninguna fila de esa capa coincide, se ejecuta sin cambios el grafo de r13, incluidas sus tablas y su red head-to-head `d53m3_k11v2`. El modelo declara ocho modelos base combinados mediante `base_model_relation: merge`.

La relevancia es acotada: se trata de un artefacto de competición reproducible, no de un modelo de propósito general. Su interés reside en la trazabilidad (replays bit a bit verificados con el evaluador oficial, procedencia fila a fila en `R14-overlay-provenance.json`) y en las prácticas de atribución de cintas de otros participantes. No dispone de licencia declarada ni de idiomas soportados, y está marcado explícitamente como solo simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; grafo ONNX heredado de r13 con capa de búsqueda exacta por observación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que no se afirma una licencia global) |
| Formato de pesos | ONNX (política de 1 852 297 bytes, SHA-256 `bd1c0e87...d3544`) |

## Arquitectura y entrenamiento

La política es una entrada de Tug of War en Microduck Arena, evaluada con el runner oficial versión 5 sobre x86-64 local. Su estructura es un merge de ocho modelos base: `jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0`, `alinalabaz/microduck-tug-tape-v2`, `GinDuck/microduck-tug-norris-t07`, `suraj-phanindra/microduck-tug-hc10-aifund`, `SSH111111/microduck-tug-p10`, `jrubiosainz/microduck-tug-cup3-p10g-3a94031b`, `GinDuck/microduck-tug-norris-p10c` y `jrubiosainz/microduck-tug-cup3-h9-29a9ef4a`. Sobre el grafo resultante se antepone una capa de lookup de 34 filas con pares (observación, acción) procedentes de cintas de semillas de rating; fuera de esas coincidencias exactas, el comportamiento es idéntico al de r13.

El "entrenamiento" en este contexto consiste en la grabación y refinamiento de cintas de acciones open-loop, una por semilla oficial, más una búsqueda estocástica local sobre la cinta en una réplica exacta del rating bout de la Arena (runner 5). La semilla 2 incorpora una mejora de +0.00008941 cm a partir de la fila 46; la semilla 4 toma las filas 60-69 tal como fueron grabadas por `alinalabaz/microduck-tug-tape-v2`, cuya card indica que se grabó a partir de `GinDuck/microduck-tug-norris-t07` y fue refinada por alinalabaz. No se declara número de tokens, composición de dataset ni fases de RLHF/DPO, por no ser aplicables.

## Capacidades

- Ejecución de una política de control para Tug of War en Microduck Arena, en modo simulación exclusivamente.
- Replay determinista de cinco rating bouts oficiales, verificado dos veces en procesos separados con resultado idéntico bit a bit.
- Lookup exacto por observación sobre 34 filas, con fallback al grafo de r13 cuando no hay coincidencia.
- Red head-to-head `d53m3_k11v2` heredada de r13, conservada sin cambios.
- Trazabilidad de procedencia por semilla y por fila mediante `R14-overlay-provenance.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Replicación de resultados de competición: el artefacto permite reproducir los cinco bouts oficiales con el evaluador de la Arena y el runner 5, obteniendo el mismo valor en x86-64, lo que sirve para auditar envíos.
- Verificación de determinismo en pipelines de evaluación: al ejecutarse dos veces en procesos separados con salida idéntica bit a bit, es útil como caso de prueba de robustez del propio evaluador.
- Estudio de atribución y linaje de artefactos: el `NOTICE`, los ficheros `R13-*` y `R14-overlay-provenance.json` documentan qué procede de cada autor y qué se modificó, lo que resulta adecuado para analizar prácticas de crédito en competiciones abiertas.
- Investigación sobre memorización por lookup: la capa de 34 filas frente al grafo subyacente permite medir cuánto de la puntuación proviene de coincidencia exacta y cuánto del comportamiento general de la política.
- Docencia sobre evaluación en robótica simulada: sirve para ilustrar diferencias entre cintas open-loop y políticas reactivas, y el efecto de perturbaciones mínimas (+0.00008941 cm) en la puntuación final.
- Comparación de merges de políticas: al declarar ocho modelos base con relación `merge`, permite estudiar cómo se combinan entradas de distintos autores y qué se conserva sin cambios.

## Benchmarks y rendimiento

Resultados declarados por el autor con el evaluador oficial (runner 5, x86-64, replay local exacto):

| Semilla | Esta entrada | r13 tug-cup6-d53m3-8868d2f0 (publicada) |
|---|---|---|
| 1 | 169.04528737068176 | 169.04528737068176 |
| 2 | 169.1247284412384 | 169.12463903427124 |
| 3 | 168.81340742111206 | 168.81340742111206 |
| 4 | 169.46210861206055 | 169.4619357585907 |
| 5 | 168.55317950248718 | 168.55317950248718 |

Agregado declarado: 168.999742269516 (`0x1.51ffde3800000p+7`), con cinco `pit_won`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto pesa 1 852 297 bytes y se ejecuta como política ONNX en simulación, no como modelo generativo.
- GPU recomendadas: no disponibles; la evaluación declarada se realizó en x86-64 local con el runner 5, sin mención de aceleración por GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor cita un runner local x86 (`runner-5`) y el evaluador oficial de Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Puntuación agregada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-cup7-d53m3-bd1c0e87 | Merge con capa de lookup | 1 852 297 bytes | 168.999742269516 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0 (r13) | Política base | no disponible | ligeramente inferior en semilla 2 y 4 | no disponible | Hugging Face |
| alinalabaz/microduck-tug-tape-v2 | Cinta grabada y refinada | no disponible | 169.46210861206055 en semilla 4 | no disponible | Hugging Face |
| GinDuck/microduck-tug-norris-t07 | Entrada de origen de la cinta anterior | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la card indica explícitamente "Simulation only"; no debe trasladarse a un entorno físico sin validación adicional.
- Sesgos conocidos: no disponibles; al ser una política de control y no un modelo de lenguaje, no aplica el concepto habitual de sesgo, pero sí el sobreajuste a las semillas y cintas concretas.
- Riesgo de sobreajuste por lookup: la capa de 34 filas está extraída de las cintas de rating, por lo que la mejora se concentra en esas observaciones exactas y no generaliza necesariamente fuera de ellas.
- Dependencia del evaluador: los resultados están ligados al runner 5 y al evaluador oficial; cambios de versión pueden invalidar los replays.
- Licencia: no se declara licencia y el autor afirma explícitamente que no se afirma una licencia global; el uso comercial queda sin base legal clara.
- Atribución: parte de las cintas proceden de otros participantes y se reutilizan con crédito, sin relicenciarse; cualquier redistribución debe respetar esa cadena de créditos en `NOTICE`.
- Idiomas y contexto: no aplica ni está disponible; no es un modelo de texto.
- Reproducibilidad: verificada en x86-64 con el runner 5 dos veces; no se declara verificación en otras arquitecturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup7-d53m3-bd1c0e87
- Modelo base principal (r13): https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0
- Cinta de la semilla 4: https://huggingface.co/alinalabaz/microduck-tug-tape-v2
- Entrada de origen de la cinta anterior: https://huggingface.co/GinDuck/microduck-tug-norris-t07
- Otras entradas base: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund, https://huggingface.co/SSH111111/microduck-tug-p10, https://huggingface.co/jrubiosainz/microduck-tug-cup3-p10g-3a94031b, https://huggingface.co/GinDuck/microduck-tug-norris-p10c, https://huggingface.co/jrubiosainz/microduck-tug-cup3-h9-29a9ef4a
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
