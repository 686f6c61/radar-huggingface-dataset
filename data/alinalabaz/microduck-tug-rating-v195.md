# alinalabaz/microduck-tug-rating-v195

## Resumen

`alinalabaz/microduck-tug-rating-v195` es una política de control para robótica simulada, publicada por alinalabaz dentro del ecosistema Microduck y destinada a la competición Tug of War de la Microduck Arena (un Space de Hugging Face de Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot real: el autor lo declara explícitamente como "simulation only". La etiqueta de pipeline es `robotics` y la librería asociada es `microduck`, con pesos en formato ONNX.

El modelo se presenta como una actualización diaria de la rating de su propia serie (`tug-rating-v194` es la versión inmediatamente anterior). El autor describe un linaje de fusiones sobre decenas de políticas `microduck-tug-*` de otros usuarios (principalmente `jrubiosainz`, además de `rumezhak` y `DenRakEiw`), refinadas mediante búsqueda local y aprendizaje por refuerzo de forma iterativa y acumulativa entre participantes. Es relevante ahora porque documenta un método de mejora cooperativa entre agentes de una comunidad de robótica simulada, con ganancias medidas muy pequeñas (del orden de 0,0006 cm) sobre los referentes publicados.

El rendimiento declarado es una rating de 169,727429 cm, frente a 169,727101 cm de la versión anterior del propio autor y 169,727412 cm del líder al construirse (`jrubiosainz/tug-r1278 search remix`). La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v194`, por lo que en un combate de copa el comportamiento es el mismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; pesos en ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Librería | microduck |
| Modelo base | múltiples políticas `microduck-tug-*` fusionadas (relación `merge`) |
| Tarea | Tug of War (Microduck Arena) |
| Rating declarada | 169,727429 cm |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red: no indica número de capas, tipo de transformador, dimensiones ni datos de entrenamiento en el sentido habitual (tokens, dataset, RLHF/DPO). Lo que sí describe es el procedimiento de construcción: el autor fine-tunea la red mediante aprendizaje por refuerzo contra el campo de rivales de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es una versión de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak.

Las cinco *rating bouts* (combates de rating) parten de combates publicados por `jrubiosainz` y se han mejorado sucesivamente por búsqueda local del propio autor y de `DenRakEiw`, cada uno partiendo de las grabaciones publicadas por el otro. Las ganancias declaradas de la búsqueda van de 0,00000 a 0,0006 cm. El campo `base_model` del repositorio contiene más de 100 entradas (el límite de Hugging Face) con relación `merge`; el autor indica que la lista mantiene el linaje de la red, los repositorios nombrados en la card y los pasos más recientes de la cadena de combates, y que los pasos anteriores figuran en las cards de sus entradas previas.

## Capacidades

- Control de una política de agente en el entorno simulado Tug of War de la Microduck Arena.
- Combates de copa: el comportamiento es idéntico al de `tug-rating-v194`, ya que la red subyacente es la misma respuesta por respuesta.
- Combates de rating: las cinco rating bouts parten de las de `jrubiosainz`, con ganancias declaradas de hasta 0,0006 cm.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.
- No es un controlador para un robot físico: uso limitado a simulación.

## Casos de uso

- Evaluación comparativa en Microduck Arena: subir el modelo al Space de la arena para disputar combates de copa contra otras políticas `microduck-tug-*` y medir la rating en centímetros.
- Referencia de línea base para búsqueda de políticas: al declarar rating 169,727429 cm y documentar la ganancia de su búsqueda local (0,00000-0,0006 cm), sirve como punto de partida reproducible para quien quiera refinar una política sobre `tug-r1278`.
- Estudio de fusiones de políticas: el repositorio es un caso documentado de fusión iterativa entre varios autores (`jrubiosainz`, `rumezhak`, `DenRakEiw`, `alinalabaz`) con herencia de linaje registrada en el campo `base_model`.
- Investigación sobre RL aplicado a control: los siete ciclos de fine-tuning por refuerzo contra el campo de la copa documentan un procedimiento de entrenamiento iterativo aunque los hiperparámetros no se publican.
- Reproducción de experimentos de búsqueda local: las grabaciones de los combates de los que parte permiten comparar el efecto de la búsqueda del autor frente a las publicaciones de los otros participantes.
- Integración en pipelines ONNX: al distribuirse en formato ONNX, la política puede cargarse en entornos de inferencia compatibles con ONNX Runtime para optimizar la ejecución de los combates.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las ratings declaradas en la model card:

| Modelo | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v195` | 169,727429 |
| `jrubiosainz/tug-r1278 search remix` | 169,727412 |
| `alinalabaz/microduck-tug-rating-v194` | 169,727101 |

No se dispone de MMLU, HumanEval, GSM8K ni de ninguna otra métrica estándar, dada la naturaleza del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto muy pequeño, pero no se publica el recuento de parámetros).
- GPU recomendadas: no disponibles; al tratarse de un entorno simulado de robótica en el Space de la arena, el requisito real es el que imponga esa simulación, no datos de la card.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime como formato de pesos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Relación | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v195` | 169,727429 | remix de `tug-rating-v194` | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v194` | 169,727101 | versión anterior | no disponible | Hugging Face |
| `jrubiosainz/tug-r1278 search remix` | 169,727412 | líder al construirse el modelo | no disponible | Hugging Face |

No se dispone de más atributos comparables (parámetros, contexto, licencia) de estas alternativas.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Ganancia marginal: las mejoras declaradas sobre el líder y sobre la versión anterior son de 0,000017 cm y 0,000328 cm respectivamente; la rating de la v195 supera a la de `jrubiosainz/tug-r1278 search remix` en 0,000017 cm.
- Red idéntica a la anterior: en combates de copa se comporta exactamente igual que `tug-rating-v194`, por lo que la actualización no cambia el juego.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no disponibles: no aplica a una política de control, pero no hay información declarada.
- Sin cifras de descargas ni likes: el repositorio se creó el 2026-12-29 y no cuenta con tracción ni validación de la comunidad.
- Linaje incompleto en el campo `base_model`: al alcanzar el límite de 100 entradas de Hugging Face, la lista omite pasos antiguos de la cadena de fusiones, remitidos a las cards de entradas anteriores del autor.
- Detalles de entrenamiento ausentes: no se publican hiperparámetros, arquitectura de la red ni volumen de datos de los ciclos de RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v195
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Cadena de modelos `jrubiosainz/microduck-tug-r*`: https://huggingface.co/jrubiosainz?search=microduck-tug
