# alinalabaz/microduck-roller-tape-v3

## Resumen

`microduck-roller-tape-v3` es una entrada para la competición Microduck Arena (modalidad Roller Sprint de 2 metros), desarrollada por el usuario alinalabaz. No es un modelo de lenguaje ni una red neuronal: es un único archivo ONNX que actúa como una política de control robótico en bucle abierto, con 61 observaciones de entrada y 14 acciones de salida.

Técnicamente es un remix de políticas publicadas por terceros (jrubiosainz). Contiene cinco cintas de acciones (tape), una por cada seed oficial de la competición. La política identifica el seed a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Cuatro de las cinco cintas son reproducciones sin cambios; la del seed 4 fue modificada mediante una búsqueda local para reducir el tiempo de finalización.

Su relevancia es acotada: sirve como referencia de cómo se pueden optimizar políticas en entornos de evaluación deterministas y como ejemplo de metodologías de remezcla en competiciones de robótica simulada. Según su propia model card, solo funciona en los cinco seeds oficiales y no es un controlador válido para un robot real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ninguna (sin red neuronal); tabla de 5 cintas de acciones en bucle abierto indexadas por seed y por acción previa |
| Parametros totales | No disponible (no aplica; archivo ONNX sin pesos de red neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada fija de 61 observaciones, salida fija de 14 acciones; horizonte de 67 pasos de control según la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | No disponible (el autor declara que no se declara ni se concede licencia sobre las cintas upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. La política es un artefacto determinista que mapea 61 observaciones a 14 acciones. Internamente almacena cinco cintas de acciones, una por seed oficial. El reconocimiento del seed se realiza comparando los ángulos articulares de la pose inicial; a partir de ahí la reproducción avanza usando como índice la acción emitida en el paso anterior.

Las cintas provienen de ejecutar las políticas `jrubiosainz/microduck-roller-d47-own-policy-34b8d478` (seeds 1, 2 y 5) y `jrubiosainz/microduck-roller-d44-own-policy-619675da` (seeds 3 y 4) sobre una réplica exacta del evaluador de la Arena en Linux x86-64. La cinta del seed 4 fue optimizada mediante búsqueda local sobre valores individuales de acción y, según la model card, con un tracker que reajusta la ejecución a su propia cinemática partiendo de un punto ligeramente más adelantado dentro del círculo de inicio permitido. El resultado para ese seed pasa de 0,841442 s a 0,839258 s, con 44 de los 67 pasos de control distintos respecto a la cinta original (primera divergencia en el paso 24).

## Capacidades

- Replay determinista de cinco trayectorias de control para los seeds oficiales del Roller Sprint de 2 metros en Microduck Arena.
- Identificación del seed a partir de 61 observaciones de entrada (ángulos articulares de la pose inicial y estado de control).
- Emisión de 14 acciones por paso de control, con 67 pasos de horizonte según la model card.
- Ejecución en formato ONNX, compatible con cualquier runtime que soporte el operador correspondiente.
- No incluye capacidades de razonamiento, lenguaje, visión ni tool calling: es exclusivamente una política de control en bucle abierto.

## Casos de uso

- Referencia para el desarrollo de políticas en Microduck Arena: una implementación mínima que sirve como línea base de control determinista contra la que comparar políticas entrenadas por aprendizaje por refuerzo.
- Validación de pipelines de evaluación robótica en simulación: útil para comprobar que un evaluador reproduce tiempos deterministas en réplicas x86-64 Linux.
- Estudio de metodologías de remezcla de políticas: ejemplo documentado de cómo combinar cintas publicadas y optimizar una trayectoria concreta mediante búsqueda local.
- Generación de demostraciones reproducibles para investigación en control: al no haber red neuronal, el resultado es 100 % determinista y trazable a los pasos de control registrados.
- Análisis de robustez de políticas en bucle abierto frente a variaciones mínimas de la pose inicial dentro del círculo permitido.
- Formación y tutoriales sobre competiciones de robótica simulada: ilustra conceptos de seed, trayectoria oficial y evaluación mediante `arena.evaluate`.

## Benchmarks y rendimiento

| Modelo | Tiempo medio (s) | Seeds completados | Evaluador |
|---|---:|---:|---|
| `microduck-roller-tape-v3` (este) | 0,840 | 5/5 | `arena.evaluate` (x86-64 Linux) |
| `jrubiosainz/microduck-roller-d47-own-policy` | 0,841 | 5/5 (según model card) | `arena.evaluate` |

| Seed | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 0,840 | `roller-d47-own-policy-34b8d478`, sin cambios |
| 2 | 0,845 | `roller-d47-own-policy-34b8d478`, sin cambios |
| 3 | 0,840 | `roller-d44-own-policy-619675da`, sin cambios |
| 4 | 0,840 | `roller-d44-own-policy-619675da` (0,841442 s), modificada localmente a 0,839258 s |
| 5 | 0,835 | `roller-d47-own-policy-34b8d478`, sin cambios |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplicables) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el artefacto es un ONNX con una tabla de cinco cintas, por lo que la huella en memoria es mínima; se puede ejecutar en CPU.
- GPU recomendadas: no se requieren GPU; la model card no menciona ninguna.
- Cabe en GPU de consumo: sí, aunque no es necesario; también funciona en CPU.
- Opciones de despliegue: cualquier runtime compatible con ONNX (ONNX Runtime, `microduck` como librería declarada) sobre Linux x86-64 según la model card.
- Latencia y throughput: la model card cita 67 pasos de control para un tiempo de finalización de ~0,84 s; no se reportan cifras de latencia por paso ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (Roller Sprint) |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-roller-tape-v3` | Política ONNX en bucle abierto (5 cintas) | No disponible (sin red neuronal) | No aplica (61→14, 67 pasos) | No disponible | Hugging Face, 0 descargas | 0,840 s medios, 5/5 |
| `jrubiosainz/microduck-roller-d47-own-policy-34b8d478` | Política publicada original | No disponible | No disponible | No disponible | Hugging Face | 0,841 s medios (según model card) |
| `jrubiosainz/microduck-roller-d44-own-policy-619675da` | Política publicada original | No disponible | No disponible | No disponible | Hugging Face | No disponible (fuente del seed 4 a 0,841442 s) |

Los detalles de arquitectura de los modelos base no están documentados en la información disponible.

## Limitaciones y advertencias

- Solo válido para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- In-sample: únicamente reejecuta los cinco seeds oficiales; cualquier otra situación de inicio no está evaluada y la política puede fallar.
- Política en bucle abierto: no reacciona a perturbaciones dinámicas, cambios de fricción ni desviaciones de la trayectoria nominal.
- Licencia no declarada: ni el modelo actual ni las cintas upstream tienen licencia publicada; el autor no afirma ni concede derechos. Para uso comercial es necesario contactar con los autores originales.
- Autores upstream citados por el propio modelo: la model card indica que varias cintas base son a su vez remezclas, por lo que la cadena de procedencia puede ser opaca.
- Construido y medido por un asistente de IA en una ejecución no supervisada, según declara el propio autor.
- Repositorio sin descargas ni likes en el momento de la consulta; el soporte y mantenimiento no están garantizados.
- El identificador "microduck-roller" puede confundirse con políticas entrenadas; este artefacto no contiene ningún parámetro de red neuronal entrenada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-roller-tape-v3
- Microduck Arena (Spaces): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-roller-d47-own-policy-34b8d478
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-roller-d44-own-policy-619675da
