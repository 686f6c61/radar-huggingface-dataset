# DenRakEiw/microduck-quacktum-leap-v6-own-policy-0782

## Resumen

Microduck-quacktum-leap-v6-own-policy-0782 es una política de control entrenada por DenRakEiw para el robot cuadrúpedo de bajo coste microduck de Pollen Robotics. Se trata de un modelo de refuerzo (reinforcement learning) ajustado a partir de la política base `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, que implementa una marcha perpetua sobre 61 dimensiones de observación y 14 acciones a 50 Hz.

El modelo se distribuye como paquete ONNX junto con un manifiesto en formato schema 2 de microduck policy manifest, pensado para cargarse en un slot de política del daemon `robotctl`. La red subyacente emplea dos capas ocultas de 256 neuronas y consume altura, velocidad y distancia, entrenada con PPO en una réplica GPU de la física del entorno Arena.

Es relevante en el ecosistema de robótica open source de bajo coste porque demuestra un flujo completo de entrenamiento y despliegue reproducible sobre un robot cuadrúpedo económico, con entrenamiento asistido por agentes de IA y una política exportable directamente a producción experimental. Sin embargo, el propio autor advierte que es una entrada de arena de simulación y no está destinada a un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (dos capas ocultas de 256 neuronas), política de RL |
| Parametros totales | no disponible (el autor indica que la red entrenada no está incluida en el repo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (política reactiva con 61 dimensionales de observación, 50 Hz) |
| Tipos de cuantizacion | no disponible (formato ONNX; normalizador integrado) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible (regla de honor del autor: renombrar a "DenRakEiw's Unpaid Intern" si se modifica) |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La política es una red neuronal densa con dos capas ocultas de 256 unidades que recibe 61 dimensiones de observación (incluyendo altura, velocidad y distancia) y produce 14 acciones a 50 Hz. El modelo empaquetado en el repo no incluye la red entrenada en sí, sino que reproduce cinco trayectorias grabadas correspondientes a los cinco arranques oficiales de la arena, reconocidas por la pose de inicio. Para cualquier otro punto de partida, el paquete redirige a la red previa `songkran-duck_6027`.

El entrenamiento partió de la política de `dafrost22/microduck-rosscomp-hill-get-your-own-policy` como inicialización para aprender a caminar, y posteriormente se optimizó la velocidad con PPO en una copia GPU del entorno de física de Arena. Parte del entrenamiento usó como referencia de ritmo (distancia sobre tiempo) las políticas `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` y `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89`, sin reutilizar acciones grabadas de estas. El código de entrenamiento corresponde al repo `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`.

## Capacidades

- Política de locomoción perpetua para el robot cuadrúpedo microduck, con 61 dimensiones de observación y 14 acciones a 50 Hz.
- Marcha reactiva en tiempo real basada en altura, velocidad y distancia del cuerpo.
- Reconocimiento de las cinco poses de inicio oficiales de Arena y reproducción de las trayectorias grabadas asociadas.
- Fallback a la política previa `songkran-duck_6027` para arranques distintos a los cinco oficiales.
- Normalizador de observación integrado en `policy.onnx`, de modo que se alimenta con observaciones crudas.
- Compatible con el daemon `robotctl` mediante manifiesto schema 2 para carga en un slot de política.
- No es un modelo multimodal ni de lenguaje: no tiene capacidades de conversación, visión, tool calling ni agentes.

## Casos de uso

- Investigación en locomoción de refuerzo: usar la política como punto de partida o referencia para experimentar con PPO sobre el entorno de física de microduck.
- Evaluación en simulación tipo Arena: reproducir las cinco trayectorias grabadas para medir tiempos y comparar resultados frente a otras políticas de la comunidad.
- Desarrollo de herramientas de despliegue para microduck: integrar `manifest.json` y `policy.onnx` en el daemon `robotctl` para probar el flujo completo de carga por slot.
- Benchmarks comunitarios de políticas: servir como entrada comparable dentro de la competición informal de la arena, dado que el repo identifica los arranques oficiales y sus marcas.
- Base de entrenamiento destilado: reutilizar la red de dos capas de 256 neuronas como inicialización para políticas nuevas orientadas a velocidad o estabilidad.
- Pruebas de normalización de observaciones: verificar pipelines que alimentan observaciones crudas a una política con normalizador embebido en ONNX.
- Experimentación docente sobre entrenamiento asistido por agentes de IA, ya que el autor documenta que el código se escribió con agentes y que el proceso se basa en políticas de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica únicamente un resultado de "0.782 s" propio del modelo (probablemente marca de tiempo en la arena), sin comparativa publicada en el repo.

## Requisitos de hardware

- Inferencia sobre robot: despliegue vía `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v6-own-policy-0782` sobre el propio microduck; requisitos de cómputo concretos no disponibles.
- Red subyacente: dos capas ocultas de 256 neuronas, por lo que la inferencia es ligera, pero el tamaño en bytes, FLOPs y VRAM no están disponibles.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible como dato explícito; por la arquitectura de red pequeña es plausible en CPU/GPU modesta, pero sin confirmación del autor.
- Opciones de despliegue: `robotctl` (daemon oficial) con `policy.onnx` y `manifest.json`; otros runtimes ONNX no están documentados.
- Entrenamiento: el autor menciona PPO en una copia GPU de la física de Arena, pero sin especificar GPU, VRAM ni duración.
- Latencia y throughput: 50 Hz fijos por diseño del bucle de control del microduck; latencias medidas no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-quacktum-leap-v6-own-policy-0782 | Política RL microduck | Red densa 2x256 (no incluida en repo; solo trayectorias) | 61 obs / 14 acciones a 50 Hz | No disponible | Repo HF disponible |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL microduck (base) | No disponible | 61 obs / 14 acciones a 50 Hz | No disponible | HF |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Política RL microduck (velocidad) | No disponible | 61 obs / 14 acciones a 50 Hz | No disponible | HF |
| songkran-duck_6027 (política previa del autor) | Política RL microduck (fallback) | No disponible | 61 obs / 14 acciones a 50 Hz | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de simulación: el autor declara explícitamente que es una entrada de arena, solo simulación, no apta para un robot real.
- El archivo no contiene la red entrenada: reproduce cinco trayectorias grabadas reconocidas por la pose de inicio; para otros arranques delega en `songkran-duck_6027`, lo que limita la generalización fuera de esos cinco casos.
- Licencia no disponible en la metadata de HF; las condiciones de uso las define el autor en la model card de forma informal (renombrado obligatorio a "DenRakEiw's Unpaid Intern" si se modifica o reutiliza la política).
- Sin idiomas ni capacidades de lenguaje: no es un modelo de texto ni multimodal; cualquier uso fuera de robótica microduck no aplica.
- Entrenamiento asistido por agentes de IA y exportado desde un checkout con cambios sin commitear, lo que reduce la trazabilidad exacta del binario publicado.
- Marca de "0.782 s" sin contexto formal ni comparativa verificable en el repo.
- Descargas y likes a 0 en el momento de la ficha, lo que implica ausencia de validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v6-own-policy-0782
- Repo base en HF: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Política de referencia 1: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Política de referencia 2: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Repo del robot: https://github.com/pollen-robotics/microduck
- Repo de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (enlace completo no disponible)
