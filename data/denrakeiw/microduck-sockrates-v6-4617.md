# DenRakEiw/microduck-sockrates-v6-4617

## Resumen

`sockrates-v6-4617` es una política de control para el robot bípedo de bajo coste Microduck, publicada por el usuario DenRakEiw en Hugging Face. No es un modelo de lenguaje: es una red neuronal entrenada por refuerzo (reinforcement learning) que produce acciones de locomoción a 50 Hz a partir de observaciones de 61 dimensiones y 14 acciones discretas/continuas, exportada en ONNX para ejecutarse en el propio robot.

El modelo es un remix explícito de trabajos previos de la comunidad (rumezhak, alinalabaz y otros autores citados en la tarjeta): combina cinco "cintas de acción" fijas, una por cada semilla oficial de la competición de simulación Sockrates, seleccionadas según la pose inicial. Su resultado declarado es un tiempo de 4,617 s, con mejoras marginales de 5 ms en la semilla 4 y de menos de un tick en la semilla 1 respecto a sus predecesores.

Su relevancia es acotada pero clara: muestra el estado del arte de la optimización de políticas ligeras para robótica de bajo coste en simulación, y sirve como referencia reproducible de cómo se compone una política perpetua (gait) en el ecosistema `robotctl`. El autor advierte explícitamente de que se trata de una entrada de arena, solo para simulación y no apta para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de control, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura interna de la red (capas, anchuras ni familia), solo su interfaz: entrada de 61 dimensiones de observación, 14 dimensiones de acción y frecuencia de control de 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto. No consta que existan resultados de entrenamiento por refuerzo convencional en este punto: el autor declara que el rendimiento proviene de cinco cintas de acción fijas, una por semilla, reconocidas a partir de la pose inicial, lo que implica una política de tipo "gait" perpetuo cargable en un slot de política.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el checkpoint se exportó desde un checkout con cambios sin confirmar. La ascendencia del resultado es explícita: la semilla 3 se toma sin cambios de `rumezhak/microduck-sock-heist-composite-v20` (4,505 s); la semilla 2 se toma de `alinalabaz/microduck-sock-heist-tape-v11` (4,935 s); las semillas 1 y 4 (4,500 s y 4,490 s) parten de las ejecuciones de composite-v20 y añaden una búsqueda propia sobre los remates; la semilla 5 (4,655 s) proviene de Sockrates v5 sin cambios. Las patas iniciales de las semillas 1, 2 y 4 heredan a su vez de Sockrates v4, que partía de los composites v18 y v19 de rumezhak. Para cualquier otra pose inicial, la tarjeta indica que se usa la red anterior del autor, `songkran-duck_6027`.

## Capacidades

- Locomoción bípeda perpetua simulada a 50 Hz con la interfaz estándar del Microduck (61-D observación, 14 acciones).
- Ejecución de cinco cintas de acción fijas, una por semilla oficial de la competición, seleccionadas a partir de la pose inicial.
- Integración con el daemon del robot mediante `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v6-4617`.
- Normalización de observaciones embebida en el grafo ONNX: no requiere preprocesado externo.
- No dispone de capacidades generativas, de visión, de audio, de razonamiento simbólico ni de llamada a herramientas.

## Casos de uso

- Benchmark reproducible de locomoción: cargar la política en el simulador del Microduck para comparar el tiempo de 4,617 s frente a otras entradas de la arena y validar mejoras de optimización.
- Investigación en optimización de gait: usar las cinco cintas como línea base para estudiar técnicas de búsqueda sobre remates, dado que las mejoras declaradas son de 5 ms o menos por semilla.
- Composición de políticas por herencia: aprovechar las patas iniciales heredadas de Sockrates v4 y v5 como punto de partida de nuevas búsquedas.
- Pruebas de integración del daemon: verificar el flujo de `robotctl` con manifiestos de esquema 2 y políticas ONNX perpetuas en un entorno de desarrollo.
- Docencia y divulgación en robótica de bajo coste: ilustrar cómo un pipeline de RL en simulación se empaqueta en un único archivo ONNX con normalizador incluido.
- Evaluación de robustez condicionada a la pose inicial: comprobar el comportamiento del reconocimiento de semilla y la caída a la política alternativa en poses no cubiertas.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen del resultado |
|---|---|---|
| 1 | 4,500 | composite-v20 de rumezhak, con remate mejorado por este autor |
| 2 | 4,935 | alinalabaz/microduck-sock-heist-tape-v11 |
| 3 | 4,505 | rumezhak/microduck-sock-heist-composite-v20, sin cambios |
| 4 | 4,490 | composite-v20 de rumezhak, con remate mejorado en un tick de 5 ms |
| 5 | 4,655 | Sockrates v5, sin cambios |
| Política | 4,617 | media declarada de esta entrada ("Sockrates v6, 4.617 s") |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y la tarjeta no publica el número de parámetros ni el tamaño del archivo ONNX.
- GPU recomendadas: no disponible; por la naturaleza del modelo (política de control a 50 Hz) no se requiere aceleración de centro de datos.
- Ejecución en hardware de consumo: no disponible de forma explícita, pero el diseño para un robot de bajo coste sugiere inferencia en CPU; no se confirma la viabilidad en GPU de consumo concreta.
- Opciones de despliegue: el propio daemon de Microduck mediante `robotctl policy load <slot>`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible (el objetivo de control es de 50 Hz por interfaz).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v6-4617 | Política de control (remix) | no disponible | no aplica | 4,617 s (media declarada) | no disponible | Hugging Face, verificado en simulación |
| rumezhak/microduck-sock-heist-composite-v20 | Política base | no disponible | no aplica | semillas donadas a v6; 3 = 4,505 s | no disponible | Hugging Face |
| alinalabaz/microduck-sock-heist-tape-v11 | Política de cintas | no disponible | no aplica | semilla 2 = 4,935 s | no disponible | Hugging Face |
| songkran-duck_6027 | Política del mismo autor para poses no cubiertas | no disponible | no aplica | no disponible | no disponible | citada en la tarjeta de v6 |

## Limitaciones y advertencias

- Restricción de uso declarada: entrada de arena, solo en simulación y no apta para un robot real.
- Es un remix, no un modelo entrenado de cero: su rendimiento depende de artefactos y autores previos, y el autor abre una discusión para eliminar contenido si algún autor original objeta.
- Licencia no disponible: no hay condiciones publicadas de uso comercial, atribución ni redistribución.
- La política falla fuera de las poses iniciales de las semillas oficiales y cae a otra red (`songkran-duck_6027`) cuyo comportamiento no está documentado aquí.
- El checkpoint se exportó desde un checkout con cambios sin confirmar, lo que limita la reproducibilidad exacta del entrenamiento pese a registrar rama y commit.
- La puntuación se expresa como tiempo medio de 4,617 s, pero las cifras por semilla incluyen tiempos mejores (4,490 s y 4,500 s), por lo que conviene verificar la agregación.
- Repositorio de 0,0 GB, 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente.
- Riesgo de alucinación no aplicable; el riesgo análogo es de sobreajuste a las condiciones exactas de la simulación y de fragilidad ante variaciones de la pose inicial.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v6-4617
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
- Repositorio de la plataforma: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
