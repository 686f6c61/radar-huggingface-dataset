# mojtabazarrrreh/PP-OCRv6-Medium-Industrial

## Resumen
PP-OCRv6 Medium Industrial es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la lectura de displays digitales de siete segmentos en entornos industriales. Lo publica el usuario mojtabazarrrreh en Hugging Face y parte del modelo PaddlePaddle/PP-OCRv6_medium_rec, sobre el que se ha hecho fine-tuning para limitar el vocabulario a los diez dígitos decimales (0-9). El objetivo es convertir la lectura de indicadores físicos (contadores, paneles de instrumentación, medidores) en datos digitales procesables.

El modelo es un reconocedor puro: no detecta la región del display, sino que recibe la imagen ya recortada (tensor de entrada de 64x320 píxeles en formato CHW/BGR) y devuelve la secuencia de dígitos con una puntuación de confianza. Está pensado para aplicarse en un pipeline de visión industrial donde antes se localiza el display con otro modelo de detección.

Su relevancia radica en que el OCR de propósito general suele fallar en displays de siete segmentos por reflejos, segmentos incompletos, bajo contraste y geometrías atípicas de los dígitos. El repositorio ocupa 0,1 GB, es de reciente publicación (diciembre de 2026) y reporta un 93,54 % de exactitud en un conjunto de test industrial propio, lo que lo hace interesante para automatización de medición y monitorización de procesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR con backbone LCNetV4 y neck EncoderWithLightSVTR; decodificación CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada fija de 64x320 píxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (vocabulario reducido a dígitos 0-9) |
| Licencia | no disponible |
| Formato de pesos | Grafo estático de inferencia de Paddle (inference.pdiparams, inference.yml, inference.json) |

## Arquitectura y entrenamiento
El modelo se construye sobre PP-OCRv6_medium_rec de PaddlePaddle. La arquitectura combina un backbone LCNetV4, un cuello de reconocimiento EncoderWithLightSVTR y un decodificador CTC (con NRTR empleado durante el entrenamiento). La entrada es un tensor [3, 64, 320] en convención BGR, y el paso final es una decodificación CTC restringida a un vocabulario de diez dígitos.

El fine-tuning se realizó con 5.839 imágenes de entrenamiento, mezclando muestras industriales propietarias (motivadas por la experiencia en la planta de LECA Iran) y datos públicos de siete segmentos (MiXaiLL76/7SEG_OCR y chakibmed/bp-monitor-seven-segment). La evaluación se hizo sobre un conjunto de test industrial propio de 418 imágenes. Se eliminaron los puntos decimales y se excluyeron las lecturas negativas, de modo que el modelo devuelve la cadena de dígitos sin calibración numérica.

## Capacidades
- Reconocimiento de displays de siete segmentos ya recortados, devolviendo la cadena de dígitos con una puntuación de confianza.
- Preservación de ceros a la izquierda (por ejemplo, "0118").
- Vocabulario restringido a los dígitos 0-9.
- Decodificación CTC en inferencia con grafo estático de Paddle.
- Acepta imágenes RGB reorientadas por EXIF y las adapta manteniendo el aspecto a la entrada fija 64x320.
- Requiere un paso de detección/crop previo: no localiza el display por sí solo.
- No soporta texto general, letras, signos, tool calling, agentes ni capacidades multilingües más allá de los dígitos.

## Casos de uso
- Monitorización de procesos industriales: cada pocos minutos se captura una foto del panel, se recorta el display y se pasa al modelo para enviar la lectura a un sistema SCADA o a una base de datos histórica.
- Lectura de contadores de consumo (agua, gas, energía): con una cámara fija y un pipeline de detección + este reconocedor se automatiza la toma de lectura sin intervención humana.
- Automatización de líneas de producción: integración del reconocedor en un flujo de control para verificar valores de temperatura, presión o velocidad mostrados en instrumentos analógicos-digitales.
- Mantenimiento predictivo: registro sistemático de indicadores de maquinaria para detectar desviaciones de tendencia a partir de series temporales de lecturas.
- Digitalización de equipos de medida portátiles (tensiómetros, multímetros): el modelo funciona bien con iluminación variable y ángulos modestos, útil en inspecciones con cámaras móviles.
- Verificación de paneles en control de calidad: comparar la lectura reconocida con el valor esperado de la línea para detectar displays defectuosos o mal calibrados.
- Telemetría en plantas sin conectividad: en instalaciones legacy, una cámara con un dispositivo embebido que ejecute PaddleOCR puede convertir paneles no conectados en datos digitales.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exact-match accuracy | 93,54 % | Test industrial propio (418 imágenes) |
| Character error rate (CER) | 2,55 % | Test industrial propio |
| Imágenes de entrenamiento | 5.839 | Mixto industrial + público |
| Imágenes de evaluación | 418 | Hold-out industrial propio |

Los resultados se miden sobre un conjunto de test industrial propietario, no sobre un benchmark público general. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible cuantitativamente; el repositorio de 0,1 GB sugiere un modelo compacto apto para CPU y GPU de gama baja, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponibles; el entorno de entrenamiento usó PaddlePaddle 3.3.0 / PaddleOCR 3.7.0, con opciones de build CPU o GPU.
- Cabe en GPU consumer: muy probablemente sí por su tamaño reducido (0,1 GB), aunque no se confirma el modelo exacto.
- Opciones de despliegue: PaddleOCR (TextRecognition) con PaddlePaddle 3.3.0; el grafo estático de Paddle es el formato de inferencia principal. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no de OCR).
- Latencia y throughput: no disponibles; la entrada fija 64x320 permite lotes pequeños y despliegue en tiempo real, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del repo | Contexto/entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PP-OCRv6 Medium Industrial | OCR de dígitos (siete segmentos) | 0,1 GB | 64x320 fijo | 93,54 % exact-match en test propio; CER 2,55 % | no disponible | Hugging Face (0 descargas) |
| PP-OCRv6_medium_rec (base) | OCR de texto general | no disponible | variable | no disponible | no disponible | Hugging Face (PaddlePaddle) |
| OCR general (Tesseract, TrOCR, etc.) | OCR de texto/dígitos | variable | variable | no disponible | variable | diversa |

No se dispone de cifras públicas para comparar directamente con modelos alternativos en la tarea concreta de siete segmentos industriales.

## Limitaciones y advertencias
- Es un reconocedor: no detecta el display. Hay que recortar la región antes de inferir.
- Vocabulario restringido a dígitos 0-9: no reconoce letras, signos, puntos decimales ni lecturas negativas.
- Elimina puntos decimales: una lectura "11.8" se devuelve como "118", sin calibración numérica.
- La puntuación de confianza no es una probabilidad calibrada de acierto.
- Exactitud medida solo en un conjunto de test industrial propio de 418 imágenes, no en benchmarks públicos; el riesgo de sobreajuste al dominio de LECA Iran no se puede descartar.
- Riesgo de alucinación modulado por el vocabulario cerrado, pero un display mal iluminado o con segmentos rotos puede producir secuencias incorrectas sin señal explícita.
- Licencia no disponible: hay que verificar permisos antes de uso comercial en producción.
- No se documentan sesgos de entrenamiento ni cobertura de idiomas.
- La robustez ante reflejos extremos, movimiento y ángulos grandes no está cuantificada.
- No se ha definido política de versiones ni mantenimiento del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mojtabazarrrreh/PP-OCRv6-Medium-Industrial
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Dataset MiXaiLL76/7SEG_OCR: https://huggingface.co/datasets/MiXaiLL76/7SEG_OCR
- Dataset chakibmed/bp-monitor-seven-segment: https://huggingface.co/datasets/chakibmed/bp-monitor-seven-segment
- Contexto industrial mencionado: https://leca.ir/
- Repositorio de código paddleocr (referencia): https://github.com/PaddlePaddle/PaddleOCR
