# bubblewright/manga-speech-bubble-segmentation

## Resumen

`bubblewright/manga-speech-bubble-segmentation` es un modelo de segmentación de instancias basado en YOLOv8m-seg, desarrollado por bubblewright, que detecta y devuelve la silueta exacta de cada bocadillo de diálogo en una página de manga. No se limita a cajas delimitadoras: produce máscaras poligonales listas para recortar, lo que lo hace útil para procesos de traducción, limpieza y rotulación de manga. Es el componente de detección de bocadillos de Bubblewright, una aplicación libre y de código abierto para traducir, limpiar y maquetar manga.

El modelo se entrenó con 6.457 páginas y 82.437 bocadillos extraídos de 72 volúmenes de Manga109-s, y se presenta en dos formatos: pesos Ultralytics YOLO (`.pt`) para Python y reentrenamiento, y un ONNX con entrada fija de 1 × 3 × 1024 × 1024. El repo ocupa 0,2 GB. Su relevancia actual radica en que combina una precisión alta en dominio (mAP50 de máscara 0,981 sobre volúmenes no vistos) con inferencia ligera: aproximadamente un segundo por página en el procesador de un portátil (Ryzen 7 8840HS).

No obstante, es un modelo estrechamente especializado en manga impreso japonés, y su licencia AGPL-3.0 (derivada del uso de Ultralytics) presenta dudas para uso comercial que conviene resolver antes de integrarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8m-seg (segmentación de instancias, backbone CNN) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Resolución de entrada | 1024 × 1024 px (tamaño de entrenamiento) |
| Tipos de cuantización | no disponible (formato original fp32 en .pt y .onnx; no se documentan cuantizaciones int8/fp16) |
| Idiomas soportados | ja (japonés, en el sentido de manga japonés; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Ultralytics `.pt` y ONNX (1 × 3 × 1024 × 1024) |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El modelo parte de YOLOv8m-seg, un detector de una etapa con rama de segmentación de instancias, ajustado a 1024 px sobre 6.457 páginas y 82.437 bocadillos procedentes de 72 volúmenes de Manga109-s. El entrenamiento se realizó en dos fases, de 20 y luego 27 épocas. La partición de validación está confirmada para la segunda fase; para la primera es muy probable que fuese la misma, aunque el registro no se conservó, según indica el autor.

Las páginas proceden de Manga109-s (Universidad de Tokio) y las máscaras de MangaSegmentation, de Minshan Xie y coautores. El conjunto de validación se reservó con 13 volúmenes excluidos del entrenamiento, aunque el autor advierte que esas mismas páginas sirvieron para seleccionar la mejor ronda, por lo que cabe esperar puntuaciones ligeramente inferiores en manga nuevo.

## Capacidades

- Segmentación de instancias de bocadillos de diálogo: devuelve contornos poligonales (`result.masks.xy`) en píxeles de página, no solo cajas.
- Detección simultánea con puntuación de confianza por instancia (`result.boxes.conf`).
- Entrada de imagen RGB a 1024 × 1024 px; admite `retina_masks=True` para bordes de máscara refinados.
- Exportación a ONNX para ejecución con ONNX Runtime sin dependencia de PyTorch.
- Reentrenamiento y fine-tuning mediante la API de Ultralytics.
- Sin capacidades de texto, tool calling, agentes, visión generalista, audio ni razonamiento multimodal.
- No realiza OCR: detecta la silueta y la posición del bocadillo, no el texto contenido.

## Casos de uso

- Traducción automática de manga: la máscara poligonal permite recortar cada bocadillo, pasar el texto a un motor OCR y después limpiar el hueco con inpainting. La detección de la forma exacta evita recomponer líneas de dibujo que se cruzan con la caja rectangular.
- Limpieza y redibujado de páginas (cleaning): con la silueta exacta, un pipeline puede rellenar el interior del bocadillo de blanco y conservar intactos los trazos que quedan fuera del contorno, algo que una caja delimitadora no permite.
- Rotulación y typesetting automatizado: las coordenadas del contorno sirven para calcular el área disponible y colocar el texto traducido respetando la forma del bocadillo.
- Herramienta de escritorio para escaneo de tankōbons: la inferencia de aproximadamente un segundo por página en CPU permite procesar tomos completos sin GPU, encajando en un flujo local.
- Digitalización de archivos y catalogación: indexar páginas por número y tamaño de bocadillos para localizar páginas de diálogo denso u hojas sin texto.
- Control de calidad en pipelines editoriales: detectar páginas donde el detector devuelve cero bocadillos o máscaras solapadas anómalas, que son los indicadores de fallo documentados.
- Segmentación previa a tareas de OCR de texto vertical japonés: al aislar la región del bocadillo, los motores OCR especializados en japonés trabajan sobre recortes limpios con la orientación correcta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre Manga109-s, con 13 volúmenes excluidos del entrenamiento: 1.221 páginas y 14.741 bocadillos.

| Métrica | Caja | Máscara |
|---|---|---|
| Precisión | 0,965 | 0,966 |
| Exhaustividad | 0,971 | 0,977 |
| mAP50 | 0,980 | 0,981 |
| mAP50-95 | 0,954 | 0,904 |

Rendimiento fuera de dominio (solo entrenado con manga; IoU 0,5, `conf=0.25`):

| Conjunto | Páginas | Bocadillos | Comparado por | Precisión | Exhaustividad |
|---|---|---|---|---|---|
| Pepper&Carrot en japonés (29 páginas en color) | 29 | 180 | Máscara | 0,89 | 0,69 |
| Fantastic Comics #17 (1941) | 20 | 251 | Caja | 0,91 | 0,69 |

No se han publicado resultados comparativos frente a otros segmentadores de bocadillos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU viable: aproximadamente 1 segundo por página en un Ryzen 7 8840HS, con `imgsz=1024`. Es el escenario de referencia del autor.
- VRAM estimada para GPU: no disponible en la información proporcionada. Con YOLOv8m-seg a 1024 px, la huella cabe holgadamente en GPU de consumo, pero no hay cifra oficial.
- GPU recomendadas: no disponibles. El modelo no exige aceleración gráfica; cualquier GPU con soporte CUDA o ejecución en CPU es utilizable.
- Cabe en GPU de consumo: sí, por arquitectura y tamaño del repo (0,2 GB); no se detallan modelos concretos.
- Despliegue: Python con `ultralytics` y `huggingface_hub` (formato `.pt`), ONNX Runtime (`.onnx`, entrada fija 1 × 3 × 1024 × 1024). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: unos 1000 ms por página en CPU de portátil; cifras en GPU no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la información proporcionada. A continuación se recoge lo poco que el autor menciona sobre el dominio:

| Modelo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|
| bubblewright/manga-speech-bubble-segmentation | Segmentación de instancias de bocadillos | AGPL-3.0 | Hugging Face (`.pt`, `.onnx`) |
| Otros detectores de bocadillos | Comparación no disponible | no disponible | no disponible |
| Segmentadores de instancias generalistas (p. ej. familia YOLOv8-seg sin ajustar) | Clases COCO; no específicos de manga | AGPL-3.0 (Ultralytics) | Disponibles, pero sin métricas comparadas aquí |

## Limitaciones y advertencias

- Bocadillos adyacentes o que se tocan se devuelven a veces como una única forma.
- Las colas largas y finas de los bocadillos pueden recortarse.
- No detecta texto sin bocadillo ni onomatopeyas.
- Todas las páginas de entrenamiento tenían al menos un bocadillo: conviene comprobar el comportamiento en páginas sin ninguno.
- Entrenado con manga impreso japonés, mayoritariamente páginas dobles en blanco y negro. Los webtoons no se han probado y el rendimiento fuera de dominio cae de forma clara (exhaustividad 0,69 en Pepper&Carrot y Fantastic Comics).
- Las métricas de validación se eligieron sobre las mismas páginas usadas para seleccionar la ronda de entrenamiento; el rendimiento real en manga nuevo será algo menor.
- Riesgo de alucinación no aplica como tal al ser segmentación, pero sí hay falsos positivos y fusiones de instancia; el autor recomienda bajar `conf` a 0,2 en Bubblewright para capturar bocadillos irregulares, a costa de más falsos positivos.
- Licencia AGPL-3.0 impuesta por el uso de Ultralytics YOLO: obliga a liberar el código derivado si se distribuye o se ofrece como servicio en red.
- Advertencia adicional sobre datos: la página de MangaSegmentation permite uso académico y comercial con atribución, pero los ficheros de anotación declaran CC BY-NC 4.0 (no comercial). Antes de un uso comercial hay que aclararlo con sus autores.
- Los términos de Manga109-s no permiten redistribuir las páginas; el repositorio no las incluye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bubblewright/manga-speech-bubble-segmentation
- Repositorio de Bubblewright: https://github.com/hackermen0/Bubblewright
- Manga109-s (Universidad de Tokio): http://www.manga109.org/
- Dataset de máscaras MangaSegmentation: https://huggingface.co/datasets/MS92/MangaSegmentation
- Dataset de etiquetas de referencia para otros cómics (Manga Layout): https://huggingface.co/datasets/mayocream/manga-layout
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Obra de ejemplo Pepper&Carrot: https://www.peppercarrot.com
- Ponencia de MangaSegmentation (CVPR 2025), citada en la model card: Xie et al., "Advancing Manga Analysis: Comprehensive Segmentation Annotations for the Manga109 Dataset"
- Artículo de Manga109, citado en la model card: Aizawa et al., "Building a Manga Dataset 'Manga109' with Annotations for Multimedia Applications", IEEE MultiMedia 2020
