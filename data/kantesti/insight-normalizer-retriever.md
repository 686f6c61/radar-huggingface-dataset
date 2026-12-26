# kantesti/insight-normalizer-retriever

## Resumen

`kantesti/insight-normalizer-retriever` es un modelo de embeddings multilingüe desarrollado por Kantesti, obtenido mediante fine-tuning de `BAAI/bge-m3` (arquitectura XLM-RoBERTa), diseñado para la normalización de nombres de pruebas de laboratorio a códigos LOINC. Forma parte del sistema Kantesti Insight Normalizer, cuya pieza principal es un selector de 12B parámetros, aunque este retriever puede emplearse de forma autónoma (`light=True`) como primera etapa de recuperación de candidatos.

El problema que resuelve es el mapeo de texto libre —nombres de analíticas escritas en 50 idiomas, con o sin especimen, unidad o método— a un código estándar LOINC 2.83 que pueda volcarse en mensajes HL7 v2 y recursos FHIR R4. El índice cubre 105.173 términos LOINC activos y en ensayo (64.776 de laboratorio, 40.397 clínicos y de encuesta), y el retriever se entrenó sobre 102.944 códigos distintos.

Es relevante ahora porque la interoperabilidad sanitaria exige normalización determinista y auditable: el modelo elige de una lista cerrada de códigos LOINC, por lo que no puede devolver códigos inexistentes, y acompaña cada sugerencia con una confianza calibrada y la marca `needs_review`. Los pesos suman 567.754.752 parámetros y el repositorio ocupa 2,6 GB, incluyendo el índice de búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (XLM-RoBERTa), fine-tuning de `BAAI/bge-m3` |
| Parametros totales | 567.754.752 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | 50 idiomas, entre ellos en, ar, az, bg, bn, ca, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, hy, id, it, ja, ka, kk, ko, lt, lv, mk, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache-2.0 para pesos y código; el contenido LOINC se rige por la licencia LOINC (incluida en el repo) |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | sentence-similarity / feature-extraction |
| Tamano del repo | 2,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-m3`, un encoder XLM-RoBERTa multilingüe ajustado para tareas de recuperación y similitud semántica, y se especializa mediante fine-tuning en la tarea de mapear denominaciones de pruebas de laboratorio a códigos LOINC. El repositorio incluye, además de los pesos, un índice (`index/`) con la tabla de códigos, los nombres empleados para búsqueda por palabras y los embeddings de los códigos.

El entrenamiento cubre 102.944 códigos distintos con al menos una línea de entrenamiento por código; el selector de 12B de la familia se entrenó sobre 59.972 ejemplos que abarcan 27.702 códigos, y 2.000 códigos se reservaron por completo fuera de todo entrenamiento para el test de códigos no vistos. Las etiquetas de los datos de entrenamiento y de los conjuntos de test construidos por Kantesti proceden de una regla escrita fija, no de personal de laboratorio; solo el conjunto hospitalario cuenta con etiquetas de expertos externos. El modelo devuelve un código de la lista cerrada LOINC junto con su nombre, una confianza calibrada, la marca `needs_review` y los mejores candidatos alternativos. No se documentan detalles de RLHF, DPO ni de decodificación especulativa.

## Capacidades

- Generación de embeddings multilingües para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Búsqueda de términos LOINC candidatos para nombres de pruebas de laboratorio en 50 idiomas.
- Normalización con restricción a lista cerrada: no puede emitir códigos fuera de la tabla LOINC 2.83.
- Salida con confianza calibrada, flag `needs_review` y lista de candidatos alternativos.
- Conversión de mensajes HL7 v2 ORU a FHIR R4 Bundle mediante el módulo `kantesti_normalizer.hl7` / `kantesti_normalizer.fhir` (solo biblioteca estándar de Python); los códigos que requieren revisión se escriben como sugerencia, conservando el texto original y el código local.
- Uso autónomo como etapa de recuperación sin el selector de 12B (`Normalizer.from_pretrained(light=True)`).
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (`text-embeddings-inference`, `endpoints_compatible`).
- No es un modelo generativo: no redacta texto libre ni interpreta resultados clínicos.

## Casos de uso

- Normalización de catálogos de laboratorio: ingerir el listado de pruebas locales de un hospital y obtener para cada una el código LOINC candidato con confianza y alternativas, para revisión humana antes de fijar el mapeo.
- Integración HL7 v2 a FHIR R4: usar `convert_hl7` para transformar mensajes ORU entrantes en Bundles FHIR, manteniendo texto original y código local y marcando como sugerencia los códigos dudosos.
- Búsqueda de pruebas en múltiples idiomas: un portal de resultados donde el paciente o el clínico escribe "Açlık kan şekeri" o "HGB" y el retriever devuelve candidatos LOINC en el idioma de entrada.
- Enriquecimiento de historiales y datasets de investigación: mapear columnas de pruebas de laboratorio heterogéneas a LOINC para homogeneizar cohortes antes de análisis estadístico.
- Etapa de recuperación previa a un re-ranker o LLM: usar `light=True` para generar los 10 candidatos por línea y delegar la selección final en el selector de 12B o en un modelo propio.
- Validación de calidad de datos clínicos: detectar líneas ambiguas (sin especimen, unidad o método) donde el sistema devuelve el código más común y señalar esos casos para revisión.
- Construcción de índices vectoriales propios: emplear los embeddings del retriever en una base vectorial para búsqueda semántica sobre terminología LOINC en 50 idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor para la etapa de búsqueda (recuperación):

| Conjunto de prueba | n | Top-1 | Código correcto entre 10 candidatos |
|---|---|---|---|
| Ítems hospitalarios, fuera de etiquetas de expertos | 1.125 | 61,0 % | 90,5 % |
| Multilingüe, grafías reservadas | 1.500 | 57,9 % | 80,6 % |
| Códigos nunca usados como respuesta de entrenamiento | 1.500 | 93,1 % | 99,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 567,75 M de parámetros en fp32 rondarían unos 2,3 GB de pesos, y en fp16/bf16 aproximadamente 1,1 GB, más el índice (`index/`) que forma parte del repositorio de 2,6 GB.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPU de consumo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la documentación.
- Cabe en GPU de consumo: previsiblemente sí por volumen de parámetros, aunque el autor no lo confirma.
- Opciones de despliegue: `transformers` con `accelerate` (dependencias declaradas: transformers, accelerate, scipy, pandas, pyarrow, huggingface_hub), Text Embeddings Inference y endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kantesti/insight-normalizer-retriever` | 567,75 M | No disponible | Retrieval de códigos LOINC multilingüe | Apache-2.0 (contenido LOINC bajo licencia LOINC) | Hugging Face |
| `BAAI/bge-m3` (modelo base) | No disponible en la información | No disponible | Embeddings multilingües generales | No disponible en la información | Hugging Face |
| `kantesti/insight-normalizer-12b` (selector de la misma familia) | 12B | No disponible | Selección final de código LOINC | No disponible en la información | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otras alternativas de normalización LOINC en la información proporcionada.

## Limitaciones y advertencias

- Las sugerencias requieren confirmación humana antes de cualquier uso clínico: una respuesta con alta confianza puede ser errónea y la precisión en un hospital nuevo puede diferir de las cifras publicadas.
- Cuando la línea de laboratorio está incompleta (sin especimen, unidad o método), el sistema devuelve el código más común que coincide, que puede no ser el que usa el laboratorio.
- LOINC contiene varios códigos que difieren solo por el método; sin método en la línea, la precisión de código exacto tiene un techo natural.
- Las etiquetas de entrenamiento y de los conjuntos de prueba de Kantesti provienen de una regla escrita fija, no de personal de laboratorio; solo el conjunto hospitalario tiene etiquetas de expertos externos.
- Cobertura lingüística desigual: inglés y 16 idiomas (árabe, checo, alemán, griego, español, estonio, francés, italiano, coreano, neerlandés, polaco, portugués, ruso, turco, ucraniano, chino) proceden de ficheros oficiales de LOINC y variantes lingüísticas; 33 idiomas usan nombres traducidos automáticamente y solo verificados de formato, sin revisión por hablantes nativos. Las listas breves de nombres coloquiales se escribieron a mano para inglés, turco y hebreo.
- Conocimiento limitado a LOINC versión 2.83: los códigos añadidos después no son conocidos.
- Restricciones de licencia: pesos y código bajo Apache-2.0, pero el contenido LOINC (códigos y nombres) está sujeto a la licencia LOINC, incluida en el repositorio (`LoincLicense_5.8.txt`, `LOINC_short_license.txt`); los términos con copyright de terceros llevan su aviso en la columna `EXTERNAL_COPYRIGHT_NOTICE`.
- No es un dispositivo médico: no interpreta resultados ni debe usarse para diagnosticar, tratar o decidir sobre cuidados.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/kantesti/insight-normalizer-retriever
- Modelo selector de la familia: https://huggingface.co/kantesti/insight-normalizer-12b
- Página del modelo en kantesti.net: https://www.kantesti.net/open-source/kantesti-normalizer-12b/
- Todos los modelos open source de Kantesti: https://www.kantesti.net/open-source/
- Kantesti AI blood test analysis: https://www.kantesti.net/
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25566315
- Licencia LOINC: https://loinc.org/license
