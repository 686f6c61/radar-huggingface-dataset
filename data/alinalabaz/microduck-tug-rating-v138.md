# alinalabaz/microduck-tug-rating-v138

## Resumen

`alinalabaz/microduck-tug-rating-v138` es una política para el reto Tug of War del Microduck Arena, un espacio de simulación gestionado por Pollen Robotics en Hugging Face. Lo publica el usuario alinalabaz y se distribuye en formato ONNX bajo la librería `microduck`, con pipeline `robotics`. El autor advierte de forma explícita en la model card que es un modelo de simulación y que no constituye un controlador para un robot real.

Se trata de una actualización diaria de rating (del 2026-12-28) construida como remezcla: los cinco combates de rating del seed 4 parten del modelo `jrubiosainz/microduck-tug-r886 search remix`, que era el líder en el momento de la construcción. La red subyacente es, respuesta por respuesta, la de `tug-rating-v137`, de modo que en un combate de copa este archivo se comporta exactamente igual que aquel. La puntuación de rating publicada es de 169,639450 cm, frente a 169,639266 de `tug-rating-v137` y 169,639447 del remix de jrubiosainz.

El modelo combina pesos de numerosos repositorios previos de la misma competición (de autores como jrubiosainz, DenRakEiw y rumezhak), listados en la cabecera como `base_model` con relación `merge`. Es relevante únicamente dentro del ecosistema Microduck Arena: no es un LLM generalista ni tiene aplicaciones fuera de esa simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe capas ni topología; se menciona una "red" y una "última capa" reajustada en el modelo antecesor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (únicamente formato ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB |
| Tipo de tarea | política para competición simulada (Microduck Arena, Tug of War) |
| Relación con modelos base | merge |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red: la model card no indica número de capas, parámetros ni tipo de modelo. Sí describe el proceso de construcción: es una remezcla en la que los cinco combates de rating del seed 4 comienzan a partir de `jrubiosainz/microduck-tug-r886 search remix`, y la red subyacente coincide respuesta por respuesta con la de `tug-rating-v137`. El autor señala que los combates provienen de combates publicados por jrubiosainz y que han sido mejorados por turnos mediante su búsqueda local y la de DenRakEiw, cada uno partiendo de los registros publicados del otro; la ganancia de la búsqueda propia se sitúa entre 0,00000 y 0,0004 cm.

Para los combates de copa, la model card indica que la red se ajustó mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. No se especifican datos de entrenamiento, volumen de episodios ni metodología de RL más allá de esta descripción. La puntuación de rating publicada es dimensional (en centímetros), lo que sugiere una métrica de distancia del reto, aunque su definición exacta no se documenta.

## Capacidades

- Generación de acciones de control para el escenario Tug of War del Microduck Arena en entorno simulado.
- Participación en combates de rating y de copa dentro del espacio Microduck Arena.
- Comportamiento equivalente al de `tug-rating-v137` en combates de copa (misma red, respuesta por respuesta).
- Compatibilidad con el formato ONNX y la librería `microduck`.
- No dispone de capacidad de generación de texto, razón por la cual no se documentan capacidades de lenguaje, tool calling, agentes ni multilingüismo.
- No soporta vision, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Participación en combates del Microduck Arena: el modelo se carga como entrada de política en el espacio `pollen-robotics/microduck-arena` para competir en la modalidad Tug of War con un rating de 169,639450 cm.
- Reproducción de resultados de `tug-rating-v137`: al compartir la misma red respuesta por respuesta, sirve para replicar exactamente el comportamiento de `tug-rating-v137` en combates de copa.
- Comparación de políticas en el leaderboard: permite contrastar el rating obtenido (169,639450 cm) frente a `tug-rating-v137` (169,639266 cm) y al remix de jrubiosainz (169,639447 cm).
- Punto de partida para búsqueda local: los registros de este modelo pueden usarse como semilla para búsquedas locales posteriores, como han hecho los autores con los combates de jrubiosainz y DenRakEiw.
- Evaluación de estrategias de remezcla: sirve para estudiar cómo la combinación de pesos de modelos previos y el ajuste por RL en siete ejecuciones afecta a la métrica de la competición.
- Repositorio de linaje para experimentos en la competición: al listar los modelos base en la cabecera (hasta el límite de 100 entradas del Hub), documenta la cadena de procedencia para reproducir experimentos dentro del ecosistema Microduck.
- Integración en pipelines de inferencia ONNX: al distribuirse en ONNX con la librería `microduck`, puede ejecutarse en entornos de simulación compatibles con ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La única métrica reportada es el rating de la competición:

| Modelo | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v138` | 169,639450 |
| `alinalabaz/microduck-tug-rating-v137` | 169,639266 |
| `jrubiosainz/microduck-tug-r886 search remix` | 169,639447 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, pero no se documenta el tamaño real de los pesos ni las necesidades de memoria de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: formato ONNX con librería `microduck`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v138` | Política ONNX para Tug of War | 169,639450 | no disponible | Hub de Hugging Face |
| `alinalabaz/microduck-tug-rating-v137` | Política ONNX para Tug of War | 169,639266 | no disponible | Hub de Hugging Face |
| `jrubiosainz/microduck-tug-r886 search remix` | Política para Tug of War | 169,639447 | no disponible | Hub de Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política para Tug of War | no disponible | no disponible | Hub de Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política para Tug of War | no disponible | no disponible | Hub de Hugging Face |

Las diferencias de rating entre los tres primeros son de décimas de milímetro (0,000183 cm frente a `v137` y 0,000003 cm frente al remix de `r886`), por lo que la ventaja de `v138` es marginal según los propios datos publicados.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es solo de simulación y no es un controlador para un robot real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no hay información sobre el dominio cultural o lingüístico de los datos de entrenamiento.
- No se documentan arquitectura, número de parámetros ni datos de entrenamiento, lo que impide auditar el modelo.
- El comportamiento en combates de copa es idéntico a `tug-rating-v137`, por lo que no aporta mejora en esa modalidad.
- La mejora de rating respecto a `tug-rating-v137` es de 0,000184 cm, un margen mínimo.
- La lista de `base_model` está limitada a 100 entradas en el Hub; los pasos anteriores de la cadena están en las model cards de las entradas previas del autor.
- La model card aparece truncada en la información proporcionada (se corta en la frase sobre `tug-rating-v7`), por lo que pueden faltar detalles de entrenamiento.
- Riesgo de alucinación: no aplica; es una política de control numérico sin generación de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v138
- Microduck Arena (espacio de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `jrubiosainz/microduck-tug-r886 search remix`: https://huggingface.co/jrubiosainz/microduck-tug-r886 (referencia citada en la model card; no se proporciona URL completa)
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `alinalabaz/microduck-tug-rating-v137`: https://huggingface.co/alinalabaz/microduck-tug-rating-v137 (referencia citada; URL inferida)
- Búsqueda web proporcionada: solo se encontró una publicación de LinkedIn sin relación con el modelo (https://www.linkedin.com/posts/sidsubramanian_onefanniemae-commonpurpose-onward-activity-7231819743937110016-E7pB), sin relevancia técnica.
