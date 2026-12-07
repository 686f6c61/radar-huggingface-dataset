# LaaGee/laagee-yolo11-leaf-segmenter

## Resumen

LaaGee YOLO11n-seg Universal Leaf Segmenter es un modelo de segmentación de instancias en tiempo real desarrollado por LaaGee, orientado a la detección y aislamiento de hojas en imágenes. Se trata de una variante del modelo YOLO11n-seg de Ultralytics, ajustada mediante entrenamiento específico para una única clase (`class 0 = leaf`), con un tamaño de pesos de aproximadamente 6 MB. El modelo se distribuye en formato ONNX y como pesos de Ultralytics, con licencia Apache 2.0.

El modelo resuelve el problema concreto de la segmentación de hojas en el contexto de la aplicación LaaGee Farmers, donde se emplea para la captura automática mediante cámara en vivo y para el aislamiento de hojas sin fondo. Su diseño ligero lo hace adecuado para despliegue en dispositivos con recursos limitados, si bien se trata de un modelo de nicho, con cero descargas y sin información publicada sobre composición del dataset de entrenamiento.

La relevancia actual del modelo reside en su aplicación práctica dentro de un pipeline agrícola concreto, más que en una contribución arquitectónica novedosa: parte de la arquitectura YOLO11-seg y la especializa en una tarea de segmentación binaria de hojas. No se dispone de información sobre el contexto máximo, los idiomas soportados ni los detalles del proceso de entrenamiento más allá de las métricas de test publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX y Ultralytics; se desconoce si se publicaron variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y pesos Ultralytics (.pt) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura YOLO11n-seg de Ultralytics, una red de detección y segmentación de instancias en tiempo real que combina un backbone convolucional con cabezas de detección de cajas y de predicción de máscaras. La variante "n" (nano) es la de menor tamaño de la familia YOLO11, lo que explica el tamaño de pesos de aproximadamente 6 MB. El modelo está especializado en una única clase, `leaf`, lo que simplifica la cabeza de clasificación respecto a un modelo genérico.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, el número de imágenes utilizadas ni si se aplicaron técnicas de aumento de datos o ajuste fino desde los pesos preentrenados de YOLO11n-seg. La model card menciona el contexto de Nigeria como etiqueta, lo que sugiere un dataset orientado a cultivos o condiciones locales, pero no se detalla su contenido. Tampoco se documenta si hubo validación cruzada o partición de datos más allá de la mención a un "held-out test split".

## Capacidades

- Segmentación de instancias en tiempo real de hojas, con una única clase de salida (`leaf`).
- Predicción de cajas delimitadoras y máscaras de segmentación por instancia.
- Aislamiento de hojas sobre fondo (background-free leaf isolation), útil para extraer recortes limpios.
- Captura automática mediante cámara en vivo, integrada en la aplicación LaaGee Farmers.
- Ejecución en dispositivos con recursos limitados gracias a su tamaño reducido (~6 MB).
- Exportación a ONNX para despliegue en entornos de inferencia estándar.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo puramente visual.

## Casos de uso

- Captura automática en aplicaciones de campo: el modelo detecta y segmenta hojas en el flujo de cámara en vivo y dispara la captura cuando la hoja está correctamente encuadrada, reduciendo la intervención manual del agricultor.
- Aislamiento de hojas sin fondo: las máscaras generadas permiten recortar la hoja y eliminar el fondo para su posterior análisis, catalogación o envío a un servicio de diagnóstico.
- Preprocesado para diagnóstico de enfermedades foliares: la segmentación limpia de la hoja sirve como entrada a un clasificador o a un modelo de visión posterior, mejorando la señal al eliminar ruido de fondo.
- Inventario y conteo de hojas: al segmentar instancias individuales, el modelo permite contar hojas en una imagen, útil para estimaciones de vigor o densidad foliar.
- Digitalización de muestras en herbarios o bancos de germoplasma: la extracción automática de la hoja sobre fondo uniforme acelera la creación de registros digitales.
- Aplicaciones móviles de agricultura de precisión: su tamaño de ~6 MB y su exportación a ONNX permiten ejecutarlo en dispositivos de gama baja o en el borde, sin depender de conectividad.
- Etiquetado asistido de datasets agrícolas: las máscaras predichas pueden servir como preanotaciones para revisión humana en la construcción de nuevos conjuntos de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (held-out test split):

| Metrica | Valor |
|---|---:|
| Box mAP@50 | 84,51 % |
| Box mAP@50-95 | 65,00 % |
| Mask mAP@50 | 80,74 % |
| Mask mAP@50-95 | 55,71 % |

No se han publicado resultados comparativos con otros modelos en la información disponible, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (~6 MB de pesos), la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; para tiempo real se recomienda al menos una GTX 1650 o superior, aunque el modelo está pensado para ejecutarse también en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en dispositivos de borde.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, y exportaciones adicionales compatibles con Ultralytics (TensorRT, OpenVINO, CoreML, entre otras) si se generan a partir de los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaaGee YOLO11n-seg Leaf Segmenter | no disponible (~6 MB de pesos) | Segmentación de hojas (1 clase) | no aplica | Apache 2.0 | Hugging Face |
| YOLO11n-seg (Ultralytics, base) | no disponible | Segmentación de instancias genérica (80 clases COCO) | no aplica | AGPL-3.0 / comercial | Ultralytics, GitHub |
| YOLOv8n-seg (Ultralytics) | no disponible | Segmentación de instancias genérica | no aplica | AGPL-3.0 / comercial | Ultralytics, GitHub |
| SAM 2 (Meta) | no disponible | Segmentación promptable genérica | no aplica | Apache 2.0 (código) / licencia de pesos variable | Meta, Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a aspectos de licencia, tarea y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- Entrenado para una única clase (`leaf`); no detecta otras clases ni objetos distintos de hojas.
- No se documenta la composición del dataset de entrenamiento, su tamaño ni su diversidad, lo que impide evaluar el riesgo de sesgo hacia condiciones concretas (iluminación, especies, fondo, geografía).
- La etiqueta "nigeria" sugiere un sesgo geográfico potencial hacia cultivos y condiciones locales; su generalización a otras regiones no está validada.
- Riesgo de falsos positivos o máscaras imprecisas en escenas con oclusiones, hojas solapadas o fondos complejos; las métricas publicadas (Mask mAP@50-95 de 55,71 %) indican margen de mejora en la precisión de máscaras a umbrales estrictos.
- No se han publicado métricas de latencia ni de rendimiento en dispositivos de borde, pese a estar orientado a ellos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias de las dependencias de Ultralytics utilizadas para el entrenamiento y la exportación.
- El repositorio tiene un tamaño de 0.0 GB según la información de Hugging Face, lo que puede indicar que los pesos no están efectivamente alojados o que la información está incompleta; conviene verificar la disponibilidad de los archivos antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaaGee/laagee-yolo11-leaf-segmenter
- Ultralytics YOLO11 (documentación y repositorio): https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics sobre segmentación: https://docs.ultralytics.com/tasks/segment/
