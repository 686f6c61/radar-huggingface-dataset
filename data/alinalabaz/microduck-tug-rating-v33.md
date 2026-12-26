# alinalabaz/microduck-tug-rating-v33

## Resumen

`alinalabaz/microduck-tug-rating-v33` es una política de control para el juego "Tug of War" de Microduck Arena, un entorno de simulación publicado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es un fichero ONNX que recibe 61 observaciones y emite 14 acciones, diseñado exclusivamente para competir en la arena simulada.

Técnicamente es un híbrido entre una red neuronal pequeña de cuatro capas (fine-tuned por refuerzo) y cinco "cintas" de acciones en bucle abierto que se reproducen en las rondas de rating. La red procede de una cadena de remixes sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`; al autor se le atribuyen siete ejecuciones de fine-tuning RL contra el campo de copa, con cambios máximos de 0,088 en cualquier peso.

Su relevancia es de nicho: sirve como referencia de cómo se encadenan remixes, búsqueda local y RL en un benchmark de robótica simulado. El modelo reporta una puntuación de rating de 169,006906 cm, frente a 169,006873 de su versión anterior (`tug-rating-v32`) y 169,006875 de `tug-r36 search remix`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward de cuatro capas (política RL) empaquetada con cinco cintas de acciones en bucle abierto |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observación de 61 entradas, historial de una acción (keying sobre la acción previa) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de políticas robóticas, no de texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red de cuatro capas con normalizador de observaciones. El autor indica que el normalizador procede sin cambios de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bd`), y que las capas ocultas y la escala de observación provienen de `DenRakEiw/microduck-songkran-duck-tug14` (revisión `b4d99d68`), con la última capa y la media del normalizador reajustadas por rumezhak. Sobre ese punto de partida, el autor ejecutó siete ejecuciones consecutivas de fine-tuning por refuerzo contra el campo de la copa, moviendo todos los pesos en un máximo de 0,088 (cambio típico de 0,01).

Las cinco rondas de rating son cintas de acciones en bucle abierto grabadas de modelos de terceros (`DenRakEiw/microduck-git-pull-force-v17g`, `v17b`, `v17f` y `jrubiosainz/microduck-tug-r27` y `r36`), con mejoras posteriores de búsqueda local del autor de entre 0,00000 y 0,00105 cm. La política detecta el inicio de una ronda de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexándose por la acción emitida en el paso anterior. En cualquier otra ronda (es decir, en toda ronda de copa) actúa la red desde el primer paso, ya que la ronda parte de una semilla aleatoria secreta y ninguna cinta llega a dispararse. No se menciona RLHF ni DPO, algo esperable en un modelo de control.

## Capacidades

- Generación de acciones de control robótico en un entorno simulado concreto (Tug of War de Microduck Arena).
- Reconocimiento de la pose inicial para clasificar rondas de rating y reproducir la cinta correspondiente.
- Reproducción fiel de cintas de acciones en bucle abierto para rankings deterministas.
- Política reactiva general (red de cuatro capas) para rondas de copa con semilla aleatoria.
- Integración como entrada de la competición Microduck Arena mediante espacio público en Hugging Face.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Participación en la categoría Tug of War de Microduck Arena: el fichero se carga como participante y puntúa en las rondas de rating y de copa según las reglas del espacio.
- Benchmark de cadenas de remixes: sirve para auditar cómo evoluciona la puntuación de rating entre generaciones (`v32` con 169,006873 cm frente a `v33` con 169,006906 cm) con trazabilidad de cada cinta de origen.
- Investigación sobre búsqueda local de plantillas en bucles abiertos: las ganancias declaradas por cinta (hasta +0,00105 cm) permiten medir cuánto aporta la búsqueda frente al punto de partida publicado.
- Experimentos de fine-tuning RL por capas con política pequeña: el modelo documenta cambios máximos de 0,088 y típicos de 0,01 a lo largo de siete ejecuciones, útil como referencia de estabilidad.
- Reproducción de experimentos: cada cinta cita la ejecución de origen (por ejemplo `01MASEN9F965WJZ1R4N91P`) y la revisión del repositorio base, lo que facilita la regeneración de resultados.
- Evaluación de robustez frente a semillas aleatorias: en copa la política no usa cintas, por lo que el modelo es un objeto de estudio relevante para medir la diferencia entre comportamiento reactivo y memorizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la puntuación de rating en Tug of War (cm):

| Entrada | Puntuación de rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v33` | 169,006906 |
| `alinalabaz/microduck-tug-rating-v32` | 169,006873 |
| `jrubiosainz/microduck-tug-r36 search remix` | 169,006875 |

Puntuaciones por cinta declaradas en la model card:

| Cinta | Origen | Puntuación (cm) | Ganancia de búsqueda local (cm) |
|---|---|---|---|
| Semilla 1 | `DenRakEiw/microduck-git-pull-force-v17g-169006@f40493f7` | 169,05800 | +0,00105 |
| Semilla 2 | `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b` | 169,12675 | +0,00000 |
| Semilla 3 | `jrubiosainz/microduck-tug-r27-8ad6477d@09609730` | 168,82380 | +0,00000 |
| Semilla 4 | `jrubiosainz/microduck-tug-r36-3bc3b22a@ebc3a288` | 169,46824 | +0,00000 |
| Semilla 5 | `DenRakEiw/microduck-git-pull-force-v17f-169006@27a21a7f` | 168,55773 | +0,00006 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere un artefacto ONNX muy pequeño.
- GPU recomendadas: no disponible; al ser una red de cuatro capas con 61 entradas y 14 salidas, la inferencia no requiere GPU dedicada.
- Cabe en GPU de consumo: presumiblemente sí en cualquier GPU moderna y probablemente también en CPU, dado el tamaño declarado del repositorio.
- Opciones de despliegue: ejecución ONNX mediante la librería `microduck` (library_name declarado) y carga en el espacio Microduck Arena; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating (cm) | Contexto | Licencia | Origen |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v33` | ONNX, política + cintas | 169,006906 | No aplica | No disponible | Remix propio sobre `tug-rating-v32` y cadenas de rumezhak y DenRakEiw |
| `alinalabaz/microduck-tug-rating-v32` | ONNX | 169,006873 | No aplica | No disponible | Generación anterior del mismo autor |
| `jrubiosainz/microduck-tug-r36 search remix` | ONNX | 169,006875 | No aplica | No disponible | Líder en el momento de la construcción |
| `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` | ONNX | No disponible (mejor en semillas 4 y 5 que sus entradas anteriores) | No aplica | No disponible | Entrada de jrubiosainz de 2026-12-19 |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la propia model card advierte de que no es un controlador para un robot real.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto ni capacidades multilingües.
- Riesgo de sobreajuste a las cinco rondas de rating: la política memoriza cintas disparadas por la pose inicial y solo la red de cuatro capas generaliza en rondas de copa con semilla aleatoria.
- Las cintas de rating provienen de terceros y de ejecuciones fechadas; si el entorno o las semillas cambian, las puntuaciones pueden no ser reproducibles.
- Detalles de atribución no resueltos: el autor señala que la entrada "Tug Norris" de GinDuck puntúa las mismas cinco rondas que `rocm-2c9884b2` hasta cinco decimales y que desconoce qué fichero fue primero.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido.
- La puntuación de rating es un número de 32 bits derivado de la posición del marcador cuando el pato de referencia cae al foso; cambios mínimos (del orden de 0,00003 cm) separan esta versión de su predecesora, por lo que las mejoras reportadas son marginales y deben interpretarse con cautela.
- El repositorio no aporta datos de benchmarks estándar (MMLU, HumanEval, GSM8K y similares), por lo que no es comparable con modelos generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v33
- Microduck Arena (espacio): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red (copa): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de las capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelos base referenciados (autor jrubiosainz): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, https://huggingface.co/jrubiosainz/microduck-tug-rating-h-27147739, https://huggingface.co/jrubiosainz/microduck-tug-rating-r25-2066e92b, https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f, https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d, https://huggingface.co/jrubiosainz/microduck-tug-r36-3bc3b22a
- Modelos base referenciados (autor DenRakEiw): https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v3-169003, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v4-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17e-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17f-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Otros modelos citados en la card: `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`, `DenRakEiw/microduck-songkran-duck-tug-rating` (sin URL completa en la información disponible)
