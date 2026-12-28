# alinalabaz/microduck-tug-rating-v101

## Resumen

`alinalabaz/microduck-tug-rating-v101` es un modelo de política para robótica publicado por el usuario `alinalabaz`, diseñado como entrada para la competición Tug of War de la Microduck Arena (Pollen Robotics) dentro de un espacio de simulación. No es un modelo de lenguaje: es una política de control que recibe 61 observaciones y produce 14 acciones, empaquetada en un único archivo ONNX y cargada mediante la librería `microduck`.

La política se organiza en dos capas: para los cinco combates de rating reproduce cintas de acciones en bucle abierto, reconocidas a partir de los ángulos articulares de la pose inicial; para cualquier otro combate (incluidos los de copa) actúa el subyacente, una red de cuatro capas afinada por refuerzo en siete ejecuciones consecutivas a partir de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. El ificherio es un remix que combina combates publicados por `jrubicainz` y `DenRakEiw` con búsqueda local propia del autor.

El dato relevante es su puntuación: 169,179528 cm, ligeramente por encima de las 169,179245 cm de `tug-rating-v100` del mismo autor y de las 169,179525 cm de `tug-r602 search remix` de `jrubicainz`. El repositorio, de 0,0 GB, tiene 0 descargas y 0 likes, y se actualizó el 2026-12-28.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (política de control; capas y normalizador detallados solo parcialmente), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control: 61 observaciones de entrada y 14 acciones de salida por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | fusión de más de 80 checkpoints de `jrubicainz`, `DenRakEiw` y `rumezhak` (relación `merge`) |
| Repo | 0,0 GB, 0 descargas, 0 likes |

## Arquitectura y entrenamiento

La política consta de una red de cuatro capas afinada por reinforcement learning a lo largo de siete ejecuciones consecutivas. La primera la corresponde a `tug-rating-v7`; la presentada es la séptima. El ajuste del autor movió las cuatro capas en pequeño grado (ningún peso varió más de 0,09) y dejó intacto el normalizador de observaciones. El entrenamiento se realizó contra el campo de la copa mediante RL, no mediante aprendizaje supervisado.

La capa de rating añade cinco cintas de acciones en bucle abierto que la política identifica a partir de los ángulos articulares de la pose inicial y reproduce indexadas por la acción emitida en el paso anterior. Cada cinta procede de un combate publicado por `jrubicainz`, mejorado alternativamente por búsqueda local del autor y de `DenRakEiw`, con ganancias marginales de entre 0,00000 y 0,0001 cm. La red subyacente es la de `tug-rating-v100`, respuesta por respuesta, por lo que en un combate de copa este archivo se comporta igual que aquel. La habilidad de tracción hereda de `DenRakEiw` y `rumezhak`.

## Capacidades

- Control de un agente Microduck en la prueba de Tug of War en simulación.
- Reconocimiento del inicio de un combate de rating a partir de ángulos articulares de la pose inicial.
- Reproducción en bucle abierto de cinco cintas de acciones específicas por semilla.
- Política estocástica o determinista de red neuronal para combates de copa u otros no incluidos en las cinco cintas.
- Salida de 14 acciones por paso a partir de 61 observaciones.
- No tiene capacidad de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes conversacionales ni multilingüismo: es exclusivamente un agente de control robótico.

## Casos de uso

- Participación en la Microduck Arena: el archivo se registra como participante en la competición de Tug of War y compite mediante la librería `microduck`; es el uso para el que fue publicado.
- Entrada base para iteraciones de rating: sus cinco cintas sirven como punto de partida para búsquedas locales en la división de rating, donde las mejoras se miden en fracciones de 0,00001 cm.
- Comparación de políticas de copa: al comportarse respuesta a respuesta como `tug-rating-v100` en combates de copa, permite contrastar el efecto de cambiar únicamente las cintas de rating sin alterar la red.
- Análisis de mezcla de botas: al ser una fusión de más de 80 checkpoints, es un punto de entrada para estudiar cómo contribuye cada linaje (jrubicainz, DenRakEiw, rumezhak) al rendimiento.
- Evaluación de robustez por semilla: las semillas 1 y 4 parten ahora de `tug-r602 search remix` de jrubicainz, lo que permite medir sensibilidad a la condición inicial en dos regímenes distintos.
- Inspección de política en ONNX: al ser un archivo único, es sencillo cargarlo en un runtime ONNX y reproducir las observaciones y acciones para depurar el comportamiento del agente.

## Benchmarks y rendimiento

La métrica publicada es la puntuación de rating, no benchmarks de JoP: no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares (no aplican a un modelo de control).

| Politica | Puntuacion de rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v101` | 169,179528 |
| `alinalabaz/microduck-tug-rating-v100` | 169,179245 |
| `jrubicainz/microduck-tug-r602 search remix` | 169,179525 |

Las diferencias entre las tres se sitúan en el orden de 10⁻⁶ a 10⁻⁴ cm.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo figura con 0,0 GB y la red tiene cuatro capas con 61 entradas y 14 salidas, pero el autor no publica el número de parámetros.
- GPU recomendadas: no disponibles; la política se publica en ONNX, lo que permite ejecución en CPU, aunque no hay datos de latencia.
- GPU consumer: no se dispone de datos de compatibilidad; por el tamaño aparente y el formato ONNX es esperable que funcione en cualquier equipo con runtime ONNX, pero esto no está confirmado por el autor.
- Opciones de despliegue: librería `microduck` (la declarada en el modelo) y cualquier runtime de inferencia ONNX compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Politics | Puntuacion (cm) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v101` | Red de 4 capas + 5 cintas ONNX | 169,179528 | N/A (61 obs., 14 acciones) | no disponible | FE, 0 descargas |
| `alinalabaz/microduck-tug-rating-v100` | Igual red, cintas anteriores | 169,179245 | N/A | no disponible | FE |
| `jrubicainz/microduck-tug-r602 search remix` | Remix de búsqueda | 169,179525 | N/A | no disponible | FE |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Base del linaje de copa | no disponible | N/A | no disponible | FE |

## Limitaciones y advertencias

- El autor lo declara explícitamente: solo para simulación. No es un controlador para un robot real.
- No se indican «sesgos» ni riesgo de alucinación en el sentido de un modelo lingüístico: el riesgo equivalente es sobreajuste a las semillas y al campo de la copa contra el que se afinó.
- La licencia no está especificada, por lo que no se puede asumir uso comercial permitido; conviene consultar al autor antes de reutilizar el archivo.
- Las cintas de rating son en bucle abierto y solo se activan si la pose inicial coincide con las ángulos articulares reconocidos; fuera de esos casos, el comportamiento depende exclusivamente de la red.
- Las ganancias de la búsqueda local sobre las cintas son muy pequeñas (0,00000 a 0,0001 cm), lo que sugiere que la métrica está saturada en la práctica.
- El repositorio tiene tamaño reportado de 0,0 GB, 0 descargas y 0 likes; el archivo puede no estar disponible para descarga o ser de extremada tamaño, dato no aclarado en la ficha.
- La `model card` menciona etiquetas de razonamiento, pero no describen ninguna funcionalidad lingüística: son residuos del formato de la plantilla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v101
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base del linaje de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de tracción: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
