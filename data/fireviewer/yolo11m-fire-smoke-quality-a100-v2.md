# fireviewer/yolo11m-fire-smoke-quality-a100-v2

## Resumen

YOLO11M Fire & Smoke es un detector de objetos especializado en la identificación de fuego y humo, desarrollado por el usuario fireviewer y publicado en Hugging Face bajo el identificador `fireviewer/yolo11m-fire-smoke-quality-a100-v2`. Se construye sobre la arquitectura YOLO11 en su variante M (medium) de Ultralytics, inicializada desde pesos preentrenados en COCO y ajustada sobre un conjunto de datos propio de imágenes de incendios. Resuelve el problema de la detección temprana de fuego y humo en imágenes RGB, una tarea crítica en sistemas de vigilancia y alerta temprana.

El modelo se distribuye como un checkpoint histórico (`best.pt`) de la época 42 de entrenamiento, conservado principalmente como fuente de reproducibilidad de una conversión publicada denominada Cadryl. El autor indica explícitamente que no se trata del detector YOLO11M recomendado actualmente, sino de una instantánea histórica cuyos pesos difieren del checkpoint mejorado A100. La entrada es RGB a 928 píxeles con letterboxing de Ultralytics y las clases son `fire` (índice 0) y `smoke` (índice 1).

La relevancia del modelo reside en su especialización: frente a detectores genéricos, ofrece dos clases acotadas al dominio de incendios y un conjunto de validación de 11.266 imágenes con 10.925 cajas de referencia. Su licencia AGPL-3.0 condiciona su uso comercial, y sus métricas declaradas (mAP@0.50 de 65,07 % y mAP@0.50:0.95 de 38,63 %) deben interpretarse como evidencia de validación interna, no como garantía de funcionamiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante M, Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt` en precisión original) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |
| Resolucion de entrada | 928 px, letterboxing de Ultralytics |
| Clases | 0 = fire, 1 = smoke |
| Tamaño del repositorio | 0,2 GB |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante M, un detector de objetos de una sola etapa basado en redes convolucionales con cuello de botella y cabecera de predicción densa, propio de la familia Ultralytics. La inicialización parte de `yolo11m.pt` preentrenado en COCO, lo que aporta características visuales genéricas antes del ajuste fino sobre el dominio de incendios. La entrada se procesa a 928 píxeles con letterboxing, una resolución superior a la estándar de 640 px que favorece la detección de objetos pequeños como conatos de fuego o columnas de humo lejanas.

El entrenamiento se realizó sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native` (revisión `8c8b197fa1c928217529a04bff434fb70a66614e`), con 78.450 imágenes de entrenamiento, 11.266 de validación y 13.523 de test. Se ejecutó en una NVIDIA A100-SXM4-80GB con batch físico de 55 y batch nominal de 64, optimizador AdamW con tasa de aprendizaje inicial de 0,0005, decaimiento coseno, 5 épocas de warmup, weight decay de 0,0005 y precisión AMP. Se desactivaron las aumentaciones Mosaic, MixUp y Copy-Paste, manteniendo un escalado de 0,3, lo que sugiere un ajuste conservador orientado a preservar la fidelidad de las anotaciones nativas. El entrenamiento se detuvo manualmente tras 42 épocas completas con paciencia configurada de 7.

## Capacidades

- Detección de objetos en imágenes RGB con dos clases: fuego (`fire`) y humo (`smoke`).
- Localización mediante cajas delimitadoras en coordenadas de píxel de la imagen original (`[x1, y1, x2, y2]`).
- Puntuación de confianza por detección, ajustable mediante umbral (`conf`).
- Procesamiento a resolución de 928 px con letterboxing, adecuado para objetos pequeños o distantes.
- Integración con la librería Ultralytics para inferencia por lotes y guardado de predicciones anotadas.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje.
- No dispone de capacidades multilingües ni de modalidades distintas de la imagen RGB.

## Casos de uso

- Vigilancia forestal con cámaras fijas: el modelo puede procesar fotogramas RGB de torres de vigilancia a 928 px para detectar columnas de humo incipientes antes de que el fuego sea visible, aprovechando la clase `smoke` y la resolución elevada para objetos lejanos.
- Monitorización de infraestructuras industriales: integrado en cámaras de planta, permite alertar sobre conatos en zonas de almacenamiento o procesos con riesgo térmico, con un umbral de confianza ajustado al dominio concreto para reducir falsos positivos por vapor o reflejos.
- Apoyo a sistemas de extinción de incendios: análisis de imágenes aéreas o de dron para localizar focos activos y delimitar su extensión mediante cajas, sirviendo de entrada a herramientas de coordinación de brigadas.
- Filtrado previo en plataformas de vídeo ciudadano: procesamiento de imágenes enviadas por usuarios para priorizar aquellas con detección de fuego o humo antes de la revisión humana.
- Investigación y reproducción de experimentos: al ser un checkpoint histórico conservado, permite reproducir la conversión Cadryl y comparar resultados con versiones posteriores del mismo autor.
- Generación de datasets aumentados: las detecciones sobre imágenes no etiquetadas pueden servir como preetiquetado para revisión humana y ampliación del conjunto de entrenamiento.
- Evaluación comparativa de detectores: su conjunto de validación fijo de 11.266 imágenes permite contrastar variantes de YOLO u otros detectores bajo las mismas condiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el split de validación de `fireviewer/fireviewer_fire_smoke_flame_v3_native` (11.266 imágenes, 10.925 cajas de referencia), época 42. Métricas no verificadas de forma independiente.

| Clase | Precision | Recall | F1 | AP50 | AP75 | AP50-95 | Cajas de referencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global | 67,51 % | 61,98 % | 64,63 % | 65,07 % | 38,89 % | 38,63 % | 10.925 |
| fire | 65,26 % | 59,98 % | 62,51 % | 62,56 % | 37,53 % | 36,83 % | 5.727 |
| smoke | 69,77 % | 63,98 % | 66,75 % | 67,58 % | 40,26 % | 40,44 % | 5.198 |

La model card menciona además una prueba externa común denominada FireAndSmoke sobre cinco checkpoints, pero no se proporcionan los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y la variante M de YOLO11, el checkpoint cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras.
- GPU de entrenamiento documentada: NVIDIA A100-SXM4-80GB con batch físico de 55 a 928 px y precisión AMP.
- GPU recomendadas para inferencia: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 4090, RTX 3090 o superior permite procesar lotes a 928 px con holgura. Para despliegues en CPU, la variante M es viable con latencia mayor.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060, RTX 4060 o superiores, aunque no se publican mediciones de VRAM ni latencia.
- Opciones de despliegue: Ultralytics (Python), exportación a ONNX, TensorRT o TFLite mediante las utilidades de Ultralytics, y servicio mediante FastAPI o similar envolviendo el pipeline de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Clases | mAP@0.50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11M Fire & Smoke (este) | no disponible (variante M) | 928 px | fire, smoke | 65,07 % | AGPL-3.0 | Hugging Face |
| YOLO11M COCO (Ultralytics) | no disponible (variante M) | 640 px por defecto | 80 clases COCO | no comparable (dominio distinto) | AGPL-3.0 | Ultralytics |
| YOLOv8M COCO (Ultralytics) | no disponible (variante M) | 640 px por defecto | 80 clases COCO | no comparable (dominio distinto) | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de otros detectores especializados en fuego y humo en la información proporcionada, por lo que la comparación numérica con alternativas del mismo dominio queda como no disponible.

## Limitaciones y advertencias

- El autor advierte de omisiones y falsos positivos ante humo tenue o lejano, fuegos pequeños, reflejos, vapor, oclusiones y cambios de dominio de cámara.
- El modelo no determina la causa, el origen geográfico ni la peligrosidad real de un incendio; las puntuaciones de validación no cualifican una alarma autónoma de emergencia.
- Es un checkpoint histórico (época 42) conservado para reproducibilidad; el autor indica que no es el detector YOLO11M recomendado actualmente y que sus pesos difieren del checkpoint mejorado A100.
- Las métricas declaradas no están verificadas de forma independiente (`verified: false` en el model-index).
- Licencia AGPL-3.0: impone obligaciones de liberación del código derivado en servicios en red, lo que puede resultar incompatible con productos comerciales cerrados.
- Las condiciones de las imágenes de origen son independientes y permanecen ligadas al dataset; deben conservarse el modelo, las etiquetas, el preprocesamiento y las revisiones del dataset de forma conjunta.
- No se proporcionan datos sobre sesgos demográficos o geográficos del conjunto de entrenamiento.
- El umbral de confianza de 0,25 del ejemplo es ilustrativo y debe ajustarse al dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke-quality-a100-v2
- Checkpoint referenciado en el ejemplo de la model card: https://huggingface.co/fireviewer/yolo11m-fire-smoke
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Documentación pública del proyecto: https://github.com/fireviewer/Fireviewer_doc/blob/main/docs/public/HUGGINGFACE.md
- Space de referencia con resultados de test externo: https://huggingface.co/spaces/fireviewer/README
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
