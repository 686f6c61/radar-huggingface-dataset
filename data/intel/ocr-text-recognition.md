# Intel/ocr-text-recognition

## Resumen

Intel/ocr-text-recognition es un pipeline de reconocimiento óptico de caracteres (OCR) empaquetado en formato OpenVINO IR y publicado por Intel. No es un modelo de lenguaje generativo, sino una composición de dos redes de visión por computador derivadas de PaddleOCR PP-OCRv4: un detector de regiones de texto basado en DBNet (`ch_PP-OCRv4_det`) y un reconocedor CRNN-CTC en su variante "server" (`ch_PP-OCRv4_rec_server`), más precisa que la variante móvil en fuentes estilizadas o decorativas.

El objetivo del paquete es ofrecer un stack OCR de extremo a extremo listo para ejecutarse con el runtime de OpenVINO sobre CPU y GPU de Intel, orientado a casos de uso de analítica urbana ("Metro") y despliegues en el borde (edge AI) con DLStreamer. El repositorio pesa aproximadamente 0,1 GB y se distribuye bajo licencia MIT, lo que facilita su integración comercial.

Su relevancia actual radica en que permite procesar flujos de vídeo e imágenes en hardware Intel sin depender de GPUs dedicadas ni de servicios en la nube, con un pipeline reproducible mediante un script de exportación y cuantización incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector DBNet (PP-OCRv4 det) + reconocedor CRNN-CTC (PP-OCRv4 rec server) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16 (precisiones soportadas en OpenVINO IR) |
| Idiomas soportados | Inglés declarado en la model card; el diccionario `ppocr_keys_v1.txt` de PP-OCRv4 cubre múltiples alfabetos |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), generado desde modelos PaddlePaddle mediante `ovc` |

## Arquitectura y entrenamiento

El pipeline combina dos modelos convertidos a OpenVINO IR con la herramienta `ovc` (OpenVINO Model Converter), que lee directamente los modelos de PaddlePaddle. La etapa de detección emplea `ch_PP-OCRv4_det`, un detector DBNet ligero que localiza regiones de texto en el fotograma; en el ejemplo de referencia se redimensiona manteniendo la relación de aspecto sobre un lienzo cuadrado de 960 px y se aplica dilatación al mapa de detección para fusionar caracteres próximos en una sola caja por palabra. La etapa de reconocimiento usa `ch_PP-OCRv4_rec_server`, un CRNN con decodificación CTC que convierte cada región recortada en una cadena de caracteres usando el diccionario `ppocr_keys_v1.txt` (índice 0 reservado para el símbolo blank y un espacio final añadido).

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento ni si hubo ajuste fino adicional por parte de Intel más allá de la conversión de formato. La model card indica que los dispositivos soportados son CPU y GPU, y que la NPU no está soportada. El script `export_and_quantize.sh` automatiza la instalación de dependencias, la descarga de los modelos PP-OCRv4, la conversión a IR y la descarga de una imagen y un vídeo de prueba (`test_video.mp4`, con señales de calle y de stop).

## Capacidades

- Detección de regiones de texto en imágenes y fotogramas de vídeo.
- Reconocimiento de cadenas de texto a partir de regiones recortadas mediante decodificación CTC.
- Procesamiento de vídeo fotograma a fotograma con dibujo de etiquetas sobre las cajas detectadas.
- Soporte de múltiples alfabetos a través del diccionario de caracteres de PP-OCRv4.
- Ejecución en CPU y GPU de Intel mediante OpenVINO Runtime; NPU no soportada.
- Integración con DLStreamer para pipelines de analítica de vídeo en el borde.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de agente: es un modelo exclusivamente de visión aplicada a OCR.

## Casos de uso

- Lectura de señalética en estaciones de metro: el pipeline detecta y transcribe carteles de andén, paneles de salidas y avisos de seguridad en flujos de vídeo, aprovechando la variante server del reconocedor para fuentes decorativas o estilizadas.
- Escaneo de documentos: extracción de texto de formularios, etiquetas y tarjetas de identificación en aplicaciones de digitalización ejecutadas localmente sobre CPU Intel, sin enviar imágenes a la nube.
- Verificación de etiquetas en logística: lectura de etiquetas de paquetes o códigos en cintas transportadoras, con despliegue en el borde mediante DLStreamer y latencia contenida al ejecutarse en hardware Intel.
- Analítica de tráfico y matrículas genéricas: el pipeline sirve como base para leer paneles y rótulos en cámaras urbanas; para matrículas específicas la model card remite al caso de uso `Intel/license-plate-recognition`.
- Digitalización de archivo histórico: procesamiento por lotes de imágenes escaneadas en servidores con CPU, usando FP16 para reducir el consumo de memoria y acelerar la inferencia.
- Automatización de accesos y control de documentación: lectura de credenciales o pases en puntos de entrada con hardware Intel integrado, al no requerir GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa unos 0,1 GB y los modelos PP-OCRv4 son ligeros, por lo que la inferencia cabe holgadamente en memoria de CPU o en GPU integrada.
- GPU recomendadas: GPUs integradas de Intel (la model card indica cambiar el dispositivo a "GPU" para ejecutar en GPU integrada); no se especifican modelos discretos.
- Cabe en hardware consumer: sí, al ejecutarse en CPU y GPU integrada de Intel sin necesidad de GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime (muestra `openvino_sample.py`), DLStreamer para pipelines de vídeo, y conversión previa con `ovc` desde PaddlePaddle.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Intel/ocr-text-recognition | Pipeline OCR (DBNet + CRNN-CTC) en OpenVINO IR | Imágenes y vídeo; entrada de detección a 960 px en el ejemplo | MIT | Hugging Face (Intel) |
| PaddleOCR PP-OCRv4 (original) | Pipeline OCR en PaddlePaddle | Imágenes; mismas redes base | Apache 2.0 (según proyecto PaddleOCR) | GitHub PaddlePaddle |
| Intel/license-plate-recognition | Pipeline OCR especializado en matrículas | Imágenes de matrículas | no disponible | Hugging Face (Intel) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta CPU y GPU; la NPU no está soportada según la model card.
- El idioma declarado en los metadatos es inglés, aunque el diccionario de PP-OCRv4 cubre más alfabetos; la precisión en otros idiomas no está verificada en la información disponible.
- Es un modelo de OCR, no un modelo de lenguaje: no genera texto libre ni razona sobre el contenido extraído.
- Riesgo de errores de reconocimiento en fuentes muy degradadas, texto manuscrito o imágenes de baja resolución; la variante server mejora sobre la móvil en fuentes estilizadas, pero no elimina el riesgo.
- La licencia MIT permite uso comercial, pero conviene revisar las licencias de los modelos PaddleOCR subyacentes y del diccionario incluido.
- El flujo de instalación requiere Python 3.11+, OpenVINO y DLStreamer, y el entorno virtual debe crearse con `--system-site-packages` para acceder a los paquetes del sistema.
- No se publican métricas de precisión ni de latencia, por lo que la validación en producción debe hacerse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/ocr-text-recognition
- Caso de uso relacionado (matrículas): https://huggingface.co/Intel/license-plate-recognition
- PaddleOCR (modelo base PP-OCRv4): https://github.com/PaddlePaddle/PaddleOCR
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
