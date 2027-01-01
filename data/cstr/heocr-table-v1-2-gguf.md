# cstr/heocr-table-v1.2-GGUF

## Resumen

heocr-table-v1.2-GGUF es la conversión nativa a formato GGUF del modelo HeOCR/heocr-reader-table, un sistema de reconocimiento óptico de caracteres (OCR) especializado en texto hebreo con estructura de tablas. Lo publica el usuario cstr y está pensado para el motor `heocr_crnn` (id 32, `--ocr-engine heocr-crnn`) del runtime CrispEmbed. El modelo resuelve la transcripción de líneas de texto hebreo renderizadas en tablas a 48 píxeles de altura, devolviendo texto decodificado mediante CTC voraz.

El artefacto original es un grafo ONNX de 16.933.302 bytes (`heocr-reader-table-v1.2.onnx`) y esta redistribución ofrece dos ficheros GGUF: F16 (17.044.608 bytes) y Q8_0 (9.971.968 bytes). Los pesos suman 8.434.091 parámetros según los metadatos del Hub. La licencia es Apache-2.0 tanto en el upstream como en esta redistribución, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero específica: no existe una oferta amplia de OCR GGUF nativo para hebreo con tablas, y esta conversión permite ejecutar el reconocedor dentro de CrispEmbed sin depender de ONNX Runtime, con paridad de etapas verificada frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN `heocr.crnn.line.v1`: 6 convoluciones 3x3 (320 canales) + 6 capas transformer (FFN 1280, 8 cabezas, head_dim 40) + cabeza CTC |
| Parámetros totales | 8.434.091 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo OCR de líneas, sin ventana de contexto textual; anchura de entrada entre 4 y 2048 px tras redimensionado) |
| Tipos de cuantización | F16 y Q8_0 (los GGUF publicados); en el barrido del autor se probaron además Q6_K, Q5_K, Q4_K, Q4_0 e IQ4_NL, que degradan la decodificación |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ONNX como artefacto upstream) |

## Arquitectura y entrenamiento

La arquitectura es un CRNN de una sola línea: entrada en escala de grises normalizada como `1 - pixel/255` con altura fija de 48 px, seis convoluciones 3x3 que elevan a 320 dimensiones, seis capas transformer con FFN de 1280, 8 cabezas y head_dim 40, y salida de logits CTC sin procesar sobre 171 clases (la clase 0 es el token blank). El preprocesado redimensiona con Pillow en modo bilineal a `(clamp(ceil(w*48/h) redondeado al alza a múltiplo de 4, 4, 2048), 48)`. La decodificación es CTC voraz con confianza softmax sobre los fotogramas no blank, umbral `min_confidence` de 0.944, y limpieza posterior de caracteres redondos, samekh y orden canónico de marcas.

No hay entrada de convención, ni modelo de lenguaje de caracteres, ni prior de palabras en esta familia. Los detalles de datos de entrenamiento (volumen de tokens, composición del dataset, si hubo ajuste por refuerzo o preferencias) no están disponibles en la información proporcionada; la model card remite a `UPSTREAM.md` para esos datos. La innovación técnica destacable es la conversión nativa a GGUF con verificación de paridad por etapas frente a ONNX Runtime: 61 etapas, 0 fallos en F32 y F16, texto decodificado idéntico y 0 discrepancias de argmax por fotograma.

## Capacidades

- OCR de líneas de texto hebreo renderizado en tablas a 48 px de altura.
- Salida de texto plano mediante decodificación CTC voraz, con puntuación de confianza por fotograma y umbral de 0.944.
- Limpieza lingüística posterior: normalización de caracteres redondos, samekh y reordenación canónica de marcas (niqqud).
- Procesado de anchuras variables, desde 4 hasta 2048 px tras el redimensionado.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento en varios pasos.
- Monolingüe en hebreo; no hay capacidades multilingües.
- No dispone de modo de pensamiento (etiquetas think), visión general, audio ni generación de código.
- No incorpora modelo de lenguaje de caracteres ni prior léxico: la única fuente de corrección son las heurísticas de limpieza posteriores.

## Casos de uso

- Digitalización de tablas hebreas escaneadas: el modelo procesa cada línea recortada de la tabla a 48 px de altura y devuelve el texto con confianza por fotograma, útil para pipelines de archivo documental en hebreo.
- Pipeline OCR dentro de CrispEmbed: activando `--ocr-engine heocr-crnn` o la variable `CRISPEMBED_HEOCR_CRNN=1`, el modelo se selecciona por arquitectura GGUF con el parámetro `-m`, sin necesidad de ONNX Runtime.
- Indexación de documentos hebreos para búsqueda: transcribir líneas de PDF con tablas (presupuestos, inventarios, extractos) y alimentar un índice full-text o un embedding posterior.
- Extracción de campos en formularios hebreos tabulados: con la confianza de 0.944 por fotograma se pueden marcar líneas para revisión humana cuando la confianza cae por debajo del umbral.
- Verificación de conversiones GGUF: el fichero Q8_0 sirve como referencia conservadora (9,97 MB) para comparar decodificación frente a F16 en entornos con memoria limitada.
- Despliegue en CPU: al ser un modelo de 8,43 M de parámetros y 10 MB en Q8_0, es viable en servidores sin GPU o en dispositivos embebidos para OCR de líneas hebreas en tiempo casi real.
- Evaluación comparativa de cuantizaciones: el barrido del autor (F16/Q8_0/Q6_K/Q5_K/Q4_K/Q4_0/IQ4_NL) sobre 6 líneas de desarrollo permite reproducir el estudio de degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas OCR estándar como CER/WER). Lo único documentado es la evidencia cualitativa y de paridad del autor:

| Prueba | Resultado |
|---|---|
| Paridad por etapas vs ONNX Runtime (F32) | 61 etapas, 0 fallos, texto decodificado idéntico, 0 discrepancias de argmax por fotograma |
| Paridad por etapas vs ONNX Runtime (F16) | 61 etapas, 0 fallos, texto decodificado idéntico, 0 discrepancias de argmax por fotograma |
| Barrido de cuantización (6 líneas de desarrollo Rivok) | F16 y Q8_0 conservan las 6 líneas decodificadas; Q8_0 con `+head_f32` tiene 0 flips de argmax por fotograma |
| Q8_0 vs F16 | 1/953 flips de argmax por fotograma; cos_global de logits mínimo 0.9999921 |

## Requisitos de hardware

- VRAM estimada: menos de 100 MB en F16 (17 MB de pesos más activaciones de las 6 capas transformer sobre 48 px de altura) y alrededor de 30–50 MB en Q8_0 (10 MB de pesos). Cabe en cualquier GPU de consumo, integrada o incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier RTX 4090, A100 o H100 lo ejecuta con holgura, pero el despliegue típico es en CPU.
- Cabe en GPU de consumo: sí, en todas, incluidas GPU integradas y Apple Silicon.
- Opciones de despliegue: runtime CrispEmbed (`--ocr-engine heocr-crnn`, `CRISPEMBED_HEOCR_CRNN=1`, `-m` con el GGUF); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, al ser un modelo OCR CRNN y no un LLM.
- Latencia y throughput: no disponibles en la información proporcionada; la evidencia del autor se ejecutó en CPU local el 2027-01-01 sin cifras de tiempo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos OCR comparables en la misma categoría (OCR hebreo con tablas en GGUF) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos del modelo ni del dataset de entrenamiento.
- Riesgo de alucinación: al ser un OCR sin modelo de lenguaje de caracteres ni prior de palabras, los errores se manifiestan como sustituciones de caracteres o líneas vacías cuando la confianza cae, no como texto inventado semánticamente.
- Limitación de contexto e idioma: monolingüe en hebreo, altura de entrada fija a 48 px y anchura máxima de 2048 px tras el redimensionado; líneas más anchas se recortan o degradan.
- La cuantización agresiva por debajo de Q8_0 degrada la decodificación: según el barrido del autor, Q6_K, Q5_K, Q4_K, Q4_0 e IQ4_NL no conservan las 6 líneas de desarrollo, por lo que Q8_0 es el mínimo recomendado en producción.
- El umbral `min_confidence` de 0.944 es fijo en la decodificación documentada; ajustarlo cambia el comportamiento y no se aportan datos de su efecto.
- Restricciones de licencia: Apache-2.0 en el upstream y en esta redistribución; se debe conservar LICENSE y NOTICE. Las lecturas son del modelo, no de CrispEmbed, y los detalles de datos y licencia de entrenamiento están en `UPSTREAM.md` del repositorio upstream.
- Caveat de producción: el modelo está pensado para líneas recortadas de tablas, no para páginas completas; requiere un detector de líneas previo. No hay soporte declarado en motores estándar como llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub, lo que sugiere que los ficheros GGUF podrían no estar aún materializados o que los metadatos están incompletos.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/heocr-table-v1.2-GGUF
- Modelo base: https://huggingface.co/HeOCR/heocr-reader-table
- ONNX upstream (revisión `823f29079553903ebbebc3d8dff60ea280f7d646`): `heocr-reader-table-v1.2.onnx`, SHA-256 `86a1fa32c2577c47ef88a48432130165a488af6215089cd29b9843c80f5c1622`
- Repositorio CrispEmbed (conversor `models/convert-heocr-crnn-to-gguf.py`, runtime `src/heocr_crnn_ocr.cpp`, evidencia `tests/results/heocr-crnn/20270101/`): no disponible como URL en la información proporcionada
