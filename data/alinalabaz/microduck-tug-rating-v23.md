# alinalabaz/microduck-tug-rating-v23

## Resumen

`microduck-tug-rating-v23` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. El modelo se presenta como una entrada para la competición Tug of War de la Microduck Arena, un entorno de simulación alojado en un Space de Hugging Face. Su función es generar acciones de control para un robot duck en esta modalidad de tira y afloja, tanto en los cinco combates de rating predefinidos (mediante reproducción de secuencias de acciones en bucle abierto) como en cualquier otro combate (mediante una red neuronal fine-tuned que actúa desde el primer paso). El autor advierte explícitamente de que se trata de un modelo solo para simulación y no de un controlador para un robot real.

El modelo es un remix construido a partir de una cadena extensa de trabajos comunitarios: las secuencias de rating proceden de entradas publicadas por `jrubiosainz`, `DenRakEiw` y del propio autor, y la red subyacente parte de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. El autor declara siete ejecuciones consecutivas de fine-tuning por refuerzo contra el campo de la copa, con cambios máximos por peso de 0,088 y un normalizador de observaciones sin modificar. La relevancia de la ficha es sobre todo como ejemplo de un ecosistema de entrenamiento e iteración comunitaria de políticas de control muy pequeñas (un único archivo ONNX) evaluadas en un evaluador compartido.

El repositorio que acompaña a esta ficha aparece con tamaño 0,0 GB y cero descargas y cero likes en el momento de la consulta, de modo que los datos de arquitectura, entrenamiento y rendimiento disponibles proceden únicamente de la model card del autor. No se dispone de información sobre licencia, idiomas, número de parámetros ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas en un único archivo ONNX, con 61 entradas de observación y 14 salidas de acción; comportamiento adicional de reproducción de secuencias en bucle abierto para los combates de rating |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la decisión se toma por paso de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB (según la información de Hugging Face) |

## Arquitectura y entrenamiento

La política se empaqueta en un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. Su operación es dual. Para los cinco combates de rating, el modelo reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce la secuencia de acciones correspondiente a ese inicio, usando como clave la acción que emitió un paso antes en bucle abierto. Para cualquier otro combate, incluidos todos los de copa, actúa la red neuronal fine-tuned desde el primer paso. La red tiene la forma del punto de partida `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`: capas ocultas y escala de observación procedentes de `DenRakEiw/microduck-songkran-duck-tug14`, y última capa y media del normalizador reajustadas por `rumezhak`.

El entrenamiento descrito consiste en siete ejecuciones consecutivas de fine-tuning por aprendizaje por refuerzo contra el campo de la copa, partiendo de la política anterior. El autor indica que el fine-tuning movió las cuatro capas ligeramente (ningún peso cambió más de 0,09; cambio típico de 0,01) y que el normalizador de observaciones no se modificó. La red de `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de esas siete ejecuciones, y esta versión es la séptima. Las cinco secuencias de rating proceden de entradas de `jrubiosainz` y `DenRakEiw`, con una mejora posterior mediante búsqueda local estocástica del autor: se cambian unas pocas acciones cerca del final del combate, se reproduce el combate en el evaluador de la Arena y se conserva el cambio si mejora la puntuación. Las ganancias declaradas de esta búsqueda van de 0,00000 a 0,00018 cm. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, que no aplican en el sentido habitual a este tipo de política.

## Capacidades

- Control de robot duck en simulación para la modalidad Tug of War de la Microduck Arena.
- Reproducción en bucle abierto de cinco secuencias de acciones de rating, reconocidas por los ángulos articulares de la pose inicial y con clave en la acción del paso anterior.
- Política neuronal reactiva desde el primer paso para cualquier combate distinto de los cinco de rating, incluidos todos los combates de copa con semilla aleatoria.
- Producción de 14 acciones de control a partir de 61 observaciones por paso.
- No se dispone de capacidades de lenguaje, visión, audio, razonamiento simbólico, tool calling ni agentes multi-paso: el modelo no es de propósito general.
- No se dispone de información sobre soporte multilingüe.

## Casos de uso

- Competición en la Microduck Arena: el modelo se envía como entrada al Space `pollen-robotics/microduck-arena` para competir en la modalidad Tug of War, donde se evalúa su puntuación en combates de rating y de copa.
- Evaluación comparativa de políticas: dado que el evaluador de la Arena puntúa la posición del marcador y las puntuaciones se mueven en pasos de 0,000006 cm, este modelo sirve como línea base reproducible para comparar políticas comunitarias de la misma familia.
- Análisis de chains de mejora: la tabla de procedencia de las cinco secuencias de rating permite reconstruir qué contribuye cada autor y cuánto aporta cada búsqueda local, lo que sirve para estudiar cómo se acumula el progreso en políticas de control muy pequeñas.
- Búsqueda local sobre secuencias de acciones: la metodología descrita (modificar unas pocas acciones al final del combate y re-evaluar en el evaluador de la Arena) es directamente reutilizable para desarrollar nuevas variantes a partir de las secuencias publicadas.
- Experimentación con fine-tuning por refuerzo de políticas de control de baja dimensión: la red de cuatro capas con 61 entradas y 14 salidas es un caso compacto para probar métodos de RL en entornos simulados.
- Pruebas de despliegue de modelos ONNX en entornos robóticos simulados: el formato de un único archivo ONNX permite integrar la política en evaluadores o simuladores propios sin dependencias pesadas, siempre dentro de simulación y no en un robot real.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K ni similares). Los únicos datos de rendimiento disponibles son las puntuaciones de los cinco combates de rating medidos en centímetros por el evaluador de la Arena.

| Combate de rating | Puntuación (cm) | Mejora de la búsqueda local (cm) |
|---|---|---|
| Semilla 1 | 169,05406 | +0,00000 |
| Semilla 2 | 169,12663 | +0,00000 |
| Semilla 3 | 168,82331 | +0,00018 |
| Semilla 4 | 169,46693 | +0,00000 |
| Semilla 5 | 168,55677 | +0,00000 |

El autor indica una puntuación global de rating de 169,005541 cm, frente a 169,005517 cm de su `tug-rating-v22` y 169,005533 cm de `jrubiosainz/microduck-tug-rating-r25` en el momento de la construcción. En un combate de copa, el autor afirma que el archivo se comporta exactamente igual que `tug-rating-v22`. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El repositorio aparece con un tamaño de 0,0 GB y un único archivo ONNX de pocas capas, de modo que la inferencia es viable en CPU sin GPU dedicada.
- No se dispone de estimaciones de VRAM publicadas; por el formato declarado (61 entradas, 14 salidas, cuatro capas), la huella en memoria es muy reducida.
- No se dispone de GPU recomendadas específicas. Cualquier GPU consumer moderna o incluso CPU es suficiente para ejecutar un ONNX de este tamaño.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) y el entorno de la librería `microduck` del Space de la Microduck Arena. No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de control no lingüístico.
- No se dispone de datos de latencia ni de throughput. La model card indica que el modelo actúa por paso de acción y que la búsqueda local re-ejecuta combates completos en el evaluador de la Arena, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v23` | no disponible | no disponible | 169,005541 cm | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v22` | no disponible | no disponible | 169,005517 cm | no disponible | no disponible en la información |
| `jrubiosainz/microduck-tug-rating-r25-2066e92b` | no disponible | no disponible | 169,005533 cm | no disponible | Hugging Face (citado como base) |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado como base) |
| `DenRakEiw/microduck-git-pull-force-v16-169004` | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado como base) |

Las alternativas son todas entradas de la misma familia comunitaria de la Microduck Arena, y la comparación se limita a los puntos de rating publicados por el autor. No se dispone de parámetros, contexto ni licencia de ninguna de ellas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de forma explícita de que el modelo no es un controlador para un robot real y de que su uso debe limitarse a la simulación.
- Licencia no disponible: no se ha publicado la licencia, por lo que el uso comercial y la redistribución no pueden asumirse.
- Dependencia de la pose inicial y de la acción previa para activar la reproducción de las secuencias de rating; un cambio en el entorno de evaluación o en la forma de las observaciones puede invalidar ese mecanismo.
- Las secuencias de rating son en bucle abierto y no responden a perturbaciones; la política neuronal solo se activa en combates distintos de los cinco de rating.
- La puntuación de rating es extremadamente sensible: el evaluador mueve las puntuaciones en pasos de 0,000006 cm, y las diferencias entre modelos de la comparativa están en el orden de 0,00001 cm, por lo que las mejoras declaradas pueden estar dentro del ruido de la evaluación.
- Procedencia compartida: las secuencias de rating se comparten con entradas de `DenRakEiw` y `jrubiosainz`, y el autor reconoce no saber qué entrada se publicó primero en el caso de "Tug Norris" frente a `rocm-2c9884b2`.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas, que no son aplicables a un modelo de control.
- El repositorio registra cero descargas y cero likes, y un tamaño de 0,0 GB en la información disponible, lo que conviene verificar antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `jrubiosainz/microduck-tug-rating-r25-2066e92b`: https://huggingface.co/jrubiosainz/microduck-tug-rating-r25-2066e92b
- Modelo base `DenRakEiw/microduck-git-pull-force-v16-169004`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
