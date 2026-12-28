# alinalabaz/microduck-tug-rating-v134

## Resumen

`alinalabaz/microduck-tug-rating-v134` es una política de control entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulación de robótica publicado en Hugging Face Spaces por Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal de política que genera comandos de control para un robot simulado que debe ganar un pulso de tracción frente a otros agentes. Lo publica el usuario `alinalabaz` y se distribuye en formato ONNX bajo la librería `microduck`.

La relevancia de esta versión concreta, etiquetada como "rating v134", es que es un remix de una red ya evaluada en la arena: la model card indica explícitamente que la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v133`, y que el único cambio afecta a los "seed 4" de los combates de rating, que ahora parten de una versión de búsqueda de `jrubiosainz`. La puntuación declarada es de 169,639010 cm, frente a los 169,638730 cm de `tug-rating-v133` y los 169,639008 cm del líder previo. El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

Conviene subrayar que la propia model card advierte de que se trata de un modelo solo para simulación y que no es un controlador para un robot real. La información técnica disponible es muy escasa: no se publican parámetros, contexto, cuantizaciones ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política para simulación robótica, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe una red de política obtenida mediante aprendizaje por refuerzo. Según el texto, el linaje de la red subyacente proviene de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez es una versión de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`), y fue afinada contra el campo de la copa en siete ejecuciones sucesivas. La parte "de rating" de esta versión se apoya en combates de rating procedentes de repositorios de `jrubiosainz`, mejorados a su vez por búsquedas locales de `alinalabaz` y de `DenRakEiw`.

La etiqueta `base_model_relation: merge` y la lista de más de cien modelos base en la cabecera indican que se trata de un merge encadenado de linajes publicados. No se dispone de información sobre número de tokens, composición de dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas del tipo de decodificación especulativa o atención lineal, que no aplican a este tipo de política. La única mejora declarada de esta versión es el cambio de punto de partida de los combates del seed 4, con una ganancia de búsqueda reportada entre 0,00000 y 0,0004 cm.

## Capacidades

- Generación de comandos de control para el robot simulado de la Microduck Arena en la prueba de Tug of War.
- Política entrenada por refuerzo contra un campo de agentes de la copa (siete ejecuciones de afinado).
- Evaluación por rating: los combates de rating del seed 4 parten de una versión de búsqueda de `jrubiosainz`.
- Comportamiento idéntico a `tug-rating-v133` en los combates de copa, según la propia model card.
- No se reportan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes multi-paso.
- No se reportan capacidades multilingües; no aplica.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: subir el modelo al Space de la arena para enfrentarlo a otras políticas de Tug of War y obtener una puntuación de rating reproducible.
- Investigación en aprendizaje por refuerzo para robótica simulada: usar la política como punto de partida o como referencia de rendimiento (~169,639 cm) en experimentos de búsqueda local.
- Análisis de linajes de merge: estudiar cómo la cadena de merges y búsquedas locales de `jrubiosainz`, `DenRakEiw` y `alinalabaz` afecta a la puntuación final, dado que las ganancias reportadas son del orden de milésimas de centímetro.
- Reproducción de experimentos: comparar `tug-rating-v134` con `tug-rating-v133` para verificar la afirmación de que la red subyacente es idéntica y que solo cambian los combates del seed 4.
- Docencia y divulgación sobre políticas de control: ejemplo de pipeline de RL sobre un entorno simulado con despliegue en ONNX.
- Integración en benchmarks internos de simulación robótica: como línea base de Tug of War en pruebas de regresión de entornos de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la puntuación de rating de la arena:

| Modelo | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v134` | 169,639010 |
| `alinalabaz/microduck-tug-rating-v133` | 169,638730 |
| `jrubiosainz/microduck-tug-r853 search remix` | 169,639008 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y los pesos se distribuyen en ONNX, pero no se publica el número de parámetros ni el tamaño del fichero.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; al ser una política pequeña en ONNX, es probable que se ejecute en CPU, pero no se confirma en la información proporcionada.
- Opciones de despliegue: formato ONNX; la librería declarada es `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v134` | Política de control (ONNX) | 169,639010 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v133` | Política de control | 169,638730 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r853` (search remix) | Política de control | 169,639008 | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de control (base) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es solo para simulación y no es un controlador para un robot real.
- La red subyacente de `tug-rating-v134` es, según la propia card, idéntica a la de `tug-rating-v133`; solo cambian los combates del seed 4. La ganancia sobre el líder previo es de 0,000002 cm, lo que hace que la mejora pueda no ser estadísticamente significativa.
- No se publica licencia, por lo que no es posible confirmar si se permite el uso comercial.
- No se publican parámetros, arquitectura detallada ni datos de entrenamiento; la reproducibilidad es limitada.
- El Hub permite un máximo de 100 entradas `base_model`, por lo que la lista de linaje de la cabecera está truncada y los pasos anteriores deben consultarse en las cards de versiones previas.
- No hay información sobre sesgos, alucinación o limitaciones de idioma, que no aplican a una política de control.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v134
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base mencionada: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Base mencionada: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Base mencionada: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base mencionada: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Base mencionada: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17k-169006
