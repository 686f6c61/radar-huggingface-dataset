# jrubiosainz/microduck-tug-r604-b0872f05

## Resumen

`jrubiosainz/microduck-tug-r604-b0872f05` es una política de control entrenada por el usuario `jrubiosainz` para la prueba de Tug of War de la Microduck Arena, una competición de robótica simulada alojada en Hugging Face Spaces por Pollen Robotics. El modelo no es un modelo de lenguaje ni un controlador para un robot real: es un remix por fusión (`base_model_relation: merge`) de diecinueve políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), exportado en formato ONNX.

La propuesta técnica es una búsqueda local sobre episodios ya existentes: cada combate de la categoría rating parte de la mejor puntuación publicada para esa semilla y se ajustan algunos valores de acción cerca del final del episodio, revalidando el resultado con el código de la Arena y conservando el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate no se modifican. El resultado agregado es una media de 169.179575 cm en las cinco semillas de rating.

Su relevancia es acotada pero clara para quien investiga optimización de políticas en simulación: documenta de forma verificable la ganancia incremental de cada semilla, incluye el SHA-256 de la política, un recibo de reproducción en dos procesos Linux x86_64 independientes y la lista exacta de fuentes con sus revisiones. El repositorio ocupa 0.0 GB en el momento de la consulta y no registra descargas ni valoraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal para robótica simulada; arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponibles; el artefacto distribuido es ONNX |
| Idiomas soportados | no disponible (política de control, sin capacidades de lenguaje) |
| Licencia | no disponible; el remix no relicencia las fuentes y solo alexhegit declara Apache-2.0 |
| Formato de pesos | ONNX (según etiqueta `onnx` y librería `microduck`) |
| Librería | `microduck` |
| Pipeline | robotics |
| Relación con modelos base | merge de 19 políticas |
| SHA-256 de la política | b0872f0518dc35bbac856c5cd08a5b69be5c555b2d494d3eb1b27d90a72064b8 |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La model card no describe la topología de la red: se limita a declarar la librería `microduck`, el pipeline de robótica y el formato ONNX. Lo que sí documenta con precisión es el procedimiento de construcción: un merge de diecinueve políticas, con `base_model_relation: merge`, al que se superponen los resultados de una búsqueda local del autor.

El método de búsqueda es incremental y verificable. Para cada una de las cinco semillas de rating se parte del mejor combate publicado por otros autores y se aplica un ajuste descendente sobre las acciones finales del episodio. Las ganancias declaradas son: 0.521928 cm en la semilla 1 (partiendo de 169.19082 cm de `tug-rating-v88` de alinalabaz), 0.085908 cm en la semilla 2 (desde `tug-rating-v66`, 169.13251 cm), 0.000173 cm en la semilla 3 (desde `tug-rating-v88`, 168.93774 cm), 0.001156 cm en la semilla 4 (desde `git-pull-force-v17zm-169009` de DenRakEiw, 169.46935 cm) y una semilla 5 con la misma puntuación que `tug-rating-v94` (168.55829 cm) pero con 41 valores de acción ajustados. En total, la media es de 169.179575 cm.

Los combates de copa, en cambio, no usan esta búsqueda sino la red de `microduck-tug-cup8-a66-g66-centre`, descrita como un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construida sobre `songkran-duck-tug14` de DenRakEiw. No se detalla el dataset de entrenamiento, el número de pasos ni si hubo refuerzo u optimización por preferencias.

## Capacidades

- Control de una política dentro de la prueba de Tug of War de la Microduck Arena, solo en simulación.
- Reproducción determinista documentada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Mejora local verificada sobre políticas base publicadas, con la ganancia cuantificada semilla a semilla.
- Compatibilidad con el ecosistema de la Microduck Arena (etiquetas `microduck-policy` y `microduck-arena`).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, uso de agentes o multilingüismo: el pipeline declarado es exclusivamente `robotics`.

## Casos de uso

- Validación de optimización de políticas en simulación: usar el modelo como referencia de cuánto mejora una política tras una búsqueda local de acciones finales, comparando la tabla de ganancias por semilla que publica la card.
- Investigación sobre búsqueda de acciones terminales en robótica simulada: el modelo documenta que cambios en las últimas acciones de un episodio pueden incrementar la puntuación, lo que permite aislar el efecto de la fase final del control.
- Reproducción de resultados en competiciones de Hugging Face Spaces: las instrucciones de ejecución (Python con numpy, MuJoCo, ONNX Runtime y el runner de la Arena) sirven como plantilla para repetir evaluaciones de otros concursantes.
- Auditoría de procedencia de un merge: el repositorio incluye `NOTICE` con cada fuente y su revisión exacta, lo que facilita verificar qué políticas base componen el resultado y qué parte es original.
- Comparación de generaciones dentro de una misma tarea: al partir de `tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v88` y `v94`, permite estudiar la evolución de puntuación de una serie de políticas sobre seeds equivalentes.
- Análisis de integrabilidad en pipelines ONNX: sirve para comprobar cómo se sirve una política ONNX en MuJoCo con ONNX Runtime como backend de inferencia.
- Registro anecdótico de colaboración abierta: el modelo documenta que ninguno de los autores base fue consultado antes de la publicación, lo que lo convierte en un caso de estudio sobre convenciones de licenciamiento en la comunidad.

## Benchmarks y rendimiento

Los únicos datos publicados son las puntuaciones de Tug of War por semilla, medidas en centímetros en el simulador de la Arena. No hay benchmarks tipo MMLU, HumanEval o GSM8K porque no es un modelo de lenguaje.

| Semilla | Puntuación (cm) | Política base | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| 1 | 169.71275 | `alinalabaz/microduck-tug-rating-v88` | 0.521928 |
| 2 | 169.21842 | `alinalabaz/microduck-tug-rating-v66` | 0.085908 |
| 3 | 168.93792 | `alinalabaz/microduck-tug-rating-v88` | 0.000173 |
| 4 | 169.47051 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` | 0.001156 |
| 5 | 168.55829 | `alinalabaz/microduck-tug-rating-v94` | Misma puntuación; 41 valores de acción ajustados |
| Media | 169.179575 | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible. La card no informa del tamaño del grafo ONNX ni del número de parámetros; el repositorio figura con 0.0 GB.
- GPU recomendadas: no disponibles. La evidencia reportada se obtuvo en el runner 5 de la Arena en Linux x86_64, sin detallar hardware gráfico.
- Cabo en GPU de consumo: no disponible. Por el tamaño del repositorio y la naturaleza de la tarea parecería viable en hardware modesto, pero no hay dato que lo confirme.
- Requisitos de software documentados: numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables ni documentadas; el modelo se ejecuta dentro de la Microduck Arena con MuJoCo y ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparación natural es con las políticas base de las que parte el merge, presentes en el mismo ecosistema y evaluadas con el mismo protocolo.

| Modelo | Relación con este modelo | Puntuación de partida (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r604-b0872f05` | Este modelo | Media 169.179575 | no disponible (remix sin relicencia) | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Fuente de las semillas 1 y 3 | 169.19082 (semilla 1) y 168.93774 (semilla 3) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Fuente de la semilla 2 | 169.13251 | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Fuente de la semilla 5 | 168.55829 | no declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Fuente de la semilla 4 | 169.46935 | no declarada | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Red que juega los combates de copa | no disponible | no declarada | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Fuente del merge | no disponible | Apache-2.0 | Hugging Face |

Las ganancias del remix son muy pequeñas en términos absolutos: la mayor es de 0.522 cm sobre un combate de casi 169 cm, y dos de las cinco semillas mejoran en menos de 0.002 cm. La ventaja, por tanto, no está en la puntuación sino en la transparencia del proceso.

## Limitaciones y advertencias

- Aviso explícito del autor: "Simulation only. Not a controller for a real robot". No debe emplearse como controlador de un robot físico.
- Licencia no disponible: las fuentes distintas de la de alexhegit (Apache-2.0) no declaran licencia, y el autor indica que no las relicencia ni pidió permiso a sus autores. El uso comercial de este remix es jurídicamente incierto.
- Sesgos conocidos: no aplican sesgos de lenguaje, pero sí un sesgo de método: la búsqueda solo toca acciones cercanas al final del episodio, por lo que la política está sobrerrepresentada en condiciones de final de combate.
- Riesgo de sobreajuste al simulador: las puntuaciones se obtienen con una versión concreta de MuJoCo (3.10.0) y de numpy (2.4.1); cambios de versión pueden alterar el resultado.
- La ganancia efectiva es marginal en tres de las cinco semillas (0.000173 cm, 0.001156 cm y 0.085908 cm), donde el tamaño del efecto es dudoso frente al ruido de simulación.
- Las semillas de rating parten de políticas de terceros, por lo que el desempeño no es inherente al entrenamiento de este modelo sino al de las fuentes.
- No hay información sobre parámetros, contexto, cuantizaciones ni idiomas: no es un modelo de lenguajes y no debe evaluarse como tal.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y su tamaño se reporta como 0.0 GB, lo que dificulta verificar su contenido sin comprobación directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r604-b0872f05
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `alinalabaz/microduck-tug-rating-v88`: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Política base `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política base `alinalabaz/microduck-tug-rating-v94`: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Política base `DenRakEiw/microduck-git-pull-force-v17zm-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de reproducción `x86-replay-receipt.json` y fichero `NOTICE`: referenciados en la model card del repositorio (rutas relativas al propio repositorio de Hugging Face).
