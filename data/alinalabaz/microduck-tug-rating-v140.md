# alinalabaz/microduck-tug-rating-v140

## Resumen

`alinalabaz/microduck-tug-rating-v140` es una política neuronal para el juego Tug of War de la Microduck Arena de Pollen Robotics, publicada exclusivamente como entrada de simulación en el Hub. No es un modelo de lenguaje ni un controlador para un robot real: su única finalidad declarada es competir en los combates de la arena simulada. El autor, `alinalabaz`, lo describe como un "remix" con una parte propia: las cinco bouts de rating parten de bouts publicados por `jrubiosainz` y han sido mejoradas iterativamente por búsqueda local del autor y de `DenRakEiw`.

El modelo se distribuye en formato ONNX y se carga mediante la librería `microduck`. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v139`, por lo que en un combate de copa se comporta exactamente igual; el cambio de esta versión está en las condiciones iniciales de los combates de rating. Su rating declarado es de 169,641203 cm, frente a los 169,640049 cm de `tug-rating-v139` y los 169,641186 cm de `jrubiosainz/microduck-tug-r885` (el líder en el momento de su construcción).

Su relevancia es acotada pero concreta: documenta el estado del arte de una cadena de mejoras cooperativa y competitiva entre varios autores sobre una misma política, con ganancias marginales de entre 0,00000 y 0,0004 cm por paso de búsqueda. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal distribuida en ONNX; librería `microduck`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Tarea | Tug of War en Microduck Arena (simulación) |
| Rating declarado | 169,641203 cm |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red: solo indica que los pesos se publican en ONNX, que la librería es `microduck` y que el modelo hereda la red de `tug-rating-v139` sin cambios. El linaje declarado es extenso: la lista de `base_model` incluye más de cien entradas con relación `merge`, procedentes de repositorios de `jrubiosainz`, `DenRakEiw`, `rumezhak` y `alinalabaz`, entre ellos `microduck-tug-cup7-rocm`, `microduck-git-pull-force-v17*`, `microduck-songkran-duck-tug14` y la serie `microduck-tug-r79` a `microduck-tug-r886`.

El procedimiento de construcción descrito es una combinación de fusión de pesos y ajuste por refuerzo. La red se afinó mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. Las cinco bouts de rating de la semilla 4 arrancan de `jrubiosainz/microduck-tug-r885` y el autor reporta una ganancia de búsqueda propia de entre 0,00000 y 0,0004 cm sobre cada una de ellas.

## Capacidades

- Control de política para el juego Tug of War de la Microduck Arena en entorno simulado.
- Inferencia en formato ONNX mediante la librería `microduck`.
- Participación en combates de copa con el mismo comportamiento que `tug-rating-v139`.
- Participación en combates de rating con condiciones iniciales remezcladas respecto a `tug-rating-v139`.
- Reproducción del linaje de bouts: la model card documenta la fuente de cada uno de los cinco combates de rating.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: sirve como entrada de referencia para medir el rating de otras políticas de Tug of War en condiciones de combate estandarizadas.
- Reproducción de resultados de rating: al documentar la fuente de cada bout y el rating obtenido, permite replicar y auditar la cadena de mejoras entre `jrubiosainz`, `DenRakEiw`, `rumezhak` y `alinalabaz`.
- Investigación sobre fusión de modelos en políticas pequeñas: el linaje `merge` de más de cien repositorios y las ganancias de 0,00000 a 0,0004 cm por paso permiten estudiar el rendimiento marginal de la búsqueda local sobre políticas ya convergidas.
- Experimentos de aprendizaje por refuerzo en simulación: la receta declarada, siete ejecuciones de RL partiendo de `tug-cup7-tug14-search-own`, es una plantilla reutilizable para afinar políticas contra un campo de oponentes.
- Punto de partida para nuevas remezclas: otros autores pueden partir de esta política para encadenar bouts de rating y publicar sus propios remixes con el mismo formato de documentación.
- Pruebas de integración de la librería `microduck` y del runtime ONNX en pipelines de simulación, al ser un artefacto pequeño (0,0 GB en el repositorio) y con una interfaz de carga sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible. El único dato de rendimiento publicado es el rating de la arena, que se compara a continuación con el de las entradas vecinas citadas en la model card.

| Modelo | Rating (cm) | Diferencia frente a esta version |
|---|---|---|
| alinalabaz/microduck-tug-rating-v140 | 169,641203 | — |
| alinalabaz/microduck-tug-rating-v139 | 169,640049 | +0,001154 |
| jrubiosainz/microduck-tug-r885 | 169,641186 | +0,000017 |

Además, el autor reporta que la ganancia propia de su búsqueda local sobre cada bout de rating oscila entre 0,00000 y 0,0004 cm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un artefacto ONNX de tamaño reducido.
- GPU recomendadas: no disponible. Al ejecutarse en simulación y distribuirse en ONNX, no se indican requisitos específicos de GPU.
- Cabe en GPU de consumo: no disponible con datos concretos; el tamaño del repositorio (0,0 GB) es compatible con ejecución en hardware muy limitado o en CPU.
- Opciones de despliegue: carga mediante la librería `microduck` y ejecución del artefacto ONNX; la Microduck Arena se sirve como Space de Hugging Face en `https://huggingface.co/spaces/pollen-robotics/microduck-arena`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v140 | Política ONNX para Tug of War | 169,641203 | No disponible | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v139 | Política ONNX para Tug of War | 169,640049 | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r885 | Política para Tug of War | 169,641186 | No disponible | No disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política base de la cadena RL | No disponible | No disponible | No disponible | Hugging Face |

Las diferencias de rating entre las tres entradas superiores son del orden de milésimas de centímetro, dentro del rango de ganancia que el autor atribuye a cada paso de búsqueda local.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que el modelo es una entrada para la Microduck Arena y que no es un controlador para un robot real.
- Sin licencia declarada: no consta licencia en la información disponible, por lo que el uso comercial queda sin marco explícito y conviene contactar con el autor antes de reutilizarlo.
- Comportamiento idéntico a `tug-rating-v139` en combates de copa: la red subyacente es la misma respuesta por respuesta, de modo que el valor añadido de esta versión se limita a los combates de rating de la semilla 4.
- Idiomas y contexto: no aplican ni están documentados, al no ser un modelo de lenguaje.
- Trazabilidad del linaje incompleta: el límite de 100 entradas `base_model` del Hub obliga al autor a omitir pasos antiguos de la cadena de bouts, que solo aparecen en las cards de versiones anteriores.
- Métricas no verificables de forma independiente: el rating y las ganancias de búsqueda son datos reportados por el autor, sin protocolo de evaluación detallado en la card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v140
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de la cadena de RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base previa de la cadena RL: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Bouts de referencia de la llegada: https://huggingface.co/jrubiosainz/microduck-tug-r885
- Versión anterior directa: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
