# dekthedev/PP-OCRv5-mobile-rec-vi-synth-RK3588

## Resumen

PP-OCRv5-mobile-rec-vi-synth-RK3588 es un reconocedor de líneas de texto en vietnamita derivado de PaddlePaddle/latin_PP-OCRv5_mobile_rec mediante fine-tuning y conversión a RKNN y ONNX. Lo publica el usuario dekthedev y está pensado para ejecutarse sobre la NPU del SoC Rockchip RK3588 (Orange Pi 5, Rock 5 y placas similares) y, a través de ONNX, sobre cualquier CPU. Resuelve un problema concreto del modelo base: el reconocedor latino original carece de clases de salida para 90 de las 134 letras vietnamitas acentuadas (todo el rango U+1EA0–U+1EF9), por lo que no puede escribir palabras como "một", "được" o "Việt". Este modelo amplía la cabeza de salida a un diccionario de 926 entradas y 928 clases (las 836 originales sin cambios y en el mismo orden, más las 90 letras añadidas) y se afina únicamente con texto sintético.

El paquete incluye el reconocedor en tres anchos de entrada (48x320, 48x640 y 48x1280) en formato RKNN fp16, un ONNX con batch y ancho dinámicos, el diccionario `vi_dict.txt`, un detector PP-OCRv5 mobile stock (pesos sin modificar) en RKNN y ONNX, y un script de pipeline completo `ocr_rk.py`. La relevancia actual está en que demuestra que un reconocedor OCR de 5,4 MB puede alcanzar precisión utilizable en vietnamita sobre una NPU de bajo consumo, con una mejora medida de 41,0 a 72,0 de precisión por palabra en el conjunto de test de VinText.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de reconocimiento de texto (familia PP-OCRv5 mobile rec, con cabeza CTC ampliada); no se detalla la topología interna en la información disponible |
| Parametros totales | No disponible (el fichero RKNN fp16 ocupa 5,4-5,6 MB y el ONNX 8,1 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de altura 48 píxeles y anchos de 320, 640 o 1280 píxeles (el ONNX admite ancho dinámico) |
| Tipos de cuantizacion | fp16 (RKNN); el detector RKNN usa entrada uint8 BGR NHWC con normalización integrada; el ONNX es float32 |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (RKNN-Toolkit2 2.5.0, runtime 2.3.2 o superior) y ONNX (opset 11) |

## Arquitectura y entrenamiento

El modelo parte de PaddlePaddle/latin_PP-OCRv5_mobile_rec, un reconocedor de líneas de texto de la familia PP-OCRv5 mobile. La modificación principal es la ampliación de la capa de salida: se pasa de 836 entradas de diccionario a 926 (las 836 originales se conservan sin cambios y en el mismo orden, y se añaden las 90 letras vietnamitas acentuadas ausentes), lo que da 928 clases de salida (clase 0 = blank, clases 1-926 = entradas de `vi_dict.txt`, clase 927 = espacio). La decodificación es CTC voraz.

El fine-tuning se realizó exclusivamente con texto sintético, sin exponer el modelo a imágenes de VinText durante el entrenamiento (las imágenes de entrenamiento de VinText fuera de Kaggle-200 se usaron como conjunto de desarrollo). Los ficheros de configuración de PaddleOCR para el entrenamiento están incluidos en `train/*.yml`, pero el generador de datos, los pesos iniciales de la cabeza ampliada, el muestreador por buckets y el script de recalibración de batch-norm no se distribuyen. Los ficheros RKNN se construyeron con RKNN-Toolkit2 2.5.0 y requieren RKNN runtime 2.3.2 o superior. El detector incluido es el PP-OCRv5 mobile stock sin cambios de pesos, convertido a RKNN fp16 a 960x960 y a ONNX.

## Capacidades

- Reconocimiento de líneas de texto en vietnamita, incluyendo las 134 letras acentuadas del idioma (rango completo U+1EA0–U+1EF9) y mayúsculas acentuadas.
- Reconocimiento de texto en escena (scene text) sobre recortes de palabras o líneas.
- Pipeline completo detección + reconocimiento mediante `ocr_rk.py`, con salida de texto, confianza y caja delimitadora por línea.
- Ejecución en NPU Rockchip RK3588 (Orange Pi 5, Rock 5 y placas similares) mediante RKNNLite, y en CPU mediante el backend ONNX.
- Entrada de imagen con normalización integrada en el detector RKNN (uint8 BGR NHWC, 960x960) y preprocesado documentado para el reconocedor (recorte BGR, redimensionado a altura 48 manteniendo proporción, padding a la derecha con ceros hasta el ancho más pequeño de 320/640/1280 que quepa, escalado `(x/255 - 0.5)/0.5`, NCHW float32, nombre de entrada `x`).
- Rotación automática de recortes verticales (relación altura/ancho ≥ 1,5) antes del reconocimiento.
- No dispone de tool calling, modo de razonamiento, capacidades de agente, visión general ni audio; es un modelo especializado exclusivamente en OCR.

## Casos de uso

- Digitalización de carteles y rótulos en vietnamita: el modelo reconoce las letras acentuadas que el reconocedor latino stock no puede emitir, lo que permite transcribir texto en escena de fotos de calles o comercios con una precisión por palabra de 72,0 en VinText test y 77,0 en VinText unseen test.
- Lectura de documentos impresos en vietnamita sobre dispositivos embebidos: con 5,4 MB de modelo RKNN y ejecución en la NPU del RK3588, se puede integrar en un Orange Pi 5 para digitalizar facturas, etiquetas o formularios sin conexión a la nube.
- Pipeline de OCR en tiempo real en placas Rockchip: el script `ocr_rk.py` combina detector y reconocedor con entrada de 960 píxeles en letterbox y devuelve texto, confianza y cajas, adecuado para aplicaciones de captura continua en dispositivos de bajo consumo.
- Procesamiento por lotes en servidor CPU: el ONNX de 8,1 MB con batch y ancho dinámicos permite ejecutar reconocimiento de líneas en infraestructura sin GPU usando onnxruntime, por ejemplo para indexar archivos escaneados.
- Extracción de texto de imágenes para motores de búsqueda o accesibilidad: la salida estructurada (texto, score, box) facilita alimentar índices de búsqueda o generar subtítulos y descripciones alternativas de imágenes con texto vietnamita.
- Validación de calidad de impresión o señalética: comparar el texto reconocido con el texto esperado en etiquetas y envases vietnamitas para detectar errores de impresión o de acentuación.
- Investigación en OCR de bajo consumo: el repositorio incluye scripts de evaluación (`scripts/eval_rec.py`) y de conversión (`scripts/convert.py`), útiles como base reproducible para experimentos de fine-tuning sintético y despliegue en NPU.

## Benchmarks y rendimiento

Precisión por palabra sobre recortes de palabras con ground truth (sin errores del detector), puntuación del propio benchmark: insensible a mayúsculas, puntuación exterior eliminada, diacríticos obligatorios. El modelo stock se ejecutó con el mismo script.

| Conjunto de test | Palabras | Precisión por palabra: este / stock | CER: este / stock | Letras acentuadas correctas: este / stock |
|---|---|---|---|---|
| VinText test (300 fotos) | 7.101 | 72,0 / 41,0 | 15,1 / 24,5 | 80,2 / 19,4 |
| VinText unseen test (500 fotos) | 9.952 | 77,0 / 44,3 | 10,9 / 21,3 | 83,9 / 21,4 |
| Kaggle-200 (200 fotos de train de VinText) | 4.615 | 75,5 / 41,8 | 12,3 / 23,5 | 81,9 / 20,0 |
| Palabras con dígitos (tres conjuntos) | 2.175 | 72,3 / 73,6 | No disponible | No disponible |

Comparación con otros modelos sobre los mismos recortes: VietOCR vgg_transformer (152 MB, CPU/GPU) obtiene 56,6 / 63,8 / 61,6 y PP-OCRv6 medium rec obtiene 40,8 / 43,5 / 41,0. En palabras con dígitos este modelo es ligeramente peor que el stock latino (72,3 frente a 73,6) y PP-OCRv6 medium es mejor que ambos (82,7).

Fotos completas (detector PP-OCRv5 mobile stock delante): la precisión por palabra extremo a extremo en VinText test + unseen (800 fotos, coincidencia estricta) pasa de 24,0 a 50,3; con el pipeline de placa (`ocr_rk.py`, letterbox 960, backend ONNX) pasa de 23,5 a 49,7. La precisión tolerante (la palabra aparece en la línea leída sobre ella) es 68,0 frente a 33,7 del stock.

Puntuación estricta (`scripts/eval_rec.py`: coincidencia exacta de cadena, mayúsculas y puntuación incluidas, solo se omite `###`): 69,4 % de las 7.201 palabras de VinText test y 73,1 % de las 10.067 palabras de unseen test (stock en test: 39,9 %); CER 16,5 % y 12,9 %. Palabras con dígitos: 71,6 % y 71,8 %.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 5,4-5,6 MB por fichero RKNN fp16 (reconocedor) más 5,0 MB del detector RKNN; 8,1 MB del ONNX del reconocedor más 4,8 MB del ONNX del detector. El consumo de memoria de ejecución no se detalla en la información disponible.
- GPU recomendadas: no aplica; el modelo está orientado a NPU Rockchip RK3588 y a CPU. No se mencionan GPU NVIDIA ni AMD.
- Cabe en hardware de bajo consumo: sí, en placas con RK3588 (Orange Pi 5, Rock 5 y similares) usando la NPU, y en cualquier CPU mediante ONNX.
- Opciones de despliegue: RKNNLite 2.3.2 con `librknnrt.so` en `/usr/lib/librknnrt.so` (backend NPU) y onnxruntime (backend CPU, `--backend onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El script imprime los tiempos de ejecución por línea, pero no se publican cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Precisión por palabra (VinText test / unseen / Kaggle-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (PP-OCRv5-mobile-rec-vi-synth-RK3588) | Reconocedor OCR | 5,4-5,6 MB RKNN; 8,1 MB ONNX | Vietnamita | 72,0 / 77,0 / 75,5 | Apache 2.0 | Hugging Face (dekthedev) |
| PaddlePaddle/latin_PP-OCRv5_mobile_rec (stock) | Reconocedor OCR | Similar al base | Latino (sin 90 letras vietnamitas acentuadas) | 41,0 / 44,3 / 41,8 | Apache 2.0 | Hugging Face (PaddlePaddle) |
| VietOCR vgg_transformer | Reconocedor OCR | 152 MB | Vietnamita | 56,6 / 63,8 / 61,6 | No disponible en la información | Proyecto VietOCR |
| PP-OCRv6 medium rec | Reconocedor OCR | No disponible | No disponible | 40,8 / 43,5 / 41,0 | No disponible en la información | PaddlePaddle |

## Limitaciones y advertencias

- Entrenado solo con texto sintético: no vio imágenes reales de VinText durante el entrenamiento, lo que puede limitar la generalización a dominios visuales muy distintos de los sintéticos.
- Peor rendimiento en palabras con dígitos que el modelo stock latino (72,3 frente a 73,6) y que PP-OCRv6 medium (82,7).
- La precisión extremo a extremo en fotos completas es de 50,3 (coincidencia estricta), muy por debajo de la precisión sobre recortes de palabras; los errores del detector dominan el pipeline.
- La salida está limitada a 928 clases y a un diccionario de 926 caracteres; caracteres fuera del diccionario no pueden emitirse.
- Las líneas más largas que el ancho máximo de 1280 píxeles se comprimen, lo que puede degradar el reconocimiento.
- Los recortes verticales (relación altura/ancho ≥ 1,5) deben rotarse 90° antes del reconocimiento; el pipeline lo hace automáticamente, pero el uso del reconocedor aislado requiere implementarlo.
- El repositorio no incluye el generador de datos sintéticos, los pesos iniciales de la cabeza ampliada, el muestreador por buckets ni el script de recalibración de batch-norm, lo que dificulta reproducir el entrenamiento.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales.
- Riesgo de alucinación en OCR: el decodificador CTC puede producir texto plausible pero incorrecto en imágenes de baja calidad, con oclusión o con tipografías poco habituales.
- Solo soporta vietnamita; no se ha evaluado en otros idiomas.
- Los ficheros RKNN requieren RKNN-Toolkit2 2.5.0 para su construcción y runtime 2.3.2 o superior para su ejecución; versiones anteriores pueden no cargarlos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dekthedev/PP-OCRv5-mobile-rec-vi-synth-RK3588
- Modelo base: https://huggingface.co/PaddlePaddle/latin_PP-OCRv5_mobile_rec
- Dataset de benchmark: https://huggingface.co/datasets/dekthedev/ViOCR-RK3588-Bench
- GitHub del autor: https://github.com/hoanghero125
- Runtime RKNN (librknnrt.so v2.3.2): https://github.com/airockchip/rknn-toolkit2/raw/v2.3.2/rknpu2/runtime/Linux/librknn_api/aarch64/librknnrt.so
