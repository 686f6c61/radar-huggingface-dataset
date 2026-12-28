# alinalabaz/microduck-sock-heist-tape-v19

## Resumen

`microduck-sock-heist-tape-v19` es una entrada para la competición Microduck Arena (tarea Sock Heist, 6 m) publicada por el usuario `alinalabaz`. No contiene ninguna red neuronal entrenada: es un único fichero ONNX de 61 observaciones de entrada y 14 acciones de salida que almacena cinco "tapes" (secuencias de acciones) en lazo abierto, una por cada semilla oficial, y que reconoce la semilla a partir de los ángulos articulares de la pose inicial para reproducir el tape correspondiente.

El modelo es un remix puro: los cinco tapes provienen de políticas ya publicadas por otros autores (`DenRakEiw/microduck-sockrates-v20-remix-4373` y `jrubiosainz/microduck-sock-heist-relay103-remix-1851dc99`), reproducidas sin cambios sobre un evaluador réplica x86-64. La única aportación propia es la selección, para cada semilla, del tape más rápido de los publicados.

Su relevancia es metodológica, no de capacidad: sirve como ejemplo de política determinista basada en grabación y reproducción, sin aprendizaje, con un rendimiento medio medido de 4,372 s en el evaluador oficial (5/5 tareas completadas), prácticamente idéntico al de la política líder en el momento de su construcción (4,373 s). Es un artefacto estrictamente de simulación y, según el propio autor, no es un controlador válido para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ninguna red neuronal: tabla de cinco tapes en lazo abierto con detección de semilla por ángulos articulares y reproducción indexada por la acción anterior |
| Parametros totales | 0 (sin parámetros entrenables); política determinista de 61 entradas y 14 salidas |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica: reproducción en lazo abierto, sin memoria más allá de la acción anterior |
| Tipos de cuantizacion | No disponible (el artefacto es un ONNX de precisión fija, sin opciones de cuantización documentadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible: no se declara licencia en el repositorio y el autor no asume ni otorga derechos sobre los tapes de origen |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

No hay entrenamiento. El fichero ONNX contiene cinco secuencias de acciones de 14 dimensiones grabadas ejecutando políticas publicadas sobre un evaluador réplica x86-64 de la Arena. En inferencia, el modelo identifica la semilla oficial comparando los ángulos articulares de la pose inicial, y a partir de ahí despacha la acción siguiente usando como índice la acción que él mismo emitió en el paso anterior. Entre las cinco semillas cubre tiempos de 4,210 s (semilla 1), 4,670 s (semilla 2), 4,275 s (semilla 3, de `jrubiosainz/microduck-sock-heist-relay103-remix-1851dc99`), 4,335 s (semilla 4, también de `jrubiosainz`) y 4,370 s (semilla 5); los cuatro restantes provienen de `DenRakEiw/microduck-sockrates-v20-remix-4373`.

No hay ingeniería de datos, RL, DPO ni decodificación especulativa: la política es determinista y no generaliza fuera de las cinco semillas oficiales. El autor indica explícitamente que el artefacto fue construido y medido por un asistente de IA en una ejecución no supervisada.

## Capacidades

- Ejecución de la tarea Sock Heist (6 m) del Microduck Arena sobre cada una de las cinco semillas oficiales, con una tasa de finalización de 5/5.
- Reproductor de acciones en lazo abierto: no reacciona a perturbaciones ni a cambios en el estado inicial más allá de la detección de semilla.
- Reconocimiento de semilla por ángulos articulares de la pose inicial.
- Control de un espacio de acciones continuo de 14 dimensiones a partir de 61 observaciones.
- Sin generación de texto, sin razonamiento, sin tool calling, sin capacidades multilingües y sin visión. No soporta agentes ni planificación multi-paso.

## Casos de uso

- Evaluación de la infraestructura de la Arena: usar este ONNX como referencia mínima para validar que el pipeline de evaluación (`arena.evaluate`) y el cargador `microduck` funcionan correctamente, porque produce un resultado determinista y conocido (4,372 s medio).
- Línea base (baseline) en competiciones de robots simulados: sirve como suelo de comparación para políticas aprendidas, al ser una aproximación no neuronal que ya iguala a la política líder en las cinco semillas oficiales.
- Estudios de sobreajuste a semillas: permite ilustrar cuánta puntuación de liderato se puede obtener únicamente memorizando trayectorias de semillas fijas, sin generalización.
- Pruebas de regresión de entornos de simulación: los tiempos por semilla (4,210 / 4,670 / 4,275 / 4,335 / 4,370 s) funcionan como valores de referencia para detectar cambios en el evaluador o en la física del entorno.
- Enseñanza de diferencias entre políticas reactivas y planes en lazo abierto: el caso muestra de forma directa cómo un artefacto sin red neuronal puede resolver una tarea concreta si el estado inicial está fijado.
- Validación de formatos ONNX y de la librería `microduck`: un fichero pequeño con interfaz 61→14 es útil como caso de prueba en herramientas de carga e inferencia ONNX.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tiempo medio en evaluador oficial (`arena.evaluate`, x86-64 Linux) | 4,372 s |
| Tiempos por semilla | 4,210 s (semilla 1), 4,670 s (semilla 2), 4,275 s (semilla 3), 4,335 s (semilla 4), 4,370 s (semilla 5) |
| Tasa de finalizacion | 5/5 |
| Referencia: `DenRakEiw/microduck-sockrates-v20-remix-4373` | 4,373 s |

Los datos son en muestra: solo se evalúan las cinco semillas oficiales reutilizadas en los tapes. Cualquier otra semilla no está evaluada.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo no tiene pesos de red neuronal y el fichero ONNX reproduce tablas de acciones.
- GPU recomendadas: no es necesaria; el ONNX puede ejecutarse en CPU x86-64, el mismo entorno donde se midió el evaluador oficial.
- GPU de consumo: cabe en cualquier GPU de consumo y tambien en CPU sin requisitos relevantes.
- Opciones de despliegue: runtime ONNX con la librería `microduck`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no se publican medidas de latencia por paso; el único dato de rendimiento es el tiempo de tarea del evaluador (4,372 s medio).

## Comparativa con modelos similares

| Modelo | Tipo de politica | Tiempo medio en Arena | Semillas cubiertas | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v19` | Tapes en lazo abierto, sin red neuronal | 4,372 s | 5/5 oficiales | No disponible |
| `DenRakEiw/microduck-sockrates-v20-remix-4373` | Politica publicada (fuente de 4 de los 5 tapes) | 4,373 s | Oficiales | No disponible |
| `jrubiosainz/microduck-sock-heist-relay103-remix-1851dc99` | Politica publicada (fuente de 1 de los 5 tapes) | No disponible en la informacion | No disponible | No disponible |

La diferencia de rendimiento entre este artefacto y `sockrates-v20-remix-4373` es de 0,001 s, dentro del ruido del evaluador. El repositorio no documenta las arquitecturas ni los datos de entrenamiento de los modelos fuente.

## Limitaciones y advertencias

- No es una politica general: solo reproduce las cinco semillas oficiales. Cualquier otra semilla no esta evaluada ni tiene comportamiento previsto.
- Reproduccion en lazo abierto: no responde a perturbaciones, ruido de actuacion ni cambios en la dinamica del entorno.
- Solo simulacion. El autor advierte expresamente que no debe usarse como controlador de un robot real.
- Licencia sin declarar: no se concede ningun derecho sobre los tapes subyacentes, que no declaran licencia. Riesgo legal para cualquier uso, comercial o no, sin aclaracion de los autores originales.
- El artefacto fue construido y medido por un asistente de IA en una ejecucion no supervisada, segun el propio autor.
- Los tiempos medidos son en muestra, sobre un evaluador replica x86-64, y no se han verificado en entornos distintos.
- Sesgos conocidos y riesgo de alucinacion no aplican en sentido convencional al no existir red neuronal, pero tampoco hay ninguna garantia de robustez fuera del regimen evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v19
- Microduck Arena (Space oficial): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/DenRakEiw/microduck-sockrates-v20-remix-4373 (commit `6c7609239150c4ba47d6fad8c906c4c6314b69fd`)
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay103-remix-1851dc99 (commit `de9f4829823ad35495d74135dbdb4e5167f17c4e`)
