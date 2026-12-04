# dataglif/job-posting-section-segmenter-large

## Resumen

Dataglif Job Posting Segmenter Large es un modelo de segmentación de texto especializado en ofertas de empleo en inglés. Dado el texto completo de una oferta, devuelve las secciones que la componen en orden de lectura, cada una con su etiqueta semántica, el texto original y los offsets de inicio y fin. Lo desarrolla dataglif, un proyecto que publica el modelo junto con una librería propia de predicción (`dataglif-job-sections`).

El modelo es un fine-tuning de answerdotai/ModernBERT-large, un transformer encoder de 395,8 millones de parámetros con arquitectura ModernBERT, adaptado a la tarea de token-classification para delimitar secciones. Emplea seis etiquetas: CONTEXT, RESPONSIBILITIES, CANDIDATE_REQUIREMENTS, JOB_DETAILS_AND_OFFER, HIRING_PROCESS_AND_NOTICES y NON_JOB_ARTIFACT. Está entrenado y evaluado exclusivamente en inglés.

Su relevancia práctica está en el procesamiento estructurado de ofertas de empleo a escala: portales, agregadores y pipelines de datos pueden convertir texto libre en secciones etiquetadas y con offsets verificables, lo que facilita la extracción posterior de requisitos, responsabilidades o condiciones laborales sin depender de heurísticas frágiles. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, base answerdotai/ModernBERT-large) |
| Parametros totales | 395.844.621 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; pesos safetensors en el repositorio (aprox. 1,58 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | token-classification / segmentacion de secciones |
| Libreria | dataglif-job-sections (v1.0.0) |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer, y se ajusta mediante fine-tuning supervisado para la tarea de token-classification orientada a delimitar secciones de una oferta de empleo. La salida no es una clasificación por token aislado, sino una agrupación de tokens consecutivos en secciones con etiqueta, offsets de inicio y fin y texto original, de modo que se garantiza la identidad `posting[start:end] == section["text"]`. Los offsets se cuentan en puntos de código Unicode, empiezan en cero y excluyen la posición final.

El conjunto de evaluación se construyó con tres anotadores que etiquetaron de forma independiente 500 ofertas de empleo; para cada oferta aprobada, un anotador reconcilió las tres versiones y otro revisó el resultado, y se puntuaron 453 ofertas en inglés. La model card no detalla el volumen ni la composición del conjunto de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no procede en un encoder de clasificación). Como innovación destacable, la librería incorpora lógica de predicción consciente de secciones y un control explícito de dispositivo (CUDA por defecto si está disponible, CPU en caso contrario, con opción `device="cpu"` y ejecución offline mediante `model_dir`).

## Capacidades

- Segmentación de ofertas de empleo en inglés en seis categorías semánticas: CONTEXT, RESPONSIBILITIES, CANDIDATE_REQUIREMENTS, JOB_DETAILS_AND_OFFER, HIRING_PROCESS_AND_NOTICES y NON_JOB_ARTIFACT.
- Devolución de secciones en orden de lectura, con etiqueta, texto original y offsets de inicio y fin verificables.
- Preservación de los saltos de línea originales del texto de entrada.
- Delimitación de fronteras que no corta palabras alfabéticas (0 fronteras dentro de palabras alfabéticas en la evaluación).
- Ejecución en GPU CUDA o CPU, con reutilización del modelo cargado entre llamadas dentro del mismo proceso.
- Ejecución offline a partir de un directorio de release descargado.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni generación de texto; su alcance es exclusivamente la segmentación etiquetada.

## Casos de uso

- Estructuración de ofertas en portales de empleo: el modelo convierte el texto libre de una oferta en secciones etiquetadas, lo que permite renderizar cada bloque (requisitos, responsabilidades, condiciones) con un tratamiento visual y de indexación distinto.
- Extracción de requisitos para motores de matching: al aislar CANDIDATE_REQUIREMENTS con offsets exactos, un pipeline posterior puede aplicar NER o reglas sobre ese fragmento concreto para extraer años de experiencia, titulaciones o tecnologías.
- Normalización de datos para agregadores y marketplaces: secciones etiquetadas y offsets verificables facilitan la deduplicación, la comparación entre ofertas y la construcción de datasets estructurados a partir de fuentes heterogéneas.
- Análisis del mercado laboral: agregar las secciones RESPONSIBILITIES y JOB_DETAILS_AND_OFFER a escala permite estudiar la evolución de tareas, salarios, beneficios y condiciones por sector o geografía.
- Limpieza de ruido de scraping: la etiqueta NON_JOB_ARTIFACT identifica navegación de sitio, campos vacíos y residuos de página, lo que permite descartarlos antes de almacenar o analizar la oferta.
- Cumplimiento y avisos de contratación: la etiqueta HIRING_PROCESS_AND_NOTICES aísla el proceso de selección, adaptaciones y avisos legales, útil para auditorías de accesibilidad o de igualdad de oportunidades.
- Extracción de condiciones laborales para comparadores de empleo: la sección JOB_DETAILS_AND_OFFER concentra salario, horario y ubicación, lo que simplifica su extracción y presentación comparada.

## Benchmarks y rendimiento

Evaluación sobre 453 ofertas de empleo en inglés aprobadas, con anotación triple y revisión posterior:

| Metrica | Resultado |
|---|---:|
| Exact-span F1 | 77,01 % |
| Labeled character-overlap F1 | 94,59 % |
| Fronteras dentro de palabras alfabeticas | 0 |

F1 por etiqueta (gold exact-span):

| Etiqueta | F1 exact-span |
|---|---:|
| CONTEXT | 66,75 % |
| RESPONSIBILITIES | 76,55 % |
| CANDIDATE_REQUIREMENTS | 84,74 % |
| JOB_DETAILS_AND_OFFER | 75,47 % |
| HIRING_PROCESS_AND_NOTICES | 82,36 % |
| NON_JOB_ARTIFACT | 84,86 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es de generación ni de razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 1,58 GB en safetensors (FP32); en FP16 o BF16 bajaría a unos 0,8 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para FP32; una RTX 4090, A100 o H100 es sobredimensionada para este modelo, pero funciona sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660 en adelante, RTX 3060, RTX 4060, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: la vía documentada es la librería `dataglif-job-sections` con `segment()`, que selecciona CUDA o CPU automáticamente y permite `device="cpu"` y `model_dir` para ejecución offline. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un encoder de token-classification, el despliegue típico sería mediante la librería o un servidor de inferencia tipo FastAPI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos alternativos de segmentación de ofertas de empleo en la informacion proporcionada. Como referencia estructural, el modelo se apoya en ModernBERT-large (395,8 M de parámetros, encoder), pero no hay datos de rendimiento de otros segmentadores comparables.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dataglif Job Posting Segmenter Large | 395,8 M | no disponible | Segmentacion de ofertas (6 etiquetas) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- El F1 exact-span global es del 77,01 %, con la etiqueta CONTEXT claramente por debajo (66,75 %), lo que implica errores frecuentes en los límites de sección para contexto, cultura y descripción general del puesto.
- El modelo delimita secciones, no genera ni resume contenido: no debe usarse para responder preguntas sobre la oferta ni para producir texto.
- La evaluación se realizó sobre 453 ofertas aprobadas; el comportamiento en dominios muy distintos (ofertas técnicas muy largas, formatos no estándar, texto con tablas) no está documentado.
- La longitud de contexto no se especifica en la model card; ofertas que excedan la ventana del encoder podrían requerir troceado y perder coherencia entre secciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de asignar etiquetas incorrectas o de fusionar o partir secciones de forma errónea cuando el formato de la oferta es atípico.
- Sesgos: no documentados; al entrenarse sobre ofertas en inglés, puede reflejar sesgos de redacción y estructura de ese corpus (por ejemplo, convenciones de portales anglosajones).
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución bajo sus términos; se recomienda conservar el aviso de atribución (NOTICE) del autor.
- La primera llamada descarga aproximadamente 1,58 GB de pesos; en entornos sin red conviene predescargar el release y usar `model_dir`.
- Dependencia de la librería `dataglif-job-sections` (versión 1.0.0) y de Python 3.10-3.13; no se documenta compatibilidad con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dataglif/job-posting-section-segmenter-large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia: https://huggingface.co/dataglif/job-posting-section-segmenter-large/blob/v1.0.0/LICENSE
- Atribución: https://huggingface.co/dataglif/job-posting-section-segmenter-large/blob/v1.0.0/NOTICE
- Métricas completas de evaluación: https://huggingface.co/dataglif/job-posting-section-segmenter-large/blob/main/evaluation.json
- Wheel del predictor (v1.0.0): https://huggingface.co/dataglif/job-posting-section-segmenter-large/resolve/v1.0.0/dataglif_job_sections-1.0.0-py3-none-any.whl
