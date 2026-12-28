# DenRakEiw/microduck-quacktum-leap-rollers-v5-own-policy-0862

## Resumen

`microduck-quacktum-leap-rollers-v5-own-policy-0862` es una política de control por refuerzo (reinforcement learning) para el robot microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es una red neuronal de política que recibe una observación de 61 dimensiones a 50 Hz y emite 14 acciones, pensada para que el robot se desplace sobre ruedas (rollers) de forma perpetua hasta que se le indique lo contrario. Se distribuye como `policy.onnx` con el normalizador de observaciones integrado y un `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon `robotctl`.

El modelo es un fine-tune de `a1rb4Ck/microduck-roller-2m`. Según la model card, la red se entrenó primero imitando la red de marcha del modelo base (solo esa red como profesora, sin usar las tablas grabadas del archivo) y después se optimizó para velocidad con PPO en una copia GPU de la física de la Arena. La red tiene capas ocultas de 384 y 256 neuronas y recibe además velocidad, altura, distancia y giro de rueda.

Un detalle importante: la red entrenada no se incluye en el repositorio. El archivo publicado reproduce cinco ejecuciones grabadas que se reconocen por la pose de inicio; desde cualquier otra pose de inicio toma el control una red de marcha antigua del autor, no entrenada sobre ruedas. El autor indica que la entrada es solo para simulación (Arena) y no para un robot real. El repositorio ocupa 0.0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP) con capas ocultas de 384 y 256 neuronas; entrada de 61 dimensiones, salida de 14 acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control a 50 Hz, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (exportación ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política es una red feed-forward con dos capas ocultas de 384 y 256 unidades que mapea observaciones de 61 dimensiones (incluyendo velocidad, altura, distancia y giro de rueda, según la model card) a 14 acciones a 50 Hz. El normalizador de observaciones está incrustado en `policy.onnx`, de modo que se alimentan observaciones en bruto. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

El proceso tuvo dos fases: primero, aprendizaje por imitación de la red de marcha de `a1rb4Ck/microduck-roller-2m` (sin usar las tablas grabadas de ese archivo); después, optimización de velocidad con PPO en una copia GPU de la física de la Arena. Para parte del entrenamiento se usó como referencia el ritmo (distancia sobre tiempo) de la entrada previa `quacktum-leap-rollers-v1-0883`, y más tarde el de `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`; en ningún caso se usaron acciones grabadas de esas entradas. Las cinco ejecuciones grabadas se aceleraron con una búsqueda propia del autor. El código se escribió con agentes de IA, según la model card.

## Capacidades

- Control locomotor sobre ruedas (rollers) para el robot microduck, con política perpetua que se ejecuta hasta recibir orden de parada.
- Entrada de 61 dimensiones y salida de 14 acciones a 50 Hz, con normalizador integrado en el ONNX.
- Reproducción de cinco ejecuciones grabadas reconocidas por la pose de inicio (entrada de Arena, solo simulación).
- Cambio automático a una red de marcha antigua del autor desde poses de inicio no reconocidas (no entrenada sobre ruedas).
- Carga directa en el daemon mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v5-own-policy-0862`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación en la Arena de microduck: la entrada está pensada para competir en la Arena (simulación) con cinco poses de inicio oficiales, donde el modelo reproduce sus ejecuciones grabadas y compite por tiempo.
- Banco de pruebas de políticas de locomoción: sirve como referencia de ritmo (distancia sobre tiempo) para comparar nuevas políticas entrenadas con PPO sobre rollers.
- Profesor para destilación: el autor permite explícitamente usar el modelo como profesor sin restricciones para entrenar políticas propias.
- Base para remezclas y edición de ejecuciones: se pueden pulir, editar o empalmar las ejecuciones grabadas (con la regla de honor de renombrar el resultado como "DenRakEiw's Unpaid Intern").
- Integración en el daemon `robotctl`: se carga en una ranura de política del robot microduck para probar el flujo de despliegue de políticas ONNX con manifiesto esquema 2.
- Estudio de transferencia simulación-robot: útil para analizar qué ocurre cuando una política entrenada en la física de la Arena se ejecuta en el robot real, dado que el autor advierte que no está pensada para un robot físico.
- Referencia de arquitectura compacta: ejemplo de MLP de 384/256 neuronas con observaciones aumentadas (velocidad, altura, distancia, giro de rueda) para control a 50 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la entrada obtuvo 0.862 s en la Arena ("Quacktum Leap Rollers v5, 0.862 s"), sin tabla comparativa ni métricas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política es una MLP pequeña (capas de 384 y 256), por lo que la inferencia en CPU es viable.
- GPU recomendadas: no disponible; el entrenamiento se hizo con PPO en una copia GPU de la física de la Arena, pero el autor no especifica el hardware.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño de la red y el formato ONNX.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`), el daemon `robotctl` de microduck mediante `robotctl policy load`, y el repositorio de entrenamiento `pollen-robotics/microduck_rl`.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz (periodo de 20 ms) según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v5-own-policy-0862 | Política RL para rollers (ONNX) | no disponible (MLP 384/256) | no aplica | 0.862 s en Arena | no disponible | Hugging Face, 0 descargas |
| a1rb4Ck/microduck-roller-2m | Modelo base de rollers (fine-tune del que deriva) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política RL para rollers (referencia de ritmo) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| quacktum-leap-rollers-v1-0883 | Entrada previa del mismo autor (referencia de ritmo) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La red entrenada no está incluida en el archivo: el ONNX reproduce cinco ejecuciones grabadas reconocidas por la pose de inicio, y desde cualquier otra pose toma el control una red de marcha antigua no entrenada sobre ruedas.
- El autor declara explícitamente que es una entrada de Arena, solo simulación, y no para un robot real.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones legales de redistribución.
- El código se escribió con agentes de IA y la exportación se hizo desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que dificulta la reproducibilidad exacta.
- Regla de honor del autor: si se pulen, editan o empalman las ejecuciones grabadas, el resultado debe llamarse "DenRakEiw's Unpaid Intern"; usar el modelo como profesor no tiene restricciones.
- No hay datos de benchmarks, parámetros totales, cuantizaciones ni latencia publicados.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v5-own-policy-0862
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Referencia de ritmo posterior: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
