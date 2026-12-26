# DenRakEiw/microduck-quacktum-leap-v3-0786

## Resumen

microduck-quacktum-leap-v3-0786 es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw el 26 de diciembre de 2026. Se trata de un modelo de aprendizaje por refuerzo exportado a ONNX como parte de una entrada de "Arena" en simulación. No es un modelo de lenguaje, sino una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz para ejecutar una marcha (gait) en el robot.

La relevancia de este modelo radica en su enfoque de remezcla (remix): combina políticas existentes (dafrost22/microduck-rosscomp-shuffle-v1 y alinalabaz/microduck-sprint-tape-v5) con una búsqueda propia sobre un réplica exacta del evaluador de la Arena, aplicando cinco "cintas de acción" (action tapes) fijas, una por semilla oficial, reconocidas desde la pose de inicio. El objetivo es reducir el tiempo de recorrido de la marcha.

Los tiempos oficiales reportados son 0.790, 0.790, 0.780, 0.790 y 0.780 s (media de 0.786 s), mejorando los 0.785 s de sprint-tape-v5 en las semillas 3 y 5. El modelo está pensado exclusivamente para simulación y no para un robot real, según advierte el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (reinforcement learning); detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones) |
| Tipos de cuantización | no disponible (exportado a ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

La arquitectura completa de la red no está detallada en la información disponible. Por las características del sistema microduck, se trata de una política de control entrenada mediante aprendizaje por refuerzo (tags: `reinforcement-learning`), con observaciones de 61 dimensiones y 14 acciones a 50 Hz. El modelo es perpetuo: se ejecuta de forma continua hasta que se le indique lo contrario, funcionando como una marcha cargada en un slot de política.

El entrenamiento parte de dafrost22/microduck-rosscomp-shuffle-v1 (0.789 s), pasa por alinalabaz/microduck-sprint-tape-v5 (0.788 s) y aplica una búsqueda propia sobre una réplica exacta del evaluador de la Arena. La estrategia consiste en cinco cintas de acción fijas (una por semilla oficial) reconocidas desde la pose de inicio; para la semilla 5 se mezclaron los últimos pasos con el final de marchas propias anteriores (quacktum-leap-v1), descendientes de marchas públicas de rumezhak, jrubiosainz, GinDuck y alinalabaz. El código se escribió con agentes de IA. El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

## Capacidades

- Ejecución de una marcha perpetua para el robot bípedo microduck en simulación (61-D de observación, 14 acciones, 50 Hz).
- Reconocimiento de la pose de inicio para seleccionar una de cinco cintas de acción fijas, una por semilla oficial.
- Mejora de tiempos de recorrido en las semillas 3 y 5 (0.780 s frente a 0.785 s).
- Carga directa en un slot de política mediante `robotctl policy load`.
- Normalizador de observaciones integrado en `policy.onnx`, de modo que se alimenta con observaciones en bruto.
- Para cualquier pose de inicio distinta de las cinco semillas oficiales, delega en la red propia anterior `songkran-duck_6027`, que camina.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, razonamiento, visión, tool calling ni multilingüismo.

## Casos de uso

- Evaluación en la Arena de simulación: el modelo está diseñado para competir en el entorno de evaluación de la Arena con las cinco semillas oficiales, donde el autor ha optimizado los tiempos de recorrido.
- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia de cómo la remezcla de políticas existentes y la búsqueda sobre un evaluador replicado pueden mejorar marchas de locomoción.
- Carga y prueba de políticas en el daemon microduck: mediante el comando `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v3-0786` se puede integrar en el flujo de trabajo del robot simulado.
- Experimentos de gait sobre el microduck: permite estudiar el efecto de cintas de acción fijas con reconocimiento de pose de inicio frente a políticas continuas.
- Comparación de estrategias de remezcla: útil para analizar cómo la combinación de runs públicas (sprint-tape-v5, quacktum-leap-v1) influye en los tiempos finales por semilla.
- Referencia de ingeniería de código con agentes de IA: dado que el autor declara que el código se escribió con agentes de IA, puede servir como caso de estudio de este flujo de trabajo.
- Evaluación de la robustez fuera de distribución: la delegación a `songkran-duck_6027` cuando la pose de inicio no es una de las cinco oficiales documenta un comportamiento de fallback interesante para estudiar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento publicados son los tiempos oficiales de la Arena por semilla:

| Semilla | Tiempo (s) |
|---|---|
| 1 | 0.790 |
| 2 | 0.790 |
| 3 | 0.780 |
| 4 | 0.790 |
| 5 | 0.780 |
| Media | 0.786 |

Comparación con la cadena de origen: rosscomp-shuffle-v1 (0.789 s), sprint-tape-v5 (0.788 s). Las semillas 3 y 5 mejoran de 0.785 s a 0.780 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el fichero `policy.onnx` pesa dentro de un repo de 0.0 GB, lo que sugiere un modelo muy pequeño; no se especifica el tamaño exacto).
- GPU recomendadas: no disponible. Al tratarse de una política de control de 61 entradas y 14 salidas a 50 Hz, es probable que se ejecute en CPU o en hardware embebido, pero esto no está confirmado en la información proporcionada.
- Si cabe en consumer GPU: no disponible.
- Opciones de despliegue: el daemon microduck mediante `robotctl policy load`; formato ONNX compatible con runtimes de ONNX.
- Latencia y throughput estimados: no disponible (frecuencia de control de 50 Hz).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v3-0786 | no disponible | Marcha microduck (simulación) | 0.786 | no disponible | Hugging Face |
| alinalabaz/microduck-sprint-tape-v5 | no disponible | Marcha microduck | 0.788 | no disponible | Hugging Face |
| dafrost22/microduck-rosscomp-shuffle-v1 | no disponible | Marcha microduck | 0.789 | no disponible | Hugging Face |
| DenRakEiw/quacktum-leap-v1 | no disponible | Marcha microduck | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor advierte explícitamente que no está pensado para un robot real ("simulation only, not for a real robot").
- Solo funciona con las cinco semillas oficiales mediante reconocimiento de pose de inicio; fuera de esas poses delega en `songkran-duck_6027`, que espera el autor que camine, pero cuyo desempeño no se detalla.
- Licencia no disponible: no se especifican términos de uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Entrada de Arena/competición: el diseño está sobreajustado a un evaluador replicado, por lo que el rendimiento fuera de ese contexto no está validado.
- Dependencia de políticas de terceros: la remezcla recurre a runs de dafrost22, alinalabaz, rumezhak, jrubiosainz, GinDuck y otros; el autor indica que si algún autor se opone, se abra una discusión.
- Exportado desde un checkout con cambios sin confirmar: la reproducibilidad exacta del entrenamiento no está garantizada.
- Repo de 0.0 GB con 0 descargas y 0 likes: modelo sin validación externa de la comunidad.
- Riesgo de sobreajuste a las cinco semillas: las mejoras de 0.005 s en las semillas 3 y 5 son márgenes muy pequeños ("crossing the line with a very small margin").

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v3-0786
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Modelo intermedio: https://huggingface.co/alinalabaz/microduck-sprint-tape-v5
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifest: `docs/policy-manifest.md` en el repositorio del daemon
