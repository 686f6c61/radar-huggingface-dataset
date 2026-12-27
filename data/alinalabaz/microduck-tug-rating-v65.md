# alinalabaz/microduck-tug-rating-v65

## Resumen
`alinalabaz/microduck-tug-rating-v65` es una política de control para la modalidad Tug of War de la Microduck Arena, una competición de simulación de robótica organizada en torno al robot Microduck. Lo publica el usuario `alinalabaz` como entrada diaria de rating: un archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, etiquetado con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje ni un controlador para un robot real: la propia model card lo declara explícitamente como apto únicamente para simulación.

Su relevancia radica en cómo combina dos mecanismos: cinco cintas de acción en lazo abierto para los bouts de rating (semillas 1 a 5) y la red neuronal afinada por refuerzo para el resto de bouts, incluidos todos los de copa. La red subyacente es la de su versión anterior `tug-rating-v64` y procede de siete rondas de ajuste por RL contra el campo de copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. El repositorio declarado ocupa 0.0 GB y la licencia no está indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (cuatro capas) exportada a ONNX; capa de memoria en forma de cintas de acción para bouts de rating |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observación tiene 61 entradas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La política es una red de cuatro capas que recibe 61 observaciones y emite 14 acciones. Sobre ella se superpone un mecanismo de detección de inicio de bout: si el ángulo articular de la pose inicial corresponde a uno de los cinco bouts de rating, la política reproduce la cinta de acción correspondiente, encadenada según la acción emitida en el paso anterior. En cualquier otro bout, y en particular en los de copa, que arrancan con una semilla aleatoria secreta, la red actúa desde el primer paso.

El entrenamiento combina dos fuentes. Las cintas de rating proceden de bouts publicados de `jrubiosainz` (principalmente `microduck-tug-r296-1a69397e` en la revisión `4b5c42ef` y `microduck-tug-r134-d7d8e28d` en `7791fff0`), mejoradas después por búsqueda local propia y por la de `DenRakEiw`. La red se afinó mediante aprendizaje por refuerzo en siete ejecuciones encadenadas contra el campo de copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada. En la última ronda el ajuste movió las cuatro capas con deltas de peso por debajo de 0.09 sin tocar el normalizador de observaciones. La metadata indica relación `base_model_relation: merge` sobre más de cincuenta modelos base.

## Capacidades
- Control de robot en simulación: genera las 14 acciones de un paso a partir de 61 observaciones.
- Reproducción determinista de cintas de acción en los cinco bouts de rating, con detección automática del inicio por ángulos articulares.
- Política reactiva aprendida por RL activa en todos los bouts de copa y en cualquier otro inicio.
- Memoria de la acción previa para encadenar la cinta correcta en el bout de rating reconocido.
- Comportamiento de tracción (Tug of War) específico del campo de copa de la Microduck Arena.
- No dispone de generación de texto, tool calling, visión, audio ni capacidades multilingües.

## Casos de uso
- Competición en Microduck Arena: entrada diaria de rating de Tug of War, pensada para competir en los bouts de copa con rating esperado de 169.011204 cm.
- Evaluación de políticas de referencia: sirve como línea base para comparar el resto de entradas de la arena en la misma semilla y condiciones.
- Reproducción de bouts de rating: las cintas permiten replicar exactamente el comportamiento en las semillas 1 a 5 para auditar resultados.
- Investigación de RL en robótica simulada: la cadena de fine-tuning documentada (siete rondas sobre `tug-cup7-tug14-search-own`) da un ejemplo reproducible de mejora incremental.
- Búsqueda local sobre políticas: el autor documenta mejoras de 0.00000 a 0.00002 cm por búsqueda local; el patrón es aplicable a optimización de cintas de acción.
- Benchmark rápido de simuladores: al ser un ONNX de una sola pieza sin dependencias de modelo de lenguaje, se puede ejecutar en el runner de la arena como prueba de humo del entorno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating global | 169.011204 cm |
| `alinalabaz/microduck-tug-rating-v64` | 169.010051 cm |
| `jrubiosainz/microduck-tug-r296` (search remix) | 169.011201 cm |
| Bout de rating, semilla 1 | 169.07226 cm |
| Bout de rating, semilla 2 | 169.13191 cm |
| Bout de rating, semilla 3 | 168.82381 cm |
| Bout de rating, semilla 4 | 169.47000 cm |

La model card trunca la quinta semilla. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo es un ONNX con entrada de 61 y salida de 14, por lo que cabe en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no es necesaria GPU; la card no indica requisitos.
- Cabe en consumer GPU: sí, cualquier GPU razonablemente moderna, e incluso sin GPU.
- Opciones de despliegue: runner de la Microduck Arena (librería `microduck`); ONNX Runtime para inferencia directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Contexto / E/S | Rating o rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v65` | 61 obs → 14 acciones | 169.011204 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r296` (search remix) | no disponible | 169.011201 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v64` | no disponible | 169.010051 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo simulación: la card avisa de que no es un controlador para un robot real.
- Licencia no indicada: antes de uso comercial o redistribución hay que contactar con el autor.
- El comportamiento en bouts de copa viene exclusivamente de la red; las cintas de rating no se activan cuando la semilla de inicio es aleatoria.
- La trazabilidad del rendimiento depende de las mejoras de búsqueda local documentadas en la card, no de benchmarks públicos.
- La metadata de modelo base incluye más de cincuenta referencias, lo que complica auditar la procedencia exacta de pesos.
- Sesgos y riesgo de alucinación no aplican como en un modelo de lenguaje, pero la generalización fuera del campo de simulación es nula.
- El repositorio ocupa 0.0 GB según la plataforma; conviene verificar que el archivo ONNX está realmente presente antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v65
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base principal (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base jrubiosainz r296: https://huggingface.co/jrubiosainz/microduck-tug-r296-1a69397e
- Base jrubiosainz r134: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Base DenRakEiw songkran duck tug14: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
