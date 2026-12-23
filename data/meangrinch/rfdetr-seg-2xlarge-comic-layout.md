# meangrinch/rfdetr-seg-2xlarge-comic-layout

## Resumen

RF-DETR-Seg 2XLarge Comic Layout es un modelo de segmentación de instancias basado en la arquitectura RF-DETR-Seg 2XLarge de Roboflow, afinado por el usuario meangrinch sobre aproximadamente 30 000 páginas de manga, webtoon/manhwa, manhua y cómic occidental. Su propósito es el análisis de maquetación (layout analysis): detectar y segmentar burbujas de diálogo, bloques de narración, texto de efectos de sonido (SFX) y viñetas (frames) en páginas de cómic.

El modelo se entrenó a resolución 864×864 con escalas múltiples y ofrece su mejor rendimiento a `resolution=1056`. Se distribuye en formato safetensors y ONNX (exportado a 1056×1056) y está pensado como componente del proyecto MangaTranslator, donde la segmentación de layout es un paso previo a la traducción automática de texto en cómics.

Es relevante porque cubre una tarea especializada con pocas alternativas abiertas: la segmentación de instancias multiclase en páginas de cómic asiático y occidental, con cuatro clases bien definidas y un pipeline de inferencia sencillo mediante la librería `rfdetr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg 2XLarge (detector transformer con cabecera de segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1056×1056 recomendada) |
| Tipos de cuantizacion | no disponible (se menciona uso de float16 en GPU; no se recomienda bfloat16 puro) |
| Idiomas soportados | no disponible (modelo de visión; las clases cubren texto en múltiples idiomas de cómic) |
| Licencia | other (uso académico y no comercial únicamente) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR-Seg 2XLarge de Roboflow (licencia Apache-2.0), un detector transformer con cabecera de segmentación de instancias, y se afina con `num_classes=4`, `resolution=1056` y `positional_encoding_size=72`. La inferencia se realiza con la clase `RFDETRSeg2XLarge` de la librería `rfdetr`, cargando los pesos safetensors con `strict=True`.

El entrenamiento se realizó durante 24 épocas a resolución 864×864 con escalas múltiples por lote (`expanded_scales`, `scale_jitter`), batch efectivo de 16 (batch_size=8, grad_accum_steps=2), optimizador AdamW con weight_decay=1e-4 y clip_max_norm=0.1, learning rate de 1e-4 con decaimiento por capa ViT (lr_vit_layer_decay=0.8, lr_component_decay=0.7), schedule coseno con 2 épocas de warmup y min_factor=0.05, EMA con decay 0.997 y tau=100, drop path 0.05, precisión bf16-mixed y semilla 42. Las aumentaciones incluyeron HorizontalFlip (p=0.5), RandomBrightnessContrast (±0.15, p=0.4), ColorJitter (p=0.35), ToGray (p=0.15), GaussianBlur (p=0.12) y GaussNoise (p=0.12). Se entrenó en una NVIDIA A100 de 80 GB. Los datos provienen de los datasets manga109-segmentation, WARD-Webtoon-SFX-dataset y comix-v0_1-pages-tiny. Los pesos se actualizaron a la versión v2 el 15 de diciembre de 2026.

## Capacidades

- Segmentación de instancias de cuatro clases: `speech_bubble` (0), `narration_block` (1), `sfx_text` (2) y `frame` (3).
- Detección de objetos asociada a cada máscara de instancia (el pipeline `rfdetr` devuelve detecciones con umbral configurable, p. ej. `threshold=0.4`).
- Procesamiento de páginas de manga, webtoon/manhwa, manhua y cómic occidental.
- Inferencia en GPU con float16 (recomendado) o en CPU; exportación ONNX a 1056×1056 para despliegue con `RFDETRInference`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de audio o vídeo: es un modelo puramente de visión para segmentación.

## Casos de uso

- Traducción automática de cómics: segmentar burbujas de diálogo, bloques de narración y texto SFX para aislar las regiones de texto antes de aplicar OCR y traducción, tal como hace el proyecto MangaTranslator del autor.
- Limpieza y redibujado de páginas: usar las máscaras de `speech_bubble` y `sfx_text` para localizar texto y aplicar inpainting sobre esas regiones.
- Extracción de paneles (frame detection): obtener las viñetas segmentadas para reordenar la lectura, generar vistas por panel o alimentar visores de lectura guiada.
- Análisis de maquetación editorial: medir densidad de burbujas, proporción de narración frente a diálogo o distribución de paneles en corpus de cómic para estudios o catalogación.
- Preprocesado para modelos de visión-lenguaje: generar regiones candidatas (paneles y burbujas) que se pasan a un VLM para descripción o traducción contextual.
- Detección de SFX en webtoons: el dataset WARD-Webtoon-SFX-dataset está orientado a efectos de sonido, útil para pipelines que separan texto narrativo de onomatopeyas.
- Automatización de digitalización y archivo: segmentar páginas escaneadas de cómic para indexar paneles y texto en bases de datos documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB en disco y el modelo se ejecuta en float16 en GPU, por lo que el pico de memoria depende de la resolución de entrada (1056×1056 recomendada).
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA A100 80 GB, pero la inferencia en float16 es viable en GPUs consumer de gama media-alta (no hay cifras oficiales).
- Cabe en GPU consumer: previsiblemente sí en GPUs con suficiente VRAM para una entrada de 1056×1056 en float16, aunque no se publican requisitos mínimos.
- Opciones de despliegue: librería `rfdetr` (PyTorch, safetensors) y ONNX mediante `RFDETRInference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles. Se advierte de que bfloat16 puro cuantiza las coordenadas de caja en pasos de 4–8+ px, por lo que se recomienda float16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos de segmentación de layout de cómic en la información proporcionada. Como referencia estructural, el modelo se basa en RF-DETR-Seg 2XLarge de Roboflow (Apache-2.0), pero no se ofrecen métricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rfdetr-seg-2xlarge-comic-layout | no disponible | no aplica (imagen 1056×1056) | no disponible | other (académico/no comercial) | Hugging Face |
| RF-DETR-Seg 2XLarge (base Roboflow) | no disponible | no aplica | no disponible | Apache-2.0 | GitHub Roboflow |
| Alternativas de segmentación de cómic | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: uso académico y no comercial únicamente, aunque el modelo base sea Apache-2.0. No es apta para producción comercial sin permiso del autor.
- Riesgo de alucinación y falsos positivos en páginas con maquetación atípica, fondos complejos o texto integrado en dibujo; el umbral de detección (`threshold`) debe ajustarse por caso.
- Entrenado a 864×864 y recomendado a 1056×1056; resoluciones muy distintas pueden degradar la precisión de las máscaras y las cajas.
- No usar bfloat16 puro en inferencia: las coordenadas de caja se cuantizan en pasos de 4–8+ px; usar float16.
- Solo cubre cuatro clases de layout; no detecta personajes, objetos ni texto fuera de esas categorías.
- No hay información sobre sesgos por tipo de cómic (predominio de manga/webtoon en los datasets) ni sobre rendimiento en idiomas o estilos poco representados.
- Los parámetros totales y los requisitos exactos de VRAM no están publicados; el tamaño de pesos no debe inferirse del recuento de parámetros sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/meangrinch/rfdetr-seg-2xlarge-comic-layout
- Proyecto MangaTranslator: https://github.com/meangrinch/MangaTranslator
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Dataset manga109-segmentation: https://huggingface.co/datasets/mayocream/manga109-segmentation
- Dataset WARD-Webtoon-SFX-dataset: https://huggingface.co/datasets/KyungsuLee/WARD-Webtoon-SFX-dataset
- Dataset comix-v0_1-pages-tiny: https://huggingface.co/datasets/emanuelevivoli/comix-v0_1-pages-tiny
