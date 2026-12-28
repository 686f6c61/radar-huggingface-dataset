# alinalabaz/microduck-tug-rating-v91

## Resumen

`microduck-tug-rating-v91` es una política de control para robótica publicada en Hugging Face por el usuario `alinalabaz`. Se trata de un único fichero ONNX que mapea 61 observaciones de entrada a 14 acciones de salida, diseñado para participar en la prueba de "Tug of War" del Microduck Arena, un entorno de simulación de robótica. No es un modelo de lenguaje: no genera texto, no razona y no puede controlar un robot físico, según advierte explícitamente la propia model card.

El modelo es un remix de una larga cadena de políticas anteriores de otros usuarios (`jrubiosainz`, `DenRakEiw`, `rumezhak`), combinando dos mecanismos distintos: cinco "cintas" de acciones en bucle abierto para los combates de clasificación (*rating bouts*) y una red neuronal sintonizada por refuerzo para el resto de combates de copa. El autor informa de una puntuación de 169,085332 cm en la prueba, frente a 169,076117 cm de su versión previa `tug-rating-v90` y 169,085329 cm de `tug-r542 search remix`.

Su relevancia es limitada y acotada al ecosistema Microduck: sirve como caso de estudio de competición iterativa de políticas ligeras en ONNX, pero no es un modelo utilizable fuera de ese entorno ni dispone de documentación técnica estándar (parámetros, arquitectura, licencia o idiomas no están publicados).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal ONNX de 4 capas (fine-tuned por RL); la model card no detalla capas, dimensiones ni activaciones |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 61 observaciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

La model card describe una política de dos modos. Para los cinco combates de clasificación, el modelo reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto, indexada por la acción que emitió un paso antes. Para cualquier otro combate (incluidos todos los de copa), actúa una red neuronal de cuatro capas fine-tuneada por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de la política de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada.

El autor indica que el ajuste movió las cuatro capas ligeramente (ningún peso varió más de 0,09) y que el normalizador de observaciones no se modificó. La red subyacente es, respuesta por respuesta, la de `tug-rating-v90`. La model card no proporciona número de tokens, composición de datos de entrenamiento ni detalles de la función de recompensa o del algoritmo de RL empleado.

## Capacidades

- Control de una política en simulación de robótica para la tarea "Tug of War" del Microduck Arena.
- Mapeo de 61 observaciones a 14 acciones en un único fichero ONNX.
- Reconocimiento de poses iniciales de combate de clasificación y reproducción de cintas de acciones en bucle abierto.
- Ejecución de la red de política fine-tuneada en combates de copa con semillas aleatorias.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento.
- No está destinado a controlar un robot real.

## Casos de uso

- Competición en el Microduck Arena: el modelo se publica explícitamente como entrada para la prueba "Tug of War" del espacio `pollen-robotics/microduck-arena` y se despliega en un entorno de simulación, nunca en hardware.
- Estudio de políticas en bucle abierto frente a políticas aprendidas: permite analizar en un solo artefacto cómo conviven cinco cintas de acciones fijas (clasificación) con una red RL (copa), y comparar su comportamiento según el tipo de combate.
- Iteración de remixes sobre cadenas de políticas: sirve como eslabón documentado en la cadena `songkran-duck-tug14` -> `tug-cup7-tug14-search-own` -> `tug-rating-v91`, útil para reproducir cómo se transmite la mejora entre autores.
- Reproducción de resultados del ranking: el autor publica la puntuación (169,085332 cm) y las fuentes de cada combate de clasificación, lo que permite verificar la tasa reportada frente a `tug-rating-v90` y `tug-r542 search remix`.
- Evaluación de inferencia ONNX en entornos ligeros: un único fichero ONNX con entradas y salidas pequeñas (61 -> 14) es un caso de prueba adecuado para pipelines de inferencia mínimos, empaquetado o despliegue en el propio espacio de evaluación.
- Análisis de robustez ante semillas secretas: al no activarse ninguna cinta en los combates de copa, el modelo sirve para estudiar el comportamiento de la red fine-tuneada cuando no puede recurrir a memorización por pose inicial.

## Benchmarks y rendimiento

| Métrica | microduck-tug-rating-v91 | microduck-tug-rating-v90 | microduck-tug-r542 search remix |
|---|---|---|---|
| Puntuación de clasificación | 169,085332 cm | 169,076117 cm | 169,085329 cm |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son las puntuaciones de la competición Microduck Arena reportadas por el autor en la model card; no son comparables con benchmarks de lenguajes o de modelos de propósito general.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,0 GB, de modo que el fichero ONNX es de tamaño reducido, pero no se publica cifra exacta ni requisito de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible de forma explícita; dada la naturaleza ONNX y el tamaño de la entrada/salida (61 -> 14), el modelo es desplegable en CPU o GPU de consumo, pero esto no está confirmado por el autor.
- Opciones de despliegue: runtime de ONNX (librería `microduck` declarada como `library_name` en los metadatos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada -> salida | Puntuación reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v91 | Política ONNX + cintas | 61 -> 14 | 169,085332 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r542 search remix | Política Microduck | no disponible | 169,085329 cm | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v90 | Política ONNX + cintas | no disponible | 169,076117 cm | no disponible | Hugging Face (referenciado en la model card) |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política Microduck (base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables fuera del ecosistema Microduck en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe emplearse en robots físicos.
- Licencia no disponible: no se publica licencia, por lo que el uso comercial queda sin autorización explícita.
- Repositorio vacío según metadatos: tamaño del repo de 0,0 GB, 0 descargas y 0 likes; no se puede confirmar la integridad ni la disponibilidad efectiva de los pesos.
- Idiomas, sesgos y alucinación no aplican como modelo de lenguaje, pero tampoco hay documentación sobre sesgos de la política ni sobre el dominio de generalización más allá del campo de combates evaluado.
- Dependencia de cadenas de remix ajenas: el rendimiento en combates de copa hereda la habilidad de tracción de `DenRakEiw` y `rumezhak`, y la red es, respuesta por respuesta, la de `tug-rating-v90`, con una ganancia propia acotada (0,00000 a 0,0046 cm en las cintas).
- Falta de especificaciones: no se publican número de parámetros, detalle de capas, cuantizaciones, contexto ni hiperparámetros de entrenamiento, lo que impide reproducir el ajuste desde la model card.
- Los combates de copa emplean semillas aleatorias secretas, por lo que el comportamiento real no se corresponde con las cintas de clasificación y no puede validarse de antemano.
- Cifras de rendimiento autoinformadas por el autor y sin verificación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v91
- Microduck Arena (espacio de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política de la que deriva la anterior: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Remix de referencia citado: `jrubiosainz/microduck-tug-r542 search remix`
- Versión previa del mismo autor: `tug-rating-v90`
