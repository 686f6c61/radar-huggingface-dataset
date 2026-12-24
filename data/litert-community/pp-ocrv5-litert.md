# litert-community/PP-OCRv5-LiteRT

## Resumen
PP-OCRv5-LiteRT es una conversión a LiteRT (el runtime on-device de Google, antiguo TensorFlow Lite) del pipeline de OCR de PaddlePaddle PP-OCRv5 en su variante mobile, publicada por la comunidad `litert-community`. Reproduce el flujo completo de detección y reconocimiento de texto en imagen usando únicamente el delegado GPU `CompiledModel` (`LITERT_CL`), sin fallback a CPU ni ONNX en las etapas neuronales.

La relevancia actual está en que permite OCR de dos etapas (detección de regiones de texto y reconocimiento por línea) sobre hardware móvil, NPU y navegador con latencias de milisegundos: el detector `ppocr_det_fp16.tflite` alcanza 8,63 ms p50 en NPU QNN/HTP y 17,6 ms p50 en GPU ML Drift sobre un Galaxy S26. El reconocedor usa una cabeza CTC sin decodificador autorregresivo, lo que elimina la necesidad de ejecutar un decoder AR en CPU como ocurre con modelos OCR basados en VLM.

El repositorio ocupa 0,1 GB y contiene los cuatro ficheros `.tflite` (detector y recognizer en fp16/fp32) más el diccionario de 18.383 caracteres. Está publicado con licencia Apache-2.0 y base en los modelos `PaddlePaddle/PP-OCRv5_mobile_det` y `PaddlePaddle/PP-OCRv5_mobile_rec`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector de mapa de probabilidad de texto (entrada `[1,3,640,640]` → salida `[1,1,640,640]`) y recognizer con cabeza CTC (entrada `[1,3,48,320]` → logits `[1,T,18385]`) |
| Parametros totales | no disponible (tamaños en disco: detector fp16 10 MB; recognizer fp16 17 MB; recognizer fp32 33 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (es OCR, no un modelo de lenguaje; la entrada es una imagen de 640×640 o una línea de 48×320) |
| Tipos de cuantizacion | fp16 y fp32 (no se publican variantes int8 ni int4) |
| Idiomas soportados | no disponible en la information proporcionada; el diccionario CTC tiene 18.383 caracteres |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |

## Arquitectura y entrenamiento
El paquete es una conversión, no un entrenamiento nuevo: los pesos proceden de `PaddlePaddle/PP-OCRv5_mobile_det` y `PaddlePaddle/PP-OCRv5_mobile_rec` (relación `base_model_relation: quantized`), reconvertidos a formato LiteRT. El detector produce un mapa de probabilidad de texto de 640×640 que se postprocesa en CPU (umbral, componentes conexas y `unclip`) para obtener cajas; cada caja se recorta y redimensiona a 48×320 y se pasa al recognizer, que devuelve logits CTC decodificados de forma greedy en CPU.

La innovación técnica clave es el uso de una cabeza CTC en lugar de un decoder autorregresivo: tanto el detector como el recognizer se ejecutan íntegramente en el delegado GPU `CompiledModel` (`LITERT_CL`), verificado en un Pixel 8a con 777/777 operaciones del detector y 827/827 del recognizer en GPU. Para navegador se añaden variantes específicas: `ppocr_rec_fp32.tflite` porque el XNNPACK wasm de LiteRT.js 2.5.3 rechaza el grafo fp16 (referencia ~430 ms/línea frente a ~21 ms/línea con fp32 en un M4 Max), y `ppocr_rec_fp32_webgpu.tflite` para evitar un fallo de LiteRT (#9661) en `BATCH_MATMUL` con 40 columnas de salida en WebGPU, reescribiendo la atención en dos productos de 20 claves y rellenando las cabezas de 15 a 16 canales. No se publica información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO para los modelos base.

## Capacidades
- Detección de regiones de texto en imágenes en color normalizadas con NCHW, media y desviación estándar ImageNet.
- Reconocimiento de líneas de texto mediante decodificación CTC greedy sobre un vocabulario de 18.383 caracteres.
- Ejecución on-device en Android (Kotlin con `CompiledModel` y acelerador GPU), en desktops con Python (`ai_edge_litert.interpreter.Interpreter`) y en navegador con LiteRT.js (wasm XNNPACK y WebGPU).
- Sin dependencia de un decoder autorregresivo, lo que reduce latencia y elimina el fallback CPU de los modelos OCR basados en VLM como Florence-2 o GOT-OCR.
- Verificación end-to-end reportada: una imagen de tres líneas leída correctamente 3/3 ("Hello OCR 2026" / "PP-OCRv5 on GPU" / "LiteRT CompiledModel").
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe explícito, visión general ni audio: el modelo es específicamente OCR.

## Casos de uso
- Digitalización de documentos en aplicaciones Android: el pipeline completo cabe en 27 MB (detector fp16 10 MB + recognizer fp16 17 MB) y se ejecuta en la NPU o GPU del teléfono; en un Galaxy S26 la suma de latencias p50 es 8,63 ms (detección en NPU) más 5,91 ms (reconocimiento en NPU), lo que permite captura continua de documentos sin subir imágenes a la nube.
- Lectura de matrículas, etiquetas y tickets en dispositivos de campo: la detección de regiones y la lectura de líneas funcionan en CPU en una Raspberry Pi 5 (460 ms p50 detector, 86,4 ms p50 recognizer con XNNPACK y 4 hilos), lo que cubre escenarios de borde sin GPU.
- OCR en el navegador sin backend: con LiteRT.js 2.5.3 en WebGPU sobre M4 Max se obtienen 12,3 ms p50 para el detector y ~6 ms/línea para el recognizer webgpu (15,1 ms p50 en medición previa con variante diferente), lo que habilita procesado de imágenes de formularios o capturas dentro de una página web sin enviar datos al servidor.
- Pipelines de extracción de texto en aplicaciones web y móviles de accesibilidad: lectura de carteles, menús o interfaces para usuarios con discapacidad visual, aprovechando que la cabeza CTC no necesita decoder AR y mantiene la inferencia dentro del presupuesto de tiempo de una interacción.
- Procesado por lotes de albaranes y facturas en un servicio de escritorio: la API Python con `Interpreter` permite integrar el pipeline en scripts de digitalización masiva en CPU o GPU, con modelos de 10 MB y 17 MB y postprocesado CPU documentado (umbral, componentes conexas, unclip, decodificación CTC).
- Clasificación previa o enrutado de documentos escaneados: detectar la presencia y posición de texto en una imagen de 640×640 con el detector aislado (salida de mapa de probabilidad) antes de decidir si merece la pena activar el recognizer o enviar el documento a un modelo mayor.
- Prototipado de OCR embebido en tiempo real sobre video: con latencias del orden de decenas de milisegundos por fotograma en GPU móvil, el detector puede ejecutarse por fotograma y el recognizer solo sobre las regiones que cambian, manteniendo el consumo energético bajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (tipo MMLU, HumanEval o métricas OCR estándar) en la información disponible. Sí se publican mediciones de latencia p50 por dispositivo:

| Escenario (edge-compat) | Dispositivo y runtime | Acelerador | Latencia p50 |
|---|---|---|---|
| `ppocr_det_fp16` | Galaxy S26, LiteRT 2.2.0 (2026-08-25) | GPU (ML Drift) | 17,6 ms |
| `ppocr_det_fp16` | Galaxy S26, LiteRT 2.2.0 (2026-08-25) | NPU (QNN/HTP) | 8,63 ms |
| `ppocr_det_fp16` | Raspberry Pi 5, LiteRT 2.2.0.dev20260804 (2026-08-31) | CPU/XNNPACK, 4 hilos | 460 ms |
| `ppocr_det_fp16` | Chromium 151 sobre M4 Max, LiteRT.js 2.5.3 (2026-08-11) | WebGPU | 12,3 ms (salida coincide con CPU) |
| `ppocr_rec_fp16` | Galaxy S26, LiteRT 2.2.0 (2026-08-26) | GPU (ML Drift) | 8,00 ms |
| `ppocr_rec_fp16` | Galaxy S26, LiteRT 2.2.0 (2026-08-26) | NPU (QNN/HTP) | 5,91 ms |
| `ppocr_rec_fp16` | Raspberry Pi 5, LiteRT 2.2.0.dev20260804 (2026-08-31) | CPU/XNNPACK, 4 hilos | 86,4 ms |
| `ppocr_rec_fp16` | Chromium 151 sobre M4 Max, LiteRT.js 2.5.3 (2026-08-11) | WebGPU | 15,1 ms (salida difiere de CPU, diferencia relativa máxima 3,6) |
| `ppocr_rec_fp32` | Chrome en M4 Max, LiteRT.js 2.5.3 | wasm XNNPACK | ~21 ms/línea |
| `ppocr_rec_fp32_webgpu` | Chrome 155 headless en M4 Max (2026-10-19/20) | WebGPU | ~6 ms/línea |

Nota de compatibilidad del reconocedor en navegador: `ppocr_rec_fp16` cae a kernels de referencia en wasm (~430 ms/línea); `ppocr_rec_fp32` misread líneas en WebGPU (coincidió con wasm en 278 de 496 líneas) por el bug de LiteRT #9661; `ppocr_rec_fp32_webgpu` coincidió con `ppocr_rec_fp32` en wasm en las 496 líneas de prueba y las 200 líneas largas, con diferencias de hasta 1,5e-4 por reexportación de los mismos pesos.

## Requisitos de hardware
- VRAM/RAM de inferencia: no se publica una cifra explícita; los tamaños de los ficheros (10 MB detector, 17 MB recognizer fp16, 33 MB recognizer fp32) dan una cota inferior del orden de decenas de megabytes de memoria de pesos, más los búferes de activación de la imagen 640×640 y las líneas 48×320.
- GPU de servidor: no se reportan mediciones en A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: el modelo está orientado a móvil (Galaxy S26 con GPU ML Drift y NPU QNN/HTP, Pixel 8a verificado en `LITERT_CL`), a Raspberry Pi 5 en CPU con XNNPACK y a navegador sobre Apple M4 Max con WebGPU. No hay datos de RTX 4090 ni de GPUs de escritorio discretas.
- Opciones de despliegue: LiteRT 2.2.0 en Android (Kotlin, `CompiledModel` con `Accelerator.GPU`), Python con `ai_edge_litert.interpreter.Interpreter` para verificación en escritorio, LiteRT.js 2.5.3 en navegador (wasm XNNPACK y WebGPU), y LiteRT 2.2.0.dev20260804 en Raspberry Pi 5 con CPU/XNNPACK a 4 hilos.
- Latencia esperada: 8,63 ms (detector, NPU Galaxy S26) y 5,91 ms (recognizer, NPU Galaxy S26); 17,6 ms y 8,00 ms en GPU ML Drift; 460 ms y 86,4 ms en Raspberry Pi 5; 12,3 ms y ~6 ms/línea en WebGPU sobre M4 Max. No se publica throughput agregado en páginas por segundo.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PP-OCRv5-LiteRT (este) | Pipeline OCR de dos etapas en LiteRT | no disponible (10 MB + 17 MB fp16) | Imagen 640×640 + línea 48×320 | Latencia p50 de 8,63 ms (det NPU) y 5,91 ms (rec NPU) en Galaxy S26; no hay precisión publicada | Apache-2.0 | Hugging Face, LiteRT/Android/Python/navegador |
| Florence-2 | VLM con tareas de OCR | no disponible | Depende del VLM; decoder autorregresivo | No comparable en la información disponible; requiere decoder AR en CPU según la model card | MIT (no verificado en esta búsqueda) | Hugging Face |
| GOT-OCR | VLM con OCR | no disponible | Decoder autorregresivo | No comparable en la información disponible | no disponible | no disponible |
| PaddleOCR PP-OCRv5 mobile (modelo base) | Pipeline OCR original en PaddlePaddle | no disponible | Mismas entradas de 640×640 y 48×320 | Referencia de precisión del original; en la información disponible solo se aporta la latencia en LiteRT | Apache-2.0 | GitHub de PaddleOCR |

La ventaja concreta documentada frente a Florence-2 y GOT-OCR es arquitectónica: su decoder autorregresivo debe ejecutarse en CPU, mientras que PP-OCRv5-LiteRT usa CTC y mantiene toda la inferencia en GPU/NPU.

## Limitaciones y advertencias
- No se publican métricas de precisión (confidence, recall, WER) en la información proporcionada; solo mediciones de latencia y una prueba cualitativa de tres líneas. No se puede evaluar calidad OCR sin pruebas propias.
- El rendimiento en navegador depende de la variante: `ppocr_rec_fp16` funciona mal en wasm (~430 ms/línea), `ppocr_rec_fp32` lee incorrectamente en WebGPU por el bug de LiteRT #9661, y `ppocr_rec_fp32_webgpu` debe comprobarse por la diferencia de hasta 1,5e-4 frente a fp32 wasm.
- Sesgos conocidos: no se documentan; el vocabulario de 18.383 caracteres del diccionario CTC condiciona qué alfabetos y caracteres pueden reconocerse, pero no se detalla la cobertura de idiomas.
- Riesgo de alucinación: el modelo no genera texto libre, sino transcripciones CTC; el riesgo se limita a errores de lectura, no a invención de contenido, aunque no hay tasas de error publicadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantía; el reconocedor y el detector heredan de PaddleOCR (Apache-2.0) y se han cuantizado y reexportado.
- Caveat de producción: la model card es literalmente un README de instrucciones y cifras; conviene verificar versiones de LiteRT (2.2.0), Android 16 y LiteRT.js 2.5.3 concretas, ya que los problemas documentados están ligados a versiones específicas del runtime.
- No se ofrecen datos de VRAM para GPU de servidor ni de throughput en lotes, por lo que no es un modelo pensado para despliegue en centros de datos con vLLM o TGI (no aplica: no es un LLM).

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/PP-OCRv5-LiteRT
- LiteRT: https://ai.google.dev/edge/litert
- PaddleOCR (PP-OCRv5): https://github.com/PaddlePaddle/PaddleOCR
- Modelo base detección: PaddlePaddle/PP-OCRv5_mobile_det
- Modelo base reconocimiento: PaddlePaddle/PP-OCRv5_mobile_rec
- Carta de medición del detector: https://github.com/john-rocky/edge-compat/blob/main/cards/pp-ocrv5__ppocr_det_fp16/CARD.md
- Carta de medición del reconocedor: https://github.com/john-rocky/edge-compat/blob/main/cards/pp-ocrv5__ppocr_rec_fp16/CARD.md
- Issue de LiteRT sobre BATCH_MATMUL en WebGPU: https://github.com/google-ai-edge/LiteRT/issues/9661
- Benchmark de runtimes LiteRT en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
