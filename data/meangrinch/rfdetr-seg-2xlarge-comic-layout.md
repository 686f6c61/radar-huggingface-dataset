# meangrinch/rfdetr-seg-2xlarge-comic-layout

## Resumen

RF-DETR-Seg 2XLarge Comic Layout es un modelo de segmentación de instancias derivado de RF-DETR-Seg 2XLarge, la familia de detectores/segmentadores de Roboflow basada en DETR con backbone híbrido. El autor, meangrinch, lo ha afinado sobre aproximadamente 30 000 páginas de manga, webtoon/manhwa, manhua y cómic occidental para resolver un problema muy concreto: localizar y segmentar los elementos de maquetación de una página (bocadillos de diálogo, bloques de narración, texto de efectos sonoros y viñetas) antes de pasarla a un pipeline de traducción automática.

El modelo forma parte del ecosistema de MangaTranslator, la herramienta del mismo autor, y actúa como primera etapa del flujo: detectar regiones de texto y viñetas para que el OCR y el inpainting posteriores se apliquen solo donde toca. No es un modelo de lenguaje ni un VLM, sino un detector-segmentador de imagen puro con 38,3 millones de parámetros y cuatro clases de salida.

Su relevancia práctica está en que cubre un nicho poco servido por los detectores genéricos (COCO, LVIS) y en que se distribuye tanto en `safetensors` como en ONNX exportado a 1056×1056, lo que facilita su integración en servicios de traducción de cómics. La licencia es restrictiva: solo uso académico y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg 2XLarge (DETR con backbone transformer, cabeza de segmentación de instancias) |
| Parametros totales | 38.338.735 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 768×768 en entrenamiento, 1056×1056 en inferencia/ONNX) |
| Tipos de cuantizacion | no disponible (se menciona uso de float16 en GPU; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de imagen); el texto detectado puede estar en cualquier idioma presente en los cómics |
| Licencia | other (solo uso académico y no comercial; base RF-DETR-Seg-2XLarge Apache-2.0) |
| Formato de pesos | safetensors y ONNX (exportado a 1056×1056) |
| Clases | speech_bubble, narration_block, sfx_text, frame |
| Resolucion de entrenamiento | 768×768 (multi-escala por lote) |
| Resolucion recomendada de inferencia | 1056×1056 |
| Tamano del repositorio | 0,3 GB |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RF-DETR-Seg de Roboflow, un transformer tipo DETR con backbone de visión y cabeza de segmentación de instancias que predice máscaras por objeto además de cajas. Se instancia como `RFDETRSeg2XLarge` con `num_classes=4`, `resolution=1056` y `positional_encoding_size=64`, y los pesos se cargan con `strict=True` sobre el estado del modelo base.

El ajuste fino se realizó sobre unas 30 000 páginas de cómic a resolución 768×768 con escalas múltiples por lote (`expanded_scales`, `scale_jitter`), durante 20 épocas, con batch efectivo de 16 (batch 8 × acumulación 2), optimizador AdamW con weight decay 1e-4 y recorte de gradiente 0,1. La tasa de aprendizaje fue 1e-4, con decaimiento por capas en el encoder (1,5e-4) y en el ViT (factor 0,8) y decaimiento por componente (0,7), programador coseno con 2 épocas de calentamiento y factor mínimo 0,05. Se aplicó EMA con decaimiento 0,997 y tau 100, precisión mixta bf16, aumentos de datos moderados (volteo horizontal con p=0,5 y variación de brillo/contraste de ±0,12 con p=0,35), semilla 42 y una única NVIDIA A100 de 80 GB.

Los conjuntos de datos citados en la model card son `mayocream/manga109-segmentation`, `KyungsuLee/WARD-Webtoon-SFX-dataset` y `emanuelevivoli/comix-v0_1-pages-tiny`. El autor advierte que para inferencia en GPU conviene usar `float16` en lugar de `bfloat16` puro, porque este último redondea las coordenadas de las cajas en pasos de 4 a 8 píxeles o más.

## Capacidades

- Segmentación de instancias de cuatro clases de maquetación: bocadillos de diálogo, bloques de narración, texto de efectos sonoros y viñetas.
- Detección de cajas delimitadoras junto con máscaras por instancia.
- Funciona sobre manga en blanco y negro, webtoon/manhwa en color, manhua y cómic occidental, según la composición del dataset de entrenamiento.
- Umbral de confianza configurable (el ejemplo de la model card usa `threshold=0.45`).
- Exportación a ONNX a 1056×1056 para despliegue sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- No procesa audio ni vídeo de forma nativa; trabaja página a página.

## Casos de uso

- Traducción automática de cómics: el modelo localiza bocadillos, narración y efectos sonoros para que el OCR se ejecute solo en esas regiones y el inpainting borre el texto original sin dañar el dibujo. Es el caso para el que fue entrenado dentro de MangaTranslator.
- Limpieza y remaquetado de páginas escaneadas: separar viñetas y bloques de texto permite recortar, reordenar o reflowar páginas para lectura en dispositivos móviles.
- Digitalización de archivos de manga: generar capas estructuradas (texto, viñetas) sobre escaneos para indexación y búsqueda posterior.
- Control de calidad en pipelines de traducción: verificar que cada página tiene sus regiones detectadas y marcar páginas problemáticas antes de enviarlas a revisión humana.
- Preprocesado para OCR especializado: aislar `sfx_text` del resto para aplicar un modelo de OCR distinto o un tratamiento tipográfico específico.
- Análisis de maquetación para investigación: estudiar distribución de bocadillos y viñetas por página, densidad de diálogo o estilo editorial en corpus de cómic.
- Herramientas de autoría y edición: asistentes que sugieren recortes o detectan viñetas vacías en borradores de webtoon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP, IoU ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: con 38,3 M de parámetros, los pesos en float16 ocupan unos 77 MB; el consumo real en inferencia lo domina la resolución de entrada (1056×1056) y las activaciones, no el tamaño del modelo. En la práctica cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia a 1056×1056; A100, H100, L4, RTX 4090, RTX 3090 o RTX 4060 Ti son suficientes. La A100 80 GB solo se usó para el entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch con el paquete `rfdetr` (clase `RFDETRSeg2XLarge`), ONNX Runtime mediante `RFDETRInference(onnx_path)`, y exportación a TensorRT u otros runtimes ONNX si se necesita latencia baja.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda `float16` en GPU y `compile=False` en el ejemplo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR-Seg 2XLarge Comic Layout | 38,3 M | Segmentación de instancias de maquetación de cómic (4 clases) | 1056×1056 en inferencia | Solo académico/no comercial | Hugging Face (safetensors + ONNX) |
| RF-DETR-Seg 2XLarge (Roboflow) | no disponible | Segmentación de instancias genérica | Resolución configurable | Apache-2.0 | GitHub de Roboflow |
| YOLOv8/YOLO11-seg (Ultralytics) | 3-60 M según variante | Segmentación de instancias genérica | 640-1280 px | AGPL-3.0 / comercial | Ultralytics, Hugging Face |
| Detectores de bocadillos tipo manga-bubble-detector | no disponible | Detección de bocadillos (sin máscaras) | variable | variable | Hugging Face, GitHub |

El modelo se diferencia de los detectores genéricos en que está especializado en cuatro clases de maquetación de cómic y produce máscaras, no solo cajas. Frente a RF-DETR-Seg 2XLarge base, la ventaja es la especialización; la desventaja, la licencia más restrictiva. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Licencia `other`: solo uso académico y no comercial. Cualquier despliegue comercial requiere permiso del autor, aunque la base RF-DETR-Seg-2XLarge sea Apache-2.0.
- Riesgo de falsos positivos y negativos en páginas atípicas: maquetaciones no convencionales, cómics experimentales o estilos muy distintos al corpus de entrenamiento pueden degradar la detección.
- El modelo está entrenado mayoritariamente sobre manga, webtoon/manhwa, manhua y cómic occidental; el rendimiento en otros formatos (tiras de prensa, novela gráfica europea atípica) no está documentado.
- `bfloat16` puro produce cuantización de coordenadas de cajas en pasos de 4-8 píxeles; usar `float16` en GPU.
- El rendimiento óptimo se declara a 1056×1056, pero el entrenamiento fue a 768×768; páginas con resoluciones muy distintas pueden requerir reescalado.
- No es un modelo de lenguaje: no genera texto, no traduce y no razona sobre el contenido; solo localiza y segmenta regiones.
- Solo cuatro clases; no distingue personajes, fondos ni otros elementos gráficos.
- El repositorio tiene muy pocas descargas y me gusta (2 y 1 en el momento de la consulta), lo que sugiere poca validación comunitaria independiente.
- Los conjuntos de datos citados incluyen material con posibles restricciones de derechos de autor; conviene revisar sus licencias antes de reutilizar el modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/meangrinch/rfdetr-seg-2xlarge-comic-layout
- Repositorio MangaTranslator: https://github.com/meangrinch/MangaTranslator
- RF-DETR de Roboflow (modelo base): https://github.com/roboflow/rf-detr
- Dataset Manga109 segmentation: https://huggingface.co/datasets/mayocream/manga109-segmentation
- Dataset WARD Webtoon SFX: https://huggingface.co/datasets/KyungsuLee/WARD-Webtoon-SFX-dataset
- Dataset Comix v0.1 pages tiny: https://huggingface.co/datasets/emanuelevivoli/comix-v0_1-pages-tiny
