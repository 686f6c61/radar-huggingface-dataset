# biltiqai/medgemma-2-26B-A4B-it-NVFP4

## Resumen

MedGemma 2 26B-A4B IT NVFP4 es una cuantización de precisión reducida del checkpoint multimodal médico google/medgemma-2-26B-A4B-it, publicada por el usuario biltiqai. El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Gemma 4 adaptado al dominio médico, capaz de procesar entradas de imagen y texto para generar respuestas conversacionales. Esta revisión concreta se ha exportado con NVIDIA Model Optimizer aplicando la receta NVFP4 (expert-only) con casting de caché KV a FP8, lo que reduce el peso del repositorio a 37,6 GB frente a los aproximadamente 52 GB que ocuparía el checkpoint BF16 equivalente.

El interés de esta ficha radica en que combina tres factores poco habituales: un modelo médico multimodal, una cuantización agresiva a 4 bits en los expertos y una calibración específicamente orientada a datos clínicos (literatura PubMed, notas clínicas sintéticas del NHS, narrativas de radiología y patología). El autor documenta una comparativa por casos frente al BF16 original y frente a una exportación NVFP4 calibrada con CNN/DailyMail, lo que permite evaluar el coste real de la cuantización en tareas médicas.

Los pesos declarados en safetensors suman 14.386.941.232 parámetros, coherente con un MoE donde solo una fracción de los expertos está activa por token (la nomenclatura A4B indica aproximadamente 4 mil millones de parámetros activos). La licencia es Health AI Developer Foundations de Google, con restricciones de uso adicionales documentadas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE), familia Gemma 4 |
| Parametros totales | 14.386.941.232 (según safetensors del repo) |
| Parametros activos | Aproximadamente 4B (según nomenclatura A4B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en expertos, caché KV en FP8; pesos en 8-bit según tags del repo |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | safetensors (transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Gemma 4, adaptado por Google al dominio médico bajo el nombre MedGemma 2. La variante A4B implica que, aunque el checkpoint contiene unos 14,4 mil millones de parámetros, solo alrededor de 4 mil millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. El pipeline declarado es image-text-to-text, por lo que acepta imágenes médicas junto con texto y produce respuestas conversacionales.

Esta revisión concreta no reentrena el modelo: es una exportación cuantizada del checkpoint BF16 original mediante NVIDIA Model Optimizer (revisión d63def425b15f7f2a158617acf74a6b030bbc066). Se aplica la receta NVFP4 expert-only de Gemma 4 con casting de caché KV a FP8. La calibración se realizó con 640 ejemplos de hasta 512 tokens en una NVIDIA GB10, con una mezcla temática documentada: 160 ejemplos de literatura PubMed, 160 notas clínicas, 96 narrativas de radiología, 80 narrativas de patología, 80 documentos procedimentales, 32 ejemplos JSON, 16 de Python y 16 de R. Las narrativas de casos y la literatura provienen de resúmenes indexados en PubMed (2025, con licencia CC BY de Europe PMC); las notas clínicas son sintéticas del dataset del NHS England y no han sido revisadas por clínicos. La calibración original del export previo usaba 512 ejemplos de CNN/DailyMail, por lo que esta revisión cambia tanto el número como la composición de las muestras.

## Capacidades

- Generación de texto conversacional en dominio médico, con soporte multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): interpretación de radiografías, mamografías y otras modalidades de imagen médica.
- Razonamiento clínico sobre preguntas de opción múltiple tipo MedQA, MedMCQA y PubMedQA.
- Extracción de información estructurada (JSON clínico con campos definidos) a partir de notas e historiales.
- Redacción de impresiones radiológicas y narrativas de casos.
- Lectura y trazado de código en Python y R (evaluado en el holdout del autor, aunque de alcance limitado).
- Soporte de modo thinking (desactivable; en las evaluaciones se ejecutó con thinking desactivado).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de radiología: el modelo puede recibir una imagen (radiografía de tórax, mamografía) junto con texto clínico y generar un borrador de hallazgos o impresión, apoyándose en su pipeline image-text-to-text y en la calibración específica con narrativas radiológicas.
- Extracción estructurada de notas clínicas: convertir historiales y notas en JSON con campos definidos (por ejemplo, ocho campos clínicos), útil para pipelines de ingesta en sistemas de historia clínica electrónica. Los benchmarks del autor muestran que la precisión por campo es alta pero el JSON estricto sin Markdown falla, por lo que requiere post-procesado.
- Respuesta a preguntas médicas de formación: servir como tutor o asistente para preguntas tipo USMLE (MedQA), con rendimiento cercano al BF16 en las evaluaciones publicadas.
- Verificación de documentación procedimental: clasificar y resumir notas de quirófano, checklists y consentimientos, aprovechando la calibración con documentos procedimentales del NHS.
- Asistencia en revisión de literatura: resumir y relacionar resúmenes PubMed, dado que parte de la calibración proviene de literatura indexada.
- Despliegue en hardware con memoria limitada: al ocupar 37,6 GB en reposo y usar NVFP4, permite servir el modelo en GPUs de una sola tarjeta con suficiente VRAM (por ejemplo, GB10 o A100 80 GB), algo inviable con el BF16 completo en configuraciones ajustadas.
- Automatización de facturación y verificación de siniestros: los benchmarks de claims-extension (duración de estancia, checklist, verificación de facturas) sugieren uso en validación de reclamaciones sintéticas, siempre con supervisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (mismos casos y criterios para las tres columnas; temperatura 0, semilla 42, thinking desactivado):

| Tarea | Casos | Google BF16 | NVFP4 CNN/DailyMail | NVFP4 médico |
|---|---:|---:|---:|---:|
| PubMedQA | 100 | 67 | 67 | 67 |
| MedMCQA | 100 | 72 | 72 | 74 |
| VQA-RAD | 32 | 25 | 25 | 25 |
| pmj-eval/documents | 34 | 21 | 20 | 20 |
| pmj-eval/crop | 27 | 20 | 22 | 22 |
| pmj-eval/MedMCQA | 100 | 65 | 63 | 63 |
| pmj-eval/stay | 16 | 12 | 9 | 11 |
| MedQA-USMLE | 1273 | 965 | 952 | 962 |
| Synthetic stay duration | 40 | 40 | 40 | 40 |
| Synthetic checklist | 40 | 39 | 38 | 39 |
| Synthetic invoice check | 40 | 23 | 27 | 25 |
| Radiology/Reported finding | 80 | 80 | 80 | 80 |
| Radiology/Effusion laterality | 24 | 24 | 24 | 24 |
| Radiology/DICOM modality | 10 | 8 | 8 | 8 |
| Mammography projection | 40 | 27 | 26 | 27 |
| Suite primaria establecida | 1802 | 1349 | 1335 | 1348 |
| Subtotal radiología puntuada | 154 | 139 | 138 | 139 |

Holdout adicional (12 historias clínicas ficticias de rtemis y 24 prompts de trazado de código):

| Tarea | Ítems | Google BF16 | NVFP4 CNN/DailyMail | NVFP4 médico |
|---|---:|---:|---:|---:|
| JSON clínico (estricto) | 12 | 0 | 0 | 0 |
| Traza Python | 12 | 11 | 10 | 10 |
| Traza R | 12 | 8 | 8 | 9 |
| Campos JSON clínicos, JSON estricto | 96 | 0 | 0 | 0 |
| Notas correctas tras quitar bloque Markdown | 12 | 12 | 12 | 12 |
| Campos correctos tras quitar bloque Markdown | 96 | 96 | 96 | 96 |

La cuantización NVFP4 con calibración médica recupera prácticamente todo el rendimiento del BF16 en la suite primaria (1348 frente a 1349 de 1802) y supera ligeramente a la calibración CNN/DailyMail (1335). En MedQA-USMLE queda 3 puntos por debajo del BF16 (962 frente a 965 de 1273). El JSON clínico estricto falla en los tres modelos por envolver la salida en bloque Markdown, lo que exige post-procesado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,6 GB; en inferencia hay que sumar la caché KV en FP8 y el overhead del runtime, por lo que se recomienda al menos 48 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA GB10 (usada por el autor para calibración y evaluación), A100 80 GB, H100 80 GB. En GPUs consumer de 24 GB (RTX 4090) no cabe con esta cuantización.
- Cabe en consumer GPU: no con NVFP4 tal cual; requeriría cuantizaciones adicionales (por ejemplo GGUF de 4 bits) no publicadas en este repositorio.
- Opciones de despliegue: vLLM (soporte NVFP4 documentado por el autor con un launcher para GB10), transformers con Model Optimizer. No se mencionan llama.cpp, Ollama ni TGI para esta revisión.
- Latencia y throughput: no disponibles; el autor indica que la latencia de API entre ejecuciones no es directamente comparable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| biltiqai/medgemma-2-26B-A4B-it-NVFP4 (esta ficha) | 14,4B totales, ~4B activos | No disponible | health-ai-developer-foundations | safetensors NVFP4 | Calibración médica, requiere vLLM |
| google/medgemma-2-26B-A4B-it (BF16) | 14,4B totales, ~4B activos | No disponible | health-ai-developer-foundations | safetensors BF16 | Referencia de calidad; ~52 GB de pesos |
| biltiqai/medgemma-2-26B-A4B-it-NVFP4 (export CNN/DailyMail) | 14,4B totales, ~4B activos | No disponible | health-ai-developer-foundations | safetensors NVFP4 | Calibración genérica; ligeramente inferior en tareas médicas |

No se dispone de datos de otros modelos médicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia Health AI Developer Foundations con política de uso prohibido adicional (PROHIBITED_USE_POLICY.txt); revisar antes de cualquier uso comercial o clínico.
- Modelo de investigación: no está validado para diagnóstico ni decisión clínica; las notas sintéticas del NHS no han sido revisadas por clínicos.
- Riesgo de alucinación en dominios médicos, especialmente en redacción de informes y extracción estructurada.
- El JSON clínico estricto falla en todos los modelos evaluados (0/12 y 0/96 campos en modo bare JSON); la salida viene envuelta en bloque Markdown y requiere stripping y validación posterior.
- La calibración usó solo entradas de texto, aunque el modelo es multimodal; el impacto en tareas de imagen no está cuantificado más allá de los benchmarks publicados.
- El conjunto de evaluación es pequeño en varias tareas (12 a 40 casos) y los templates de código son limitados; las conclusiones sobre fidelidad de informes o seguridad clínica son acotadas.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del inglés médico.
- Longitud de contexto no disponible en la información proporcionada.
- El autor advierte que la latencia entre ejecuciones no es directamente comparable por diferencias de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biltiqai/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Export previo (CNN/DailyMail): https://huggingface.co/biltiqai/medgemma-2-26B-A4B-it-NVFP4/tree/48647cd2cefe0a42e99fc18b0ebc40c4cdab7e6b
- Pesos upstream de Google (revisión): https://huggingface.co/google/medgemma-2-26B-A4B-it/tree/7b3cfd24a9016d61812993108993b225c840f38e
- Launcher vLLM para GB10: https://github.com/Aarna-Tech-Consultants-Private-Limited/medgemma-2-nvfp4-vllm
- Manifiesto de calibración: calibration-manifest.jsonl (en el repositorio)
- Script de reconstrucción: rebuild_calibration.py (en el repositorio)
- Dataset NHS England de notas sintéticas: https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes/tree/368a5bd2a55090a0bae3436f2823d606c5077158
- Europe PMC: https://europepmc.org/
- Benchmarks clínicos completos: clinical-benchmarks.json (en el repositorio)
- Holdout de historias ficticias: https://huggingface.co/datasets/rtemis/synthetic-clinical-notes/tree/17cd468f6066c61d279d886b0131649d4aaa2096
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Licencia en repositorio: LICENSE.txt
- Política de uso prohibido: PROHIBITED_USE_POLICY.txt
- Aviso de modificaciones: MODIFICATIONS.txt
