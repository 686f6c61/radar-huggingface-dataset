# flintglass/PrismParse-Clean-9B-GGUF

## Resumen

PrismParse-Clean-9B es un modelo de vision-lenguaje especializado en OCR y parseo de documentos, desarrollado por Flintglass Labs. Se distribuye aquí en formato GGUF cuantizado para su uso con llama.cpp, junto con el proyector visual (mmproj) necesario para el procesamiento de imágenes. El modelo parte de una base Qwen3.5-9B y ha sido afinado específicamente para convertir imágenes de documentos en Markdown estructurado, tablas y fórmulas LaTeX.

La relevancia del modelo reside en su enfoque en un dominio estrecho: la extracción de contenido estructurado a partir de documentos visuales. Según los datos de la model card, el ajuste fino sobre la base Qwen3.5-9B produce mejoras sustanciales en métricas de similitud de caracteres (CharSim) y F1 de tokens (TokF1), pasando de un 83,03% a un 99,96% en CharSim para documentos múltiples, y de un 78,09% a un 99,20% en fórmulas matemáticas.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 9B), licencia Apache-2.0 y soporte únicamente para inglés. El repositorio GGUF ocupa 22,6 GB e incluye cuantizaciones Q4_K_M, Q5_K_M y Q8_0, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) basada en Qwen3.5-9B, con proyector visual mmproj |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); pesos BF16 en el modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj F16; BF16 en el checkpoint base |

## Arquitectura y entrenamiento

El modelo es un VLM (vision-language model) construido sobre Qwen3.5-9B, al que se le añade un proyector visual (mmproj) para el procesamiento de imágenes. La model card indica que se trata de un checkpoint fusionado ("merged") entrenado y evaluado en BF16 antes de la cuantización a GGUF. El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre el conjunto de validación (n=750, val loss 0,0034).

El entrenamiento se realizó sobre el corpus `flintglass/PrismParse-Clean-Corpus`, que según la model card está libre de CROHME, DocVQA y CORD (conjuntos habituales de OCR y parseo de documentos). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó con decodificación greedy idéntica (temperature=0.0, enable_thinking=False, mismo prompt de sistema OCR) tanto en el conjunto de test (n=500, 5 categorías) como en latex_math/test (n=250, 4 familias de fórmulas programáticas no vistas).

## Capacidades

- Generación de texto a partir de imágenes de documentos (OCR visual).
- Parseo de documentos a Markdown estructurado.
- Conversión de gráficos a tablas (`chart_to_table`).
- Extracción de tablas financieras (`financial_table`).
- Procesamiento de facturas y recibos (`invoice_receipt`).
- Reconocimiento de fórmulas matemáticas y conversión a LaTeX (`latex_math`).
- Parseo de documentos estructurados genéricos (`structured_doc`).
- Pipeline image-text-to-text con soporte de conversación.
- Compatible con llama.cpp y endpoints compatibles.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Digitalización de facturas y recibos: el modelo convierte imágenes de facturas en tablas estructuradas con alta fidelidad (100,00% TokF1 en `invoice_receipt` según la model card), adecuado para pipelines contables automatizados.
- Extracción de tablas financieras: permite transformar capturas o escaneos de estados financieros en tablas Markdown listas para su ingestión en bases de datos, con un 100,00% de CharSim y TokF1 reportado en `financial_table`.
- Conversión de gráficos a tablas: útil para informes y dashboards donde los datos solo existen como imagen; el modelo logra un 99,96% CharSim en `chart_to_table`.
- Reconocimiento de fórmulas matemáticas: convierte imágenes de ecuaciones a LaTeX (98,71% CharSim en `latex_math`), útil en entornos académicos y de publicación científica.
- Parseo de documentos estructurados: extracción de contenido de documentos con estructura compleja (99,99% CharSim en `structured_doc`), aplicable a contratos, formularios y expedientes.
- Procesamiento por lotes en local: al distribuirse en GGUF con cuantizaciones Q4_K_M, Q5_K_M y Q8_0, puede ejecutarse con llama.cpp en hardware modesto para tareas de digitalización masiva sin depender de APIs externas.
- Integración en pipelines de RAG documental: el Markdown estructurado generado puede alimentar índices de recuperación para sistemas de pregunta-respuesta sobre documentos escaneados.

## Benchmarks y rendimiento

Los resultados reportados en la model card se midieron sobre el checkpoint BF16 fusionado antes de la cuantización, con decodificación greedy idéntica.

Resumen global (test_multi n=500 + latex_math/test n=250):

| Modelo | CharSim multi-doc | TokF1 multi-doc | CharSim math (n=250) | TokF1 math (n=250) |
|---|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 83,03% | 90,85% | 78,09% | 66,49% |
| flintglass/PrismParse-Clean-9B | 99,96% | 99,91% | 99,20% | 98,17% |
| Delta vs base | +16,93 pts | +9,06 pts | +21,11 pts | +31,68 pts |

Desglose por categoría (test_multi, n=500):

| Categoría | n | Base CharSim / TokF1 | PrismParse CharSim / TokF1 | Delta |
|---|---:|---:|---:|---:|
| chart_to_table | 123 | 61,71% / 75,37% | 99,96% / 99,90% | +38,25 / +24,53 pts |
| financial_table | 123 | 93,40% / 99,23% | 100,00% / 100,00% | +6,60 / +0,77 pts |
| invoice_receipt | 122 | 80,65% / 94,55% | 99,99% / 100,00% | +19,34 / +5,45 pts |
| latex_math | 9 | 72,32% / 55,24% | 98,71% / 96,52% | +26,39 / +41,28 pts |
| structured_doc | 123 | 97,13% / 96,89% | 99,99% / 99,99% | +2,86 / +3,10 pts |

Referencias de VLMs sin ajuste sobre test_multi (n=500):

| Modelo | CharSim multi-doc | TokF1 multi-doc |
|---|---:|---:|
| Gemma-4-31B-IT (Gen) | 88,26% | 95,50% |
| Qwen3.8-27B | 87,30% | 95,46% |
| Gemma-4-26B-A4B-IT | 83,21% | 92,99% |
| Qwen3-VL-8B-Instruct | 81,76% | 91,83% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia orientativa por tamaño de cuantización (no confirmada por el autor): Q4_K_M en torno a 5-6 GB, Q5_K_M en torno a 6-7 GB, Q8_0 en torno a 9-10 GB, más el proyector visual F16 (aproximadamente 1-2 GB adicionales).
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es desplegable en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090, RTX 4090, RTX 4080) en cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: sí, en cuantizaciones Q4_K_M y Q5_K_M según el tamaño estimado; Q8_0 requiere mayor VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF con mmproj), endpoints compatibles; otras opciones como vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CharSim multi-doc | TokF1 multi-doc | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| flintglass/PrismParse-Clean-9B | ~9B | No disponible | 99,96% | 99,91% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | 83,03% | 90,85% | No disponible en la información | Hugging Face |
| Qwen3-VL-8B-Instruct | ~8B | No disponible | 81,76% | 91,83% | No disponible en la información | Hugging Face |
| Gemma-4-31B-IT (Gen) | ~31B | No disponible | 88,26% | 95,50% | No disponible en la información | Referencia vía OpenRouter |

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso con documentos muy extensos.
- Los benchmarks reportados se midieron sobre el checkpoint BF16 antes de la cuantización; el rendimiento de las versiones GGUF Q4_K_M, Q5_K_M y Q8_0 puede diferir.
- El modelo está especializado en OCR y parseo de documentos; su uso fuera de ese dominio no está evaluado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en documentos con baja calidad de imagen o estructuras no vistas durante el entrenamiento.
- No se documentan sesgos conocidos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene verificar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en flujos agénticos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismParse-Clean-9B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismParse-Clean-9B
- Corpus de entrenamiento: flintglass/PrismParse-Clean-Corpus (referenciado en la model card, sin URL directa disponible)
- Modelo base original: Qwen/Qwen3.5-9B (referenciado en la model card, sin URL directa disponible)
