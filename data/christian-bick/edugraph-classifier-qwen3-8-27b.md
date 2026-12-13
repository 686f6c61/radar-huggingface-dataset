# christian-bick/EduGraph-Classifier-Qwen3.8-27B

## Resumen

EduGraph-Classifier-Qwen3.8-27B es un adaptador de clasificación multimodal publicado por christian-bick que convierte el backbone Qwen3.8-27B en un clasificador multi-etiqueta de ejercicios de matemáticas de educación K-12 (estándares CCSS, en inglés). Dada una única imagen de un enunciado o de una solución trabajada, el modelo devuelve tres listas de etiquetas pertenecientes a la ontología EduGraph: áreas (qué matemáticas aparecen), ámbitos (restricciones y representaciones) y habilidades (qué se le pide al estudiante). No es un modelo de generación de texto libre, sino un cabezal de clasificación de 1.340 salidas acoplado a un adaptador LoRA de lenguaje sobre el backbone.

El interés técnico está en el enfoque: en lugar de hacer prompting zero-shot sobre el LLM, el autor entrena un adaptador PEFT (LoRA/QLoRA) más un cabezal multi-etiqueta que se aplica sobre la representación del último token del prompt, con una política de salida y un catálogo de "lentes" (familias de etiquetas opcionales) que definen qué se evalúa en cada imagen. El modelo base se carga en NF4, lo que permite ejecutar un backbone de 27B en una GPU de 48 GB.

La relevancia es acotada pero clara: sirve como línea base reproducible para etiquetado automático de ejercicios matemáticos en inglés dentro de un pipeline educativo, con métricas de validación publicadas (84,65% de coincidencia exacta con las anotaciones evaluadas y micro-F1 de 98,82% sobre las etiquetas evaluadas). El repositorio es pequeño (0,3 GB) porque solo contiene el adaptador y el cabezal, no los pesos del backbone.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3.8-27B) con cabezal de clasificación multi-etiqueta de 1.340 salidas sobre el último token del prompt |
| Parámetros totales | No disponible para el adaptador; el backbone es Qwen3.8-27B |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Backbone cargado en NF4 (QLoRA); pesos del adaptador en safetensors; requisito de GPU con soporte BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + cabezal); backbone descargado por separado desde Qwen/Qwen3.8-27B en revisión fijada |

## Arquitectura y entrenamiento

El modelo combina un backbone vision-language Qwen3.8-27B (pesos fijados en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` y cargados en NF4) con un adaptador LoRA de lenguaje y un cabezal de clasificación de 1.340 salidas. El cabezal se aplica sobre la representación del último token del prompt, y el objetivo de entrenamiento usa las mismas familias de anotación que la evaluación. La inferencia requiere el predictor `edugraph-classify` (repositorio GitHub con revisión fijada `9a6da76b8705ab3495e4d63ebebf30b00af716b9`), que verifica el procesador, el prompt, la política de salida y el catálogo de lentes; una llamada genérica de generación de texto solo con el adaptador omite el cabezal de clasificación.

El entrenamiento usó las 6.002 imágenes de entrenamiento de EduGraph Exercises v0.40.0-01 (revisión `745936e690348c90dc1880035b1ab0cf18064bdc`) con la ontología EduGraph v0.40.0. El conjunto de validación contiene 681 imágenes de preguntas y 681 de soluciones trabajadas. No se detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de una imagen de ejercicio matemático en tres listas: áreas, ámbitos y habilidades de la ontología EduGraph.
- Reconocimiento de contenido matemático en imágenes de enunciados y de soluciones trabajadas (visión + lenguaje).
- Salida estructurada con umbral fijo de 0,5: el predictor devuelve todas las etiquetas con puntuación igual o superior a ese umbral.
- Manejo de "lentes": familias de etiquetas opcionales (por ejemplo, rango numérico) que se evalúan solo si la imagen tiene una etiqueta de referencia en esa familia.
- Cobertura declarada de bandas K-6, grados 7-8 y high school dentro del corpus CCSS.
- No soporta, según la información disponible, generación de texto libre, tool calling, razonamiento multi-paso ni agentes; es un clasificador, no un asistente.

## Casos de uso

- Etiquetado automático de bancos de ejercicios: procesar lotes de imágenes de problemas matemáticos en inglés y asignar áreas, ámbitos y habilidades para indexar un repositorio educativo y habilitar búsqueda por concepto.
- Construcción de grafos de conocimiento curriculares: usar las etiquetas de la ontología EduGraph para enlazar ejercicios con nodos de un grafo de prerrequisitos y generar rutas de aprendizaje.
- Control de calidad de contenido editorial: clasificar ejercicios nuevos y comparar las etiquetas predichas con las anotadas por el equipo editorial para detectar discrepancias en la asignación de habilidades.
- Filtrado y enriquecimiento de datasets de investigación educativa: etiquetar corpus de problemas CCSS para estudios de dificultad, cobertura curricular o análisis de sesgos en materiales.
- Línea base reproducible para investigación en clasificación multimodal educativa: el repositorio fija revisiones de dataset, ontología, backbone y código, lo que permite replicar la validación de 1.362 imágenes.
- Preetiquetado asistido para anotadores humanos: generar una primera propuesta de etiquetas sobre una imagen y que el anotador la revise, reduciendo el tiempo de anotación manual (con revisión obligatoria por la tasa de etiquetas extra en familias no evaluadas).

## Benchmarks y rendimiento

Evaluación sobre el split oficial de validación completo (1.362 imágenes: 681 preguntas y 681 soluciones), con las reglas de evaluación "lens-aware" del dataset. El mismo split se usó para selección de modelo; no existe test split separado.

| Comparación con las anotaciones de validación | Conjuntos exactos | Micro precisión | Micro recall | Micro-F1 |
|---|---:|---:|---:|---:|
| Etiquetas evaluadas por el dataset | 1.153 / 1.362 | 99,22% | 98,42% | 98,82% |
| Todas las predicciones crudas frente a las mismas anotaciones parciales | 0 / 1.362 | 41,81% | 98,42% | 58,69% |

| Métrica adicional | Valor |
|---|---|
| Macro-F1 | 95,42% |
| Preguntas con coincidencia exacta | 566 / 681 |
| Soluciones con coincidencia exacta | 587 / 681 |
| Salidas estructuralmente válidas | 100% |
| Exact sets, banda K-6 | 720 / 878 |
| Exact sets, grados 7-8 | 141 / 162 |
| Exact sets, high school | 276 / 304 |

La diferencia entre la primera y la segunda fila es clave: en inferencia no hay etiquetas de referencia, y el predictor emite todas las salidas con puntuación ≥ 0,5, incluidas las de familias no evaluadas para esa imagen (mediana de ocho etiquetas extra por imagen). El 84,65% de coincidencia exacta no describe la concordancia exacta de la lista completa devuelta.

## Requisitos de hardware

- GPU CUDA visible con soporte BF16; la ejecución de referencia usó una NVIDIA A40 de 48 GB.
- El backbone se carga en NF4, lo que reduce el peso del modelo de 27B pero exige reservar espacio en disco local para los pesos completos del backbone además del adaptador.
- Entorno de referencia: Linux, Python 3.12 y `uv` con el grupo de dependencias `training` (`uv sync --locked --group training --python 3.12`).
- Despliegue mediante el predictor `edugraph-classify` (`edugraph-classify multilabel predict --model-directory ... --image ...`); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El modelo es un adaptador especializado de clasificación educativa y no existe en la documentación una tabla frente a otros clasificadores de ejercicios matemáticos o frente al backbone Qwen3.8-27B sin adaptar.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduGraph-Classifier-Qwen3.8-27B | Adaptador LoRA + cabezal de clasificación | No disponible (backbone 27B) | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluado solo sobre ejercicios sintéticos CCSS en inglés; el rendimiento en fotografías de aula, escritura a mano, hojas de ejercicios completas u otros currículos es desconocido.
- El vocabulario tiene 1.340 etiquetas, pero las anotaciones de entrenamiento contienen 722 etiquetas positivas distintas y las de validación 510; algunas etiquetas no tienen evidencia de reconocimiento aprendido.
- Los rangos numéricos y las combinaciones de etiquetas de fracciones siguen siendo difíciles según la model card.
- En inferencia no hay etiquetas de referencia: todas las predicciones con puntuación ≥ 0,5 se devuelven, incluidas etiquetas de familias no evaluadas (mediana de ocho por imagen), que pueden ser irrelevantes o erróneas.
- La puntuación de 84,65% corresponde a validación usada también para selección de modelo; no hay test independiente y puede estar optimista.
- Pequeñas diferencias de hardware o software pueden mover puntuaciones a través del umbral de 0,5.
- Una llamada genérica de generación de texto con solo el adaptador omite el cabezal de clasificación y produce resultados no válidos para esta tarea.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del backbone Qwen3.8-27B.
- El modelo no genera texto, no razona de forma multi-paso ni soporta tool calling; usarlo fuera de la clasificación de imágenes es un error de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christian-bick/EduGraph-Classifier-Qwen3.8-27B
- Backbone Qwen3.8-27B (revisión fijada): https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Dataset EduGraph Exercises v0.40.0-01: https://huggingface.co/datasets/christian-bick/edugraph-exercises/tree/745936e690348c90dc1880035b1ab0cf18064bdc
- Ontología EduGraph v0.40.0: https://github.com/christian-bick/edugraph-ontology/releases/tag/v0.40.0
- Repositorio del predictor: https://github.com/christian-bick/edugraph-classify
- Sitio de EduGraph: https://www.edugraph.io
