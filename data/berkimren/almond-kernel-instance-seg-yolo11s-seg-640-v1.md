# berkimren/almond-kernel-instance-seg-yolo11s-seg-640-v1

## Resumen

Almond kernel instance segmentation YOLO11S-SEG 640 v1 es un modelo de segmentación de instancias entrenado por el usuario berkimren sobre la librería Ultralytics. Su objetivo es detectar y segmentar almendras (granos de almendra) y marcadores ArUco en imágenes de caja de luz, orientado a aplicaciones de agricultura y control de calidad alimentaria. El modelo se basa en la arquitectura YOLO11S-SEG y opera a una resolución de entrada de 640 píxeles.

La relevancia del modelo radica en su especialización y en el uso de un split a nivel de espécimen (specimen-level split) para evitar fugas de datos entre entrenamiento, validación y test. El dataset incluye 138 imágenes con 4.695 polígonos de almendra y 552 polígonos de marcador ArUco (cuatro por imagen, para escala en milímetros), con siete cultivares fusionados en una única clase `almond`. El modelo reporta métricas muy altas en validación, con matices importantes que se detallan en las secciones de benchmarks y limitaciones.

Al ser un modelo pequeño (variante "s" de YOLO11) y entrenado con pesos preentrenados en COCO, es adecuado para despliegues de bajo coste en entornos de inspección visual, si bien su licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), librería Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red de detección y segmentación de instancias de una sola etapa (single-stage) que predice simultáneamente cajas delimitadoras y máscaras de instancia. Se partió de pesos preentrenados en COCO y se realizó un ajuste fino (fine-tuning) a 640 píxeles de resolución durante hasta 100 épocas en una única GPU. La variante "s" (small) reduce el número de parámetros y el coste computacional respecto a variantes mayores (m, l, x), lo que la hace adecuada para inferencia en tiempo real en hardware modesto.

El conjunto de entrenamiento consta de 138 imágenes capturadas con un iPhone 15 Pro Max a 4032x3024 sobre fondo blanco en una caja de luz. Contiene 4.695 polígonos de almendra y 552 polígonos de marcador ArUco (cuatro por imagen, usados para obtener escala en milímetros). Los siete cultivares (Lauranne, Belona, Guara, Soleta, Makako, Penta y Marinada) se fusionaron en una única clase `almond`, de modo que el modelo no distingue variedades. Se mantuvo el split original a nivel de espécimen (76/38/24), de forma que cada grano físico aparece solo en un split, aunque las imágenes de test muestran repetidamente los mismos 152 granos. No se indica el uso de RLHF/DPO (no aplica a modelos de visión) ni técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de instancias de almendras (clase `almond`) en imágenes de caja de luz con fondo blanco.
- Detección y segmentación de marcadores ArUco (clase `marker`) para calibración de escala en milímetros.
- Predicción conjunta de cajas delimitadoras y máscaras de instancia mediante la API de Ultralytics (`model.predict`).
- Inferencia configurable a 640 píxeles (`imgsz=640`).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües, audio ni modo de pensamiento (etiquetas think); es un modelo puramente visual de segmentación.
- No distingue cultivares concretos: los siete están fusionados en una sola clase.

## Casos de uso

- Control de calidad en líneas de envasado de almendra: el modelo segmenta cada grano en imágenes de caja de luz para contar piezas y medir su área en milímetros gracias a los marcadores ArUco. Es adecuado por su resolución fija de 640 px y su coste bajo de inferencia.
- Clasificación de tamaño y calibre en agricultura: a partir de las máscaras y la escala en milímetros, se pueden calcular distribuciones de tamaño por lote para clasificar calibres comerciales.
- Detección de fragmentos y granos partidos: al segmentar instancias individuales, se pueden identificar piezas pequeñas o irregulares en una bandeja mediante umbrales de área y forma.
- Agricultura de precisión e investigación: análisis fenotípico de cultivares de almendra usando el modelo como extractor de instancias, combinado con mediciones geométricas posteriores.
- Automatización de auditorías de muestras: el modelo procesa tandas de imágenes de laboratorio para generar conteos y métricas de escala de forma reproducible.
- Integración en pipelines de visión con Arduino/edge: la variante small y la inferencia a 640 px permiten desplegar en GPU de consumo o dispositivos edge para inspección en tiempo real.
- Como punto de partida para fine-tuning en otros frutos secos o cultivos: la arquitectura YOLO11S-SEG y la licencia AGPL permiten reentrenar sobre datasets propios (con las restricciones de licencia comentadas).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 99,5 % | 98,2 % |
| mAP@50-95 | 69,9 % | 64,4 % |
| Precision | 99,8 % | 98,6 % |
| Recall | 100,0 % | 98,8 % |

Desglose por clase (validación):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| almond | 99,5 % | 100,0 % | 100,0 % |
| marker | 99,5 % | 99,7 % | 100,0 % |

Estos valores provienen de una única ejecución sobre el split de validación del dataset indicado. No hay comparación pública con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como orientación general de la variante YOLO11S-SEG, el consumo de memoria es bajo (del orden de 1–2 GB en FP16 a 640 px), aunque no se aporta un dato concreto.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una única GPU sin identificar el modelo.
- Compatibilidad con GPU de consumo: por la variante "s" y la resolución 640, es esperable que funciones en GPUs de consumo tipo RTX 3060/4060 o superiores, aunque no se ha publicado una medición específica.
- Opciones de despliegue: librería Ultralytics (inferencia con `model.predict`), y exportaciones estándar de Ultralytics (ONNX, TensorRT, OpenVINO) no documentadas explícitamente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Tamaño | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| almond-kernel-instance-seg-yolo11s-seg-640-v1 | Segmentación de instancias (almendra + marcador) | YOLO11S-SEG (parámetros no disponibles) | 640 px | Box mAP@50 99,5 %; Mask mAP@50 98,2 % | AGPL-3.0 |
| YOLO11S-SEG (COCO) | Segmentación de instancias general | Variante s | 640 px | no disponible en esta ficha | AGPL-3.0 |
| YOLOv8S-SEG (COCO) | Segmentación de instancias general | Variante s | 640 px | no disponible en esta ficha | AGPL-3.0 |

No se dispone de otros modelos de segmentación específicos de almendra en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y dominio: entrenado exclusivamente con imágenes de caja de luz, iPhone 15 Pro Max, fondo blanco y 640 px; probable degradación fuera de ese dominio (iluminación exterior, fondos variados, otros dispositivos).
- Los siete cultivares están fusionados en una sola clase `almond`; el modelo no identifica variedad.
- El split de test reutiliza los mismos 152 granos en las imágenes, por lo que las métricas de validación pueden no reflejar una generalización perfecta a granos completamente nuevos.
- Riesgo de alucinación de instancias (falsos positivos) en fondos con objetos similares, especialmente a 640 px con objetos pequeños.
- Licencia AGPL-3.0: uso comercial requiere una licencia Enterprise de Ultralytics; el código de la API también está bajo AGPL.
- El dataset de entrenamiento está bajo CC BY 4.0 y exige citar a su autor (Rodrigues, P., 2026, DOI 10.5281/zenodo.24681350).
- No hay datos sobre tipos de cuantización soportados, latencia ni throughput, lo que limita la planificación de despliegue en producción.
- Descargas y likes en el repositorio son 0 en el momento de la consulta; el modelo no cuenta con validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/almond-kernel-instance-seg-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/almond-kernel-instance-seg-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.24681350
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/badem-tanesi-ornek-bolutleme-tane-duzeyinde-b-yolo11s-seg
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
