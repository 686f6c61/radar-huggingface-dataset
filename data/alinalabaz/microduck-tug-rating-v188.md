# alinalabaz/microduck-tug-rating-v188

## Resumen

`alinalabaz/microduck-tug-rating-v188` es una política de control para robótica publicada en Hugging Face por el usuario alinalabaz, pensada exclusivamente como entrada para la competición Tug of War de la Microduck Arena, un espacio de simulación alojado en Hugging Face Spaces. No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card advierte de que su uso es solo en simulación ("Simulation only") y que no debe emplearse en hardware real.

La ficha corresponde a una actualización diaria de rating fechada el 28 de diciembre de 2026. El modelo es un remix que combina una red ya existente (la de su predecesor `tug-rating-v187`, idéntica "answer for answer") con cinco combates de rating regenerados a partir de los combates publicados por jrubiosainz, en concreto el remix de búsqueda `tug-r1235`. El resultado declarado es una puntuación de rating de 169,726415 cm, ligeramente por encima del predecesor (169,725670 cm) y del líder previo (169,726398 cm).

El repositorio tiene un tamaño de 0,0 GB, sin descargas ni likes en el momento de la consulta, y declara una cadena de modelos base de más de cien entradas que documenta su linaje de fusiones y fine-tuning. La relevancia es acotada: se trata de un artefacto de investigación iterativa dentro de un ranking de arena, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política para simulación; se menciona una "red" subyacente heredada de `tug-rating-v187`, sin detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se etiqueta como ONNX, sin variantes de cuantización declaradas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx` del repositorio) |

Otros metadatos del repositorio: pipeline declarado `robotics`, librería `microduck`, relación de modelo base `merge`, fecha de creación 2026-12-28T23:48:18Z y de actualización 2026-12-28T23:48:21Z.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: solo indica que existe una red subyacente idéntica a la de `tug-rating-v187` y que el entrenamiento consiste en un ajuste fino por refuerzo contra el campo de la competición de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/tug-cup7-tug14-search-own` (que a su vez es `DenRakEiw/songkran-duck-tug14` con la última capa reajustada por rumezhak).

La parte propia de esta versión es la regeneración de los cinco combates de rating del "seed 4", que ahora arrancan desde el remix de búsqueda `jrubiosainz/tug-r1235`. La ganancia declarada de la búsqueda local sobre esos combates de origen está en el rango de 0,00000 a 0,0005 cm. Cada combate proviene de los combates publicados por jrubiosainz y ha sido mejorado de forma iterativa por búsqueda local del autor y de DenRakEiw, partiendo cada uno de las grabaciones publicadas del otro. No se aportan datos sobre tokens de entrenamiento, composición del dataset ni técnicas de optimización más allá del RL mencionado.

## Capacidades

- Control de política para el modo Tug of War de la Microduck Arena (simulación).
- Participación en combates de "rating" (evaluación continua del ranking) y de "copa" (eliminatorias).
- Comportamiento en combate de copa equivalente, según la model card, al de `tug-rating-v187`, ya que la red subyacente es la misma.
- Capacidades multilingües: no aplica (no es un modelo de lenguaje).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible / no aplica.
- No disponible cualquier capacidad de control de robot real; explícitamente descartada por el autor.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: el modelo se sube al espacio de la competición para medir su rating frente al resto de políticas en condiciones reproducibles de simulación.
- Investigación sobre búsqueda local y remezclas de políticas: las ganancias declaradas (0,00000 a 0,0005 cm por combate) permiten estudiar cómo se propaga una mejora marginal a través de cadenas de remezcla.
- Reproducción de experimentos de RL iterativo: la cadena de cien modelos base documenta el linaje completo, útil para trazar qué pasos de entrenamiento producen cada mejora.
- Estudio de rankings con actualizaciones diarias: al publicar una versión al día, permite analizar la variación del rating y la estabilidad del líder a lo largo del tiempo.
- Evaluación de robustez en emparejamientos de copa: al compartir red con `tug-rating-v187`, sirve como control para aislar el efecto de cambiar los combates de rating sin cambiar la política.
- Benchmarking de infraestructura de inferencia ONNX: el formato ONNX y el tamaño de repositorio nulo permiten probar pipelines de carga y ejecución de políticas ligeras en el entorno `microduck`.

## Benchmarks y rendimiento

La model card publica únicamente métricas de rating del Tug of War (medida en centímetros), no benchmarks académicos.

| Metrica | microduck-tug-rating-v188 | microduck-tug-rating-v187 | jrubiosainz/tug-r1235 search remix |
|---|---|---|---|
| Rating (cm) | 169,726415 | 169,725670 | 169,726398 |
| Ganancia de busqueda local por combate | 0,00000 a 0,0005 cm | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican ni aparecen).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 0,0 GB y los pesos están en ONNX, sin detalle de tamaño ni precisión).
- GPU recomendadas: no disponible; al ser un artefacto de simulación para una arena, la ejecución real ocurre en la infraestructura del Space, no en hardware del usuario.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: librería `microduck` (declarada en el repo) y carga de pesos ONNX; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-rating-v188 | no disponible | no disponible | 169,726415 | no disponible | Hugging Face, 0 descargas |
| microduck-tug-rating-v187 | no disponible | no disponible | 169,725670 | no disponible | Hugging Face |
| jrubiosainz/tug-r1235 search remix | no disponible | no disponible | 169,726398 | no disponible | Hugging Face |
| rumezhak/tug-cup7-tug14-search-own | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card descarta explícitamente su uso como controlador de un robot real.
- Diferencia de rendimiento marginal: la mejora sobre `tug-rating-v187` es de 0,000745 cm y sobre `tug-r1235` de 0,000017 cm, dentro del orden de magnitud de la ganancia de búsqueda declarada, por lo que la significancia práctica no está demostrada.
- En combates de copa el modelo se comporta exactamente igual que `tug-rating-v187` (misma red subyacente), por lo que no aporta capacidad nueva en ese escenario.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso fuera de la arena.
- Repositorio con 0 descargas y 0 likes y tamaño 0,0 GB: no hay evidencia pública de validación independiente del rating declarado.
- Sesgos, riesgo de alucinación y limitaciones de idioma: no aplica o no disponible al no ser un modelo de lenguaje.
- Cadena de modelos base de más de cien entradas: la trazabilidad completa exige consultar las fichas de versiones anteriores, como indica el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v188
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base relevantes citados:
  - https://huggingface.co/jrubiosainz/microduck-tug-r1235-789a5dff
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Papers, blogs y demos adicionales: no disponibles.
