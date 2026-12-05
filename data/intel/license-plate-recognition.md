# Intel/license-plate-recognition

## Resumen

License Plate Recognition es un pipeline compuesto publicado por Intel en Hugging Face que combina dos modelos especializados para localizar matrículas de vehículos en vídeo y leer su contenido alfanumérico. El primer componente es un detector YOLOv8 afinado para localizar matrículas como cajas orientadas; el segundo es el reconocedor de texto PaddleOCR PP-OCRv4, que convierte cada recorte en una cadena de texto. Ambos se distribuyen como modelos OpenVINO IR en FP32 y se orquestan mediante DLStreamer y GstAnalytics sobre GStreamer.

El modelo no es un LLM ni un transformer generativo, sino una solución de visión por computador orientada a despliegue en el edge. Está pensado para ejecutarse en CPU, GPU y NPU de Intel a través de OpenVINO, lo que permite integrarlo en infraestructuras de videovigilancia, peajes y control de accesos sin depender de aceleradores de gran formato. Su relevancia actual radica en la madurez del stack OpenVINO 2026 y DLStreamer, que ya derivan automáticamente el decodificador CTC para el reconocedor PaddleOCR incluido.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLOv8 (detección de objetos) + reconocedor PaddleOCR PP-OCRv4 (CTC de reconocimiento de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 únicamente en el paquete distribuido; el script de exportación no realiza cuantización |
| Idiomas soportados | en (etiqueta de idioma declarada); el reconocedor PP-OCRv4 es multilingüe según PaddleOCR, pero el pipeline se documenta en inglés |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml + .bin); modelos originales en PyTorch (YOLOv8) y PaddlePaddle (PP-OCRv4) |

## Arquitectura y entrenamiento

El pipeline se compone de dos redes independientes encadenadas. La primera es un YOLOv8 (variante yolov8n según la ruta del archivo `yolov8n_retrained.xml`) reentrenado para detectar matrículas como cajas delimitadoras orientadas; devuelve una caja por matrícula. La segunda es `ch_PP-OCRv4_rec_infer`, el reconocedor de texto de PaddleOCR PP-OCRv4, que actúa como clasificador downstream sobre cada región recortada y produce la cadena de caracteres. La decodificación CTC la deriva automáticamente DLStreamer 2026.0 o superior, que expone el texto reconocido como metadato `GstAnalytics.ClsMtd` con relación `CONTAIN` respecto a la detección.

No se detallan en la model card el número de tokens de entrenamiento ni la composición exacta del dataset. Sí se indica que el detector fue entrenado principalmente con matrículas europeas y estadounidenses, y que su precisión depende de la distribución regional de los datos; para otras regiones se recomienda reentrenar el YOLOv8 con un conjunto representativo. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión. La innovación técnica destacable es la integración con DLStreamer y GstAnalytics para construir el pipeline completo con elementos GStreamer (`gvadetect`, `gvaclassify`, `gvawatermark`) sin necesidad de un `model-proc` externo para esta variante concreta.

## Capacidades

- Detección de matrículas de vehículos en flujos de vídeo mediante cajas orientadas.
- Reconocimiento óptico de caracteres sobre cada matrícula detectada, con salida como cadena de texto.
- Ejecución sobre CPU, GPU y NPU de Intel mediante OpenVINO.
- Integración nativa con DLStreamer y GStreamer para pipelines de analítica de vídeo en tiempo real.
- Exposición del texto reconocido como metadato GstAnalytics para su consumo por etapas posteriores.
- Soporte de vídeo de entrada con decodificación estándar (`decodebin3`) y salida anotada con marca de agua y muxado H.264 mediante OpenH264.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.
- Capacidades multilingües limitadas por el diccionario de caracteres del reconocedor; para alfabetos no latinos se requiere un `model-proc` personalizado.

## Casos de uso

- Peajes y control de accesos: el pipeline lee matrículas en puertas, depósitos y entradas de aparcamiento en tiempo real, encadenando detección y OCR sobre el flujo de cámara.
- Búsqueda de vehículos y forense: indexación de las matrículas observadas en una estación para consultas investigativas posteriores, gracias a la salida estructurada como metadatos.
- Monitorización de flotas y autobuses: correlación de matrículas detectadas con horarios operativos para verificar la presencia y puntualidad de vehículos.
- Aparcamientos inteligentes: registro automático de entradas y salidas con lectura de matrícula en el edge, sin enviar vídeo a la nube.
- Control de accesos a instalaciones privadas: verificación de matrículas autorizadas en barreras y garajes con inferencia local sobre CPU o NPU Intel.
- Analítica de tráfico urbano: conteo y clasificación de vehículos por matrícula en despliegues de videovigilancia municipal con OpenVINO sobre hardware Intel existente.
- Despliegue en dispositivos de borde: al ejecutarse en CPU, GPU y NPU Intel, encaja en cajas de videovigilancia y equipos industriales sin GPU dedicada de gran formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ejecutarse en FP32 con OpenVINO sobre CPU, GPU y NPU Intel, no se especifican requisitos de memoria de vídeo.
- GPU recomendadas: no se detallan modelos concretos; la model card indica soporte para GPU Intel a través de OpenVINO.
- Cabe en GPU de consumo: no disponible como dato explícito; el soporte declarado es CPU, GPU y NPU Intel, no GPU de consumo de otros fabricantes.
- Opciones de despliegue: OpenVINO 2026, DLStreamer 2026.0 o superior, GStreamer con bindings de Python, y el script `export_and_quantize.sh` para descargar modelos y vídeo de muestra.
- Latencia y throughput: no disponibles.
- Requisitos de software: Python 3.11 o superior, entorno virtual con `--system-site-packages`, `setupvars.sh` de OpenVINO y `setup_dls_env.sh` de DLStreamer, además de exportar `PYTHONPATH` con las rutas de DLStreamer.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el pipeline se apoya en componentes ampliamente extendidos: YOLOv8 de Ultralytics para detección y PaddleOCR PP-OCRv4 para reconocimiento, ambos con versiones upstream públicas, pero no se aportan métricas comparativas frente a otras soluciones de reconocimiento de matrículas.

## Limitaciones y advertencias

- La precisión del detector depende de la distribución regional de los datos de entrenamiento; fue entrenado principalmente con matrículas europeas y estadounidenses y requiere reentrenamiento para otras regiones.
- El paquete distribuido es FP32 y el script de exportación no realiza cuantización, lo que puede limitar el rendimiento en hardware modesto.
- El reconocedor PP-OCRv4 es un modelo CTC; para variantes distintas o alfabetos no latinos se necesita un `model-proc` personalizado con el diccionario de caracteres adecuado.
- La model card advierte de que la validación previa se realizó con el stack de desarrollo RC1, por lo que pueden existir diferencias con versiones estables.
- El módulo Python de DLStreamer no está en `sys.path` por defecto; es necesario exportar `PYTHONPATH` manualmente.
- No se documentan sesgos específicos, tasas de alucinación (no aplica a un modelo de OCR) ni restricciones adicionales de licencia MIT para uso comercial.
- Al ser un pipeline de dos etapas, los errores del detector (matrículas no localizadas o cajas imprecisas) se propagan al OCR y producen lecturas vacías o incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/license-plate-recognition
- Script de exportación y descarga: https://huggingface.co/Intel/license-plate-recognition/resolve/main/export_and_quantize.sh
- Detector YOLOv8 de matrículas (Intel Edge AI Resources): https://github.com/open-edge-platform/edge-ai-resources
- PaddleOCR PP-OCRv4: https://github.com/PaddlePaddle/PaddleOCR
- Ejemplo DLStreamer de reconocimiento de matrículas: https://github.com/open-edge-platform/dlstreamer/blob/main/samples/gstreamer/gst_launch/license_plate_recognition/license_plate_recognition.sh
- Referencia de `model_proc` de DLStreamer: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/dev_guide/model_proc_file.html
