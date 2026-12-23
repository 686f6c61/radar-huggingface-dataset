# ishekkhal/flinch

## Resumen

Flinch es un modelo visual de privacidad de código abierto desarrollado por ishekkhal (Abhishek Khanra) que detecta y redacta secretos en pantalla en tiempo real. Se trata de un pipeline de tres etapas con un total de 2,70 millones de parámetros (10,31 MB en ONNX FP32) que combina un detector de texto, un OCR basado en CNN pura y un transformer de layout 2D. Su propuesta diferencial es funcionar íntegramente en local, sin APIs en la nube, sin motores OCR externos y sin LLMs.

El modelo está pensado para proteger información sensible (PII, credenciales, números de tarjeta) en capturas de pantalla y flujos de vídeo en directo sobre hardware de consumo. Se entrenó íntegramente en una única NVIDIA RTX 4060 de 8 GB de VRAM con precisión mixta bf16 y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque aborda un problema creciente de privacidad en herramientas de captura y streaming, ofreciendo una alternativa ligera (menos de 11 MB) y ejecutable en CPU o CoreML frente a soluciones basadas en modelos grandes o servicios cloud.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 etapas: detector CNN (829.954 params), OCR CNN pura (942.401 params) y transformer de layout 2D (926.018 params) |
| Parámetros totales | 2.698.373 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; MAX_CHARS=128 en la etapa de layout) |
| Tipos de cuantización | FP32 ONNX (10,31 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (OCR ASCII, 97 clases) |
| Licencia | Apache 2.0 (Copyright 2026 Abhishek Khanra) |
| Formato de pesos | ONNX (det_v8.onnx, ocr_v7_b32.onnx, layout_v9.onnx) + config.json |

## Arquitectura y entrenamiento

Flinch se organiza en tres etapas encadenadas. La primera es un detector que recibe imágenes BGR de 640x640 y produce mapas de 320x320 de dos canales. La segunda es un OCR basado en CNN pura con batch B=32 y 97 clases ASCII. La tercera es un transformer de layout 2D con MAX_CHARS=128 que reconstruye la estructura del texto detectado. En macOS, las etapas 1 y 2 se ejecutan en el Execution Provider de CoreML y la etapa 3 en CPU.

El entrenamiento se dividió por etapas. La etapa 1 se destiló offline sobre 3.429 fotos de COCO val2017 (CC-BY 4.0) usando PaddlePaddle/PP-OCRv6_tiny_det_onnx como profesor offline; no se distribuyen pesos del profesor ni código de Paddle. La etapa 3 se entrenó con generadores sintéticos propios de escritorio, UI y logs, combinados con los datasets nvidia/Nemotron-PII (CC-BY 4.0) y piimb/privy (MIT). El autor declara cero fuga de datos del benchmark StreamBench 1.1, utilizado únicamente como evaluación aislada de solo lectura. Todo el entrenamiento se realizó en una RTX 4060 de 8 GB con bf16 AMP.

## Capacidades

- Detección de secretos y PII en pantalla en tiempo real (credenciales, contraseñas, números de tarjeta, fechas de nacimiento, cadenas de conexión).
- OCR integrado basado en CNN pura, sin dependencias de motores OCR externos.
- Redacción configurable de las regiones detectadas (por ejemplo, modo `black`).
- Procesamiento de capturas de pantalla estáticas y de flujos de vídeo con detección de cambios de frame.
- Ejecución completamente local, sin llamadas a APIs en la nube ni a LLMs.
- Soporte de ONNX Runtime con aceleración CoreML en macOS para las etapas 1 y 2.
- Soporte multilingüe limitado al alfabeto ASCII (97 clases); no cubre cirílico, japonés, coreano, chino ni kazajo.

## Casos de uso

- Redacción de capturas para soporte técnico: procesar una captura antes de adjuntarla a un ticket y enmascarar credenciales, correos o números de tarjeta detectados por el pipeline, evitando fugas accidentales.
- Protección en streaming y grabación de pantalla: aplicar el modelo frame a frame con detección de cambios (diff de 320x180) para redactar secretos en directo antes de emitir la señal.
- Herramientas de captura de pantalla en escritorio: integrar Flinch como paso previo al guardado para redactar automáticamente PII en la imagen resultante.
- Cumplimiento de privacidad en entornos sin conexión: desplegar en equipos aislados donde no se permite enviar datos a servicios cloud, aprovechando que el modelo pesa 10,31 MB y corre en CPU o CoreML.
- Monitorización de logs en pantalla: detectar cadenas de conexión y credenciales visibles en terminales o dashboards y aplicar redacción antes de compartir la vista.
- Filtrado previo en pipelines de anonimización de vídeo: usar Flinch como primera capa rápida (latencia media de 15-21 ms) antes de modelos más pesados que confirmen y refinen las regiones redactadas.

## Benchmarks y rendimiento

Evaluado con StreamBench 1.1 en un Apple MacBook Pro M4 Pro (24 GB, ONNX Runtime CoreML EP + CPU EP), con BOX_THRESH=0.35, MAX_CHARS=128, HOLD_FRAMES=2 y diff de frame 320x180 (diff.max() <= 3):

| Track | Métrica | Valor |
|---|---|---|
| Classic (400 vídeos, 13.034 secretos) | Puntuación | 39,37 / 100 (IC 95%: 38,16-41,13) |
| Classic | Latencia media / p95 / máx | 21,07 ms / 33,66 ms / 292,78 ms |
| Street (60 vídeos, 1.506 secretos) | Puntuación | 11,61 / 100 |
| Street | Latencia media / p95 / máx | 15,49 ms / 23,61 ms / 190,10 ms |
| Clean (100 sesiones, 18.000 frames) | Pérdida de palabras | 0,742% (9,77% frames interrumpidos) |

Duración total de la suite completa: 2 h 58 min 27 s, sin cierres inesperados. StreamBench 1.1 puntúa cada track por separado, sin promedio combinado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el total de pesos es de 10,31 MB en FP32, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; se evaluó en Apple M4 Pro (CoreML EP + CPU EP). Entrenado en RTX 4060 de 8 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos unos pocos cientos de MB libres; también ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime (CPU EP y CoreML EP en macOS); el repositorio incluye `redact.py`, `flinch.py` y un adaptador de StreamBench 1.1.
- Latencia y throughput estimados: 21,07 ms de media y 33,66 ms p95 en el track Classic sobre M4 Pro; 15,49 ms de media en Street.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los modelos habituales de detección de PII en texto (como los basados en Nemotron-PII) no cubren el caso de OCR sobre imagen con redacción en tiempo real, y los motores OCR (PP-OCR, Tesseract) no realizan detección de secretos. No disponible.

## Limitaciones y advertencias

- OCR solo ASCII (97 clases): no cubre texto no latino (ruso, japonés, coreano, chino, kazajo) ni números de intercomunicadores o de casas de 0-11 px (track Street con 11,61 / 100).
- Fugas conocidas en categorías concretas: frases semilla BIP-39 de varias palabras (100,00% de fuga), contraseñas en texto plano dependientes de contexto (93,41%), CVC (93,27%), caducidad (91,93%), fecha de nacimiento (91,87%), widget (87,18%) y cadenas de conexión (80,61%), identificadas como foco de la versión v10.
- Es una red de seguridad de privacidad en tiempo real, no una garantía de seguridad al 100%.
- Riesgo de falsos negativos en entornos con texto muy pequeño o degradado; el 9,77% de frames interrumpidos en el track Clean indica pérdidas puntuales de detección.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de copyright; no se documentan restricciones adicionales.
- Solo se documenta inglés como idioma; no hay soporte declarado para otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/ishekkhal/flinch
- Repositorio GitHub: https://github.com/IshekKhal/flinch
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset piimb/privy: https://huggingface.co/datasets/piimb/privy
- Benchmark StreamBench 1.1: https://github.com/IgorBlink/StreamBench
- Profesor de destilación (PP-OCRv6_tiny_det_onnx): https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- COCO val2017: http://images.cocodataset.org/zips/val2017.zip
