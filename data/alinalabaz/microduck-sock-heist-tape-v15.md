# alinalabaz/microduck-sock-heist-tape-v15

## Resumen

`microduck-sock-heist-tape-v15` es una política de control para la simulación de robótica *Microduck Arena* (tarea «6 m Sock Heist»), publicada por el usuario `alinalabaz`. No es un modelo de lenguaje ni una red neuronal: es un único fichero ONNX que recibe 61 observaciones y emite 14 acciones, y que internamente almacena cinco «cintas» de acciones en bucle abierto, una por cada semilla oficial de la arena.

El modelo no entrena nada propio. Las cinco cintas se obtuvieron ejecutando políticas publicadas por terceros (`jrubiosainz/microduck-sock-heist-relay5-5c074b39`, `DenRakEiw/microduck-sockrates-v13-4596` y `DenRakEiw/microduck-sockrates-v8-4612`) en una réplica exacta x86-64 del evaluador de la arena, y eligiendo por semilla la trayectoria más rápida. El autor lo declara explícitamente como un remix sin aportación propia.

Su relevancia es acotada y de nicho: sirve como referencia de línea base de velocidad en la tarea (media de 4,594 s frente a los 4,595 s del líder que existía al construirlo) y como ejemplo de cómo se pueden explotar huecos de evaluación con políticas deterministas en bucle abierto. No sirve para robótica real: es solo simulación y no es un controlador para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: fichero ONNX con tabla de búsqueda determinista. 5 cintas de acciones en bucle abierto, una por semilla oficial; identifica la semilla por los ángulos articulares de la pose inicial y reproduce la cinta indexada por la acción emitida en el paso anterior |
| Parametros totales | No disponible (no es una red neuronal con pesos entrenados; el repo ocupa 0,0 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: es una política de control con 61 entradas (observaciones) y 14 salidas (acciones) por paso. En sentido de «ventana», el horizonte registrado de cada cinta es de 4,46 a 4,91 s de trayectoria |
| Tipos de cuantizacion | No disponible (en el sentido habitual de cuantización de LLM no aplica; el artefacto es ONNX) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | No disponible. La model card declara que no se declara licencia para las cintas originales ni se afirma ni concede ninguna |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

El artefacto es un fichero ONNX, sin red neuronal en su interior. La lógica descrita es: se leen 61 observaciones, se reconoce la semilla oficial a partir de los ángulos articulares de la pose inicial y, a partir de ahí, se reproduce la cinta de acciones correspondiente a esa semilla, con el índice de la cinta determinado por la acción que el propio modelo produjo en el paso anterior. Es, por tanto, una política determinista y en bucle abierto, sin realimentación de la observación más allá de la identificación inicial de la semilla.

No hay entrenamiento, ni datos de entrenamiento, ni RLHF/DPO, ni fase de ajuste. Las cintas se obtuvieron ejecutando políticas de terceros sobre una réplica exacta x86-64 del evaluador de la arena y almacenando las acciones emitidas. Tampoco hay innovación técnica propia: la model card afirma literalmente que no hay nada propio en el remix, más allá de seleccionar por semilla la trayectoria publicada más rápida. Gracias en la propia tarjeta a `DenRakEiw` y `jrubiosainz` por publicar sus políticas, y se indica que varias de las cintas de origen son a su vez remixes.

## Capacidades

- Control de una única tarea cerrada de simulación: «6 m Sock Heist» de Microduck Arena, exclusivamente en inferencia con el evaluador oficial `arena.evaluate`.
- Identificación de semilla a partir de la pose inicial (ángulos articulares) entre las cinco semillas oficiales.
- Reproducción determinista de cinco trayectorias completas: 4,460 s (semilla 1), 4,910 s (semilla 2), 4,485 s (semilla 3), 4,490 s (semilla 4) y 4,625 s (semilla 5).
- Interfaz fija de 61 entradas y 14 salidas, compatible con la librería `microduck` y el pipeline `robotics` de Hugging Face.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades agénticas ni multilingüismo.
- No es un controlador para robot real: la tarjeta lo marca como solo simulación.

## Casos de uso

- Línea base de velocidad en el evaluador oficial: sirve como referencia de tiempo mínimo por cinta para medir nuevas políticas en la tarea Sock Heist, ya que su media medida (4,594 s) queda en el nivel del mejor resultado publicado en el momento de construirse.
- Validación reproducible de pipelines de evaluación: al ser un ONNX determinista, permite comprobar que la réplica local del evaluador (`arena.evaluate`, x86-64 Linux) reproduce los resultados esperados antes de evaluar políticas propias.
- Estudio de vulnerabilidades de evaluación: documenta un caso real de política en bucle abierto que reconoce la semilla y reedita trayectorias, útil para diseñar evaluadores resistentes a este tipo de atajos.
- Pruebas de integración de la librería `microduck`: por su tamaño despreciable (repo de 0,0 GB) y formato único ONNX, se usa como caso de humo para validar carga, serialización y firma de entradas/salidas.
- Demostración en la Microduck Arena de Hugging Face Spaces: es una entrada válida en el espacio `pollen-robotics/microduck-arena`, útil como ejemplo público de un participante basado en remix.
- Análisis de atribución y procedencia en remixes: la tabla de la model card, con los commits exactos de origen de cada cinta, sirve como material de estudio sobre trazabilidad en derivados de modelos publicados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Evaluador oficial `arena.evaluate`, x86-64 Linux | 4,594 s de media |
| Tiempos por semilla (s) | 4,46 / 4,91 / 4,485 / 4,49 / 4,625 |
| Tareas completadas | 5/5 |
| Referencia comparada en la model card | 4,595 s de `sock-relay-V remix` de `jrubiosainz`, líder al construirse |
| Evaluación en semillas distintas de las cinco oficiales | No evaluada (solo se reproduce en muestra, in-sample) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y además no son aplicables a esta categoría de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo ocupa 0,0 GB y el artefacto es un único ONNX con cinco cintas de acciones, por lo que la huella de memoria es despreciable.
- GPU recomendadas: no disponible. Al no existir red neuronal, no requiere aceleración; la model card solo menciona ejecución en x86-64 Linux para la medición.
- GPU de consumo: no aplica ni es necesaria; el requisito relevante es una CPU x86-64 para reproducir la réplica del evaluador.
- Opciones de despliegue: carga mediante ONNX y la librería `microduck`; la tarjeta no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles como tales. La única métrica temporal es el tiempo de tarea del evaluador (4,46–4,91 s por semilla).
- Requisito adicional: el entorno debe corresponder a la zona de simulación Microduck Arena y a una réplica fiel del evaluador; fuera de ese entorno no se ha validado.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Sock Heist | Contexto / interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v15` | ONNX determinista con 5 cintas grabadas | 4,594 s de media, 5/5 completadas | 61 entradas, 14 salidas | No disponible (no se afirma ni concede) | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay5-5c074b39` | Política de la arena (origen de las cintas de las semillas 1 y 5) | No disponible en la información | No disponible | No disponible | Hugging Face, commit `c47e0021...` |
| `DenRakEiw/microduck-sockrates-v13-4596` | Política de la arena (origen de las semillas 2 y 4) | No disponible en la información | No disponible | No disponible | Hugging Face, commit `e24eaffa...` |
| `DenRakEiw/microduck-sockrates-v8-4612` | Política de la arena (origen de la semilla 3) | No disponible en la información | No disponible | No disponible | Hugging Face, commit `478e10f1...` |
| `jrubiosainz` `sock-relay-V remix` | Política de la arena | 4,595 s de media (referencia citada) | No disponible | No disponible | No disponible en esta ficha |

La comparación con modelos de propósito general (LLM, VLM) no tiene sentido aquí: la categoría es la de políticas de control dentro de la Microduck Arena, y los únicos comparables son otras entradas de la arena.

## Limitaciones y advertencias

- Alucinación en sentido estricto: no aplica, pero existe un riesgo equivalente de fallo silencioso. El modelo solo reproduce las cinco semillas oficiales; ante cualquier otra condición inicial, la tarjeta no garantiza comportamiento alguno («in-sample: solo se reproducen las cinco semillas oficiales; cualquier otra cosa no se evalúa»).
- Es un bucle abierto: no corrige su trayectoria ante perturbaciones, cambios de física o dinámica distinta a la del evaluador. Cualquier desviación puede invalidar toda la cinta.
- Dependencia fuerte del entorno: los resultados medidos se obtuvieron en una réplica exacta x86-64 del evaluador. Otra plataforma, versión del simulador o del evaluador puede dar resultados distintos y no comparables.
- Licencia no declarada y procedencia ajena: no se declara licencia para las cintas originales ni se afirma ni concede ninguna. El autor indica que si algún autor original se opone, se abra una discusión en el repositorio. Para cualquier uso que requiera cláusulas claras de uso comercial o redistribución, este artefacto no ofrece garantías.
- Autoría limitada: la model card afirma que no hay nada propio salvo la selección por semilla de la trayectoria más rápida; el mérito corresponde a `jrubiosainz` y `DenRakEiw`, y varias cintas de origen son a su vez remixes, de modo que la cadena de atribución es más larga que los tres modelos base listados.
- Prohibido para robótica real: la tarjeta lo etiqueta explícitamente como solo simulación y no como controlador para un robot físico.
- Cerrada a una sola tarea y sin generalización: no procesa lenguaje, no tiene capacidades generales y no acepta otra instrucción que la tarea Sock Heist en las cinco semillas oficiales.
- Sin adopción observable: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación independiente por terceros.
- Artificialidad del caso: la model card indica que el artefacto fue construido y medido por un asistente de IA en una ejecución no supervisada, dato relevante para evaluar la fiabilidad de los resultados reportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v15
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay5-5c074b39 (commit `c47e0021d2cf7bcb307049ad61652a3daa9afad6`)
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v13-4596 (commit `e24eaffa95fd5f483895796317428f6c679b5c70`)
- Modelo base 3: https://huggingface.co/DenRakEiw/microduck-sockrates-v8-4612 (commit `478e10f18c1325641576db21a90f66aa9e6e7a0d`)
- Papers, blogs y demos adicionales: no disponible en la información proporcionada.
