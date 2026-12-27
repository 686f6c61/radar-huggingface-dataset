# alinalabaz/microduck-tug-rating-v52

## Resumen

`alinalabaz/microduck-tug-rating-v52` es una política de control para robótica simulada, publicada en formato ONNX dentro del ecosistema Microduck. Su tarea concreta es el juego "Tug of War" de la Microduck Arena, un entorno de competición donde dos políticas compiten tirando de un objeto; no está pensada para controlar un robot real. Toma 61 observaciones como entrada y produce 14 acciones como salida en un único fichero ONNX.

La política combina dos mecanismos: por un lado, cinco "rating tapes" (trayectorias de acciones en bucle abierto) que la red reproduce cuando reconoce una pose inicial concreta de los cinco bouts de rating; por otro, una red neuronal de cuatro capas afinada mediante refuerzo que actúa desde el primer paso en cualquier otro bout, incluidos los de copa. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v51`; el remix solo modifica las cintas de rating.

Su relevancia es de nicho pero clara: muestra un flujo de trabajo de búsqueda local sobre trayectorias publicadas por otros autores (DenRakEiw, jrubiosainz, rumezhak) combinado con afinado por refuerzo iterativo de una política existente, con mejoras medidas al quinto decimal (del orden de 0,0006 cm como máximo). El rating declarado es 169,009616 cm, ligeramente por encima del 169,009584 cm de su versión anterior y del 169,009585 cm de la entrada que lideraba la tabla en el momento de su construcción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa de 4 capas, exportada a ONNX (sin detalles de capas ni funciones de activación disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: no es un modelo de lenguaje; entrada de 61 observaciones y salida de 14 acciones por paso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La parte de red neuronal de cuatro capas proviene de una cadena de derivaciones: `DenRakEiw/microduck-songkran-duck-tug14` como base, cuya última capa y media del normalizador fueron reajustadas por rumezhak en `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), y sobre la que alinalabaz ejecutó siete rondas sucesivas de afinado por refuerzo contra el campo de la copa. El afinado movió las cuatro capas ligeramente, sin alterar ningún peso en más de 0,09, y dejó intacto el normalizador de observaciones. La arquitectura exacta (dimensiones de capa, activaciones, función de pérdida) no está documentada en la información disponible.

El entrenamiento combina dos fuentes. Por un lado, un ajuste por refuerzo iterativo (siete "runs" encadenados) sobre la política base. Por otro, la construcción de las cinco cintas de rating por búsqueda local sobre trayectorias ya publicadas: cada cinta se graba a partir de un bout de otro autor y posteriormente se mejora con búsqueda local propia, con ganancias declaradas de entre 0,00000 y 0,00063 cm. La red no tiene, por tanto, datos de entrenamiento supervisado tipo corpus: su "dataset" son interacciones de simulación y trayectorias heredadas.

## Capacidades

- Control de una política de "Tug of War" en simulación: 61 observaciones de entrada y 14 acciones de salida por paso.
- Reconocimiento de las cinco poses iniciales de rating y reproducción en bucle abierto de la cinta correspondiente, indexada por la acción emitida en el paso anterior.
- Control reactivo desde el primer paso en bouts de copa, donde el inicio es una semilla aleatoria secreta y ninguna cinta llega a dispararse.
- Comportamiento de tirón heredado de las políticas de DenRakEiw y rumezhak.
- No soporta tool calling, agentes, razonamiento multilingüe ni otras capacidades propias de modelos de lenguaje.
- No incluye modo de razonamiento, visión ni audio.

## Casos de uso

- Competición en Microduck Arena: la política se sube como entrada al espacio `pollen-robotics/microduck-arena` y compite en la modalidad Tug of War, donde se evalúa por la distancia de tirón (cm). Es su integración prevista y la única documentada.
- Evaluación comparativa de políticas de control: sirve como referencia para medir cuánto aporta la búsqueda local sobre cintas ajenas frente a la búsqueda de otros autores, al declarar las ganancias por bout.
- Estudio del efecto de afinado por refuerzo ligado: al documentarse que ningún peso cambia más de 0,09 y que eso modifica el desempeño en copa, resulta útil para experimentos sobre sensibilidad de políticas de control.
- Automatización de la reproducción de trayectorias conocidas: en entornos de benchmarking con posiciones iniciales fijas, la política actúa como grabadora-reproductora fiable de cinco trayectorias de referencia.
- Investigación sobre "policy merging" y remixes: la ficha documenta la procedencia de cada una de las cinco cintas (bout, run y marca de tiempo), lo que permite auditar cadenas de derivación en trabajos de reproducibilidad.
- Docencia en aprendizaje por refuerzo aplicado a robótica simulada: como ejemplo compacto de pipeline (política base, afinado por refuerzo, búsqueda local sobre trayectorias, exportación a ONNX) con un único fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos valores numéricos son de la propia competición Tug of War (distancia en cm), que se recogen a continuación como métrica del entorno y no como benchmark estándar:

| Bout | Fuente del tableau | Distancia en la fuente | Ganancia por búsqueda local | Distancia final declarada |
|---|---|---|---|---|
| Rating seed 1 | `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` | 169,06943 cm | +0,00063 cm | 169,07006 cm |
| Rating seed 2 | `jrubiosainz/microduck-tug-r169-7bcb0965@3b848eee` | 169,12687 cm | +0,00000 cm | 169,12687 cm |
| Rating seed 3 | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` | 168,82381 cm | +0,00000 cm | 168,82381 cm |
| Rating seed 4 | `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` | 169,46933 cm | +0,00000 cm | 169,46933 cm |
| Rating seed 5 | `jrubiosainz/microduck-tug-r79-c0ff0158@9dbd36d5` | 168,55797 cm | +0,00004 cm | 168,55801 cm |

El rating agregado declarado para esta entrada es de 169,009616 cm.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es de 0,0 GB y el fichero ONNX es pequeño, pero no se publica el número de parámetros ni el tamaño exacto de pesos).
- GPU recomendadas: no disponible; por el tamaño del artefacto y el número de entradas (61 observaciones), cualquier GPU consumer habitual es en principio más que suficiente.
- Cabría en GPU consumer: sí, por el tamaño aparente del modelo; no se especifican modelos concretos.
- Opciones de despliegue: inferencia ONNX directa (ONNX Runtime) o en el entorno de Microduck Arena. No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye métricas de rendimiento comparables más allá de la distancia de rating, que sí permite situar esta entrada frente a otras de la misma arena:

| Entrada | Rating / distancia | Observaciones |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v52` | 169,009616 cm | Esta entrada; red idéntica a `tug-rating-v51` |
| `alinalabaz/microduck-tug-rating-v51` | 169,009584 cm | Versión anterior; red idéntica, cintas distintas |
| `jrubiosainz` "tug-r171 search remix" | 169,009585 cm | Líder en el momento de construir esta entrada |
| `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd` | No disponible | Punto de partida de la red en la copa |
| `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68` | No disponible | Base procedente del afinado de rumezhak |

## Limitaciones y advertencias

- Es un modelo de simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica como modelo generativo de texto, pero sí existe riesgo de comportamiento fuera de distribución en bouts de copa, donde la red actúa desde el primer paso con semillas aleatorias.
- Las cinco cintas de rating dependen de poses iniciales concretas; si el entorno cambia la pose de inicio, la política pasará al modo red y su rendimiento en rating no está garantizado.
- Las ganancias de búsqueda local son extremadamente pequeñas (0,00000 a 0,00063 cm) y las registradas como +0,00000 cm implican que, en cuatro de los cinco bouts, el remix reproduce exactamente la cinta fuente.
- No hay documentación de arquitectura, parámetros ni cuantización, lo que dificulta el análisis técnico independiente.
- No está disponible información sobre idiomas ni sobre otros dominios distintos del juego Tug of War.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v52
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la red: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de la cinta de rating seed 1 y 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009
- Fuente de la cinta de rating seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r169-7bcb0965
- Fuente de la cinta de rating seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Fuente de la cinta de rating seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
