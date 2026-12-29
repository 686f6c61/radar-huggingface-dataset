# cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed43

## Resumen

exp44-crnn-mishneh-pre-unlab-f2-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el autor cyttic. Se trata de un lector CRNN con decodificación CTC entrenado exclusivamente sobre 50.000 líneas sintéticas para transcribir manuscritos hebreos de estilo sefardí medieval. El modelo corresponde a la ejecución `c_f2_pre_s43` del experimento exp44, que evalúa un método de «páginas sin etiquetar» (unlabelled-pages) sobre el manuscrito Mishneh Torah conservado en la British Library (Or. 10037, siglo XV).

El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia MIT. Su relevancia radica en el interés de la comunidad de humanidades digitales por los modelos ligeros de transcripción entrenados con datos sintéticos cuando las transcripciones reales son escasas o están restringidas: en este caso, ni las imágenes de línea ni los conjuntos sintéticos se publican. Los resultados de desarrollo reportados por el autor son un CER de 0,2293 y un WER de 0,8459 sobre 2 páginas y 152 líneas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia; no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito sefardí según la descripción del autor) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente convolucional (CRNN) con decodificación CTC, un esquema clásico para reconocimiento de texto en imagen que no requiere segmentación previa por caracteres. El modelo se entrenó desde cero («pretrain from scratch») con 50.000 líneas sintéticas procedentes del conjunto local `mt_glyph_c_f2_50k`. El identificador indica semilla 43 y pliegue 2 (fold 2) de un experimento más amplio (exp44) dedicado a validar el método de páginas sin etiquetar.

El manuscrito objetivo es el *Mishneh Torah* de la British Library (Or. 10037, siglo XV, escritura sefardí). Las transcripciones de referencia provienen del grupo de hebreo de la HTR Winter School 2025 (coordinado por Bianca Plattner, repositorio CC BY-SA 4.0), y las imágenes pertenecen al proyecto «Ktiv» de la British Library y la National Library of Israel. No se detallan innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni fases de RLHF o DPO; el entrenamiento se limita a preentrenamiento supervisado sobre datos sintéticos para la tarea de transcripción.

## Capacidades

- Reconocimiento de texto manuscrito en imagen de línea, en concreto escritura hebrea de estilo sefardí medieval.
- Transcripción sin segmentación previa gracias a la decodificación CTC (imagen a secuencia de caracteres).
- Entrenamiento con datos sintéticos que permite compensar la falta de transcripciones reales.
- Modelo muy ligero (5,3 millones de parámetros), apto para entornos con recursos limitados.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documentan capacidades multilingües más allá del contexto hebreo del manuscrito.

## Casos de uso

- Digitalización de manuscritos hebreos medievales: el modelo transcribe líneas aisladas del *Mishneh Torah* y sirve como lector base en rutinas de HTR, dado su entrenamiento específico sobre escritura sefardí.
- Proyectos de humanidades digitales con presupuesto bajo: con 5,3 millones de parámetros puede ejecutarse en CPU o GPU modesta para procesar lotes amplios de líneas.
- Generación de datos de entrenamiento para modelos mayores: sus salidas pueden servir como transcripciones preliminares para revisión humana o como punto de partida para entrenar lectores más grandes.
- Investigación sobre aprendizaje con datos sintéticos: es un ejemplo reproducible (semilla y pliegue documentados) para estudiar el impacto de datos sintéticos en HTR de alfabetos poco representados.
- Evaluación de métodos de «páginas sin etiquetar»: al ser la ejecución `c_f2_pre_s43` de exp44, permite analizar la variabilidad entre pliegues y semillas del método.
- Segmentación y estudio paleográfico parcial: la salida CTC alineada con la línea ofrece información sobre la longitud y estructura de la escritura, apta para análisis comparativos de tipología escrituraria sefardí.
- Integración en pipelines de archivo y lectura de colecciones: puede incrustarse como componente en flujos que combinen OCR/HTR con corrección posterior.

## Benchmarks y rendimiento

Resultados reportados por el autor en página de desarrollo (2 páginas, 152 líneas, decodificación greedy):

| Conjunto | CER | WER |
|---|---|---|
| Desarrollo (2 páginas, 152 líneas, greedy) | 0,2293 | 0,8459 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y la tarea es distinta de los benchmarks convencionales de procesamiento de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros el requisito es muy bajo, del orden de decenas de MB en precisión completa y menos aún en cuantización, aunque no se publican cifras oficiales.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer es sobrada.
- Cabe en GPU consumer: sí, por tamaño, aunque no se detallan modelos concretos.
- Opciones de despliegue: el formato es safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje generativo, sino un CRNN de reconocimiento de línea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-unlab-f2-seed43 | 5.329.926 | no aplica | CER 0,2293 / WER 0,8459 en desarrollo (152 líneas) | MIT | Hugging Face, safetensors |
| Modelos HTR generalistas de CRNN sobre alfabeto latino | no disponible | no aplica | no disponible | variable | variable |
| Lector hebreo de la HTR Winter School 2025 | no disponible | no aplica | no disponible | no disponible | repositorio GitHub (transcripciones CC BY-SA 4.0) |

No se dispone de modelos comparables con datos verificables para esta tarea concreta en la información proporcionada; la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con 50.000 líneas sintéticas; no se ha evaluado sobre un conjunto de test independiente, solo sobre 2 páginas de desarrollo.
- El CER de 0,2293 y el WER de 0,8459 implican una tasa de errores alta escrita por palabra; no debe usarse sin revisión humana en transcripciones definitivas.
- El WER elevado puede deberse en parte a la segmentación de palabras propia del hebreo y del manuscrito; el autor no detalla la metodología de normalización.
- Solo está validado para escritura hebrea sefardí del manuscrito indicado (Or. 10037); su rendimiento en otros manuscritos, autores o estilos escriturarios no está documentado.
- Las imágenes de línea y el conjunto sintético no están publicados; no es posible reproducir el entrenamiento desde cero.
- La licencia MIT aplica a los pesos, pero las transcripciones utilizadas para la evaluación están bajo CC BY-SA 4.0 y las imágenes pertenecen a la British Library y a la National Library of Israel, con sus propias condiciones de uso.
- Es un modelo de reconocimiento de imagen a secuencia; no es un modelo de lenguaje y no debe emplearse para generación de texto, agentes ni tool calling.
- No se documentan sesgos; sin embargo, cualquier aplicación sobre manuscritos no representados en el entrenamiento sintético puede degradarse de forma impredecible.
- El modelo ha tenido 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed43
- Repositorio de transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto «Ktiv» (imágenes, British Library / National Library of Israel): no disponible como enlace directo en la información proporcionada.
