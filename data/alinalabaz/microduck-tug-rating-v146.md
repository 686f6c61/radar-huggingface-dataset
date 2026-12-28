# alinalabaz/microduck-tug-rating-v146

## Resumen

`alinalabaz/microduck-tug-rating-v146` es una política entrenada para la competición de simulación Tug of War del espacio Microduck Arena, no un controlador para robot físico. El modelo pertenece a la librería y ecosistema `microduck`, se publica en formato ONNX y está etiquetado con el pipeline `robotics`. El autor es `alinalabaz` y la model card deja claro que su uso es exclusivamente de simulación.

Se trata de un remix de una entrada anterior, `tug-rating-v145`, del mismo autor: la red subyacente es idéntica, "respuesta por respuesta", y solo cambian las cintas de rating utilizadas para puntuar los combates. El modelo se construye sobre una cadena de modelos base procedentes de `jrubiosainz`, `DenRakEiw` y `rumezhak`, con una relación declarada de tipo `merge`. La ficha indica que el autor afinó la red por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

La relevancia de esta entrada es muy acotada: se presenta como una instantánea diaria de rating con una puntuación declarada de 169,642028 cm, ligeramente por encima de `tug-rating-v145` (169,642022 cm) y de `jrubiosainz/tug-r943 search remix` (169,642023 cm, el líder en el momento de construirla). El repositorio ocupa 0,0 GB y registra 0 descargas y 0 me gusta en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de red neuronal del ecosistema `microduck`, empaquetada como ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a una política de control en simulación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (noapplicable) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`onnx` en las etiquetas del repositorio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. Los metadatos describen una política (`microduck-policy`) destinada a la arena de simulación (`microduck-arena`) con la etiqueta de tarea `robotics` y empaquetado ONNX. La model card indica que la red fue afinada mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez ya era un ajuste de la última capa de `DenRakEiw/microduck-songkran-duck-tug14`.

La entrada es un remix de `tug-rating-v145` en el que, según la model card, solo difieren las cintas de rating: la búsqueda local del autor se aplicó sobre combates ya publicados por otros usuarios (`jrubiosainz` y `DenRakEiw`), con ganancias declaradas de entre 0,00000 y 0,0004 cm sobre cada cinta de origen. La lista de modelos base incluye decenas de revisiones intermedias de la cadena de combates (`tug-r134` hasta `tug-r937`, además de `tug-cup7-rocm`, `songkran-duck-tug14` y `git-pull-force`), con la limitación de 100 entradas `base_model` que impone el Hub; las cadenas más antiguas se documentan en las fichas de entradas previas. No se aportan datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO, por lo que no están disponibles.

## Capacidades

- Generación de acciones de control en simulación Tug of War dentro de Microduck Arena.
- Evaluación en combates de copa contra el campo de contenders de la arena.
- Sincronización exacta de comportamiento con `tug-rating-v145` en combates de copa, al compartir red.
- Puntuación de rating separada de la política, mediante cintas de combates propias.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, visión, audio, multilingüismo, tool calling ni uso de agentes.
- No es un controlador válido para robots reales.

## Casos de uso

- Competición simulada en Microduck Arena: la política se carga como entrada de la arena para disputar la modalidad Tug of War frente a otras políticas publicadas.
- Seguimiento de ranking diario: la ficha acompaña a cada bot con un rating refrescado a fecha de 2026-12-28, útil para comparar pequeñas mejoras de búsqueda local.
- Evaluación comparada de políticas: sirve como referencia de "misma red, distintas cintas" para medir cuánto aporta una búsqueda local sobre el rating.
- Investigación en RL aplicado a simulación: permite reproducir el linaje de *fine-tuning* por refuerzo sobre `microduck-tug-cup7-tug14-search-own` en siete ejecuciones encadenadas.
- Integración en pipelines de evaluación de simuladores: al estar en ONNX, puede cargarse en entornos de inferencia estándar de la librería `microduck` para ejecutar combates por lotes.
- Estudio de cadenas de *merge* y remix: la lista extensa de modelos base y la relación `merge` la convierten en un caso documentado de construcción iterativa de políticas donde cada entrada hereda y re-compara cintas.
- Pruebas de regresión de comportamiento: al compartir red con `tug-rating-v145`, se puede usar para verificar que los cambios en la tabla de rating no alteran la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada es el rating de la entrada:

| Metrica | Valor |
|---|---|
| Rating de la entrada | 169,642028 cm |
| Rating de `tug-rating-v145` (versión anterior) | 169,642022 cm |
| Rating de `jrubiosainz/tug-r943 search remix` (líder al construirla) | 169,642023 cm |
| Ganancia de la búsqueda local sobre cada cinta | entre 0,00000 y 0,0004 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El peso del repositorio se lista como 0,0 GB, sin más detalle sobre el tamaño del archivo ONNX.
- GPU recomendadas: no disponibles; como política ONNX de simulación no se especifica un mínimo por modelo de GPU.
- Cabe en GPU de consumo: no se indica; al no haber datos de tamaño ni de formato adicional, no puede afirmarse.
- Opciones de despliegue: runtime de la librería `microduck` y ejecución ONNX dentro de Microduck Arena; no se detallan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta política).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating declarado | Red | Licencia | Estado |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v146` | Remix de rating | 169,642028 cm | Igual a `tug-rating-v145` | no disponible | Actual |
| `alinalabaz/microduck-tug-rating-v145` | Entrada previa | 169,642022 cm | Red base | no disponible | Referencia anterior |
| `jrubiosainz/microduck-tug-r943 search remix` | Remix de búsqueda | 169,642023 cm | no disponible | no disponible | Líder al construir v146 |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Modelo base de la cadena | no disponible | Red de partida del RL | no disponible | Base |

Diferencias relevantes: las tres entradas de la tabla comparativa de rating presentan diferencias por debajo de 0,00001 cm; la única mejora real de v146 respecto a v145 es la recomposición de las cintas de rating, no del modelo. La ganancia declarada de la búsqueda local (hasta 0,0004 cm por cinta) sigue siendo superior al margen observado entre entradas. No hay otros modelos comparables con datos publicados.

## Limitaciones y advertencias

- Restricción explícita: es una política para simulación; la model card advierte que "no es un controlador para un robot real".
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica como tal, ésta no es una política generativa de lenguaje; los riesgos son de sobreajuste a las cintas de rating y al campo de la copa.
- La mejora sobre `tug-rating-v145` es de 0,000006 cm, un valor demasiado pequeño para considerarse una mejora significativa; la red es la misma.
- El propio autor limita la lista de `base_model` a 100 entradas y deja el resto a las fichas de entradas anteriores, lo que dificulta rastrear el linaje completo desde esta ficha.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- No hay idiomas, tokens, tamaño de contexto ni benchmarks publicados, por lo que no es evaluable por métricas convencionales.
- No se documentan parámetros, tipo de cuantización ni latencia, lo que impide estimar coste de despliegue desde el repositorio.

## Enlaces

- [alinalabaz/microduck-tug-rating-v146 en Hugging Face](https://huggingface.co/alinalabaz/microduck-tug-rating-v146)
- [Microduck Arena (Space de Hugging Face)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- Modelos base citados, entre otros:
  - [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
  - [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
  - [jrubiosainz/microduck-tug-cup7-rocm-2c9884b2](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2)
  - [jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd)
  - [DenRakEiw/microduck-git-pull-force-v17zf-169007](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zf-169007)
  - [DenRakEiw/microduck-git-pull-force-v17zh-169009](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009)
  - [DenRakEiw/microduck-git-pull-force-v17zs-169009](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
