# Intel/ocr-text-recognition

## Resumen

Intel/ocr-text-recognition es un caso de uso de OCR (reconocimiento óptico de caracteres) publicado por Intel en Hugging Face, empaquetado como pipeline de OpenVINO. No es un modelo de lenguaje generativo, sino una composición de dos modelos de PaddleOCR PP-OCRv4: un detector de regiones de texto basado en DBNet (variante `ch_PP-OCRv4_det`) y un reconocedor CRNN-CTC en su variante "server" (`ch_PP-OCRv4_rec_server`), más precisa que la variante móvil sobre tipografías estilizadas o decorativas. Ambos se convierten a formato OpenVINO IR mediante la herramienta `ovc`, que lee directamente los modelos de PaddlePaddle.

El paquete está orientado a despliegues de borde y a casos de analítica de vídeo (el autor lo enmarca como "Metro Analytics"), con soporte de ejecución en CPU y GPU a través de OpenVINO, y sin soporte de NPU. La licencia es MIT y el repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamaño reducido de los dos modelos que lo componen. El pipeline declarado es image-to-text y el idioma declarado es inglés, aunque el reconocedor emplea el diccionario `ppocr_keys_v1.txt` de PP-OCRv4, que cubre caracteres latinos y de otros alfabetos.

Su relevancia actual reside en que ofrece un stack OCR completo, listo para integrarse en aplicaciones de lectura de señalética, escaneo de documentos y verificación de etiquetas, con un coste computacional bajo y un formato de despliegue (OpenVINO IR) optimizado para hardware Intel. Para quien necesite OCR en producción sobre CPU sin depender de GPUs dedicadas, es una opción directa y con licencia permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector DBNet (PP-OCRv4 det) + reconocedor CRNN-CTC (PP-OCRv4 rec server) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP32, FP16 (precisión soportada); cuantización INT8 vía script `export_and_quantize.sh` (el nombre del script lo sugiere, aunque la model card solo declara FP32 y FP16) |
| Idiomas soportados | Inglés declarado en la model card; el diccionario PP-OCRv4 cubre múltiples alfabetos, pero no se detallan en la información disponible |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), generado desde modelos PaddlePaddle |
| Modelo base | PP-OCRv4 de PaddlePaddle |
| Framework de origen | PaddlePaddle |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Tamaño del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El pipeline combina dos redes convolucionales. La etapa de detección usa `ch_PP-OCRv4_det`, un detector DBNet ligero que produce un mapa de probabilidad de texto; en el ejemplo de OpenVINO se aplica un umbral de 0,3 y una dilatación con kernel 9x25 para fusionar caracteres próximos en una sola caja por palabra o línea. La etapa de reconocimiento usa `ch_PP-OCRv4_rec_server`, un CRNN con decodificación CTC que convierte cada región recortada en una cadena de caracteres, usando un mapa de etiquetas construido como símbolo en blanco + caracteres del diccionario `ppocr_keys_v1.txt` + espacio final.

No se proporcionan en la información disponible datos sobre el volumen de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO (no aplica a un modelo OCR). La innovación técnica relevante es la conversión directa de modelos PaddlePaddle a OpenVINO IR con `ovc` y la posibilidad de ejecutar todo el pipeline en CPU o GPU integrada sin reescribir el código, además del redimensionado con preservación de relación de aspecto (letterboxing sobre un lienzo cuadrado de 960x960) para no deformar el texto antes de la detección.

## Capacidades

- Detección de regiones de texto en imágenes y fotogramas de vídeo.
- Reconocimiento de cadenas de texto dentro de cada región detectada, con decodificación CTC.
- Procesamiento de vídeo fotograma a fotograma, con anotación de las cajas detectadas sobre la imagen.
- Lectura de señalética, paneles de salidas, avisos de seguridad y carteles.
- Extracción de texto de formularios, etiquetas y tarjetas de identificación.
- Verificación de etiquetas de paquetes o códigos de barras en logística.
- Soporte multilingüe "out of the box" según la model card, aunque el idioma declarado es inglés.
- Ejecución en CPU y GPU mediante OpenVINO; no soporta NPU.
- No incluye tool calling, razonamiento multi-paso ni modo de pensamiento: es un modelo de visión puro, no un LLM.

## Casos de uso

- Lectura de señalética en estaciones de metro: el pipeline procesa el vídeo de una cámara y anota sobre cada cartel el texto reconocido, útil para inventariar paneles de salidas y avisos de seguridad en tiempo real sobre CPU.
- Digitalización de documentos escaneados: se detectan las regiones de texto de formularios y etiquetas y se extraen las cadenas para volcarlas a un sistema de gestión documental, con coste bajo al ejecutarse en CPU.
- Verificación de etiquetas en logística: lectura de etiquetas de paquete o códigos de barras en una línea de clasificación, comparando el texto reconocido con el pedido esperado.
- Análisis de vídeo con DLStreamer: al estar etiquetado para DLStreamer, el pipeline puede encadenarse en una canalización de analítica de vídeo que detecte y lea texto en flujos continuos.
- Extracción de texto de capturas o imágenes fijas en aplicaciones de accesibilidad: convertir el texto de una imagen en cadena legible para lectores de pantalla o indexación.
- Procesamiento en dispositivos de borde sin GPU dedicada: al soportar CPU y GPU integrada Intel, es adecuado para equipos industriales o mini-PC donde no hay acelerador dedicado.
- Preprocesado para pipelines de LLM: usar el OCR para extraer texto de imágenes y alimentar después un modelo de lenguaje con el contenido reconocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser modelos convolucionales ligeros y ejecutarse en CPU o GPU integrada, la huella de memoria es reducida (el repositorio completo ocupa ~0,1 GB).
- GPU recomendadas: GPU integrada Intel (el ejemplo permite cambiar el dispositivo a "GPU"); no se detallan modelos discretos concretos.
- Cabe en GPU de consumo: sí, al estar pensado para CPU y GPU integrada; no requiere una GPU dedicada de gama alta.
- Opciones de despliegue: OpenVINO Runtime (muestra `openvino_sample.py`), conversión con `ovc`, y script `export_and_quantize.sh` para descarga, conversión y cuantización.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Hardware | Formato | Notas |
|---|---|---|---|---|---|
| Intel/ocr-text-recognition | Pipeline OCR (DBNet + CRNN-CTC, PP-OCRv4) | MIT | CPU/GPU vía OpenVINO | OpenVINO IR | Empaquetado para borde y DLStreamer |
| PaddleOCR PP-OCRv4 (original) | Pipeline OCR | Apache 2.0 (según proyecto PaddleOCR) | CPU/GPU vía PaddlePaddle | Paddle | Modelo base del que deriva este paquete |
| Tesseract OCR | OCR clásico | Apache 2.0 | CPU | Propio | Alternativa histórica, sin pipeline de detección+reconocimiento basado en deep learning en la misma medida |

No se dispone en la información proporcionada de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- No soporta NPU; solo CPU y GPU.
- El idioma declarado es inglés, aunque el diccionario de PP-OCRv4 cubre más alfabetos; la cobertura real multilingüe no se detalla.
- Es un pipeline OCR, no un modelo generativo: no razona, no responde preguntas ni hace tool calling.
- Riesgo de error en tipografías muy estilizadas, texto muy pequeño o imágenes con bajo contraste; la variante "server" mitiga parte de esto frente a la móvil, pero no lo elimina.
- El umbral de detección (0,3 en el ejemplo) y la dilatación son parámetros ajustables; una configuración inadecuada puede fragmentar o fusionar palabras incorrectamente.
- La model card menciona soporte multilingüe "out of the box" sin especificar qué idiomas; conviene validar el idioma objetivo antes de producción.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las licencias de los modelos PaddlePaddle subyacentes.
- El paquete depende de OpenVINO y DLStreamer instalados en el sistema (el ejemplo requiere `--system-site-packages` en el entorno virtual).

## Enlaces

- Hugging Face: https://huggingface.co/Intel/ocr-text-recognition
- Repositorio PaddleOCR (modelo base PP-OCRv4): https://github.com/PaddlePaddle/PaddleOCR
- Caso de uso relacionado, reconocimiento de matrículas: https://huggingface.co/Intel/license-plate-recognition
- OpenVINO (motor de inferencia): no disponible en los resultados de búsqueda
- Documentación de DLStreamer: no disponible en los resultados de búsqueda
