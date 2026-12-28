# Mithil-AI/platelite

## Resumen

PlateLite es un modelo de reconocimiento óptico de caracteres (OCR) especializado en matrículas de vehículos indias, desarrollado por Mithil Maske bajo el sello Mithil-AI. A diferencia de los lectores genéricos, está diseñado para funcionar en dispositivos móviles y de borde (edge) sin conexión, partiendo de una imagen ya recortada de la matrícula y devolviendo hasta 12 caracteres alfanuméricos.

El modelo tiene aproximadamente 2,0 millones de parámetros y ocupa 8,1 MB en formato FP32 (2,7 MB en INT8), lo que lo hace apto para inferencia on-device. Se entrenó íntegramente con datos sintéticos generados por procedimiento, sin una sola fotografía real de matrícula, una innovación que evita problemas de privacidad y de disponibilidad de datasets etiquetados.

Es relevante ahora porque demuestra que un modelo de visión muy pequeño, destilado por generación sintética, puede superar a lectores generalistas mucho más grandes en una tarea concreta, con un coste computacional mínimo y despliegue en ONNX, TFLite/LiteRT y Core ML.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera (detalles exactos no disponibles) |
| Parámetros totales | 2.018.701 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 192 × 96 píxeles en escala de grises) |
| Tipos de cuantización | FP32 e INT8 |
| Idiomas soportados | Inglés (matrículas indias en alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite/LiteRT, Core ML, safetensors |

## Arquitectura y entrenamiento

PlateLite es un modelo de imagen a texto que recibe un recorte en escala de grises de 192 × 96 píxeles con valores 0–255 y produce una salida de tipo `float32` con forma 1 × 12 × 37: doce posiciones de carácter y 37 clases (0 = vacío, 0–9 y A–Z). La predicción se obtiene tomando la clase de mayor probabilidad en cada fila y descartando las vacías. El archivo `plate_reader.py` añade las reglas del formato indio y una puntuación de confianza. La model card no especifica la arquitectura interna (número de capas, convoluciones, etc.), por lo que ese dato figura como no disponible.

El entrenamiento se realizó exclusivamente con datos sintéticos: un generador produce matrículas de una y dos líneas, en seis colores (blanco, amarillo, negro, verde, rojo y azul), con letras pintadas a mano, series estatales (`MH12AB1234`), BH, comerciales, EV, temporales, militares y vintage. No se partió de pesos preentrenados. No se menciona el uso de RLHF ni DPO, ni el número exacto de tokens o imágenes de entrenamiento (no disponible).

## Capacidades

- Reconocimiento de matrículas indias de una y dos líneas, vistas de frente o ligeramente desde el lado.
- Soporte de formatos: series estatales, BH, comerciales, EV, temporales, militares y vintage.
- Diversidad cromática: placas blancas, amarillas, negras, verdes, rojas y azules, incluidas letras pintadas a mano.
- Salida estructurada de hasta 12 caracteres con puntuación de confianza.
- Despliegue en plataformas móviles y de borde: ONNX Runtime, LiteRT/TFLite (Android) y Core ML (iOS 15 o superior).
- Ejecución totalmente offline, sin conexión a red.
- Integración con un detector previo (por ejemplo, `Mithil-AI/yolov8-license-plate-detector`) para localizar la matrícula en una foto completa.
- No incluye tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- **Control de accesos en parkings y garajes:** alimentado por un detector YOLO más PlateLite, el sistema lee la matrícula en un dispositivo de borde sin conexión y abre la barrera; el modelo de 2,7 MB cabe en un SoC de bajo consumo y ofrece ~18 ms por placa.
- **Aplicaciones móviles de registro de vehículos:** integración con Core ML o LiteRT para que un operario fotografíe la matrícula y obtenga el texto al instante en un iPhone o Android, sin enviar imágenes a la nube.
- **Auditoría de flotas y logística:** procesamiento por lotes de miles de recortes de matrículas almacenados en un servidor, usando ONNX Runtime, para inventariar vehículos y detectar duplicados.
- **Investigación y control en carretera (uso interno):** asistencia a operadores con lecturas automáticas de matrículas en entornos de baja latencia; debe combinarse con revisión humana por el riesgo de error (75 % de acierto completo).
- **Digitalización de archivos históricos:** extracción de matrículas de fotografías antiguas de vehículos indios para construir catálogos o bases de datos, con validación manual posterior.
- **Pruebas de concepto de ALPR/ANPR en educación e investigación:** el modelo y su generador sintético sirven para experimentar con pipelines de OCR de bajo coste y para evaluar técnicas de entrenamiento sin datos reales.
- **Verificación en puntos de carga de vehículos eléctricos:** lectura de matrículas de vehículos en un cargador inteligente para asociar sesiones de carga, con preprocesado y detección previos.

## Benchmarks y rendimiento

Evaluación sobre 106 matrículas indias reales no usadas en entrenamiento (criterio: todos los caracteres correctos; O y 0 se consideran equivalentes para todos los lectores comparados). El intervalo de confianza del 95 % es 67–83 %.

| Modelo | Recorte ajustado | 30 % de espacio extra | Tamaño | Tiempo/placa |
|---|---|---|---|---|
| **PlateLite** | **80 / 106 (75 %)** | **82 / 106 (77 %)** | 8,1 MB | 18 ms |
| RapidOCR (PP-OCRv6 small) | 64 / 106 | 63 / 106 | 31,7 MB | 439 ms |
| fast-plate-ocr XS v2 | 39 / 106 | 14 / 106 | 3,3 MB | 3 ms |
| fast-plate-ocr S v2 | 24 / 106 | 17 / 106 | 5,3 MB | 24 ms |
| EasyOCR | 17 / 106 | 15 / 106 | 98,3 MB | no medido |

Desglose de PlateLite en recorte ajustado: una línea 51/66 (77 %), dos líneas 29/40 (73 %), blancas 34/43 (79 %), amarillas 41/55 (75 %). Con confianza ≥ 0,9 respondió a 70 placas y falló 3. El modelo INT8 acertó 78/106. Los tiempos corresponden a dos hilos en un procesador de portátil.

## Requisitos de hardware

- **VRAM estimada:** 8,1 MB en FP32 y 2,7 MB en INT8; cabe holgadamente en cualquier GPU, CPU o NPU de móvil.
- **GPU recomendadas:** no requiere GPU dedicada; funciona en CPU. Para despliegues de servidor con grandes volúmenes, cualquier GPU consumer (p. ej. RTX 4090) está muy por encima de las necesidades.
- **GPU de consumo:** sí, cabe en todas las GPU consumer y también en Raspberry Pi y SoCs móviles.
- **Opciones de despliegue:** ONNX Runtime (cualquier plataforma), LiteRT/TFLite (Android), Core ML (iOS 15+), PyTorch mediante el código del repositorio de GitHub.
- **Latencia y throughput:** ~18 ms por placa en dos hilos de CPU (FP32). La velocidad en teléfonos reales no se ha medido; Core ML se convirtió pero no se ejecutó en un dispositivo Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Aciertos (106 placas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlateLite | 2,0 M | Imagen 192 × 96 gris | 80 (75 %) | Apache 2.0 | Hugging Face + GitHub |
| RapidOCR (PP-OCRv6 small) | no disponible | OCR general | 64 | no disponible | Hugging Face |
| fast-plate-ocr XS v2 | no disponible | Matrículas multitud | 39 | no disponible | Hugging Face |
| fast-plate-ocr S v2 | no disponible | Matrículas multitud | 24 | no disponible | Hugging Face |
| EasyOCR | no disponible | OCR general | 17 | no disponible | Hugging Face |

La comparación favorece a PlateLite porque se construyó específicamente para matrículas indias; los demás son lectores generalistas o multinacionales.

## Limitaciones y advertencias

- **Precisión limitada:** lee correctamente ~3 de cada 4 placas reales; no debe usarse solo en decisiones con consecuencias legales o de acceso (multas, control de accesos) sin verificación humana.
- **Alucinación y confusiones:** confunde caracteres visualmente parecidos como B/8 y falla con letras inclinadas, decorativas, logotipos u otro texto en la placa.
- **Cobertura de formatos escasa:** apenas probado en placas negras, verdes, rojas, azules, militares y temporales.
- **Sin soporte:** letras curvas, escrituras regionales, fotos giradas o boca abajo y matrículas de otros países.
- **Dependencia de recorte:** requiere que la imagen contenga solo la matrícula; no localiza placas en una foto completa (necesita detector previo).
- **Evaluación pequeña:** solo 106 placas reales; el intervalo de confianza (67–83 %) es amplio y el test se usó para elegir el modelo, lo que puede inflar ligeramente el resultado.
- **Privacidad:** las matrículas son datos personales; respetar la normativa aplicable y no compartir imágenes sin permiso.
- **Licencia:** Apache 2.0 permite uso comercial, modificación y redistribución; conservar la atribución y el aviso de licencia.
- **Core ML:** convertido pero no validado en dispositivo Apple real.

## Enlaces

- [Hugging Face: Mithil-AI/platelite](https://huggingface.co/Mithil-AI/platelite)
- [Repositorio GitHub: PlateLite](https://github.com/mithilai/PlateLite)
- [Informe técnico (PDF)](https://github.com/mithilai/PlateLite/blob/main/paper/platelite.pdf)
- [Detector de matrículas recomendado](https://huggingface.co/Mithil-AI/yolov8-license-plate-detector)
