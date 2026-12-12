# mlboydaisuke/PP-OCRv5-OpenVINO

## Resumen

PP-OCRv5-OpenVINO es una conversión del sistema de reconocimiento óptico de caracteres PP-OCRv5 de PaddleOCR a formatos ejecutables sobre hardware Intel: ONNX (opset 17), OpenVINO IR con pesos fp32 y blobs precompilados para la NPU Intel AI Boost. El autor, mlboydaisuke, parte de la versión LiteRT publicada por litert-community y la reempaqueta para que pueda ejecutarse en NPU, GPU integrada y CPU de procesadores Intel Core Ultra, además de ofrecer los ficheros ONNX para otros runtimes.

El paquete incluye dos grafos independientes que componen el pipeline clásico de OCR: `ppocr_det_fp16`, encargado de la detección de cajas de texto, y `ppocr_rec_fp16`, encargado del reconocimiento de las cadenas dentro de cada caja. No es un modelo generativo ni un transformer de lenguaje: son redes convolucionales ligeras de 17,7 MB y 33,8 MB respectivamente en formato ONNX, pensadas para inferencia de baja latencia en el borde.

Su relevancia actual radica en que demuestra latencias de un dígito de milisegundos en NPU Intel (8,29 ms para detección y 4,95 ms para reconocimiento en un Core Ultra 9 386H), con verificación numérica frente a la salida de referencia en CPU fp32. Es, por tanto, una pieza útil para integrar OCR en aplicaciones de escritorio o pipelines locales sin depender de GPU dedicada ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales de detección y reconocimiento de texto (PP-OCRv5), exportadas a ONNX opset 17 y OpenVINO IR |
| Parametros totales | No disponible (tamaños de fichero: 17,7 MB detección ONNX; 33,8 MB reconocimiento ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Pesos fp32 en el IR de OpenVINO; ONNX derivado de fp16; blobs NPU precompilados |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, OpenVINO IR (.xml/.bin) y blobs NPU (.blob) |

## Arquitectura y entrenamiento

El modelo reproduce la arquitectura de PP-OCRv5, el sistema de OCR de PaddleOCR, en su variante LiteRT. Se compone de dos etapas secuenciales: un detector de texto que localiza las regiones con contenido textual y un reconocedor que transcribe cada región recortada. Ambos grafos se convirtieron desde TFLite a ONNX con tf2onnx 1.17.0 y posteriormente a OpenVINO IR.

La conversión requirió un parche de una línea sobre el manejador de tf2onnx 1.17.0, que descartaba el sesgo de dos capas FULLY_CONNECTED del reconocedor; sin ese arreglo las salidas no coincidían con el `.tflite` original. Tras el parche, las salidas ONNX alcanzan coseno ≥ 0,9999 frente al TFLite de referencia en CPU. Los blobs NPU se compilaron con OpenVINO 2026.4.1 y el driver Intel NPU 32.0.100.4841. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni sobre si hubo ajuste fino adicional.

## Capacidades

- Detección de regiones de texto en imágenes mediante `ppocr_det_fp16`.
- Reconocimiento de cadenas de texto dentro de cada caja detectada mediante `ppocr_rec_fp16`.
- Ejecución en NPU Intel AI Boost, GPU integrada Intel, CPU Intel y GPU NVIDIA (vía ONNX Runtime CUDA EP).
- Exportación a ONNX para su uso con ONNX Runtime (CPU EP, CUDA EP, OpenVINO EP) y a OpenVINO IR.
- Blobs NPU precompilados para evitar la compilación en tiempo de carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre: es un pipeline de OCR puro.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentos en escritorio: integrar los dos grafos en una aplicación local que procese facturas o formularios escaneados, aprovechando la NPU del portátil para no consumir batería con la GPU dedicada.
- Extracción de texto en tiempo real desde capturas de pantalla: con 8,29 ms de detección y 4,95 ms de reconocimiento por ejecución en NPU, es viable procesar fotogramas continuos en herramientas de accesibilidad o traducción en pantalla.
- Procesamiento por lotes en servidores sin GPU: usar el ONNX con ONNX Runtime CPU EP (62,66 ms detección y 17,68 ms reconocimiento por ejecución) en máquinas Intel convencionales donde no hay acelerador dedicado.
- OCR en dispositivos móviles con Qualcomm: los mismos ficheros ONNX compilados por Qualcomm AI Hub alcanzan 7,24 ms en la NPU del Snapdragon X2 Elite y 7,05 ms en la del Galaxy S26 para detección, lo que permite apps de digitalización sin backend.
- Preprocesado de pipelines de datos: alimentar un sistema de indexación o búsqueda documental extrayendo texto de PDFs e imágenes antes de pasarlo a un modelo de lenguaje o a un motor de búsqueda.
- Automatización de archivo y clasificación documental: combinar la detección y el reconocimiento con reglas de negocio para etiquetar documentos entrantes según su contenido textual.
- Integración en herramientas de línea de comandos: empaquetar los blobs NPU en un CLI de OCR para equipos Intel Core Ultra, con carga de 0,01 s y 0,02 s respectivamente.

## Benchmarks y rendimiento

Latencia medida por el autor en un MSI Stealth 16 AI+ con Core Ultra 9 386H, RTX 5080 Laptop a 95 W y Windows 11, mediana de 30 ejecuciones (numpy a numpy), con verificación de coseno frente a la salida de referencia en CPU fp32.

| Grafo | Procesador | Runtime | ms | Carga (s) | Verificación |
|---|---|---|---|---|---|
| ppocr_det_fp16 | Intel AI Boost NPU | OpenVINO 2026.4.1 (blob) | 8,29 | 0,01 | PASS (cos ≥ 0,9996) |
| ppocr_det_fp16 | Intel AI Boost NPU | ONNX Runtime + OpenVINO EP | 8,35 | 311,11 | FAIL (cos 0,2421) |
| ppocr_det_fp16 | Intel iGPU | ONNX Runtime + OpenVINO EP | 10,92 | 2,06 | FAIL (cos 0,9848) |
| ppocr_det_fp16 | RTX 5080 Laptop | ONNX Runtime CUDA EP | 9,12 | 1,37 | PASS (cos ≥ 0,9999) |
| ppocr_det_fp16 | Core Ultra 9 386H CPU | ONNX Runtime CPU EP | 62,66 | 0,33 | referencia |
| ppocr_det_fp16 | Snapdragon X2 Elite NPU | Qualcomm AI Hub (QNN) | 7,24 | 0,39 | no comparado |
| ppocr_det_fp16 | Galaxy S26 NPU | Qualcomm AI Hub (QNN) | 7,05 | 0,17 | no comparado |
| ppocr_rec_fp16 | Intel AI Boost NPU | OpenVINO 2026.4.1 (blob) | 4,95 | 0,02 | PASS (cos ≥ 0,9999) |
| ppocr_rec_fp16 | Intel AI Boost NPU | ONNX Runtime + OpenVINO EP | 4,36 | 7,39 | PASS (cos ≥ 0,9999) |
| ppocr_rec_fp16 | Intel iGPU | ONNX Runtime + OpenVINO EP | 2,55 | 1,43 | PASS (cos ≥ 0,9999) |
| ppocr_rec_fp16 | RTX 5080 Laptop | ONNX Runtime CUDA EP | 8,29 | 1,24 | PASS (cos ≥ 0,9999) |
| ppocr_rec_fp16 | Core Ultra 9 386H CPU | ONNX Runtime CPU EP | 17,68 | 0,24 | referencia |

No se han publicado métricas de precisión OCR (exactitud de caracteres o palabras) en la información disponible; los datos anteriores son exclusivamente de latencia y consistencia numérica.

## Requisitos de hardware

- Huella en disco mínima: 0,1 GB para el repositorio completo.
- NPU Intel AI Boost: requiere OpenVINO 2026.4.1 y driver Intel NPU 32.0.100.4841 para importar los blobs; con otras versiones hay que recompilar el IR.
- GPU integrada Intel: funciona con ONNX Runtime + OpenVINO EP, con latencias de 10,92 ms (detección) y 2,55 ms (reconocimiento).
- CPU Intel: opción de referencia con ONNX Runtime CPU EP, 62,66 ms y 17,68 ms por ejecución.
- GPU NVIDIA: funciona con ONNX Runtime CUDA EP; usar el ONNX en fp32 (el fp16 produce NaN en el detector según las pruebas del autor).
- No requiere GPU de consumo para funcionar en NPU o iGPU; cabe en cualquier portátil con Core Ultra.
- Opciones de despliegue: OpenVINO Runtime (blobs o IR), ONNX Runtime con CPU EP, CUDA EP u OpenVINO EP, y compilación QNN vía Qualcomm AI Hub para Snapdragon.
- Throughput estimado: en NPU Intel, aproximadamente 120 detecciones por segundo y 200 reconocimientos por segundo en ejecución aislada; el rendimiento real del pipeline completo depende del número de cajas por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv5-OpenVINO | OCR convolucional (det + rec) | 17,7 MB + 33,8 MB ONNX | No aplica | Apache 2.0 | Hugging Face, GitHub |
| litert-community/PP-OCRv5-LiteRT | OCR convolucional (det + rec) | No disponible | No aplica | No disponible en la información | Hugging Face |
| PaddleOCR PP-OCRv5 original | OCR convolucional (det + rec) | No disponible | No aplica | Apache 2.0 | Repositorio PaddleOCR |

No se dispone de datos de benchmarks de precisión que permitan comparar la calidad de reconocimiento frente a alternativas como Tesseract o EasyOCR; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de OCR, no de lenguaje: no genera texto libre, no razona y no admite instrucciones en lenguaje natural.
- Los blobs NPU están atados a OpenVINO 2026.4.1 y al driver 32.0.100.4841; en otras versiones hay que recompilar el IR, lo que añade complejidad operativa.
- El ONNX fp16 del detector produce NaNs en CUDA EP según las pruebas del autor; debe usarse el ONNX en fp32 en esa ruta.
- El ONNX Runtime con OpenVINO EP falla la verificación numérica en detección (cos 0,2421 en NPU y 0,9848 en iGPU), por lo que no es una ruta fiable para ese grafo.
- El sesgo de dos capas FULLY_CONNECTED del reconocedor se perdió en la conversión original de tf2onnx 1.17.0; los ficheros de este repositorio incorporan el parche, pero conversiones propias sin él darán salidas incorrectas.
- No hay información sobre sesgos, cobertura de idiomas ni tasas de alucinación (concepto no aplicable a OCR, pero sí la tasa de error de carácter, que no se reporta).
- Sin métricas de precisión publicadas: no se puede garantizar la calidad de transcripción en dominios específicos sin evaluación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LiteRT y del PP-OCRv5 original antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/PP-OCRv5-OpenVINO
- Modelo base LiteRT: https://huggingface.co/litert-community/PP-OCRv5-LiteRT/tree/f4bcc36c81910abb1acf2401d07a570e6fa37a32
- Repositorio GitHub con scripts y metodología: https://github.com/john-rocky/windows-zoo
