# medyas/arabic_PP-OCRv6_small_rec

## Resumen

`medyas/arabic_PP-OCRv6_small_rec` es un modelo de reconocimiento óptico de caracteres (OCR) para texto árabe impreso, desarrollado por el usuario `medyas` como fine-tuning del reconocedor `PaddlePaddle/PP-OCRv6_small_rec`. Cubre una carencia concreta: la release unificada de PP-OCRv6 solo incluye CJK y 46 escrituras latinas, sin modelo de reconocimiento árabe, por lo que este es el primer fine-tune de la familia v6 adaptado al árabe.

La arquitectura es la del reconocedor PP-OCRv6 small: backbone PPLCNetV4 y cabeza MultiHead (CTCHead + NRTRHead) con MultiLoss, inicializada desde pesos de PaddleOCR sin conocimiento previo de árabe, con la cabeza de reconocimiento (~1050 clases) reinicializada de forma aleatoria. Se entrenó sobre 800.000 líneas sintéticas de texto árabe impreso (26 fuentes, fondos texturizados, inversión de polaridad) y se seleccionó el checkpoint de la época 11 por menor CER en un conjunto real escaneado.

Su relevancia práctica está en los resultados: ~10 % de CER en texto impreso moderno escaneado y ~11-13,5 % en documentos y presentaciones, lo que lo sitúa en el rango medio-alto de KITAB-Bench frente a Tesseract, PaddleOCR sin afinar y varios VLM generalistas, con licencia Apache 2.0 y un tamaño lo bastante pequeño para inferencia en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPLCNetV4 (backbone) + MultiHead: CTCHead + NRTRHead, con MultiLoss |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (reconocimiento de línea de texto, no modelo generativo) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | árabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de PaddleOCR/PaddlePaddle (tamaño de repo 0.0 GB según el Hub) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de reconocimiento de texto de PP-OCRv6 en su variante small: un backbone convolucional PPLCNetV4 que extrae características visuales de la línea de texto y una cabeza MultiHead que combina decodificación CTC y NRTR (transformer-based) bajo una pérdida múltiple. El punto de partida es `PaddlePaddle/PP-OCRv6_small_rec`, que no tiene prior de árabe; la cabeza de ~1050 clases se reinicializa al azar por desajuste de forma y solo el backbone se carga en modo no estricto, de modo que la precisión es cercana a cero durante las primeras 1-2 épocas.

El corpus de entrenamiento son 800.000 líneas sintéticas de árabe impreso (generación v2: 26 fuentes, 15 base y 11 de display, fondos texturizados e inversión de polaridad), que amplían el corpus v1 publicado `medyas/arabic-ocr-printed-500k` (500.000 muestras), no disponible aún en el Hub en su versión de 800k. El checkpoint publicado corresponde a la época 11, elegida por el menor CER sobre un conjunto real escaneado. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto árabe impreso en una sola línea (image-to-text), orientado a recortes de línea de documentos escaneados, presentaciones y páginas de texto impreso.
- Salida de transcripción de caracteres árabes, incluidos signos diacríticos según el normalizador empleado en la evaluación.
- Manejo de múltiples fuentes tipográficas (26 en entrenamiento), fondos texturizados e inversión de polaridad de la imagen.
- Integración directa con el pipeline de PaddleOCR (detección + reconocimiento) mediante la librería `PaddleOCR`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general (descripción de imágenes) ni procesamiento de audio.
- Limitado a árabe: no es multilingüe ni cubre escrituras latinas o CJK integradas en la misma línea.

## Casos de uso

- Digitalización de documentos escaneados modernos: el modelo reconoce líneas de texto árabe con ~10 % de CER en el conjunto real `patsocr`, adecuado para convertir PDFs escaneados en texto indexable cuando no se dispone de un OCR árabe fino.
- Extracción de texto en presentaciones y documentos de oficina: ~11-13,5 % de CER en `isippt` lo hace viable para recuperar contenido de diapositivas y documentos estandarizados antes de pasar los datos a un sistema de búsqueda o resumen.
- Preprocesamiento para pipelines de VLM: una primera pasada de OCR con este modelo alimenta a un modelo multimodal con transcripción ya hecha, reduciendo coste y latencia frente a pasar la imagen a un VLM grande.
- Indexación de corpus árabe para búsqueda y RAG: transcribir líneas de recortes de documentos digitalizados y enriquecer un índice BM25 o vectorial con texto limpio.
- Validación y control de calidad en digitalización masiva: comparar la salida del OCR con metadatos o transcripciones parciales para detectar páginas mal escaneadas o mal segmentadas en lotes grandes.
- Automatización de procesos documentales en administración: captura de campos de texto impreso en formularios o notificaciones, combinada con reglas de extracción posterior.
- Procesamiento local sin nube: al ser un reconocedor pequeño con licencia Apache 2.0 y librería PaddleOCR, puede ejecutarse en equipos con CPU o GPU de consumo para digitalización privada de documentos.

## Benchmarks y rendimiento

Métricas de la época 11 evaluadas sobre subconjuntos reales de KITAB-Bench (CER y WER, menor es mejor). `patsocr` es el conjunto de selección; `isippt` y `historyar` están retenidos:

| Subconjunto | Tipo | n | CER (strict) | CER (loose) | CER (no-mirror) | WER (strict) |
|---|---|---|---|---|---|---|
| patsocr | impreso escaneado real (selección) | 500 | 10,2 % | 9,8 % | 10,2 % | no disponible |
| isippt | presentaciones / documentos (retenido) | 500 | 13,5 % | 12,7 % | 10,9 % | 47,3 % |
| historyar | impreso escaneado histórico (retenido) | 200 | 50,3 % | 49,3 % | 49,8 % | 98,2 % |

Comparativa en los mismos conjuntos de KITAB-Bench (CER, menor es mejor), recogida de la model card:

| Modelo | patsocr (PATS-A01) | isippt (ISI-PPT) |
|---|---|---|
| Gemini-2.0-Flash | 0,01 | 0,06 |
| GPT-4o | 0,23 | 0,08 |
| arabic_PP-OCRv6_small_rec (este modelo) | 0,10 | 0,11-0,135 |
| Qari (VLM especializado en OCR árabe) | 0,00 | 0,52 |
| Tesseract | 0,14 | 0,31 |
| AIN-7B (VLM árabe) | 0,26 | 0,36 |
| GPT-4o-mini | 0,53 | 0,15 |
| PaddleOCR sin afinar | 0,77 | 0,81 |
| Qwen2.5-VL | 0,98 | 1,27 |
| Surya | 4,66 | 4,25 |

Notas metodológicas de la model card: el scorer oficial de KITAB-Bench es más agresivo que el normalizador de este modelo (insensible a diacríticos más plegado de alef, teh marbuta y alef maksura y eliminación de tatweel), por lo que el CER reportado es una cota superior conservadora. La métrica "no-mirror" sobre `isippt` (10,9 %) se calcula sobre los n=341 recortes sin ambigüedad de reordenación visual-logical (dígitos occidentales o pares de corchetes), artefacto de recuento en la decodificación, no un fallo real del modelo. `historyar` (50,3 %) refleja una brecha de dominio real: árabe escaneado histórico con degradación, tipografía antigua y diacritización intensa que el corpus sintético no modela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por la naturaleza small de PP-OCRv6 (backbone PPLCNetV4 y cabeza de reconocimiento de ~1050 clases), la huella esperada es de apenas unos cientos de MB, pero el dato no está publicado.
- GPU recomendadas: no se especifican en la documentación; el modelo puede desplegarse en GPU de consumo o en CPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido del backbone y la cabeza; no se documentan requisitos mínimos exactos.
- Opciones de despliegue: librería PaddleOCR con PaddlePaddle (la opción documentada); no se citan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Árabe impreso moderno | Árabe documental | Comentario |
|---|---|---|---|---|---|
| arabic_PP-OCRv6_small_rec | OCR reconocedor (PPLCNetV4) | Apache 2.0 | ~10,2 % CER (patsocr) | ~11-13,5 % CER (isippt) | Pequeño, local, estable entre conjuntos |
| Tesseract | OCR clásico | Apache 2.0 | 0,14 | 0,31 | Más débil en presentaciones |
| PaddleOCR sin afinar (v5/v6) | OCR reconocedor | Apache 2.0 | 0,77 | 0,81 | Prácticamente inservible en árabe sin fine-tune |
| Gemini-2.0-Flash | VLM propietario | no disponible (propietaria) | 0,01 | 0,06 | Superior en precisión, requiere API externa |
| GPT-4o | VLM propietario | no disponible (propietaria) | 0,23 | 0,08 | Mejor en documentos que en patsocr |
| Qari | VLM especializado en árabe | no disponible | 0,00 | 0,52 | Sobreajuste sospechado en patsocr; se derrumba en isippt |
| AIN-7B | VLM árabe | no disponible | 0,26 | 0,36 | Modelo más grande y menos preciso en OCR |

## Limitaciones y advertencias

- Brecha de dominio en árabe histórico: 50,3 % de CER en `historyar`; no apto para manuscritos antiguos ni documentos con fuerte diacritización y papel degradado.
- El modelo se entrenó exclusivamente con datos sintéticos (800k líneas generadas); la generalización a escaneos reales degradados está limitada por el realismo de esa síntesis.
- La cabeza de reconocimiento se reinicializó aleatoriamente sobre un backbone sin prior árabe; el checkpoint publicado corresponde a la época 11, no a un entrenamiento convergido en régimen óptimo.
- Ambigüedad de "decode-mirror" en líneas con dígitos occidentales o corchetes: la reordenación visual-lógica puede producir penalizaciones en el scorer aunque el texto sea correcto.
- Solo árabe; no maneja texto bilingüe, latino ni CJK dentro de la misma línea.
- No hay cuantizaciones publicadas ni benchmarks de latencia, por lo que el dimensionamiento en producción debe validarse empíricamente.
- Las cifras v5→v6 de la study no son una ablación limpia de backbone: la rama v6 usó un corpus mayor y mejorado (800k frente a 500k, fuentes de display y fondos texturizados).
- Licencia Apache 2.0 permisiva para uso comercial, pero al derivar de PaddleOCR conviene revisar las licencias de los modelos base y de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medyas/arabic_PP-OCRv6_small_rec
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Modelo de referencia v5 (línea base etiquetada): https://huggingface.co/medyas/arabic_PP-OCRv5_mobile_rec
- Corpus v1 publicado: https://huggingface.co/datasets/medyas/arabic-ocr-printed-500k
- Artículo KITAB-Bench: https://arxiv.org/abs/2502.14949
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
