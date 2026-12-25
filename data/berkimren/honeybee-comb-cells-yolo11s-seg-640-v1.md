# berkimren/honeybee-comb-cells-yolo11s-seg-640-v1

## Resumen

Honeybee-comb-cells-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Su propósito es detectar y segmentar celdas de panal de abeja, distinguiendo entre celdas visibles y celdas ocluidas (dos clases), sobre imágenes en escala de grises de 1920x1080 px. El modelo se entrenó desde pesos preentrenados en COCO a una resolución de entrada de 640 px durante hasta 100 épocas en una única GPU.

La relevancia del modelo radica en su aplicación en robótica agrícola y sistemas de monitorización apícola: permite a robots o cámaras inspeccionar panales y localizar celdas individuales, incluidas las parcialmente ocultas, lo que facilita tareas como el mapeo robótico de la colmena o la evaluación del estado del panal. Con 182 imágenes de entrenamiento y 10 543 polígonos anotados (3 703 celdas visibles y 6 840 ocluidas), el modelo alcanza un mAP@50 de caja del 91,8% y un mAP@50-95 de caja del 79,5%, según los datos declarados por el autor.

Es un modelo especializado, pequeño y ligero, orientado a inferencia embebida o en GPU de consumo, y su licencia AGPL-3.0 impone restricciones relevantes para uso comercial sin licencia empresarial de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de visión; no procesa texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), librería Ultralytics |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO11S-SEG de Ultralytics, una red de detección y segmentación de instancias de una sola etapa con backbone y cabeza de segmentación. Se entrenó partiendo de pesos preentrenados en COCO, a una resolución de 640 px, durante hasta 100 épocas y en una sola GPU. No se documenta el uso de RLHF, DPO ni técnicas de refinamiento por preferencias, algo esperable en un modelo de visión de estas características.

Los datos de entrenamiento provienen del dataset `berkimren/honeybee-comb-cells-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.15042164), compuesto por 182 imágenes en escala de grises de 1920x1080 px con 10 543 polígonos anotados: 3 703 celdas visibles y 6 840 celdas ocluidas. Las máscaras originales se generaron con Segment Anything (SAM) y fueron clasificadas por los autores; la región más grande de cada máscara RLE se convirtió en polígono y se descartaron las máscaras que no correspondían a celdas. Se eliminaron 78 imágenes sin etiquetas de celdas y se mantuvo la partición original del dataset (136 / 22 / 24 para entrenamiento, validación y prueba). Las imágenes PNG se convirtieron a JPEG con calidad 95. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de celdas de panal en imágenes, distinguiendo dos clases: celda visible y celda ocluida.
- Detección de celdas parcialmente ocultas, con un AP@50 del 87,3% para la clase ocluida.
- Procesamiento de imágenes en escala de grises de alta resolución (1920x1080 px) redimensionadas a 640 px para inferencia.
- Integración sencilla con la librería Ultralytics mediante `YOLO(...).predict(...)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).
- No dispone de modo de razonamiento ni capacidades de audio o texto.

## Casos de uso

- Mapeo robótico de panales: un robot equipado con cámara puede ejecutar el modelo sobre imágenes del panal para localizar y segmentar celdas visibles y ocluidas, generando un mapa espacial de la colmena; el modelo es adecuado por su ligereza y su capacidad de detectar celdas parcialmente ocultas.
- Monitorización apícola automatizada: cámaras fijas en colmenas pueden analizar periódicamente imágenes para estimar la cobertura y el estado de las celdas, usando la segmentación por instancias para contar celdas visibles y ocluidas.
- Control de calidad en inspección de panales: en pipelines de inspección, el modelo segmenta cada celda para detectar anomalías o celdas no operculadas, aprovechando el rendimiento del 91,3% de mAP@50 en máscara.
- Integración en sistemas de visión embebida: al ser un modelo YOLO11S-SEG de tamaño pequeño, puede desplegarse en GPU de consumo o dispositivos edge para inferencia en tiempo real en granjas o laboratorios.
- Investigación en comportamiento de abejas: los investigadores pueden usar las máscaras generadas para cuantificar la proporción de celdas ocluidas frente a visibles y correlacionarla con variables de la colmena.
- Etiquetado asistido y aumento de datos: las predicciones del modelo pueden servir como preetiquetado para nuevas imágenes de panales, reduciendo el coste de anotación manual en proyectos de visión agrícola.
- Documentación y trazabilidad en estudios de robótica: al estar entrenado sobre un dataset público con DOI, el modelo puede reproducirse y citarse en publicaciones sobre mapeo robótico de colmenas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 91,8% (0,91814) | 91,3% |
| mAP@50-95 | 79,5% (0,79494) | 61,1% |
| Precision | 84,8% | 84,6% |
| Recall | 83,3% | 83,1% |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Celda visible | 94,6% | 82,3% | 88,7% |
| Celda ocluida | 87,3% | 81,8% | 81,3% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un YOLO11S-SEG, el consumo es bajo y cabe holgadamente en GPU de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: cualquier GPU con soporte CUDA; el entrenamiento se realizó en 1 GPU (modelo no especificado). Para inferencia, GPUs de consumo como RTX 3060, RTX 4090 o superiores son suficientes; también es viable en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (variante S de YOLO11).
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT o TFLite mediante las utilidades de Ultralytics; también es posible usar `hf_hub_download` para cargar `best.pt`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| honeybee-comb-cells-yolo11s-seg-640-v1 | YOLO11S-SEG | no disponible | 640 px | mAP@50 caja 91,8% | AGPL-3.0 | Hugging Face |
| YOLO11S-SEG (COCO pretrained) | YOLO11S-SEG | no disponible | 640 px | no comparable (otro dominio) | AGPL-3.0 | Ultralytics |
| Modelos de segmentación genéricos (SAM) | Segment Anything | no disponible | variable | no comparable (sin clase de celdas) | Apache-2.0 / otras | Público |

No se dispone de modelos comparables específicos para segmentación de celdas de panal en la información proporcionada; la comparativa con alternativas de la misma tarea queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento es pequeño (182 imágenes) y procede de una única fuente, por lo que el modelo puede generalizar mal a condiciones de iluminación, ángulos o colmenas diferentes.
- Riesgo de alucinación: como modelo de segmentación, puede producir máscaras falsas o incompletas en imágenes fuera de distribución; las celdas no detectadas por SAM en el dataset original quedaron sin etiquetar, lo que introduce ruido en las anotaciones.
- Limitaciones de contexto o idioma: no aplica idioma (modelo de visión); la resolución de entrada se reduce a 640 px, lo que puede perder detalle en celdas pequeñas de imágenes de 1920x1080 px.
- Restricciones de licencia: los pesos están bajo AGPL-3.0, lo que implica obligaciones de copyleft; el uso comercial requiere una licencia empresarial de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados; el modelo no incluye cuantizaciones documentadas ni métricas de latencia; se recomienda validar en el dominio de despliegue antes de usarlo en sistemas críticos.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/honeybee-comb-cells-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/honeybee-comb-cells-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.15042164
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bal-arisi-peteginde-goz-bolutleme-robotik-pet-yolo11s-seg
