# flintglass/PrismParse-Clean-9B

## Resumen

PrismParse-Clean-9B es un modelo de visión-lenguaje (VLM) especializado en OCR y parseo de documentos, desarrollado por Flintglass Labs mediante fine-tuning del modelo base Qwen/Qwen3.5-9B. Su propósito es convertir imágenes de documentos —tablas financieras, facturas, gráficos, documentos estructurados y fórmulas matemáticas en LaTeX— en texto Markdown o LaTeX limpio y fiel al original. Con 9.400 millones de parámetros, se posiciona como una alternativa de tamaño medio para pipelines de extracción documental.

La relevancia del modelo reside en su estrategia de procedencia de datos: se ha entrenado exclusivamente con el corpus propio flintglass/PrismParse-Clean-Corpus, compuesto por 6.000 imágenes renderizadas de forma programática bajo licencia Apache-2.0, sin recurrir a datasets de OCR de terceros como CROHME, DocVQA, CORD o IDL. Esto elimina las restricciones de licencia que habitualmente afectan a los modelos de OCR comercial y permite su uso en producción sin dependencias de datos no comerciales.

El modelo se distribuye con licencia Apache-2.0, pesos en safetensors y cuantizaciones GGUF publicadas en un repositorio separado. Está orientado a un único idioma (inglés) y su interfaz es image-text-to-text, por lo que espera una imagen como entrada y devuelve texto estructurado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en transformer (derivado de Qwen/Qwen3.5-9B) |
| Parámetros totales | 9.409.813.744 (9,4 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M, Q5_K_M, Q8_0 (con mmproj-F16); BF16 en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad image-text-to-text, y se ha ajustado mediante fine-tuning supervisado sobre el corpus flintglass/PrismParse-Clean-Corpus. Este corpus contiene 4.500 documentos renderizados en múltiples categorías (chart_to_table, financial_table, invoice_receipt, latex_math, structured_doc) más 1.500 ecuaciones LaTeX renderizadas programáticamente en 10 familias de fórmulas. Todo el material se generó con pipelines de renderizado programático basados en matplotlib y PIL, sin fotografías escaneadas ni datos de terceros.

El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre el conjunto de validación (n=750, val loss 0,0034). La evaluación se realizó con decodificación greedy idéntica (temperature=0.0, enable_thinking=False, mismo prompt de sistema de OCR) tanto para el modelo base como para el modelo ajustado. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones arquitectónicas adicionales más allá del ajuste multimodal.

## Capacidades

- Extracción de texto de documentos e imágenes con salida en Markdown estructurado.
- Conversión de tablas financieras a formato tabular fiel (100,00% CharSim en la categoría financial_table).
- Parseo de facturas y recibos (invoice_receipt) con alta fidelidad de caracteres y tokens.
- Conversión de gráficos (chart_to_table) a representaciones tabulares.
- OCR de fórmulas matemáticas y ecuaciones a LaTeX, incluyendo familias de fórmulas no vistas durante el entrenamiento.
- Procesamiento de documentos estructurados genéricos.
- Entrada image-text-to-text: acepta imágenes junto con instrucciones de texto.
- Capacidad conversacional (tag conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: limitado al inglés.

## Casos de uso

- Digitalización de facturas y recibos: el modelo convierte imágenes de facturas en tablas Markdown con fidelidad de tokens del 100,00% en la categoría invoice_receipt, lo que permite alimentar sistemas de contabilidad y ERP con datos estructurados sin transcripción manual.
- Extracción de tablas financieras: informes y estados de cuenta pueden procesarse para obtener tablas exactas (100,00% CharSim y TokF1), adecuado para pipelines de análisis financiero automatizado.
- Conversión de gráficos a datos: a partir de capturas de gráficos, el modelo genera tablas con los valores representados (99,96% CharSim), útil para reutilizar datos publicados solo en formato visual.
- OCR de matemáticas y publicación científica: la conversión de ecuaciones a LaTeX (99,20% CharSim en 250 imágenes, incluidas 4 familias de fórmulas no vistas) permite reconstruir contenido matemático para editores, plataformas educativas o repositorios de artículos.
- Procesamiento masivo de documentos estructurados: con un rendimiento del 99,99% en structured_doc, puede integrarse en pipelines de ingesta documental para normalizar contratos, formularios y expedientes a Markdown.
- Archivado y búsqueda documental: al generar Markdown limpio, los documentos escaneados pueden indexarse en motores de búsqueda o sistemas RAG, mejorando la recuperación de información sobre corpus históricos.
- Automatización de flujos de oficina: combinado con herramientas de orquestación, el modelo puede procesar lotes de imágenes y devolver texto estructurado para su validación posterior, reduciendo la intervención manual en tareas repetitivas de transcripción.

## Benchmarks y rendimiento

Resultados verificados con decodificación greedy idéntica (temperature=0.0, enable_thinking=False), comparando el modelo base y el ajustado.

Resumen global (test_multi n=500 + latex_math/test n=250):

| Modelo | Multi-Doc CharSim ↑ | Multi-Doc TokF1 ↑ | Math (n=250) CharSim ↑ | Math (n=250) TokF1 ↑ |
|---|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 83,03% | 90,85% | 78,09% | 66,49% |
| flintglass/PrismParse-Clean-9B | 99,96% | 99,91% | 99,20% | 98,17% |
| Delta vs base | +16,93 pts | +9,06 pts | +21,11 pts | +31,68 pts |

Desglose por categoría (test_multi, n=500):

| Categoría | n | Base CharSim / TokF1 | PrismParse-Clean-9B CharSim / TokF1 | Delta |
|---|---:|---:|---:|---:|
| chart_to_table | 123 | 61,71% / 75,37% | 99,96% / 99,90% | +38,25 pts / +24,53 pts |
| financial_table | 123 | 93,40% / 99,23% | 100,00% / 100,00% | +6,60 pts / +0,77 pts |
| invoice_receipt | 122 | 80,65% / 94,55% | 99,99% / 100,00% | +19,34 pts / +5,45 pts |
| latex_math | 9 | 72,32% / 55,24% | 98,71% / 96,52% | +26,39 pts / +41,28 pts |
| structured_doc | 123 | 97,13% / 96,89% | 99,99% / 99,99% | +2,86 pts / +3,10 pts |

Referencias de VLM sin ajuste sobre test_multi (n=500):

| Modelo | Multi-Doc CharSim ↑ | Multi-Doc TokF1 ↑ |
|---|---:|---:|
| Gemma-4-31B-IT (Gen) (OpenRouter ref) | 88,26% | 95,50% |
| Qwen3.8-27B (OpenRouter ref) | 87,30% | 95,46% |
| Gemma-4-26B-A4B-IT (OpenRouter ref) | 83,21% | 92,99% |
| Qwen3-VL-8B-Instruct (OpenRouter ref) | 81,76% | 91,83% |

Nota del autor: los conjuntos de test y latex_math/test no se solapan con train/validation, pero fueron renderizados por el mismo pipeline programático (matplotlib/PIL), por lo que las puntuaciones miden generalización a contenido no visto dentro de ese pipeline, no a fotografías escaneadas o manuscritas ni a benchmarks externos de OCR del mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB de pesos, por lo que se necesitan en torno a 20-24 GB de VRAM considerando overhead de activaciones y el proyector multimodal.
- VRAM estimada en GGUF: Q8_0 en torno a 10-11 GB; Q5_K_M en torno a 7-8 GB; Q4_K_M en torno a 6-7 GB (más el mmproj-F16 para la parte visual).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput en BF16; L40S o RTX 6000 Ada para cargas medias.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) en BF16 y en GPUs con 8-12 GB usando cuantizaciones GGUF Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors BF16 en servidor; el pipeline image-text-to-text es compatible con frameworks de inferencia multimodal.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismParse-Clean-9B | 9,4 mil millones | no disponible | OCR documental y LaTeX | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9 mil millones aprox. | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8 mil millones aprox. | no disponible | VLM generalista | no disponible en la información | OpenRouter (referencia) |
| Gemma-4-26B-A4B-IT | 26 mil millones (A4B) | no disponible | VLM generalista | no disponible en la información | OpenRouter (referencia) |

En las referencias de VLM sin ajuste sobre test_multi, PrismParse-Clean-9B supera a los modelos generalistas comparados en CharSim y TokF1 (99,96% / 99,91% frente a 88,26% / 95,50% del mejor referencia), si bien esas referencias no están ajustadas específicamente para OCR documental.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse solo con datos renderizados programáticamente, puede presentar sesgos hacia ese estilo visual concreto.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de OCR, la generación de contenido ausente en la imagen es un riesgo inherente.
- Limitación de dominio: los conjuntos de evaluación se generaron con el mismo pipeline de renderizado (matplotlib/PIL) que el entrenamiento, por lo que el rendimiento sobre fotografías escaneadas, documentos manuscritos o imágenes del mundo real no está validado.
- Limitación de idioma: solo inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar documentos de gran tamaño sin pruebas previas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B también debe cumplir su propia licencia Apache-2.0.
- Caveat para producción: el modelo no ha sido evaluado en benchmarks externos de OCR (DocVQA, CORD, etc.), por lo que las cifras publicadas no son directamente comparables con las de modelos evaluados en esos conjuntos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-Clean-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismParse-Clean-9B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismParse-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
