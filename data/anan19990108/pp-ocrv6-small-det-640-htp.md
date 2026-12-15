# anan19990108/pp-ocrv6-small-det-640-htp

## Resumen

El modelo `anan19990108/pp-ocrv6-small-det-640-htp` es una conversión y cuantización del detector de regiones de texto `PP-OCRv6_small_det_onnx` de PaddlePaddle, orientada a la ejecución en hardware especializado de Qualcomm (HTP v73 del SoC QCS8550). No es un modelo de lenguaje: es un detector de objetos especializado en localizar cajas de texto en imágenes de 640 × 640 píxeles, primer paso habitual de un pipeline OCR.

El autor publica el mismo checkpoint en varios formatos y precisiones: ONNX FP32 e INT8 (W8A8 con QDQ), TFLite de referencia en coma flotante y TFLite INT8, además de contextos binarios nativos de QNN para Android y Linux. El preprocesado de imagen y la decodificación de polígonos se ejecutan en el host, de modo que el modelo solo resuelve la inferencia de detección.

Su relevancia práctica radica en el tamaño (entre 2,85 MB y 9,88 MB según formato) y en las cifras de latencia publicadas en el HTP: la variante INT8 reduce la mediana de 45,7 ms a 12,9 ms en el backend nativo QNN y de 15,5 ms a 3,9 ms en TFLite QNN, lo que permite desplegar detección de texto en dispositivos embebidos con NPU Qualcomm sin depender de la CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos para regiones de texto (checkpoint PP-OCRv6 small detection de PaddlePaddle); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 × 640) |
| Tipos de cuantizacion | FP32, INT8 W8A8 (QDQ en ONNX; INT8 en TFLite y contextos QNN) |
| Idiomas soportados | no disponible (detección de texto independiente del idioma; el modelo no transcribe) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32 e INT8), TFLite (float e INT8), QNN context bin (Android y Linux) |
| Tamaño de ficheros | ONNX FP32 9,85 MB; TFLite float 9,88 MB; TFLite INT8 2,85 MB; ONNX INT8 2,85 MB; QNN context Android 6,47 MB; QNN INT8 Linux 3,05 MB; QNN INT8 Android 3,31 MB |
| Entrada | Imagen 640 × 640 (preprocesado en host) |
| Salida | Regiones de texto (polígonos decodificados en host) |
| Hardware objetivo | Qualcomm QCS8550, HTP v73; QAIRT 2.47.0.260601; TFLite C 2.11.1; ORT 1.24.4 (QNN EP) |
| Modelo base | PaddlePaddle/PP-OCRv6_small_det_onnx (revisión 28fe5895c24fd108c19eb3e8479f4ab385fbfc62) |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `inference.onnx` publicado por PaddlePaddle dentro de la familia PP-OCRv6, en su variante small de detección con entrada de 640 × 640. La información disponible no detalla la arquitectura interna (número de capas, tipo de backbone ni parámetros totales), solo el pipeline declarado (`object-detection`) y el propósito: detectar regiones de texto.

No se documenta el proceso de entrenamiento del modelo base (datos, número de tokens o imágenes, técnicas de aumento, ni si hubo etapas de refinamiento). Lo que sí se documenta es el proceso de conversión y cuantización realizado por el autor: exportación a ONNX, generación de un build TFLite de referencia en coma flotante, cuantización INT8 W8A8 con nodos QDQ para ONNX, cuantización INT8 para TFLite y compilación de contextos nativos QNN para el HTP v73 de QCS8550 en Android y Linux. El autor incluye verificación de integridad mediante SHA-256 del checkpoint de origen y ficheros `SHA256SUMS`.

## Capacidades

- Detección de regiones de texto en imágenes de 640 × 640, devolviendo polígonos que el host decodifica.
- Ejecución en coma flotante y en INT8 W8A8, con ficheros separados para cada precisión.
- Despliegue en CPU mediante ONNX Runtime (build FP32) y en NPU Qualcomm HTP v73 mediante QNN (contextos nativos) o mediante los execution providers QNN de ONNX Runtime y TFLite.
- Compatibilidad con Android y Linux aarch64 en el hardware objetivo declarado (QCS8550).
- No realiza reconocimiento de texto (es solo detector); el reconocimiento requeriría un modelo de recocimiento adicional del pipeline PP-OCR.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, visión general ni capacidades de audio: es un modelo de visión especializado en detección.

## Casos de uso

- Digitalización de documentos en dispositivos embebidos: integrar el detector como primera etapa de un pipeline OCR en un terminal con QCS8550, localizando las líneas de texto antes de pasarlas a un reconocedor; el build INT8 de 2,85 MB cabe holgadamente en memoria y la latencia medida en TFLite QNN es de 3,9 ms de mediana.
- Lectura de matrículas o rótulos en cámaras industriales: el detector localiza la región de texto en cada fotograma y el host recorta y envía al reconocedor; la latencia p95 de 3,946 ms en TFLite QNN permite procesar vídeo a decenas de fotogramas por segundo.
- Escaneo de recibos y tickets en aplicaciones móviles Android: usar el contexto QNN de 6,47 MB con QAIRT 2.47 para ejecutar la detección en la NPU del dispositivo y reservar la CPU para el preprocesado y la decodificación de polígonos.
- Extracción de texto en formularios y etiquetas logísticas: el detector marca las zonas con texto y el sistema posterior aplica reglas de recorte por región; el formato ONNX FP32 (9,85 MB) sirve para validar en CPU antes de pasar a INT8 en producción.
- Procesado por lotes en servidores Linux aarch64: con ONNX Runtime y el execution provider QNN se puede ejecutar el modelo INT8 en el HTP de un SoC QCS8550 embebido en un servidor de borde, con una mediana de 13,0 ms por imagen según las mediciones publicadas.
- Control de calidad de OCR: ejecutar el detector en modo float y en modo INT8 sobre el mismo conjunto de imágenes para comparar la caída de precisión y recall (en las mediciones del autor, Hmean pasa de 33,23 % a 32,42 % en ONNX QNN EP y sube a 34,34 % en TFLite QNN) y decidir la precisión de despliegue.
- Prototipado multiplataforma: el mismo checkpoint en ONNX y TFLite permite desarrollar en un PC con ONNX Runtime CPU y desplegar después en Android o Linux aarch64 sin cambiar el modelo, solo el runtime.

## Benchmarks y rendimiento

El autor publica mediciones sobre un subconjunto de 50 imágenes de validación del ejemplo upstream. Las columnas de calidad muestran el valor en coma flotante seguido del valor en INT8. Los tiempos usan 10 calentamientos y excluyen el preprocesado y la decodificación en host.

| Ámbito Linux HTP | Subconjunto | Precisión | Recall | Hmean | p50 / p95 ms, float → INT8 |
|---|---|---|---|---|---|
| ONNX QNN EP `Session.Run` | 50 imágenes | 42,31 % → 42,06 % | 27,36 % → 26,37 % | 33,23 % → 32,42 % | 46,940 / 47,249 → 13,027 / 14,116 |
| Backend nativo QNN execute | 50 imágenes | 42,31 % → 42,06 % | 27,36 % → 26,37 % | 33,23 % → 32,42 % | 45,731 / 46,543 → 12,933 / 13,998 |
| TFLite QNN `Invoke` | 50 imágenes | 42,31 % → 43,51 % | 27,36 % → 28,36 % | 33,23 % → 34,34 % | 15,488 / 15,578 → 3,899 / 3,946 |

No se han publicado resultados de benchmarks estándar (tipo ICDAR, MMLU, HumanEval o GSM8K) en la información disponible; las cifras anteriores son las únicas mediciones incluidas en la model card. El propio autor advierte de que el Hmean absoluto es bajo en ese subconjunto.

## Requisitos de hardware

- VRAM/RAM: el modelo ocupa entre 2,85 MB (INT8) y 9,88 MB (float) en disco; la memoria de trabajo en inferencia es del orden de decenas de MB, pero no se publica una cifra exacta.
- GPU recomendadas: no aplica; el objetivo declarado es la NPU Qualcomm HTP v73 del SoC QCS8550.
- Consumer GPU: no hay builds CUDA ni ROCm documentados; en GPU de consumo solo sería ejecutable la variante ONNX FP32 mediante ONNX Runtime CPU o un backend genérico, sin datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (CPU para FP32; QNN EP 1.24.4 para INT8), TFLite C 2.11.1 con backend QNN, y backend nativo QNN con QAIRT 2.47.0.260601. No se documentan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: p50 de 3,899 ms y p95 de 3,946 ms con TFLite QNN INT8; p50 de 12,933 ms y p95 de 13,998 ms con backend nativo QNN INT8; p50 de 13,027 ms y p95 de 14,116 ms con ONNX QNN EP INT8. En float, las medianas están entre 15,488 ms (TFLite QNN) y 46,940 ms (ONNX QNN EP). No se publica throughput agregado.
- Dependencias de entorno: Linux aarch64 o Android, QAIRT 2.47.0.260601, TFLite C 2.11.1, ORT 1.24.4 para los ejemplos de QNN; los contextos QNN son específicos del target (QCS8550 HTP v73).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| anan19990108/pp-ocrv6-small-det-640-htp | Detector de texto (conversión cuantizada) | 2,85–9,88 MB | ONNX, TFLite, QNN | Apache-2.0 | Optimizado para HTP v73 de QCS8550; mediciones de latencia publicadas |
| PaddlePaddle/PP-OCRv6_small_det_onnx | Detector de texto (original) | no disponible | ONNX | Apache-2.0 | Checkpoint de origen; sin cuantización ni contextos QNN |
| PP-OCRv6 (otras variantes de detección de PaddlePaddle) | Detector de texto | no disponible | ONNX y otros | Apache-2.0 | No se dispone de datos comparativos en la información proporcionada |
| Otros detectores de texto (por ejemplo, familia DBNet) | Detector de texto | no disponible | ONNX, TFLite | variable | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se conocen las métricas del propio modelo frente a su versión en coma flotante.

## Limitaciones y advertencias

- El modelo solo detecta regiones de texto; no reconoce ni transcribe caracteres. Un pipeline OCR completo necesita un modelo de reconocimiento adicional.
- El Hmean absoluto publicado es bajo (33,23 % en float y 32,42–34,34 % en INT8 sobre el subconjunto de 50 imágenes), por lo que conviene validar la calidad en el dominio concreto antes de usarlo en producción.
- Las mediciones de latencia excluyen el preprocesado de imagen y la decodificación de polígonos, que se ejecutan en el host y pueden dominar el tiempo total en algunos despliegues.
- Los contextos QNN son específicos de target (QCS8550, HTP v73, QAIRT 2.47.0.260601); no son portables a otros SoC ni a versiones distintas de QAIRT sin recompilación.
- El modelo base está entrenado para imágenes de 640 × 640; no se documenta el comportamiento con otras resoluciones ni con texto muy pequeño o inclinado.
- No se documentan sesgos, idiomas soportados ni evaluación por tipo de escritura; la detección es independiente del idioma, pero el rendimiento puede variar según el alfabeto y la tipografía.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; el repositorio incluye `LICENSE`, `NOTICE` y `THIRD_PARTY_LICENSES.txt` que deben revisarse.
- El repositorio tiene un tamaño de 0,1 GB y 135 descargas en el momento de la consulta; es un artefacto de conversión de un tercero, no una publicación oficial de PaddlePaddle.
- La model card enlaza a un repositorio con nombre distinto (`pp-ocrv6-small-det-640-htp-onnx-tflite-qnn`) en las rutas de descarga; conviene verificar que los ficheros descargados coinciden con los hashes de `SHA256SUMS`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp
- Repositorio referenciado en las rutas de descarga: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Checkpoint de origen (revisión fijada): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx/blob/28fe5895c24fd108c19eb3e8479f4ab385fbfc62/inference.onnx
- Resultados completos de evaluación: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado con resultados anteriores: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/5009713ac8cf717c5efb52a7a9053a4e1fc151d3/README.md
- Ejemplos de inferencia (ONNX CPU): https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/tree/main/examples
- Guía Linux TFLite INT8: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/examples/LINUX_INT8.md
- Guía Linux ONNX QNN EP e INT8 nativo: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/examples/LINUX_QNN_INT8.md
- Guía Android (float): https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/examples/ANDROID.md
- Guía Android INT8: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/examples/ANDROID_INT8.md
- Configuración de entrada/salida y postprocesado: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/config.json
- Sumas de verificación: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/anan19990108/pp-ocrv6-small-det-640-htp-onnx-tflite-qnn/blob/main/LICENSE
