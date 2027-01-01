# cstr/heocr-modern-v1.1-GGUF

## Resumen

heocr-modern-v1.1-GGUF es la conversión nativa a formato GGUF del modelo HeOCR/heocr-reader-modern (versión 1.1), un modelo de reconocimiento óptico de caracteres (OCR) especializado en hebreo, redistribuido por el usuario cstr para el motor `heocr_crnn` de CrispEmbed. No es un modelo de lenguaje generativo, sino un modelo de visión de tipo CRNN (red convolucional y recurrente) que convierte líneas de texto escaneadas en hebreo a texto transcrito mediante decodificación CTC greedy.

El modelo resuelve la lectura de líneas de texto en hebreo a partir de imágenes en escala de grises de 48 píxeles de altura, con una arquitectura compacta de aproximadamente 8,4 millones de parámetros. Su relevancia radica en la redistribución con licencia Apache-2.0 de un motor OCR hebreo de uso local y ligero, ejecutable en CPU, sin necesidad de modelos de lenguaje auxiliares ni priors de palabras.

La disponibilidad es incipiente: en el momento de la consulta registra 0 descargas y 0 likes, y el repositorio tiene un tamaño muy pequeño (por debajo de 0,1 GB). La model card documenta explícitamente la arquitectura, los procesos de cuantización y la evaluación en un panel acotado de 100 líneas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (`heocr.crnn.line.v1`): 6 convoluciones 3x3 (320d) seguido de 6 capas transformer (FFN 1280, 8 cabezas, head_dim 40), salida CTC cruda con 171 clases (0 = blank) |
| Parámetros totales | 8.434.091 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo OCR por líneas, no generativo) |
| Entrada | Imagen en escala de grises, altura fija de 48 px, normalización `1 - pixel/255`, anchura `clamp(ceil(w*48/h)` redondeada al alza a múltiplo de 4, mínimo 4, máximo 2048 px) |
| Tipos de cuantización | F16 (referencia) y Q8_0 (cuantización conservadora); la model card menciona además evaluaciones con Q6_K, Q5_K, Q4_K, Q4_0 e IQ4_NL |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefactos F16 y Q8_0) |
| Modelo base | `HeOCR/heocr-reader-modern` (revisión `7ca65fcb8852730958cdcaa22084f0a135b40292`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `heocr.crnn.line.v1` y sigue un esquema CRNN con atención de tipo transformer: recibe una línea de texto en escala de grises normalizada como `1 - pixel/255` con 48 px de altura, procesa la imagen con seis convoluciones 3x3 (320 dimensiones de canal), seis capas transformer (FFN de 1280, 8 cabezas, dimensión por cabeza 40) y emite logits CTC crudos sobre 171 clases, donde la clase 0 es el token en blanco. El preprocesado usa Pillow con redimensionado bilineal; la decodificación es CTC greedy con confianza softmax sobre fotogramas no blancos, `min_confidence` de 0,932 y limpieza posterior de letras redondas, samekh y direccionalidad, más ordenación canónica de marcas. No hay entrada de convención, ni modelo de lenguaje de caracteres, ni prior de palabras en esta familia.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, si hubo ajuste fino con RLHF/DPO). La model card indica que los detalles de datos y licencias de entrenamiento están en `UPSTREAM.md` del repositorio del modelo base. La conversión desde ONNX a GGUF se realizó con `models/convert-heocr-crnn-to-gguf.py` y la cuantización con `build/crispembed-quantize`; el motor de ejecución es `src/heocr_crnn_ocr.cpp` de CrispEmbed. La model card reporta paridad por etapas frente a ONNX Runtime (61 etapas, 0 fallos en F32 y F16) y que la cuantización Q8_0 mantiene el texto decodificado idéntico en un barrido de 6 líneas, con 2 inversiones de argmax sobre 953 fotogramas y un coseno global mínimo de logits de 0,9999944.

## Capacidades

- OCR de líneas de texto en hebreo a partir de imágenes en escala de grises.
- Reconocimiento de texto con ordenación canónica de marcas y limpieza posterior de letras redondas, samekh y direccionalidad.
- Decodificación CTC greedy con estimación de confianza por fotograma y umbral mínimo configurable (`min_confidence` 0,932).
- Limpieza de salida específica del hebreo (orden bidireccional de marcas y caracteres especiales).
- Ejecución local en CPU (la evaluación de la model card es en CPU).
- Integración como motor OCR en CrispEmbed (`--ocr-engine heocr-crnn`, variable `CRISPEMBED_HEOCR_CRNN_OCR=1`, archivo `-m` seleccionado por arquitectura GGUF).
- No ofrece generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües fuera del hebreo.

## Casos de uso

- Digitalización de archivos hebreos históricos: se procesan líneas escaneadas en escala de grises, el modelo segmenta y recodifica cada línea con CTC y se vuelcan los textos para búsqueda o corpus. Su idoneidad radica en la limpieza bidi y en el orden canónico de marcas, críticos para el hebreo.
- Lectura de documentos administrativos y formularios en hebreo: OCR de líneas de recibos y formularios sobre CPU en servidores sin GPU, con la ventaja de que solo requiere ~10 MB en Q8_0.
- Procesado por lotes sin GPU: la model card registra un coste medio de 1.080 ms por línea en CPU, adecuado para pipelines nocturnos de digitalización masiva.
- Integración en herramientas de escritorio (CrispEmbed): el motor `heocr_crnn` usa el archivo GGUF directamente, lo que permite incrustar OCR hebreo en aplicaciones locales sin dependencias de ONNX Runtime.
- Verificación de calidad de OCR con umbral de confianza: el campo `min_confidence` (0,932) permite marcar líneas dudosas para revisión manual antes de aceptar la transcripción.
- Recuperación de texto en corpus de investigación: en un panel acotado de 100 líneas (conjunto Rivok/tesseract-heb-rivok-v2-lines, licencia CC-BY-SA-4.0) la model card reporta CER normalizado micro de 0,0201 y macro de 0,0196, y WER normalizado micro de 0,0983, lo que lo hace apto como transductor base en investigación con revisión posterior.
- Normalización de glifos y marcas: el postprocesado canónico de marcas permite usar la salida como paso previo en pipelines de corrección ortográfica o de comparación de ediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta únicamente una evaluación acotada en CPU sobre 100 líneas del conjunto Rivok/tesseract-heb-rivok-v2-lines (licencia CC-BY-SA-4.0):

| Métrica (panel 100 líneas, Rivok) | Resultado |
|---|---|
| CER normalizado micro | 0,0201 |
| CER normalizado macro | 0,0196 |
| CER crudo micro | 0,0538 |
| WER normalizado micro | 0,0983 |
| Tiempo medio por línea (CPU) | 1.080 ms |

No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica, pero la huella de pesos es múltiple del tamaño del archivo (9.971.968 bytes en Q8_0; 17.044.608 bytes en F16), por lo que la memoria necesaria está en el orden de decenas de megabytes; no requiere GPU.
- GPU recomendadas: no se especifican. El modelo está pensado para CPU; la model card documenta evidencia local en CPU.
- Cabida en GPU consumer: no aplica como requisito; por tamaño (8,4 M parámetros) cabría prácticamente en cualquier GPU, pero no se publican datos de ejecución en GPU.
- Opciones de despliegue: motor `heocr_crnn` de CrispEmbed (`--ocr-engine heocr-crnn`, `CRISPEMBED_HEOCR_CRNN_OCR=1`); la conversión se hizo con `models/convert-heocr-crnn-to-gguf.py` y `build/crispembed-quantize`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput: 1.080 ms por línea de media en CPU según la model card; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables dentro de la misma categoría (OCR de hebreo en CRNN/GGUF). La comparativa no está disponible.

## Limitaciones y advertencias

- Especialización estricta en hebreo (`he`): no reconoce otros idiomas.
- No es un modelo generativo: no admite instrucciones, tool calling, agentes, razonamiento ni contexto conversacional.
- Sin modelo de lenguaje de caracteres ni prior de palabras en esta familia: la corrección de errores depende en gran parte del postprocesado y de la confianza CTC.
- Altura de entrada fija a 48 píxeles y anchura limitada a 2048 píxeles (mínimo 4): imágenes con resoluciones extremas requieren ajuste previo.
- La evaluación de calidad se basa en un panel acotado de 100 líneas de un único conjunto (Rivok); el rendimiento fuera de ese dominio (tipografías, escaneos degradados, documentos contemporáneos) no está documentado.
- Las lecturas producidas son del modelo y no de CrispEmbed; los detalles de datos y licencias de entrenamiento remiten a `UPSTREAM.md` del repositorio del modelo base y no se detallan aquí.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia; deben conservarse los avisos de LICENSE y NOTICE del repositorio.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de transcripción, especialmente en líneas con confianza baja; conviene usar el umbral `min_confidence` (0,932) para filtrar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: comunidad y soporte técnico limitados.
- La cuantización Q8_0 presenta 2 inversiones de argmax sobre 953 fotogramas respecto a F16; si se requiere identidad exacta por fotograma, la model card menciona la variante `+head_f32`.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/cstr/heocr-modern-v1.1-GGUF
- Modelo base: https://huggingface.co/HeOCR/heocr-reader-modern
- Panel de evaluación mencionado (Rivok/tesseract-heb-rivok-v2-lines): https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Documentación de CrispEmbed (motor `heocr_crnn`, converters, evidencia): en el repositorio de CrispEmbed citado en la model card; no se proporciona URL directa en la información disponible.
- No se han encontrado otros enlaces relevantes en la búsqueda web (los resultados obtenidos tratan sobre el término CSTR en química y rehabilitación psicosocial, sin relación con este modelo).
