# alinalabaz/microduck-tug-rating-v141

## Resumen

`alinalabaz/microduck-tug-rating-v141` es una policy de simulación para la competición Tug of War de la Microduck Arena, un entorno de robótica simulada impulsado por la comunidad. Lo publica el usuario alinalabaz y se distribuye dentro del ecosistema `microduck` (librería `microduck`, pipeline `robotics`) en formato ONNX, con la finalidad de servir como controlador de un agente en dicha competición. No es un modelo de lenguaje: es una red neuronal de control que, dado el estado de la simulación, produce acciones motoras.

Su relevancia es acotada y muy específica del certamen: la model card lo declara explícitamente como "simulation only" y advierte de que no es un controlador para un robot real. Se trata de una entrada de rating del 28 de diciembre de 2026, construida como *remix* sobre los bouts publicados por jrubiosainz, cuya puntuación declarada es de 169,641448 cm en el benchmark interno de la arena (frente a 169,641203 cm de su versión anterior `tug-rating-v140` y 169,641447 cm del líder citado, `tug-r900 search remix`).

El peso técnico del artefacto está en la cadena de refinamiento: la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v140`, mientras que los cinco bouts de rating del seed 4 parten ahora de la búsqueda de jrubiosainz. El repositorio ocupa 0,0 GB en el Hub y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (policy de robótica basada en red neuronal; sin detalles de capas en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB |
| Relación con el modelo base | merge |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-28T12:00:44Z |
| Fecha de actualización | 2026-12-28T12:00:47Z |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: no se especifican número de capas, dimensión de las representaciones, tipo de bloque ni función de activación. Lo que sí se documenta es el proceso de construcción. La policy subyacente se obtuvo mediante aprendizaje por refuerzo (*fine-tuning* por RL) contra el campo de competición de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. La versión `v141` reutiliza exactamente la misma red que `tug-rating-v140`, es decir, no hay cambios en los pesos de la policy.

El cambio de `v141` respecto a `v140` reside en los bouts de rating: los cinco bouts del seed 4 arrancan ahora desde el *search remix* `jrubiosainz/microduck-tug-r900`, y cada uno ha sido mejorado de forma iterativa por la búsqueda local del autor y por la de DenRakEiw, partiendo cada uno de los registros publicados por el otro. La ganancia declarada de la búsqueda local sobre la fuente de cada bout se sitúa entre 0,00000 y 0,0004 cm. No se indica el número de tokens de entrenamiento (no aplica), la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones de control en el entorno simulado de Tug of War de la Microduck Arena.
- Participación en bouts de la competición (bouts de rating y bouts de copa), con comportamiento idéntico a `tug-rating-v140` en los bouts de copa.
- Puntuación estimada en el baremo interno de la arena: 169,641448 cm.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, *tool calling* ni agentes multi-paso.
- No se documenta soporte multilingüe ni modo de razonamiento (etiquetas think o similares).
- Integración con la librería `microduck` y consumo de pesos en formato ONNX.

## Casos de uso

- Participación en la Microduck Arena: el modelo se carga como policy en el espacio `pollen-robotics/microduck-arena` y compite en la modalidad Tug of War frente a otras policies del certamen, aprovechando su puntuación de 169,641448 cm y su procedencia de la línea `tug-r900`.
- Referencia de *baseline* para investigación en RL: sirve como punto de partida reproducible para comparar estrategias de búsqueda local sobre bouts existentes, dado que la model card documenta la cadena exacta de fuentes de cada bout y la ganancia obtenida (0,00000 a 0,0004 cm).
- Análisis de cadenas de *remix*: el repositorio enumera hasta 100 entradas `base_model`, lo que permite estudiar cómo evoluciona el rendimiento a lo largo de fusiones sucesivas de policies en la arena.
- Evaluación de formatos de exportación: al publicarse en ONNX dentro de la librería `microduck`, puede usarse para validar la inferencia de policies exportadas en entornos de simulación con distintos *runtimes* compatibles con ONNX.
- Reproducción de bouts concretos: la tabla de la model card asocia cada bout con su fuente, lo que facilita replicar resultados bout a bout en un entorno controlado de simulación.
- Experimentación educativa en robótica simulada: adecuado para demostrar el ciclo completo de entrenamiento por RL, *search* sobre policies y publicación en el Hub dentro de un entorno de competición acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es la puntuación interna de la arena:

| Métrica | Valor |
|---|---|
| Rating en la Microduck Arena (Tug of War) | 169,641448 cm |
| `alinalabaz/microduck-tug-rating-v140` (versión previa) | 169,641203 cm |
| `jrubiosainz/microduck-tug-r900 search remix` (líder citado al construir) | 169,641447 cm |
| Ganancia de la búsqueda local por bout | 0,00000 a 0,0004 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio se reporta como 0,0 GB, lo que sugiere un artefacto de muy pequeño tamaño, pero no se confirma el número de parámetros).
- GPU recomendadas: no disponibles.
- Ejecución en GPU de consumo: no confirmada; el formato ONNX y el tamaño reportado del repositorio apuntan a que la inferencia sería ligera, pero no hay datos que lo verifiquen.
- Opciones de despliegue: librería `microduck` (declarada en el campo `library_name`) con pesos ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de policy).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v141` | Policy de simulación (Tug of War) | ONNX | 169,641448 cm | No disponible | Hub, 0 descargas |
| `alinalabaz/microduck-tug-rating-v140` | Policy de simulación (Tug of War) | ONNX | 169,641203 cm | No disponible | Hub |
| `jrubiosainz/microduck-tug-r900 search remix` | Policy de simulación (Tug of War) | No disponible | 169,641447 cm | No disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Policy de simulación (base de la red) | No disponible | No disponible | No disponible | Hub |

Las diferencias de rating entre las tres primeras entradas son del orden de 0,000001 a 0,000245 cm, es decir, indistinguibles en la práctica según los propios datos de la model card. No hay información sobre parámetros, contexto ni licencia de ninguna de las alternativas.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es "simulation only" y de que **no es un controlador para un robot real**; no debe desplegarse en hardware físico.
- La licencia no está disponible, por lo que no puede asumirse permiso para uso comercial ni redistribución.
- La red subyacente es idéntica a la de `tug-rating-v140`; la mejora de `v141` procede únicamente de los bouts de rating, no de un cambio en la policy. En bouts de copa el comportamiento es el mismo.
- La ganancia reportada respecto a las fuentes de los bouts es mínima (0,00000 a 0,0004 cm) y el rating queda a 0,000001 cm del líder citado, dentro del ruido de la métrica; no debe interpretarse como una mejora sustancial de capacidad.
- El límite de 100 entradas `base_model` del Hub obliga a truncar la línea genealógica en esta tarjeta; los pasos anteriores solo aparecen en las tarjetas de entradas previas.
- No hay datos de sesgos, alucinación ni comportamiento fuera de distribución porque no es un modelo generativo de lenguaje; no obstante, no se documenta ningún análisis de robustez de la policy.
- El repositorio no registra descargas ni "likes", y el tamaño reportado es 0,0 GB, lo que puede indicar que los artefactos de pesos no están incluidos o son de tamaño despreciable; conviene verificar la presencia de archivos ONNX antes de intentar cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v141
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado como punto de partida de la búsqueda: https://huggingface.co/jrubiosainz/microduck-tug-r900-6dfd0998
- Modelo base de la policy (copa): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la policy (copa, ROCm): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base de la policy (copa, ROCm, variante): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base (songkran): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada previa del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v140
