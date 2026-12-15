# anan19990108/pp-ocrv6-tiny-det-640-htp

## Resumen

pp-ocrv6-tiny-det-640-htp es una conversión y cuantización del detector de texto PP-OCRv6 Tiny de PaddlePaddle, publicada por el usuario anan19990108. El modelo detecta regiones de texto en imágenes de 640 × 640 píxeles y se distribuye en múltiples formatos: ONNX (FP32 e INT8 W8A8), TFLite (referencia en coma flotante e INT8) y contextos nativos QNN para el acelerador HTP v73 del SoC Qualcomm QCS8550. El objetivo es desplegar detección de texto en dispositivos edge con aceleración NPU, manteniendo el pipeline de preprocesado y decodificación de polígonos en el host.

El modelo deriva del checkpoint `inference.onnx` de PaddlePaddle/PP-OCRv6_tiny_det_onnx (revisión `2ba1506c0380b8f0b03dd142459aac66d4421f6c`), bajo licencia Apache-2.0. Su relevancia radica en que ofrece artefactos listos para ejecutar en hardware Qualcomm con cuantización INT8 verificada: los tiempos de inferencia en HTP pasan de unos 24,4 ms (p50, FP32) a unos 10,3 ms (p50, INT8) en ONNX QNN EP, y de 7,8 ms a 2,4 ms en TFLite QNN. El repositorio ocupa 0,0 GB y los ficheros individuales pesan entre 0,65 MB y 1,85 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de texto de PP-OCRv6 Tiny (red neuronal convolucional de detección de regiones de texto; detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | FP32, INT8 W8A8 (QDQ en ONNX; INT8 nativo en TFLite y QNN) |
| Idiomas soportados | No disponible (la detección de regiones de texto es independiente del idioma; el reconocimiento no forma parte de este modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32, INT8), TFLite (float, INT8), QNN context bin (FP32/INT8) |

Tamaños de fichero por variante: ONNX FP32 1,75 MB; TFLite float 1,78 MB; TFLite INT8 0,65 MB; QNN context Android 1,85 MB; QNN native INT8 Linux 0,85 MB; ONNX INT8 0,72 MB; QNN native INT8 Android 1,04 MB.

## Arquitectura y entrenamiento

Se trata de un modelo de detección de texto de la familia PP-OCRv6 en su variante Tiny, orientado a inferencia en dispositivos con recursos limitados. La entrada es una imagen de 640 × 640 píxeles y la salida son regiones de texto que el host decodifica en polígonos; el preprocesado de imagen y la decodificación de polígonos se ejecutan fuera del modelo. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o si hubo etapas de ajuste fino.

La aportación de esta publicación no es el entrenamiento, sino la conversión y cuantización del checkpoint original de PaddlePaddle a ONNX, TFLite y QNN, con verificación de calidad y latencia en el HTP v73 del QCS8550 (QAIRT 2.47.0.260601, TFLite C 2.11.1, ORT 1.24.4 con QNN EP). Se incluyen sumas SHA-256 y un fichero `evaluation/results.json` con el método de verificación del checkpoint.

## Capacidades

- Detección de regiones de texto en imágenes de 640 × 640 píxeles.
- Ejecución en CPU (ONNX Runtime), en TFLite y en el acelerador HTP v73 de Qualcomm vía QNN.
- Variantes en coma flotante e INT8 W8A8 para equilibrar precisión y latencia.
- Despliegue en Linux aarch64 y Android sobre QCS8550.
- No incluye reconocimiento de texto (OCR completo): solo localiza regiones; el reconocimiento requiere un modelo adicional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de generación de texto.

## Casos de uso

- Digitalización de documentos en dispositivos edge: el modelo localiza líneas y bloques de texto en capturas de 640 × 640 y el pipeline del host recorta las regiones para pasarlas a un reconocedor OCR; su tamaño (0,65–1,85 MB) permite incluirlo en aplicaciones móviles o embebidas.
- Lectura de matrículas o señalización en cámaras industriales: con latencias p50 de 2,4 ms en TFLite QNN INT8, es apto para procesar flujos de vídeo en tiempo real sobre QCS8550.
- Escaneo de recibos y etiquetas en terminales Android: la variante QNN para Android (context_qnn.bin, 1,85 MB; context_int8.bin, 1,04 MB) se integra en aplicaciones nativas con QAIRT 2.47.
- Preprocesado de pipelines OCR en servidores aarch64: la variante ONNX FP32 (1,75 MB) se ejecuta en ONNX Runtime CPU sin dependencias de GPU, útil para lotes de imágenes en Linux aarch64.
- Control de calidad en líneas de producción: detección de texto impreso en envases o piezas para verificar presencia y posición antes de un OCR posterior.
- Investigación en cuantización: el repositorio incluye mediciones comparativas FP32 frente a INT8 (precisión, recall, Hmean y latencias p50/p95) que sirven como referencia para estudiar el impacto de W8A8 en detectores de texto pequeños.
- Prototipado de OCR móvil: los ejemplos de Android e INT8 incluidos en el repositorio facilitan la integración en aplicaciones de demostración.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre un subconjunto de 50 imágenes de validación (columnas float → INT8; tiempos con 10 calentamientos, excluyendo preprocesado y decodificación en el host):

| Ámbito Linux HTP | Precisión | Recall | Hmean | p50 / p95 ms (float → INT8) |
|---|---|---|---|---|
| ONNX QNN EP `Session.Run` | 38,58% → 39,47% | 24,38% → 22,39% | 29,88% → 28,57% | 24,448 / 25,148 → 10,282 / 10,329 |
| QNN native backend execute | 38,58% → 39,47% | 24,38% → 22,39% | 29,88% → 28,57% | 24,714 / 25,395 → 10,067 / 10,118 |
| TFLite QNN `Invoke` | 38,58% → 37,07% | 24,38% → 21,39% | 29,88% → 27,13% | 7,838 / 7,978 → 2,415 / 2,463 |

El propio autor advierte de que el Hmean absoluto es bajo en ese subconjunto de evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque no aplican a un detector de texto.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa entre 0,65 MB y 1,85 MB según la variante y cabe en memoria de sistema de cualquier dispositivo.
- GPU recomendadas: no aplica; el objetivo es CPU (ONNX Runtime), TFLite y el NPU HTP v73 de Qualcomm QCS8550.
- Consumer GPU: no es su escenario; puede ejecutarse en CPU sin problema.
- Plataformas verificadas: Linux aarch64 y Android sobre QCS8550 con QAIRT 2.47.0.260601, TFLite C 2.11.1 y ORT 1.24.4 con QNN EP.
- Opciones de despliegue: ONNX Runtime (CPU o QNN EP), TFLite (float e INT8), QNN native backend (contextos `context_qnn.bin` y `context_int8.bin`).
- Latencia estimada: p50 de 24,4 ms (FP32) y 10,3 ms (INT8) en ONNX QNN EP; p50 de 7,8 ms (float) y 2,4 ms (INT8) en TFLite QNN; p95 entre 10,1 ms y 25,4 ms según variante.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| anan19990108/pp-ocrv6-tiny-det-640-htp | Detector de texto PP-OCRv6 Tiny cuantizado | 0,65–1,85 MB por fichero | ONNX, TFLite, QNN | Apache-2.0 | Optimizado para HTP v73 de QCS8550; métricas propias en subconjunto de 50 imágenes |
| PaddlePaddle/PP-OCRv6_tiny_det_onnx | Detector de texto PP-OCRv6 Tiny original | No disponible | ONNX | Apache-2.0 | Checkpoint base del que deriva este modelo; sin cuantización ni artefactos QNN/TFLite |
| Otros detectores de texto ligeros (p. ej. DBNet/EAST cuantizados) | Detección de texto | No disponible | No disponible | Variable | No se dispone de datos comparativos en la información proporcionada |

No hay datos de benchmarks comparativos con alternativas en la información disponible.

## Limitaciones y advertencias

- Solo detecta regiones de texto; no reconoce caracteres ni devuelve transcripciones.
- El Hmean absoluto en el subconjunto de evaluación es bajo (29,88% en FP32, 28,57% en ONNX INT8, 27,13% en TFLite INT8); la calidad puede no ser suficiente para producción sin validación propia.
- La cuantización INT8 reduce ligeramente el recall (24,38% → 22,39% en ONNX/QNN; 24,38% → 21,39% en TFLite) y el Hmean.
- Los artefactos QNN están ligados a hardware y versiones concretas (QCS8550, HTP v73, QAIRT 2.47.0.260601); no son portables a otros SoC o versiones de QAIRT.
- El preprocesado de imagen y la decodificación de polígonos deben implementarse en el host; el modelo no los incluye.
- No se dispone de información sobre sesgos, idiomas o robustez frente a dominios distintos al de evaluación.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse los avisos de LICENSE, NOTICE y THIRD_PARTY_LICENSES.txt del repositorio.
- El repositorio indica un tamaño de 0,0 GB y no se han publicado métricas de benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/pp-ocrv6-tiny-det-640-htp
- Repositorio de artefactos (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/pp-ocrv6-tiny-det-640-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- Checkpoint base (revisión): https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx/blob/2ba1506c0380b8f0b03dd142459aac66d4421f6c/inference.onnx
- README detallado: https://huggingface.co/anan19990108/pp-ocrv6-tiny-det-640-htp-onnx-tflite-qnn/blob/1969257b2e2102ffe42d2a4f0a0d3bb2cc803319/README.md
