# kantesti/insight-normalizer-retriever

## Resumen

`kantesti/insight-normalizer-retriever` es un modelo de embeddings multilingüe para recuperación y normalización de términos de análisis clínicos hacia códigos LOINC. Lo desarrolla Kantesti como primera etapa (retriever e índice) de su sistema Insight Normalizer, y se basa en un ajuste fino de `BAAI/bge-m3`, un encoder XLM-RoBERTa de 567.754.752 parámetros. Su función es, dada una denominación de prueba de laboratorio en cualquiera de 50 idiomas, devolver los códigos LOINC candidatos más probables para que un segundo modelo (el selector de 12B) o una persona confirmen la asignación.

La relevancia práctica está en la interoperabilidad clínica: mapear nombres locales, abreviaturas y traducciones a LOINC es un cuello de botella habitual al convertir mensajes HL7 v2 a recursos FHIR R4. El índice cubre 105.173 términos LOINC 2.83 (64.776 de laboratorio y 40.397 clínicos y de encuesta), y el retriever se entrenó sobre 102.944 códigos distintos. La licencia es Apache-2.0 para pesos y código, con la licencia LOINC aplicable al contenido de códigos y nombres.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), ajuste fino de `BAAI/bge-m3` |
| Parámetros totales | 567.754.752 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 50 idiomas (en, ar, az, bg, bn, ca, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, hy, id, it, ja, ka, kk, ko, lt, lv, mk, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, th, tl, tr, uk, ur, uz, vi, zh) |
| Licencia | Apache-2.0 (pesos y código); contenido LOINC bajo licencia LOINC |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamaño del repositorio | 2,6 GB |
| Pipeline | `sentence-similarity` / `feature-extraction` |
| Versión LOINC cubierta | 2.83 (105.173 términos activos y en prueba) |

## Arquitectura y entrenamiento

El modelo es un encoder bi-direccional tipo XLM-RoBERTa derivado de `BAAI/bge-m3`, optimizado para generar embeddings de frases y nombres de pruebas de laboratorio que se comparan por similitud coseno contra un índice de embeddings de códigos LOINC. No es un modelo generativo: produce vectores y el sistema recupera los candidatos más cercanos del índice incluido en el repositorio (`index/`, con la tabla de códigos, los nombres usados para búsqueda por palabras y los embeddings de códigos).

El retriever se entrenó sobre 102.944 códigos distintos, con al menos una línea de entrenamiento por código. El selector de 12B asociado se entrenó con 59.972 ejemplos que cubren 27.702 códigos, y se reservaron 2.000 códigos fuera de todo entrenamiento para la prueba de códigos no vistos. Las etiquetas de entrenamiento y de los conjuntos de prueba construidos por Kantesti provienen de una regla escrita fija, no de personal de laboratorio; solo el conjunto hospitalario tiene etiquetas de expertos externos. Los nombres en inglés y en 16 idiomas provienen de ficheros oficiales de LOINC y variantes lingüísticas; los 33 idiomas restantes usan nombres traducidos automáticamente y solo revisados en formato. No se documentan detalles de RLHF ni de DPO, dado que es un modelo de embeddings.

## Capacidades

- Recuperación de candidatos LOINC para nombres de pruebas de laboratorio en 50 idiomas, con selección restringida a una lista cerrada de 105.173 códigos.
- Búsqueda semántica y por palabras sobre el índice de códigos incluido en el repositorio.
- Salida con código, nombre LOINC, confianza calibrada, indicador `needs_review` y siguientes candidatos.
- Conversión de mensajes HL7 v2 ORU a FHIR R4 Bundle mediante `kantesti_normalizer.hl7` y `kantesti_normalizer.fhir` (solo biblioteca estándar de Python).
- Uso autónomo sin el modelo de 12B (`Normalizer.from_pretrained(light=True)`).
- Soporte de tool calling / function calling: no disponible (es un modelo de embeddings).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; forma parte de un pipeline de normalización.
- Capacidades especiales: modo de evaluación reproducible con `benchmark=True` para repetir la medición ocultando las grafías multilingües del índice.

## Casos de uso

- Normalización de resultados de laboratorio en integración HL7/FHIR: el modelo recibe el nombre local de la prueba y devuelve candidatos LOINC con confianza; los que marcan `needs_review` se escriben como sugerencia en el Bundle FHIR, conservando el texto original y el código local.
- Migración de catálogos de laboratorio a LOINC: para un hospital con miles de pruebas en varios idiomas, el retriever genera los 10 candidatos principales por prueba y un revisor humano confirma, reduciendo el trabajo manual frente a la búsqueda en la tabla LOINC.
- Búsqueda multilingüe en historiales clínicos: permite consultar por nombre de prueba en 50 idiomas sobre un índice único de códigos, útil en entornos con documentación en varios idiomas.
- Enrutado previo a un modelo mayor: en el pipeline de Insight Normalizer, el retriever filtra de 105.173 códigos a 10 candidatos y el selector de 12B elige entre ellos; ejecutar solo la etapa de búsqueda (`light=True`) reduce requisitos de hardware.
- Sistemas de mensajería clínica y middleware de interoperabilidad: integración en pasarelas que reciben ORU de distintos laboratorios y necesitan proponer un código estándar antes de almacenar en FHIR.
- Evaluación y auditoría de codificación: repetir la medición con `benchmark=True` para comprobar el rendimiento sobre grafías multilingües no vistas y sobre códigos nunca usados como respuesta de entrenamiento.
- Búsqueda semántica de pruebas para profesionales: interfaz que sugiere el código LOINC más probable a partir de una abreviatura o nombre coloquial (por ejemplo, HGB con espécimen y unidad).

## Benchmarks y rendimiento

Resultados de la etapa de búsqueda publicados en la model card:

| Conjunto de prueba | n | Top-1 | Código correcto entre 10 candidatos |
|---|---|---|---|
| Ítems hospitalarios, fuera de etiquetas de expertos | 1.125 | 61,0 % | 90,5 % |
| Multilingüe, grafías reservadas | 1.500 | 57,9 % | 80,6 % |
| Códigos nunca usados como respuesta de entrenamiento | 1.500 | 93,1 % | 99,7 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 567.754.752 parámetros en safetensors, el peso ronda 2,3 GB en fp32 y aproximadamente 1,1 GB en fp16/bf16.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, por el tamaño del encoder; el repositorio completo ocupa 2,6 GB por el índice incluido.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` (etiqueta del Hub), endpoints compatibles; el paquete `kantesti_normalizer` requiere `transformers`, `accelerate`, `scipy`, `pandas`, `pyarrow` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kantesti/insight-normalizer-retriever` | 567,7 M | No disponible | Recuperación LOINC multilingüe | Apache-2.0 + licencia LOINC | Hugging Face |
| `BAAI/bge-m3` (modelo base) | No disponible en la información | No disponible | Embeddings multilingües generales | MIT (según el modelo base, no confirmado aquí) | Hugging Face |
| `kantesti/insight-normalizer-12b` | 12 B (selector) | No disponible | Selección de código LOINC | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se incluye comparación numérica.

## Limitaciones y advertencias

- Las sugerencias requieren confirmación humana antes de uso clínico; una respuesta con alta confianza puede ser incorrecta y la precisión en un hospital nuevo puede diferir de las cifras publicadas.
- Cuando la línea de laboratorio no especifica espécimen, unidad o método, el sistema devuelve el código coincidente más común, que puede no ser el usado por el laboratorio concreto.
- LOINC contiene varios códigos que difieren solo por método; sin método en el texto, la precisión exacta tiene un techo natural.
- Las etiquetas de entrenamiento y de los conjuntos de prueba de Kantesti provienen de una regla escrita fija, no de personal de laboratorio; solo el conjunto hospitalario tiene etiquetas de expertos externos.
- Cobertura lingüística desigual: inglés y 16 idiomas usan nombres oficiales de LOINC y variantes lingüísticas; 33 idiomas usan nombres traducidos automáticamente y solo revisados en formato, sin revisión de hablantes nativos.
- Solo cubre LOINC 2.83; los códigos añadidos después no se conocen.
- No es un dispositivo médico: no interpreta resultados y no debe usarse para diagnosticar, tratar ni decidir sobre cuidados.
- Restricción de licencia: aunque los pesos y el código son Apache-2.0, el contenido LOINC (códigos y nombres) está sujeto a la licencia LOINC, con avisos de copyright de terceros en la columna `EXTERNAL_COPYRIGHT_NOTICE`.
- Kantesti no está afiliada a Regenstrief Institute y este no respalda el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-normalizer-retriever
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Selector de 12B: https://huggingface.co/kantesti/insight-normalizer-12b
- LoRA del selector: https://huggingface.co/kantesti/insight-normalizer-12b-lora
- Dataset LabReportBench-Normalization: https://huggingface.co/datasets/kantesti/LabReportBench-Normalization
- Licencia LOINC: https://loinc.org/license
- Repositorio MIT-LCP mimic-code: https://github.com/MIT-LCP/mimic-code
- Sitio de LOINC: http://loinc.org
