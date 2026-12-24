# DenRakEiw/microduck-songkran-duck-sock-heist-4665

## Resumen

`microduck-songkran-duck-sock-heist-4665` es una política de control para robots, no un modelo de lenguaje. La publica el usuario DenRakEiw en Hugging Face como entrada para la Arena de simulación del robot microduck de Pollen Robotics, y es un finetune derivado de `rumezhak/microduck-sock-heist-composite-v19`. El modelo resuelve una tarea muy concreta: ejecutar una trayectoria de locomoción ("sock heist") en cinco semillas oficiales del entorno de evaluación, con tiempos de 4,530 a 4,970 s (media 4,665 s).

Técnicamente es una política de red neuronal exportada a ONNX que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el normalizador de observaciones integrado en `policy.onnx`. No es un transformer ni un MoE: se trata de una política de aprendizaje por refuerzo (RL) entrenada en el repositorio `pollen-robotics/microduck_rl`, con rama `denrakeiw-070` y commit `6c0b5d452`.

Su relevancia es acotada: solo tiene sentido dentro del ecosistema microduck y su Arena de simulación. La model card indica explícitamente que es "simulation only, not for a real robot" y que, fuera de las cinco poses de inicio reconocidas, la política no controla la locomoción (se delega en la red anterior `songkran-duck_6027`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de red neuronal exportada a ONNX (arquitectura interna no disponible) |
| Parámetros totales | no disponible (tamaño del repo: 0,0 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones, 50 Hz) |
| Tipos de cuantización | no disponible (exportación ONNX estándar) |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El modelo es una política perpetua de control para microduck, con espacio de observación de 61 dimensiones y espacio de acción de 14 dimensiones ejecutado a 50 Hz. Los pesos se distribuyen en `policy.onnx`, con el normalizador de observaciones embebido, por lo que la política acepta observaciones en bruto. El manifiesto `manifest.json` sigue el esquema 2 descrito en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento combina varios componentes. La base es `rumezhak/microduck-sock-heist-composite-v19`: la semilla 2 reproduce esa ejecución sin cambios y la semilla 4 es esa misma ejecución con los últimos pasos mejorados por los autores del finetune. Las semillas 1, 3 y 5 parten de `rumezhak/microduck-sock-heist-composite-v18` y se optimizaron 15, 30 y 10 ms respectivamente mediante una búsqueda CMA-ES por etapas: persecución de la propia trayectoria ligeramente adelantada, búsqueda de los últimos pasos sobre tiempo de finalización y perturbaciones aleatorias estabilizadas con un LQR durante la búsqueda (no en ejecución). El entorno de evaluación es una réplica exacta del evaluador de la Arena. El código de entrenamiento está en `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

La política se organiza como cinco cintas de acción fijas, una por semilla oficial, reconocidas a partir de la pose de inicio. Fuera de esas poses de inicio, la locomoción se delega en la red anterior del autor, `songkran-duck_6027`.

## Capacidades

- Locomoción de microduck en simulación: una cinta de acción fija por cada una de las cinco semillas oficiales de la Arena.
- Reconocimiento de la pose de inicio para seleccionar la cinta correspondiente.
- Ejecución perpetua a 50 Hz hasta recibir orden de parada (gait cargada en una ranura de política).
- Consumo de observaciones en bruto gracias al normalizador embebido en el ONNX.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación en la Arena de simulación: la política sirve como entrada de concurso para medir tiempos de finalización en las cinco semillas oficiales (4,530–4,970 s, media 4,665 s).
- Referencia para experimentación en RL: útil para estudiar cómo una búsqueda CMA-ES por etapas con estabilización LQR durante la búsqueda reduce el tiempo de finalización en 10–30 ms.
- Carga y despliegue en el daemon microduck: se instala con `sudo robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sock-heist-4665` y se ejecuta como gait perpetua.
- Validación de pipelines ONNX: ejemplo de política ONNX con normalizador integrado y manifiesto en esquema 2 para probar la carga de políticas en el daemon.
- Análisis de arranque y frenada: la mejora de los últimos pasos y la salida temprana del semáforo rojo de v19 sirven como base para estudiar optimización de fases concretas del movimiento.
- Comparación de políticas derivadas: permite contrastar resultados frente a `microduck-sock-heist-composite-v19` (semilla 2 sin cambios) y las variantes v18 usadas como punto de partida.

## Benchmarks y rendimiento

La model card no reporta benchmarks convencionales (MMLU, HumanEval, GSM8K). Sí reporta tiempos del evaluador de la Arena:

| Semilla | Tiempo (s) | Origen |
|---|---|---|
| 1 | 4,550 | Entrenamiento propio desde v18 (-15 ms) |
| 2 | 4,970 | Reproducción sin cambios de `microduck-sock-heist-composite-v19` |
| 3 | 4,550 | Entrenamiento propio desde v18 (-30 ms) |
| 4 | 4,530 | v19 con últimos pasos mejorados |
| 5 | 4,725 | Entrenamiento propio desde v18 (-10 ms) |
| Media | 4,665 | — |

No se proporcionan tablas comparativas frente a otros modelos o políticas.

## Requisitos de hardware

- No se especifica VRAM en la información disponible; el repositorio ocupa 0,0 GB y la exportación es ONNX.
- No se indican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo.
- Despliegue: daemon microduck con `robotctl policy load`, carga de política ONNX en ranura y ejecución a 50 Hz.
- Latencia y throughput: no disponibles; el ciclo de control declarado es de 50 Hz.
- La model card advierte que es solo para simulación y no para un robot real.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v19` | Modelo base, semilla 2 replicada sin cambios | no disponible | no aplica | no disponible |
| `rumezhak/microduck-sock-heist-composite-v18` | Punto de partida de las semillas 1, 3 y 5 | no disponible | no aplica | no disponible |
| `songkran-duck_6027` | Red anterior del autor para poses de inicio no reconocidas | no disponible | no aplica | no disponible |
| `DenRakEiw/microduck-songkran-duck-sock-heist-4665` | Este modelo: media 4,665 s en cinco semillas | no disponible | no aplica | no disponible |

No se dispone de datos comparativos de rendimiento y licencia de los modelos citados más allá de lo indicado en la model card.

## Limitaciones y advertencias

- La model card la clasifica explícitamente como "simulation only, not for a real robot"; no debe emplearse en hardware físico.
- La política solo funciona correctamente desde cinco poses de inicio reconocidas; desde cualquier otra, recurre a la red previa `songkran-duck_6027`.
- Es una solución de cinta fija por semilla; no generaliza como política de locomoción continua.
- Licencia no disponible: no se puede asumir uso comercial sin confirmar con el autor.
- Exportada desde un checkout con cambios sin confirmar (`6c0b5d452`), lo que reduce la reproducibilidad exacta del entrenamiento.
- Repositorio de 0,0 GB con 0 descargas y 0 likes en el momento de la consulta; ecosistema de uso muy reducido.
- Depende de los trabajos de `rumezhak`, `bp-tsuji`, `HlibPlakhtii`, `lphatnguyen`, `jrubiosainz` y `a1rb4Ck`; el autor pide que cualquier autor con objeción abra una discusión.
- Riesgos de sesgo o alucinación: no aplica al ser un modelo de control, no generativo.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sock-heist-4665
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Entrenamiento: repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
