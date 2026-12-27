# alinalabaz/microduck-sock-heist-tape-v17

## Resumen

`microduck-sock-heist-tape-v17`, publicado por alinalabaz, es una política para el benchmark de simulación Microduck Arena, en concreto la tarea de 6 m «Sock Heist». No es un modelo neuronal: el repositorio contiene un único archivo ONNX que recibe 61 observaciones y emite 14 acciones, y en su interior almacena cinco cintas de acciones en bucle abierto, una por cada semilla oficial del entorno.

La política identifica la semilla a partir de los ángulos articulares de la pose inicial y después reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Es, por tanto, un artefacto de control determinista y no generalizable fuera de las cinco semillas evaluadas.

Su relevancia es acotada pero clara: es una entrada de tipo «remix» que combina trayectorias publicadas por otros participantes (jrubiosainz y DenRakEiw) y mejora en 0,005 s la semilla 2 mediante una búsqueda local sobre el tiempo de finalización. El autor declara 4,468 s de media en el evaluador oficial, frente a 4,469 s de la entrada que lideraba la tabla en el momento de construirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: archivo ONNX con tabla de búsqueda y cinco cintas de acciones en bucle abierto |
| Parametros totales | No disponible (no hay pesos entrenados; solo tablas de acciones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: entrada de 61 observaciones por paso, historial de un paso (acción anterior) |
| Tipos de cuantizacion | No disponible (no se documenta cuantización del ONNX) |
| Idiomas soportados | No disponible (tarea de robótica simulada, sin texto) |
| Licencia | No disponible (el autor no declara licencia; tampoco se declara para las cintas de origen) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto es un modelo ONNX de 61 entradas y 14 salidas que encapsula cinco cintas de acciones, una por semilla oficial (1 a 5), cada una con un tiempo de finalización entre 4,280 s y 4,770 s. El mecanismo de selección de cinta depende exclusivamente de los ángulos articulares de la pose inicial; el avance dentro de la cinta se indexa con la acción emitida en el paso inmediatamente anterior. No hay red neuronal, ni inferencia probabilística, ni adaptación al estado observado más allá de ese reconocimiento inicial.

El «entrenamiento» se reduce a grabación de trayectorias y búsqueda local. Las cintas de las semillas 1, 3 y 5 provienen sin cambios de `jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3@c075bb9cb112b7ccc6b255d3a9a6e29dfaee3d22`; la semilla 4 proviene sin cambios de `DenRakEiw/microduck-sockrates-v16-4473@4159a9df0f4562a13c56d22548838cb175e49c2b`; la semilla 2 se grabó de `jrubiosainz` (4,770005 s) y se modificó aquí hasta 4,769925 s, con 15 de los 264 pasos de control distintos respecto al origen, el primero en el paso 238. Los cambios se obtuvieron con búsqueda local sobre el tiempo de finalización en una réplica exacta del evaluador de la Arena en x86-64 Linux, con un tracker que reajusta la trayectoria a su propio movimiento (partiendo también de un punto unos milímetros más adelantado dentro del círculo de inicio permitido) y búsqueda sobre valores de acción individuales.

## Capacidades

- Ejecución de la tarea Sock Heist de 6 m en las cinco semillas oficiales del benchmark Microduck Arena.
- Reconocimiento de semilla mediante la pose inicial (ángulos articulares), sin clasificador neuronal.
- Reproducción determinista de cintas de acciones (bucle abierto), sin reacción a perturbaciones externas.
- Salida de 14 acciones de control por paso a partir de 61 observaciones.
- Formato ONNX desplegable en runtimes estándar (ONNX Runtime, etc.).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo: es un controlador específico de simulación.
- Restricción explícita del autor: solo para simulación; no es un controlador para un robot real.

## Casos de uso

- Evaluación de referencia en Microduck Arena: se registra la entrada en el espacio `pollen-robotics/microduck-arena` para obtener una puntuación reproducible en las cinco semillas oficiales (4,468 s de media, 5/5 finalizadas).
- Línea base para comparar políticas aprendidas: sirve como cota inferior de tiempo de finalización frente a las que se entrenan con refuerzo o imitación en la misma tarea.
- Reproducción de resultados en réplica del evaluador: al ser ONNX determinista, permite validar que la réplica local del entorno coincide con el evaluador oficial antes de entrenar o ajustar nuevas políticas.
- Estudio de técnicas de búsqueda local sobre trayectorias: la mejora de la semilla 2 (15 pasos modificados de 264) es un ejemplo documentado de optimización sobre valores de acción individuales en tiempo de misión.
- Análisis de la arquitectura de tareas de la Liga Microduck: sirve para comprender cómo se estructuran las entradas/salidas (61 observaciones, 14 acciones) y cómo se registran semillas en la Arena.
- Curiosidad educativa sobre «políticas» sin red neuronal: ilustra cómo un artefacto ONNX con tablas puede resolver entornos deterministas de horizonte corto frente a millones de parámetros entrenados.
- Integración en pipelines de comparación de políticas en simulación: al ser un archivo único y pequeño (tamaño de repo 0,0 GB), se descarga y ejecuta sin GPUs en entornos CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo medio en evaluador oficial (x86-64 Linux, `arena.evaluate`) | 4,468 s |
| Tiempos por semilla (s) | 4,280 / 4,770 / 4,370 / 4,450 / 4,470 |
| Semillas finalizadas | 5/5 |
| Comparación con `jrubiosainz/microduck-sock-heist-relay67-remix` (media, en el momento de construir) | 4,469 s |
| Mejora semilla 2 | de 4,770005 s a 4,769925 s |
| Pasos de control modificados (semilla 2) | 15 de 264 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores corresponden a una evaluación en muestra, solo sobre las cinco semillas oficiales; cualquier otra condición no está evaluada.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el modelo es un ONNX con tablas de acciones y el tamaño del repositorio es 0,0 GB. Ejecutable en CPU.
- GPU recomendadas: no se requiere GPU. Funciona en CPU x86-64 (plataforma en la que se midió el evaluador oficial).
- Cabe en cualquier GPU consumer y en ordenadores sin GPU, así como en Raspberry Pi u otros dispositivos con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime; el runtime `microduck` indicado por la librería; integración en el espacio de Hugging Face `pollen-robotics/microduck-arena`.
- Latencia y throughput: no disponible. El coste dominante será el del simulador de la Arena, no el del modelo (consulta de tabla).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Tiempo medio (5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v17` | ONNX con cintas en bucle abierto | No disponible (tablas) | 4,468 s (5/5) | No disponible | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3` | Política publicada (remix) | No disponible | 4,469 s (línea base del autor) | No disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v16-4473` | Política publicada | No disponible | No disponible | No disponible | Hugging Face |

Las tres entradas pertenecen al mismo espacio (Microduck Arena, tarea Sock Heist) y comparten la limitación de no declarar licencia. Los datos de parámetros y de latencia del resto de políticas no se han publicado en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no aplica en el sentido habitual; el artefacto solo es válido para las cinco semillas oficiales. Con cualquier otra pose inicial o semilla no hay evaluación ni garantía de comportamiento.
- Riesgo de alucinación: no aplica (no genera texto). El riesgo equivalente es la ejecución de una cinta que no corresponda al estado real si el reconocimiento de semilla falla o si el entorno introduce variabilidad no capturada.
- Bucle abierto: la política no reacciona a perturbaciones; si el simulador varía el estado por ruido numérico o cambios de versión, la cinta puede fallar. Los resultados son en muestra, sobre las cinco semillas del evaluador, no una medida de generalización.
- Idiomas: no aplica; no hay soporte lingüístico.
- Licencia: no se declara ninguna; además, las cintas de origen provienen de repositorios de terceros sin licencia declarada y el autor no asume ni concede derechos sobre ellas. Uso comercial sin claridad legal.
- Uso en robot real: el autor advierte explícitamente de que es solo para simulación y no un controlador para un robot físico.
- Origen asistido por IA: el autor indica que la entrada fue construida y medida por un asistente de IA en una ejecución desatendida; conviene verificarlo de forma independiente.
- Dependencia de la réplica del evaluador: las mejoras (especialmente la semilla 2) se han obtenido y medido con una réplica exacta del evaluador en x86-64 Linux; pequeñas diferencias de plataforma podrían alterar los tiempos por milisegundos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v17
- Espacio de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3 (commit c075bb9cb112b7ccc6b255d3a9a6e29dfaee3d22)
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v16-4473 (commit 4159a9df0f4562a13c56d22548838cb175e49c2b)
