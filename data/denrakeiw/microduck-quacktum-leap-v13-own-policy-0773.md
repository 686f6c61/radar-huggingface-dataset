# DenRakEiw/microduck-quacktum-leap-v13-own-policy-0773

## Resumen

microduck-quacktum-leap-v13-own-policy-0773 es una política de control de locomoción para el robot cuadrúpedo microduck de Pollen Robotics, distribuida por el autor DenRakEiw como fine-tuning de la política de dafrost22. El modelo no es un modelo de lenguaje: es una red neuronal de política entrenada con aprendizaje por refuerzo (PPO) que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz. Se publica como paquete de política perpetua para el daemon `robotctl`, con los pesos en formato ONNX y el normalizador de observaciones integrado en el propio fichero.

La relevancia principal del modelo es su condición de entrada de arena (arena entry) en simulación: reproduce cinco carreras grabadas de 0,773 s cada una, reconocidas a partir de la pose inicial, y emplea una red antigua propia (`songkran-duck_6027`) para cualquier otra pose de inicio. El autor advierte explícitamente de que el entrenamiento se ha realizado en una copia GPU de la física de la arena y de que el modelo es solo para simulación, no para un robot real.

Aunque el repositorio declara la etiqueta `onnx` y está asociado a la tarea `robotics`, el tamaño del repositorio aparece como 0,0 GB y no se publican datos de licencia ni de idiomas. La red entrenada no se incluye en el fichero: lo que se distribuye es la reproducción de las cinco carreras grabadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas ocultas de 256 neuronas (entrada de 61 observaciones, salida de 14 acciones), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política continua a 50 Hz, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje); datos de idiomas no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones integrado) y `manifest.json` (schema 2 del manifiesto de políticas de microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Modo de ejecucion | Política perpetua (gait cargado en un slot de política) |

## Arquitectura y entrenamiento

La política es una red menor que la red de referencia de dafrost22: dos capas ocultas de 256 neuronas que, además de las observaciones estándar del microduck, reciben altura, velocidad y distancia. El autor indica que la red primero aprendió a caminar partiendo de la red incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y después se afinó para maximizar velocidad mediante PPO en una copia GPU de la física de la arena.

Durante parte del entrenamiento se usó como referencia el ritmo (distancia sobre tiempo) de `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` y `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89`, sin reutilizar acciones grabadas de esos modelos. Tampoco se emplean carreras grabadas de dafrost22. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin commitear.

## Capacidades

- Control de locomoción del microduck: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz en modo de política perpetua.
- Reproducción de cinco carreras grabadas en la arena oficial, reconocidas por la pose de inicio, con una duración de 0,773 s cada una.
- Ejecución de la política `songkran-duck_6027` en poses de inicio distintas de las cinco oficiales.
- Uso como política base o profesor para seguir entrenando políticas propias.
- Despliegue directo mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v13-own-policy-0773`.
- Normalización de observaciones integrada en `policy.onnx`: las observaciones se alimentan en crudo.
- No dispone de capacidad de lenguaje, visión, tool calling ni razonamiento multi-paso: es una política de robótica.

## Casos de uso

- Entrada de arena en simulación: el paquete reproduce las cinco carreras oficiales de 0,773 s reconocidas por la pose de inicio, lo que permite usarlo como participante en competiciones de la arena sin disponer de los sensores de altura, velocidad y distancia que la red original requiere.
- Investigación en aprendizaje por refuerzo: sirve como punto de partida para entrenar políticas derivadas con PPO en el repositorio `pollen-robotics/microduck_rl`, aprovechando la invitación del autor a continuar el entrenamiento.
- Estudio de gait y velocidad: permite analizar el efecto de la altura, la velocidad y la distancia en la política a partir de las carreras registradas.
- Integración en pipelines con el daemon `robotctl`: la política se carga en un slot y se ejecuta como gait perpetua, con el manifiesto conforme al schema 2, lo que facilita pruebas automatizadas de carga de políticas.
- Comparación de estrategias en la arena: sirve como referencia de ritmo para equipos de simulación junto con las políticas de `jrubiosainz`.
- Prototipado de remixes: el autor permite editar, pulir o empalmar las carreras registradas siempre que la política resultante se denomine "DenRakEiw's Unpaid Intern", lo que permite derivar variantes sobre las grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento explícito es la duración de las cinco carreras registradas: 0,773 s por ejecución.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo se distribuye como ONNX y el tamaño del repositorio figura como 0,0 GB, por lo que la inferencia no requiere GPU obligatoriamente.
- GPU recomendadas: no disponible. El entrenamiento se realizó en GPU (copia GPU de la física de la arena), pero no se especifica modelo.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `robotctl policy load` en el daemon de microduck; ejecución del modelo ONNX con cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponible. El control opera a 50 Hz, por lo que cada acción debe resolverse en menos de 20 ms, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Slots observados | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v13-own-policy-0773 | Política RL (MLP 256x2) | 61 obs, 14 acciones, 50 Hz | Arena (0,773 s), simulación | no disponible | Hugging Face |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL (base del fine-tuning) | Política de referencia de dafrost22 | Rama base | no disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Política RL (referencia de ritmo) | no disponible | Sprint | no disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | Política RL (referencia de ritmo) | no disponible | Sprint | no disponible | Hugging Face |

No se dispone de métricas de rendimiento comparativas publicadas entre estas políticas.

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no está pensado para un robot real.
- La red entrenada no se incluye en el fichero: lo distribuido son las cinco carreras grabadas; la arena no proporciona la altura, velocidad y distancia que la red necesita.
- Para poses de inicio distintas de las cinco oficiales, el comportamiento depende de la política antigua `songkran-duck_6027`, de rendimiento inferior al de las carreras grabadas.
- La licencia no figura en la información disponible, aunque el autor permite usar la política como profesor sin condiciones y exige, como regla de honor, el nombre "DenRakEiw's Unpaid Intern" en políticas derivadas de ediciones o empalmes de las carreras.
- El código se escribió con agentes de IA y el export se realizó desde un checkout con cambios sin commitear, lo que reduce la trazabilidad de la reproducción.
- No existe información de sesgos ni de alucinación: no es un modelo de lenguaje.
- No se publican datos de parámetros, cuantización ni latencia, por lo que no puede dimensionarse la inferencia a partir del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v13-own-policy-0773
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Entrenamiento: repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
