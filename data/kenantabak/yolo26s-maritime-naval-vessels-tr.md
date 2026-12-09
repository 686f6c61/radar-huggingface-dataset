# kenantabak/yolo26s-maritime-naval-vessels-tr

## Resumen

YOLO26s-maritime-naval-vessels-tr es un modelo de detección de objetos basado en la arquitectura YOLO26s, desarrollado por kenantabak y entrenado sobre la plataforma EVREN con una GPU NVIDIA H200. Está especializado en la detección de seis clases de embarcaciones y medios navales en imágenes de vigilancia marítima y portuaria, un nicho concreto dentro de la visión por computador aplicada a seguridad y monitorización costera.

El modelo se distribuye en dos formatos: pesos PyTorch (`best.pt`) y un grafo ONNX (`best.onnx`), lo que facilita su despliegue tanto en entornos de entrenamiento y ajuste fino como en inferencia ligera con ONNX Runtime. Trabaja con entradas de 640×640 píxeles y reporta métricas de validación de mAP@50 del 93,29 % y mAP@50-95 del 82,47 %, según la model card del autor.

Su relevancia radica en ser un detector de propósito específico (seis clases navales) frente a los detectores genéricos, con licencia Apache 2.0 que permite uso comercial. El repositorio es pequeño (0,1 GB) y el modelo es de tamaño "s" (small) dentro de la familia YOLO26, lo que lo hace adecuado para inferencia en tiempo real en hardware moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de la familia YOLO26, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640) |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch y ONNX en precisión original; el ONNX admite cuantización posterior por el usuario) |
| Idiomas soportados | tr, en (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s, un detector de objetos de una etapa (single-stage) de la familia YOLO26, con resolución de entrada de 640×640 píxeles. Se entrenó sobre la plataforma EVREN utilizando una única GPU NVIDIA H200, según indica el autor en la model card. La tarea es detección multiclase con seis categorías de embarcaciones y medios navales en escenarios de vigilancia marítima y portuaria.

No se especifican en la información disponible el número de tokens de entrenamiento (no aplica a visión), la composición exacta del dataset, el número de imágenes, ni si se aplicaron técnicas de aumento de datos, destilación o ajuste fino adicional. Tampoco se detallan innovaciones técnicas específicas más allá de las propias de la arquitectura YOLO26s. El autor menciona que este modelo es distinto de su detector previo de una sola clase de buques de guerra (`yolo26s-maritime-naval-vessel-detection-tr`), orientado aquí a seis clases genéricas de navegación y defensa.

## Capacidades

- Detección de objetos en imágenes: identifica seis clases de embarcaciones y medios navales en escenas marítimas y portuarias.
- Salida en formato de detección estándar (cajas delimitadoras y puntuaciones de confianza) compatible con el ecosistema Ultralytics y ONNX Runtime.
- Inferencia en CPU mediante ONNX Runtime (el ejemplo de la model card usa `CPUExecutionProvider`) y en GPU si el proveedor de ejecución lo permite.
- Despliegue en pipelines de visión por computador con entrada fija de 640×640.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multimodales de texto, audio ni visión generativa; es exclusivamente un detector.

## Casos de uso

- Vigilancia portuaria automatizada: el modelo puede procesar flujos de cámaras fijas en puertos para detectar y clasificar embarcaciones en seis categorías, alimentando paneles de control de tráfico marítimo con cajas y confidencias en tiempo real.
- Monitorización costera y de fronteras: integrado en sistemas de cámaras térmicas o visibles, permite alertar sobre la presencia de medios navales no autorizados en zonas restringidas, aprovechando su mAP@50 del 93,29 %.
- Seguridad de instalaciones offshore: detección de embarcaciones que se aproximan a plataformas petrolíferas, parques eólicos marinos o boyas de señalización, con despliegue en dispositivos edge mediante el grafo ONNX.
- Análisis forense de imágenes satelitales o aéreas: procesamiento por lotes de capturas para inventariar embarcaciones en una zona y generar informes de presencia naval, usando el modelo en modo offline.
- Automatización de tráfico marítimo (VTS): combinación con sistemas de identificación automática (AIS) para verificar visualmente las embarcaciones declaradas y detectar discrepancias entre el AIS y la imagen.
- Investigación académica en visión por computador: como baseline de detección multiclase naval con licencia Apache 2.0, útil para comparar arquitecturas YOLO26 frente a otras familias en dominios marítimos.
- Integración en drones de vigilancia: el tamaño "s" del modelo y su exportación a ONNX permiten ejecutarlo en plataformas embarcadas con recursos limitados para patrullaje aéreo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 | 93,29 % |
| mAP@50-95 | 82,47 % |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican; no hay tablas de comparación con otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un detector YOLO26s a 640×640 en FP32 se estima del orden de 1-2 GB, y menos de 1 GB en FP16/INT8, aunque esta cifra no la confirma el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia basta con GPU consumer (RTX 3060, RTX 4090) o incluso CPU.
- Cabe en GPU consumer: sí, por el tamaño "s" del modelo y la resolución de entrada moderada.
- Opciones de despliegue: ONNX Runtime (ejemplo oficial en la model card con `CPUExecutionProvider`), Ultralytics (carga de `best.pt`), y potencialmente TensorRT o OpenVINO tras conversión desde ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-maritime-naval-vessels-tr | no disponible (variante small) | 640×640 | mAP@50 93,29 %; mAP@50-95 82,47 % | Apache 2.0 | Hugging Face (29 descargas) |
| yolo26s-maritime-naval-vessel-detection-tr (mismo autor) | no disponible | 640×640 | no disponible | no disponible | Hugging Face |
| Detectores YOLO genéricos (p. ej. YOLOv8/YOLO11) | variable | 640×640 | no comparable (clases COCO, no navales) | AGPL/GPL en muchos casos | Amplia |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con un dataset no descrito, puede presentar sesgos hacia las condiciones de iluminación, geografía y tipos de embarcación presentes en los datos de entrenamiento.
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos y falsos negativos; sin información sobre el dataset de validación ni matrices de confusión, no es posible cuantificar el error por clase.
- Limitaciones de contexto o idioma: no aplica contexto textual; las etiquetas de idioma (tr, en) son metadatos de la model card, no capacidades del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar las licencias de las dependencias (Ultralytics puede imponer AGPL en algunos componentes) antes de producción.
- Caveats para producción: el autor no detalla el dataset, el número de imágenes ni la distribución de clases; las métricas reportadas son de validación y pueden no generalizar a dominios distintos (por ejemplo, cámaras nocturnas o imágenes satelitales). El modelo tiene pocas descargas (29) y ningún "like", por lo que su validación por la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/kenantabak/yolo26s-maritime-naval-vessels-tr
- Plataforma EVREN: https://evren.ssyz.org.tr
- Modelo relacionado del mismo autor: `kenantabak/yolo26s-maritime-naval-vessel-detection-tr`
