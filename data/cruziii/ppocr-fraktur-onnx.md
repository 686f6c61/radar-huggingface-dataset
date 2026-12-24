# cruziii/ppocr-fraktur-onnx

## Resumen

PP-OCRv6 Fraktur ONNX es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto impresas en escritura fraktur o blackletter alemana histórica. Lo desarrolla el usuario cruziii y parte del reconocedor `PP-OCRv6_small_rec` de PaddleOCR (arquitectura PPLCNetV4 + SVTR + CTC), afinado sobre impresos alemanes históricos y exportado a ONNX con un vocabulario diplomático de 152 caracteres.

Su relevancia radica en tres factores: es extremadamente compacto (5,95 MB en FP16 y 11,80 MB en FP32), funciona 100 % en local sobre CPU x86 sin GPU (entre 39 y 69 líneas por segundo) y conserva glifos históricos como `ſ`, `aͤ`, `oͤ`, `uͤ`, `⸗` y `ꝛ` de forma nativa. Resuelve un problema clásico de las humanidades digitales: la digitalización fiable de corpus alemanes impresos entre los siglos XVI y XX, donde los modelos OCR genéricos fallan de forma severa (Tesseract v5 registra un 21,42 % de CER en prensa histórica).

El modelo se distribuye junto con un detector de líneas específico para fraktur (`fraktur_det_r2.onnx`, 2,35 MB) y un diccionario UTF-8 de 540 bytes. Incluye una demo en WebAssembly en Hugging Face Spaces y forma parte de un conjunto de cuatro modelos OCR históricos del mismo autor (fraktur, griego antiguo, antiqua y hebreo con niqqud).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PaddleOCR `PP-OCRv6_small_rec` (PPLCNetV4 + SVTR + CTC), reconocedor de líneas de texto |
| Parámetros totales | No disponible (tamaño de fichero: 5,95 MB FP16, 11,80 MB FP32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada `float32[batch, 3, 48, W]` con anchura dinámica `W` y salida `float32[batch, T, 154]` con `T ≈ W // 8` |
| Tipos de cuantización | FP16 (pesos) con E/S FP32; FP32 |
| Idiomas soportados | Alemán (`de`), con vocabulario diplomático de 152 caracteres históricos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ppocrv6_fraktur_fp16.onnx`, `ppocrv6_fraktur_fp32.onnx`), detector `fraktur_det_r2.onnx`, diccionario `fraktur_dict.txt` |

Detalles adicionales de la entrada y la salida:

- Orden de canales BGR, redimensionado a altura 48 conservando la relación de aspecto y normalización `(pixel - 127,5) / 127,5`.
- Decodificación CTC voraz: índice `0` = blank, `1..152` = caracteres de `fraktur_dict.txt`, índice `153` = espacio.
- Ambos ficheros ONNX se plegaron por constantes (de 1.060 a 503 nodos) y se verificaron frente a los pesos originales de Paddle con un 100,00 % de coincidencia exacta de caracteres sobre 1.500 líneas de test.

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas basado en la arquitectura de PaddleOCR `PP-OCRv6_small_rec`, que combina un backbone PPLCNetV4, un módulo de atención y modelado de secuencia SVTR y una cabeza CTC. No es un transformer generativo ni un modelo visión-lenguaje: produce directamente una secuencia de etiquetas de caracteres a partir de la imagen de una línea, lo que permite que el tamaño del checkpoint se mida en megabytes y no en cientos de millones de parámetros.

El ajuste fino se realizó sobre impresos alemanes históricos empleando GT4HistOCR como conjunto de datos de referencia y un vocabulario diplomático de 152 símbolos, lo que permite emitir directamente grafías históricas en lugar de normalizarlas. No se dispone de información sobre el número de tokens o líneas de entrenamiento, la composición exacta del dataset ni sobre el uso de RLHF o DPO (no aplica en un modelo discriminativo de OCR). Tampoco se documentan innovaciones como decodificación especulativa; la optimización se centra en el plegado de constantes y la exportación a ONNX para inferencia CPU.

El autor publica también un detector de líneas dedicado (`fraktur_det_r2.onnx`, multiescala), cuyo uso reduce un 27,9 % el CER a página completa sobre VD-SBB. A modo de referencia, la ficha del autor incluye una nota sobre una evaluación de muestra extremo a extremo en cinco páginas escaneadas de una edición de 1857 de los cuentos de Grimm (9.716 caracteres), aunque el dato numérico de esa evaluación queda truncado en la información disponible.

## Capacidades

- Reconocimiento de texto impreso en escritura fraktur o blackletter alemana a nivel de línea, con salida de transcripción diplomática.
- Conservación nativa de glifos históricos: `ſ` (s larga), diacríticos vocálicos (`aͤ`, `oͤ`, `uͤ`), doble guion `⸗` y `ꝛ` (r rotunda).
- Vocabulario fijo de 152 caracteres, más blank y espacio (154 clases en la salida).
- Detección de líneas específica para fraktur mediante un modelo ONNX auxiliar multiescala.
- Inferencia 100 % offline con ONNX Runtime, sin envío de datos a servicios externos.
- Funcionamiento sobre CPU x86 sin GPU, con rendimiento de aproximadamente 39 a 69 líneas por segundo en FP32.
- Compatibilidad con ecosistemas PaddleOCR y RapidOCR para el preprocesado y el pipeline de detección.
- Demo ejecutable en navegador mediante WebAssembly sin subir ficheros.
- No dispone de tool calling, ni de modo de razonamiento, ni de capacidades de visión general más allá del OCR de líneas, ni de generación de texto libre.

## Casos de uso

- Digitalización de libros impresos en fraktur: el modelo reconoce líneas de impresos alemanes históricos conservando la ortografía original, lo que permite generar transcripciones diplomáticas fieles para ediciones críticas sin postprocesado manual de glifos.
- Proyectos de humanidades digitales con presupuesto de cómputo nulo: al ejecutarse íntegramente en CPU a decenas de líneas por segundo y ocupar menos de 12 MB, se puede procesar un corpus completo en un portátil o un servidor sin GPU.
- Digitalización de prensa histórica alemana: el modelo obtuvo un 3,87 % de CER en modo zero-shot sobre el conjunto `lines_fraktur` de BnL Historical Newspapers (3.507 líneas), por delante de TrOCR zero-shot (35,98 %) y de Tesseract v5 (21,42 %).
- Integración en pipelines de digitalización de bibliotecas y archivos: el par detector (`fraktur_det_r2.onnx`) más reconocedor encaja en flujos OCR-D para segmentar y transcribir páginas escaneadas de los siglos XVI a XVIII.
- Aplicaciones de escritorio y móviles offline: los ficheros de 5,95 MB en FP16 caben en cualquier bundle de aplicación, lo que habilita visores de PDF con OCR para libros antiguos sin conexión (el autor distribuye la aplicación ShelfPDF para Windows).
- Enriquecimiento de catálogos y búsqueda en colecciones: transcribir automáticamente portadas, encabezados y pies de página de catalogaciones antiguas permite indexar títulos en fraktur para su recuperación posterior.
- Investigación sobre historia de la tipografía y de la lengua: el vocabulario diplomático y la conservación de formas históricas facilitan estudios cuantitativos sobre evolución ortográfica (por ejemplo, el uso de la s larga) a partir de corpus masivos.
- Evaluación comparativa de motores OCR: el modelo sirve como referencia ligera de CPU en experimentos que comparan arquitecturas de OCR histórica frente a modelos entrenados en dominio.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente en el model-index).

Prueba en dominio sobre GT4HistOCR (conjunto de test completo, 27.254 líneas):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| OCR de líneas de fraktur alemán histórico (test en dominio, held-out) | GT4HistOCR, test completo (27.254 líneas) | CER (%) | 0,62 |

Evaluación zero-shot sobre BnL Historical Newspapers (`lines_fraktur`, 3.507 líneas de test). Las puntuaciones de las líneas base están citadas por el autor del paper de ICDAR 2026 (Agbeti-Messan et al., tabla 5):

| Modelo | Entrenado en BnL | Tamaño / parámetros | CER (%) | Fuente |
|---|---|---|---:|---|
| VAN | Sí (en dominio, 9.817 líneas) | 2,4 M (GPU) | 3,01 | ICDAR 2026 (tabla 5) |
| Mamba-AR | Sí (en dominio, 9.817 líneas) | 14,1 M (GPU) | 3,05 | ICDAR 2026 (tabla 5) |
| DAN | Sí (en dominio, 9.817 líneas) | 3,1 M (GPU) | 3,06 | ICDAR 2026 (tabla 5) |
| PP-OCRv6 Fraktur ONNX (este modelo) | No (zero-shot) | 5,95 MB FP16 / 11,8 MB FP32 (CPU) | 3,87 (raw con `ſ`: 6,91) | Evaluación local directa con C++ ORT |
| TrOCR (ajustado) | Sí (en dominio en BnL) | ~334 M (GPU) | 4,71 | ICDAR 2026 (tabla 5) |
| DANIEL (ajustado) | Sí (en dominio en BnL) | ~146,5 M (GPU) | 6,18 | ICDAR 2026 (tabla 5) |
| PERO-OCR (`pero_eu_cz_print_newspapers_2022-09-26`) | No (zero-shot, prensa europea) | CNN-BiLSTM preentrenado | 15,73 | ICDAR 2026 (tabla 5) |
| Tesseract v5 | No (zero-shot) | LSTM genérico | 21,42 | ICDAR 2026 (tabla 5) |
| TrOCR (zero-shot) | No (zero-shot) | ~334 M | 35,98 | ICDAR 2026 (tabla 5) |

Nota sobre normalización: como el modelo emite glifos diplomáticos (`ſ`, `⸗`) y la referencia de BnL usa `s` y comillas modernas, el 3,87 % corresponde a una alineación estándar `ſ→s` / guion / comillas (`norm_full`). Sin ninguna normalización (`raw_all`), la salida diplomática obtiene un 6,91 % de CER.

Evaluaciones zero-shot adicionales (corpus nunca vistos en entrenamiento):

| Corpus | Periodo y género | Granularidad | Muestra | CER (%) |
|---|---|---|---:|---:|
| OCR-D-GT-VD-SBB | Siglos XVI-XVIII, Biblioteca Estatal de Berlín | Línea única (rec) | 300 líneas (12.982 caracteres) | 10,42 moderno (11,51 diplomático) |
| NZZ-black-letter-gt | 1780-1947, periódico suizo (ruidoso) | Línea única (rec) | 300 líneas (11.426 caracteres) | 13,99 moderno (16,05 diplomático) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier configuración; los pesos ocupan 5,95 MB en FP16 y 11,80 MB en FP32, y el consumo real depende sobre todo de la resolución de entrada y del tamaño de lote.
- GPU recomendadas: no se requiere GPU. En caso de usarla, cualquier GPU con soporte CUDA para ONNX Runtime (A100, H100, RTX 4090, RTX 3090, etc.) sirve; no hay requisitos específicos de VRAM más allá de la memoria de activaciones.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en iGPU y dispositivos móviles con ONNX Runtime; el caso de uso principal declarado es CPU x86.
- Opciones de despliegue: ONNX Runtime (el modelo está verificado con un backend C++ ORT), WebAssembly en navegador, integración en pipelines PaddleOCR y RapidOCR para detección y preprocesado, y aplicaciones de escritorio.
- Latencia y throughput: aproximadamente 39 a 69 líneas por segundo en CPU x86 con el fichero FP32, que según el autor es aproximadamente 1,4 veces más rápido que el FP16 en CPU. No se publican datos de latencia por línea ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto o cobertura | CER en prensa histórica (zero-shot salvo indicación) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| PP-OCRv6 Fraktur ONNX (este modelo) | 5,95 MB FP16 / 11,8 MB FP32 | Línea de texto fraktur, 152 caracteres diplomáticos | 3,87 (BnL, zero-shot) | Apache 2.0 | Hugging Face, demo WebAssembly, app de escritorio |
| TrOCR (ajustado en BnL) | ~334 M | Línea de texto, orientado a inglés contemporáneo | 4,71 (en dominio) | No disponible en la información proporcionada | Disponible en Hugging Face |
| PERO-OCR (`pero_eu_cz_print_newspapers_2022-09-26`) | CNN-BiLSTM preentrenado, tamaño no disponible | Línea de texto, prensa europea | 15,73 | No disponible en la información proporcionada | Disponible para descarga |
| Tesseract v5 | LSTM genérico, tamaño no disponible | Línea o página, multilingüe | 21,42 | Apache 2.0 | Ampliamente disponible |
| DANIEL (ajustado en BnL) | ~146,5 M | Línea de texto, histórico | 6,18 (en dominio) | No disponible en la información proporcionada | Disponible en Hugging Face |

Ventajas clave del modelo frente a las alternativas: entre uno y dos órdenes de magnitud menos de tamaño que TrOCR o DANIEL, ejecución en CPU y un CER competitivo en modo zero-shot sin entrenamiento en el dominio de destino. Alternativas del mismo autor para otros alfabetos históricos se agrupan en `cruziii/ppocr-historical-ocr-onnx`.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente para alemán impreso en fraktur; no debe esperarse buen rendimiento en manuscritos, en tipografías antiqua modernas, en otros idiomas ni en documentos con rotaciones o deformaciones severas.
- Riesgo de alucinación en sentido OCR (sustituciones de caracteres): en corpus ruidosos como prensa suiza de los siglos XVIII-XX el CER sube hasta 13,99 % en modo normalizado y 16,05 % en diplomático, por lo que las transcripciones requieren revisión humana en material degradado.
- Dependencia de la normalización: la comparación justa con referencias modernas requiere aplicar `ſ→s`, unión de guiones y normalización de comillas; sin ella, el CER sobre BnL pasa de 3,87 % a 6,91 %.
- Limitación de contexto y granularidad: es un reconocedor de líneas, no de página completa; necesita un detector de líneas previo (recomendado `fraktur_det_r2.onnx`) y un orden de lectura gestionado por el pipeline.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; conviene revisar la licencia de los corpus de evaluación citados (GT4HistOCR, BnL Historical Newspapers, VD-SBB) si se reutilizan datos.
- Caveats para producción: los resultados del model-index figuran como no verificados (`verified: false`) y las cifras de los modelos comparados provienen de un único paper de ICDAR 2026; el repositorio declara un tamaño de 0,0 GB pese a distribuir ficheros de varios megabytes, y no se documenta la versión mínima de ONNX Runtime ni el hardware exacto de las mediciones de throughput.
- Falta de trazabilidad: no se publican parámetros totales ni detalles del conjunto de entrenamiento, lo que dificulta auditar posibles sesgos de los datos históricos empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cruziii/ppocr-fraktur-onnx
- Demo en Hugging Face Space (WebAssembly): https://huggingface.co/spaces/cruziii/fraktur-ocr-demo
- Colección de modelos OCR históricos (fraktur, griego antiguo, antiqua, hebreo con niqqud): https://huggingface.co/cruziii/ppocr-historical-ocr-onnx
- Aplicación de escritorio ShelfPDF en Microsoft Store: https://apps.microsoft.com/detail/9P26WT27V4T3
- Repositorio GitHub de ShelfPDF: https://github.com/crurui/ShelfPDF
- Página del proyecto sobre OCR de fraktur: https://shelfpdf.com/fraktur-ocr/
- Paper de referencia ICDAR 2026 (arXiv:2604.00725): https://arxiv.org/abs/2604.00725
- Dataset GT4HistOCR: https://huggingface.co/datasets/GT4HistOCR
- Dataset de evaluación BnL Historical Newspapers: https://huggingface.co/datasets/MarcoPerson/bnl-historical-newspaper-ocr
