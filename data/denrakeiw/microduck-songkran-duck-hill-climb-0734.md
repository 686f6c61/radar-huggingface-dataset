# DenRakEiw/microduck-songkran-duck-hill-climb-0734

## Resumen

`microduck-songkran-duck-hill-climb-0734` es una política de control para el robot educativo microduck de Pollen Robotics, publicada por el usuario DenRakEiw en Hugging Face. No es un modelo de lenguaje, sino un controlador entrenado mediante aprendizaje por refuerzo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz para ejecutar una marcha (gait) de subida de colina en un entorno simulado. Se distribuye como fichero ONNX con el normalizador de observaciones ya integrado y un manifiesto conforme al esquema 2 del daemon de microduck.

La entrada es explícitamente una aportación de tipo "remix": recombina cinco cintas de acciones fijas, una por semilla oficial (semillas 1 a 5), reconocidas a partir de la pose inicial y reproducidas sin cambios. Las trayectorias provienen de otros autores: `jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed` (semillas 1 y 4, la segunda grabada por `alinalabaz/microduck-hill-tape-v2`), `rumezhak/microduck-hill-remix-leader4` (semilla 2) y `rumezhak/microduck-hill-remix-leader5` (semillas 3 y 5), que es además el modelo base declarado. Para cualquier otra pose inicial, delega en una red anterior del propio autor, `songkran-duck_6027`.

Los tiempos declarados para las cinco semillas son 0,730, 0,740, 0,735, 0,730 y 0,735 s, con una media de 0,734 s. El propio autor advierte de que es una entrada de arena (arena entry), solo para simulación y no apta para un robot real. El repositorio figura con 0 descargas, 0 likes y un tamaño de 0,0 GB, con licencia e idiomas sin especificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control entrenada con aprendizaje por refuerzo; red neuronal no descrita en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (ontología de salida: ONNX, sin cuantización declarada) |
| Idiomas soportados | No disponibles (no es un modelo multilingüe) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones integrado) más `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

El repositorio declara la librería `microduck` y el pipeline `robotics`. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con la advertencia de que el paquete se exportó desde un checkout con cambios sin confirmar. La model card no detalla la topología de la red, el número de parámetros, el número de pasos de entrenamiento ni la composición del dataset; en consecuencia, estos datos figuran como no disponibles.

Con respecto a la metodología, la descripción es explícita: el resultado no proviene de una búsqueda o entrenamiento nuevo, sino de la recombinación de cintas de acciones publicadas por otros usuarios. El controlador reconoce cinco poses iniciales asociadas a cinco semillas oficiales y reproduce las cintas correspondientes sin modificación; fuera de esas poses iniciales, la política recurre a una red previa del mismo autor (`songkran-duck_6027`). La interfaz es una política perpetua: del mismo modo que una marcha, se carga en una ranura de política y se ejecuta hasta que se ordene lo contrario. El modelo funciona a 50 Hz con 61 entradas de observación y 14 salidas de acción.

## Capacidades

- Generación de marcha perpetua para el robot microduck en simulación, a 50 Hz, con 61 dimensiones de observación y 14 acciones.
- Reproducción exacta de cinco secuencias de acciones predefinidas, una por semilla oficial (1 a 5), seleccionadas por reconocimiento de la pose inicial.
- Ejecución de subida de colina (hill climb) en el entorno simulado correspondiente a las semillas oficiales.
- Normalización de observaciones integrada en el fichero ONNX, de modo que la entrada se proporciona en bruto.
- Carga en el daemon del robot mediante `robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-hill-climb-0734`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: la etiqueta `reinforcement-learning` describe el paradigma de entrenamiento, no un modelo de lenguaje.
- No se declaran capacidades multilingües ni de procesamiento simbólico.

## Casos de uso

- Evaluación de políticas en torneos o arenas de microduck: el modelo se presenta como entrada de arena con resultados por semilla, útil para comprobar el tiempo medio de una marcha (0,734 s) frente a otros participantes.
- Reproducción de cintas de acciones en simulación: dado que las cintas se reproducen sin cambios, sirve para verificar de forma determinista una trayectoria concreta en las poses iniciales reconocidas.
- Pruebas de regresión de un daemon de control: el manifiesto sigue el esquema 2 y el ONNX incluye el normalizador, por lo que el modelo se puede usar como referencia estable para validar el flujo `robotctl policy load`.
- Banco de comparación en la biblioteca `microduck_rl`: el punto de control del commit `6c0b5d452` permite reproducir la exportación y contrastar resultados con la rama del repositorio de entrenamiento.
- Docencia sobre aprendizaje por refuerzo aplicado a robótica: ilustra la separación entre observaciones, acciones, frecuencia de control y política cargable en una ranura.
- Estudio de la caída a una red de respaldo: permite analizar el comportamiento cuando la pose inicial no coincide con ninguna de las cinco reconocidas y se delega en `songkran-duck_6027`.

## Benchmarks y rendimiento

La model card declara los siguientes tiempos por semilla para la tarea de subida de colina:

| Semilla | Tiempo (s) | Origen de la cinta |
|---|---|---|
| 1 | 0,730 | `jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed` (según la card; procedencia de semillas 1 y 4 no individualizada más allá de esa mención) |
| 2 | 0,740 | `rumezhak/microduck-hill-remix-leader4`, grabada mediante `alinalabaz/microduck-hill-tape-v2` |
| 3 | 0,735 | `rumezhak/microduck-hill-remix-leader5` |
| 4 | 0,730 | `jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed` |
| 5 | 0,735 | `rumezhak/microduck-hill-remix-leader5` |
| Media | 0,734 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. No se declara el tamaño de la red ni el número de parámetros, por lo que no se puede estimar el consumo de memoria; el repositorio completo ocupa 0,0 GB.
- GPU recomendadas: no disponible. El uso previsto es el control en tiempo real del microduck a 50 Hz, no la inferencia de un modelo de gran tamaño.
- Cabe en GPU de consumo: no disponible por falta de datos de tamaño del modelo; el despliegue descrito es a través del daemon del robot.
- Opciones de despliegue: `robotctl policy load <slot> ...` sobre el daemon de microduck; el artefacto es `policy.onnx` con normalizador integrado y `manifest.json` (esquema 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce la frecuencia de control nominal de 50 Hz, pero no mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Relación | Tiempo medio declarado | Base / procedencia | Licencia |
|---|---|---|---|---|
| `rumezhak/microduck-hill-remix-leader5` | Modelo base (finetune) | No disponible en esta ficha | Modelo de rumezhak | No disponible |
| `rumezhak/microduck-hill-remix-leader4` | Fuente de la cinta de la semilla 2 (vía `alinalabaz/microduck-hill-tape-v2`) | No disponible en esta ficha | Modelo de rumezhak | No disponible |
| `jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed` | Fuente de las cintas de las semillas 1 y 4 | No disponible en esta ficha | Modelo de jrubiosainz | No disponible |
| `DenRakEiw/microduck-songkran-duck-hill-climb-0734` | Este modelo | 0,734 s | Remix de los anteriores | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparados en la información proporcionada, de modo que la comparativa se limita a la relación de procedencia y a los tiempos declarados para este modelo.

## Limitaciones y advertencias

- Es una entrada de arena (arena entry) destinada solo a simulación: el autor advierte explícitamente de que no debe usarse en un robot real.
- No contiene búsqueda ni entrenamiento nuevo: recombina cintas de acciones de otros autores, por lo que sus resultados pertenecen a esas ejecuciones previas.
- El reconocimiento de pose inicial limita la cobertura a cinco semillas oficiales; fuera de esas poses, el comportamiento procede de una red anterior del propio autor (`songkran-duck_6027`) y no está caracterizado en la model card.
- Licencia no disponible: no consta permiso explícito para uso comercial ni para redistribución, y el autor solicita que cualquier autor de las cintas originales que se oponga lo manifieste en las discusiones del repositorio.
- Exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que reduce la reproducibilidad exacta del artefacto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validación externa ni evidencia de uso independiente.
- No se declaran sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; las limitaciones relevantes son de control, simulación y licencia.
- En producción: la mención `rm/Docker` no disponible, la conversión a formatos de despliegue convencionales y la integración con pipelines estándar de inferencia no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-hill-climb-0734
- Modelo base: https://huggingface.co/rumezhak/microduck-hill-remix-leader5
- Fuente de cintas (semilla 2): https://huggingface.co/rumezhak/microduck-hill-remix-leader4
- Herramienta de grabación de cintas: https://huggingface.co/alinalabaz/microduck-hill-tape-v2
- Fuente de cintas (semillas 1 y 4): https://huggingface.co/jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL verificada en la información proporcionada)
