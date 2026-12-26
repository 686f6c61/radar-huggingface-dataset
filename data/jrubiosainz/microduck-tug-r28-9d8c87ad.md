# jrubiosainz/microduck-tug-r28-9d8c87ad

## Resumen

`jrubiosainz/microduck-tug-r28-9d8c87ad` es una política de control para la competición de simulación Microduck Arena, concretamente para la prueba de "Tug of War" (tirar de la cuerda). Lo publica el usuario `jrubiosainz` y se distribuye como un merge de políticas previas de varios autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor) junto con una búsqueda propia que refina las acciones finales de cada combate.

El modelo no es un modelo de lenguaje: es una política neuronal en formato ONNX para robótica simulada, etiquetada con `pipeline_tag: robotics` y la librería `microduck`. Su relevancia radica en que documenta de forma verificable cómo una búsqueda local sobre trayectorias existentes mejora ligeramente los resultados en la Arena (media de 169,006064 cm en cinco semillas) manteniendo intactas las primeras 26 acciones de cada combate.

El repositorio tiene un tamaño de 0,0 GB y 0 descargas en el momento de la consulta; la model card advierte explícitamente de que es solo para simulación y no es un controlador válido para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible (los orígenes declaran licencias heterogéneas: alexhegit Apache-2.0, el resto sin licencia declarada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Se sabe que la política se ejecuta con ONNX Runtime 1.24.4 (y en pruebas con numpy 2.4.1 y MuJoCo 3.10.0) en el runner de la Arena. El repositorio es un `merge` de 18 políticas base listadas en `base_model`, con relación `base_model_relation: merge`, y añade una búsqueda propia que modifica "unas pocas acciones cerca del final de un combate".

El procedimiento de búsqueda se documenta con precisión: cada combate de rating parte del mejor combate publicado para esa semilla, se modifica un pequeño número de acciones al final, se reproduce sobre el código de la propia Arena y se conserva el cambio si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan. No se indica si el entrenamiento reutilizado incluyó técnicas como RLHF o DPO (en el contexto de una política de control, otras técnicas de optimización), y no se proporcionan datos de entrenamiento por tokens ni composición de dataset.

## Capacidades

- Política de control para la tarea Tug of War en Microduck Arena (robótica simulada).
- Ejecución en inferencia mediante ONNX y MuJoCo; determinista y reproducible.
- Resultados verificados en cinco semillas (Seed 1 a Seed 5) con una media de 169,006064 cm.
- Búsqueda local sobre trayectorias: modifica acciones próximas al final del combate.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (no es un modelo de lenguaje).
- No es un controlador para robots reales, según la propia model card.

## Casos de uso

- Evaluación de políticas en Microduck Arena: sirve como entrada de referencia para Tug of War y permite comparar puntuaciones (cm) entre políticas en condiciones reproducibles.
- Reproducción determinista de experimentos: el archivo `x86-replay-receipt.json` y el SHA-256 `9d8c87ada0d75ecaae11bd144772d940b117368500e1ce19cdbee952f1f30986` permiten verificar que dos procesos Linux x86_64 independientes obtienen los mismos cinco resultados y la misma traza.
- Investigación en optimización de trayectorias: el método descrito (buscar al final del combate y revalidar sobre el simulador) es reproducible y podría estudiarse como ejemplo de refinamiento por búsqueda sobre políticas neuronales.
- Línea base para nuevos merges: al declarar sus orígenes en `NOTICE` con revisiones exactas, puede usarse como punto de partida para otros autores que quieran mejorar las puntuaciones por semilla.
- Benchmark interno de pipelines de simulación: sirve para validar versiones de MuJoCo, ONNX Runtime y numpy (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) al replicar el mismo resultado.
- Auditoría de créditos y licencias en cadenas de merges: la inclusión de `NOTICE` con todas las fuentes y revisiones exactas permite revisar de dónde procede cada política base.

## Benchmarks y rendimiento

| Semilla | Longitud (cm) | Origen |
|---|---|---|
| Seed 1 | 169,05503 | `alinalabaz/tug-rating-v25` (sin cambios) |
| Seed 2 | 169,12669 | `tug-cup8-a66-g66-centre` (+0,000095 cm de búsqueda) |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` (+0,000489 cm) |
| Seed 4 | 169,46784 | `tug-cup8-a66-g66-centre` (+0,000906 cm) |
| Seed 5 | 168,55696 | `alinalabaz/tug-rating-v24` (+0,000131 cm) |
| Media | 169,006064 | — |

No se dispone de tablas comparativas frente a otras políticas fuera de las fuentes citadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (repositorio de 0,0 GB; las políticas Microduck son ligeras, pero la card no cuantifica el tamaño).
- GPU recomendadas: no disponibles; el entrenamiento o la evaluación se hacen en Linux x86_64 con ONNX Runtime 1.24.4.
- Cabe en GPU de consumo: no confirmado en la documentación; el uso de ONNX Runtime sugiere que podría ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 documentada) sobre MuJoCo 3.10.0 y numpy 2.4.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoría | Longitud media / resultado | Notas |
|---|---|---|---|
| `jrubiosainz/microduck-tug-r28-9d8c87ad` | Política Tug of War | 169,006064 cm (media 5 semillas) | Merge con búsqueda local documentada |
| `alinalabaz/microduck-tug-rating-v25` | Política Tug of War | Seed 1: 169,05503 cm | Fuente de la semilla 1 |
| `alinalabaz/microduck-tug-rating-v23` | Política Tug of War | Seed 3: 168,82331 cm | Base del refinamiento en Seed 3 |
| `alinalabaz/microduck-tug-rating-v24` | Política Tug of War | Seed 5: 168,55683 cm | Base del refinamiento en Seed 5 |

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente que no es un controlador válido para un robot real.
- Licencias heterogéneas: alexhegit declara Apache-2.0 y el resto de fuentes no declaran licencia; el autor indica que no se reasigna licencia a esos trabajos ni pidió permiso antes de publicar, y ofrece una discusión para atender objeciones.
- Mejoras muy pequeñas: el refinamiento añade entre 0,000095 cm y 0,000906 cm por semilla, y las primeras 26 acciones de cada combate no se modifican.
- Sin datos de sesgos, alucinación ni idiomas (no aplica a una política de control), pero tampoco se documenta el comportamiento fuera del dominio de la Arena.
- No se publican parámetros, arquitectura interna ni tamaño en disco, lo que limita la evaluación técnica del modelo.
- Sin descargas ni likes registrados y creado el 2026-12-26; es una entrada reciente sin validación externa más allá de la reproducción x86 documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r28-9d8c87ad
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base secundaria: https://huggingface.co/alinalabaz/microduck-tug-rating-v25
