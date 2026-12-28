# bubblewright/manga-speech-bubble-segmentation

## Resumen

`bubblewright/manga-speech-bubble-segmentation` es un modelo de segmentación de instancias basado en YOLOv8m-seg, ajustado por el proyecto Bubblewright para detectar y delimitar globos de diálogo en páginas de manga. A diferencia de un detector de objetos, devuelve la máscara poligonal exacta de cada globo, lo que permite recortar el texto original y rehacer la rotulación en flujos de traducción de manga.

Lo desarrolla bubblewright, un proyecto de código abierto para aplicar traducción, limpieza y rotulación en manga. El modelo se publica bajo licencia AGPL-3.0, con pesos en formato Ultralytics `.pt` y ONNX, y está entrenado específicamente sobre manga japonés impreso a 1024 px.

Su relevancia práctica está en su precisión declarada sobre Manga109-s (Mask mAP50 de 0.981 y Mask mAP50-95 de 0.904 en 1,221 páginas no usadas en entrenamiento) y en su bajo coste de inferencia: alrededor de 1 segundo por página en CPU de portátil. No es un modelo de lenguaje ni uno multimodal como los que suelen aparecer en este blog: es un componente de visión por computador, aunque encaja como pieza clave en pipelines de traducción automática de cómic.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m-seg (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible (YOLOv8m-seg suele rondar 27 M en la implementación estándar de Ultralytics, pero el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolución de entrenamiento fija a 1024 px |
| Tipos de cuantizacion | no disponible explícitamente; exportación ONNX sin cuantización declarada. Longitud de entrada: 1 × 3 × H × W, H y W divisibles por 32, lado mayor a 1024 |
| Idiomas soportados | japonés (manga japonés impreso); validado también en Pepper&Carrot en japonés y Fantastic Comics #17 en inglés con peores métricas |
| Licencia | AGPL-3.0 (Ultralytics); las anotaciones MangaSegmentation usadas en entrenamiento tienen CC BY-NC 4.0 según su ficha original, con matiz de uso académico y comercial con atribución |
| Formato de pesos | `.pt` (Ultralytics) y `.onnx` |
| Tamaño del repositorio | 0.3 GB |
| Tarea | image-segmentation (instancias) |
| Datos de entrenamiento | Manga109-s, 72 volúmenes, 6,457 páginas, 82,437 globos |
| Pipeline | ultralytics / onnx |

## Arquitectura y entrenamiento

El modelo es un YOLOv8m-seg ajustado por transferencia desde los pesos preentrenados de Ultralytics. Usa una columna vertebral C2f con cuellos PAN-FPN y una cabeza de segmentación que predice máscaras prototipo y coeficientes por instancia, de modo que la salida es un polígono de máscara por globo con su confianza asociada. La entrada se fija a 1024 px, dimensión a la que fue entrenado con 6,457 páginas y 82,437 globos a partir de los 72 volúmenes de Manga109-s que el autor mantuvo separados de la evaluación.

El entrenamiento se realizó en dos etapas: 20 épocas y luego 27 adicionales. El autor confirma que la partición de evaluación se respetó en la segunda etapa, pero señala que el registro de la primera no se conservó, aunque muy probablemente usó la misma partición. Las anotaciones de máscaras provienen del conjunto MangaSegmentation de Minshan Xie y coautores, que se apoya en las imágenes de Manga109-s de la Universidad de Tokio. No hubo RLHF, DPO ni técnicas de post-entrenamiento; se trata de un ajuste supervisado de segmentación de instancias.

## Capacidades

- Segmentación de instancias de globos de diálogo con máscara poligonal exacta (no solo la caja).
- Salida con confianza por máscara, adecuada para filtrar con un umbral (`conf=0.25` por defecto; el propio Bubblewright usa `conf=0.2` para globos con bordes dentados).
- Soporte de inferencia a través de `ultralytics` en Python y a través de ONNX Runtime con el archivo `.onnx`.
- Exportación y reentrenamiento a partir del `.pt` original.
- Detección de globos en páginas a doble página en blanco y negro, típicas de manga impreso japonés.
- Devuelve los contornos en píxeles de la página, lo que facilita el recorte o la sustitución del texto.
- No incluye OCR ni reconocimiento de texto: solo detecta y segmenta el globo.
- No realiza detección de paneles ni de orden de lectura; eso corresponde a otras herramientas del proyecto Bubblewright.
- Capacidad multilingüe de detección limitada al dominio visual del manga; el idioma de los textos no se evalúa como tal.

## Casos de uso

- Traducción automática de manga en un pipeline propio: el segmentador devuelve la máscara de cada globo para recortar el texto original, aplicar OCR sobre el recorte y luego sustituir el globo por texto traducido. La máscara poligonal evita dañar el fondo cuando el globo tiene cola o bordes irregulares.
- Limpieza (cleaning) y relettering en Bubblewright u otras aplicaciones similares: la máscara se usa para rellenar el globo con blanco antes de colocar el texto traducido, sin dejar restos del texto japonés.
- Preprocesado para OCR en corpus de manga: pasar la máscara como región de interés restringe el OCR a los globos y reduce falsos positivos sobre onomatopeyas y texto libre.
- Indexación y búsqueda de diálogos en archivos de manga escaneado: recortes por globo, asociados a número de página y coordenadas, permiten construir índices o interfaces de lectura asistida.
- Investigación sobre análisis de manga: genera etiquetas de segmentación de globos para estudios de estructura de página, estadísticas de diálogo o preentrenamiento de otros modelos con Manga109-s como banco de referencia.
- Prototipado rápido en CPU: con aproximadamente 1 segundo por página en un portátil Ryzen 7 8840HS, permite procesar lotes medianos en máquinas sin GPU, útil para demos o validación de pipelines.
- Control de calidad en digitalización: detectar globos en un archivo escaneado para verificar que ninguna página ha perdido su rotulación o que los escaneos no tienen zonas en blanco anómalas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Manga109-s, 1,221 páginas y 14,741 globos de 13 volúmenes excluidos del entrenamiento:

| Métrica | Caja | Máscara |
|---|---|---|
| Precisión | 0.965 | 0.966 |
| Recall | 0.971 | 0.977 |
| mAP50 | 0.980 | 0.981 |
| mAP50-95 | 0.954 | 0.904 |

El autor advierte que esas mismas páginas se usaron para elegir la mejor ronda de entrenamiento, así que en manga nuevo cabe esperar puntuaciones ligeramente inferiores.

Resultados fuera de dominio (IoU 0.5, `conf=0.25`):

| Corpus | Páginas | Globos | Comparado por | Precisión | Recall |
|---|---:|---:|---|---:|---:|
| Pepper&Carrot en japonés (color), 29 páginas | 29 | 180 | Máscara | 0.89 | 0.69 |
| Fantastic Comics #17 (1941), 20 páginas | 20 | 251 | Caja | 0.91 | 0.69 |

## Requisitos de hardware

- Inferencia en CPU sin GPU: alrededor de 1 segundo por página en un Ryzen 7 8840HS, según el autor.
- GPU consumer: el modelo cabe con holgura en tarjetas de 8 GB o menos; no se publican cifras de VRAM ni de throughput en GPU.
- GPU de datacenter (A100, H100): no se documentan benchmarks ni requisitos; el modelo es lo bastante pequeño como para no necesitarlas.
- Despliegue: soportado en Python con `ultralytics` (el ejemplo de la model card carga el `.pt` desde Hugging Face con `hf_hub_download`) y en ONNX Runtime con el `.onnx`. No se mencionan exportaciones a TensorRT, OpenVINO ni despliegues vía vLLM, llama.cpp o TGI, que en cualquier caso no aplican a un segmentador de instancias.
- Tamaño de entrada recomendado: `imgsz=1024`, lados divisibles por 32, lado mayor a 1024. Reducir la resolución degrada la calidad de las máscaras.
- Ajustes recomendados por el autor: `retina_masks=True` para obtener máscaras de alta calidad y `conf=0.2` para globos con bordes dentados.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Métricas | Licencia |
|---|---|---|---:|---|
| bubblewright/manga-speech-bubble-segmentation | YOLOv8m-seg | no disponible | 1024 px | Mask mAP50 0.981 / 0.904 en Manga109-s | AGPL-3.0 |
| YOLOv8m-seg preentrenado en COCO | Segmentación de instancias genérica | ~27 M | 640–1280 px | mAP COCO; no entrena sobre globos de manga | AGPL-3.0 (Ultralytics) |
| Detector de paneles y globos tipo Magi o modelos Manga109 genéricos | Detección de cajas / paneles | variable | variable | dominios distintos (paneles, personajes) | variable |

No se han localizado cifras públicas de comparación directa entre este modelo y otros segmentadores de globos de manga en la información disponible; los modelos comparables más cercanos entrenados sobre Manga109 se orientan a detección de paneles o a análisis global de página, no a máscara de globo.

## Limitaciones y advertencias

- Los globos que se tocan a menudo se devuelven como una sola forma.
- Las colas largas y finas de los globos pueden quedar recortadas.
- El texto sin globo y los efectos sonoros no se detectan.
- Todas las páginas de entrenamiento tenían al menos un globo; conviene comprobar el comportamiento en páginas sin ninguno.
- Entrenado solo con manga japonés impreso, sobre todo a doble página en blanco y negro; no se ha probado con webtoons y el rendimiento en cómic occidental cae de forma notable (recall 0.69 en los dos corpus externos citados).
- El modelo no hace OCR: la calidad del pipeline de traducción dependerá del OCR que se encadene detrás.
- El autor usó las páginas de evaluación para seleccionar la ronda de entrenamiento, por lo que las métricas pueden estar optimistamente sesgadas en manga nuevo.
- Licencia AGPL-3.0: obliga a licenciar bajo AGPL cualquier obra derivada distribuida que haga uso del modelo o de sus pesos.
- Riesgo adicional para uso comercial: las máscaras de entrenamiento provienen de MangaSegmentation, cuya página indica uso académico y comercial con atribución, mientras que los propios archivos de anotación citan CC BY-NC 4.0 (no comercial). Antes de un uso comercial conviene consultar con los autores de ese conjunto.
- Las imágenes de Manga109-s no se redistribuyen y sus términos no permiten pasarlas a terceros.
- La partición de evaluación de la primera etapa de entrenamiento no quedó registrada; el autor cree que fue la misma que en la segunda.
- No se han publicado benchmarks comparativos ni study de sesgos adicionales; cualquier despliegue en producción debería incluir evaluación propia sobre el corpus objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bubblewright/manga-speech-bubble-segmentation
- Repositorio del proyecto Bubblewright: https://github.com/hackermen0/Bubblewright
- Manga109: http://www.manga109.org/
- Conjunto MangaSegmentation: https://huggingface.co/datasets/MS92/MangaSegmentation
- Manga Layout (etiquetas de los corpus externos): https://huggingface.co/datasets/mayocream/manga-layout
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Ejemplo de página de la model card: Pepper&Carrot, episodio 34, David Revoy, CC BY 4.0, https://www.peppercarrot.com
- Cita Xie et al. 2025: "Advancing Manga Analysis: Comprehensive Segmentation Annotations for the Manga109 Dataset", CVPR 2025
- Cita Aizawa et al. 2020: "Building a Manga Dataset 'Manga109' with Annotations for Multimedia Applications", IEEE MultiMedia 27(2):8-18, doi:10.1109/mmul.2020.2987895
