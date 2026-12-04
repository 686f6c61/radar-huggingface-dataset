# nadijfer/YOLOv8n-Leaf-Freshness

## Resumen

YOLOv8n-Leaf-Freshness es un modelo de deteccion de objetos basado en la arquitectura YOLOv8n de Ultralytics, ajustado para localizar y clasificar hojas de plantas en tres estados fisiologicos: sana (Sehat), amarilleando (Menguning) y seca (Kering). Lo desarrolla el autor nadijfer junto con un equipo de tres estudiantes de la Facultad de Ciencias de la Computacion de la Universitas Brawijaya (Indonesia), como proyecto final de la asignatura de Procesamiento Digital de Imagenes y Vision por Computador.

El modelo parte de los pesos preentrenados de YOLOv8n, la variante mas pequena de la familia YOLOv8, y se reentrena sobre un subconjunto de imagenes de hojas segmentadas por ROI (variante C2 del dataset PCD v2) sin aumento de color HSV, de modo que se preservan las senales cromaticas naturales de clorofila, amarilleamiento y pardeamiento. La entrada de inferencia es de 224 x 224 pixeles y la salida son cajas delimitadoras con una de las tres clases.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a demostracion academica y a experimentos de vision por computador aplicada a agricultura. No es un modelo de lenguaje ni un modelo generativo: es un detector convolucional compacto pensado para ejecucion en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLOv8n (detector de objetos de una etapa, backbone CNN) |
| Parametros totales | no disponible (YOLOv8n, orden de ~3,2 M en la variante estandar; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible (pesos en .pt de PyTorch; cuantizacion INT8/FP16 posible via exportacion Ultralytics, no documentada) |
| Idiomas soportados | en, id (etiquetas de clase en ingles e indonesio) |
| Licencia | MIT |
| Formato de pesos | .pt (PyTorch, Ultralytics); otros formatos via exportacion no documentados |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, la variante nano de la familia YOLOv8 de Ultralytics: un detector de objetos de una sola etapa con backbone convolucional, cuello de tipo PAN-FPN y cabecera de deteccion desacoplada. La entrada se fija en 224 x 224 pixeles (`imgsz=224`), una resolucion inferior a la habitual de 640 en YOLOv8, lo que reduce coste computacional a cambio de menor detalle espacial.

El entrenamiento se realizo sobre la variante `v2` del dataset PCD, subconjunto `C2` de imagenes de hojas segmentadas por ROI. La clave del ajuste es que se desactivo el aumento de color HSV (`nohsv`), de forma que el modelo aprende a apoyarse en las senales cromaticas reales asociadas al estado fisiologico de la hoja (verde para sana, amarillo para amarilleamiento, marron para seca) en lugar de invariancia al color. La model card no detalla el numero de imagenes, la division train/val/test, el numero de epocas ni la funcion de perdida empleada. No se documenta uso de RLHF ni de tecnicas de alineacion, algo no aplicable a un detector.

## Capacidades

- Deteccion de objetos: localiza hojas en la imagen mediante cajas delimitadoras.
- Clasificacion en tres clases: `Sehat` (sana), `Menguning` (amarilleando) y `Kering` (seca).
- Salida con puntuacion de confianza por deteccion, lo que permite filtrar con umbrales (el ejemplo de la model card usa `conf=0.15`).
- Inferencia sobre imagenes individuales con la API de Ultralytics (`model.predict`).
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica mas alla de las etiquetas de clase en ingles e indonesio.
- Capacidades especiales: ninguna documentada (sin vision multimodal, sin audio, sin modo de razonamiento).

## Casos de uso

- Clasificacion de frescura en horticultura: el modelo permite etiquetar hojas de un cultivo como sanas, amarilleando o secas para monitorizar el estado nutricional o hidrico de la planta a partir de fotografias.
- Control de calidad en postcosecha: en una linea de inspeccion, se podria usar para descartar hojas u hortalizas de hoja que muestren amarilleamiento o secado, aprovechando la deteccion con caja delimitadora para localizar el producto afectado.
- Aplicacion movil de diagnostico en campo: al ser YOLOv8n y operar a 224 x 224, el modelo es candidato a ejecucion en dispositivos de gama baja o en el borde, permitiendo capturar una hoja con el movil y obtener el estado en tiempo casi real.
- Prototipo de agricultura de precision: integrado en un dron o camara fija, podria servir para muestrear el estado foliar de un invernadero y generar mapas de amarilleamiento.
- Docencia y proyectos academicos: sirve como ejemplo reproducible de ajuste fino de YOLOv8 sobre un dataset propio con anotaciones de clase y caja, util para asignaturas de vision por computador.
- Investigacion en vision aplicada a plantas: como linea base para comparar estrategias de aumento de color (con y sin HSV) en la deteccion de estres foliar.
- Preprocesado en pipelines de analisis de imagenes agricolas: la salida de cajas y clases puede alimentar etapas posteriores de conteo o segmentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, precision, recall ni matrices de confusion, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB en FP32 para un YOLOv8n a 224 x 224 (estimacion orientativa; no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics (no documentadas en la model card); ejecucion directa con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n-Leaf-Freshness | no disponible (~3,2 M en YOLOv8n estandar) | 224 x 224 | 3 (estado foliar) | MIT | Hugging Face |
| YOLOv8n (COCO, Ultralytics) | ~3,2 M | 640 x 640 | 80 (COCO) | AGPL-3.0 / Enterprise | Ultralytics |
| YOLOv8s (COCO, Ultralytics) | ~11,2 M | 640 x 640 | 80 (COCO) | AGPL-3.0 / Enterprise | Ultralytics |

La comparativa se limita a la familia YOLOv8 porque la model card no menciona alternativas especificas de clasificacion de frescura foliar. No se dispone de datos de rendimiento para comparar mAP entre este ajuste y los modelos base.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el dataset PCD v2 C2 de la Universitas Brawijaya; la generalizacion a otras especies, iluminaciones o camaras no esta validada.
- La desactivacion del aumento de color HSV hace que el modelo dependa fuertemente del color; cambios de iluminacion, balance de blancos o filtros podrian degradar la precision.
- Entrada fija de 224 x 224: hojas pequenas o muy alejadas en la imagen pueden no detectarse.
- Umbral de confianza bajo en el ejemplo (`conf=0.15`), lo que sugiere que el modelo puede producir falsos positivos si no se ajusta el umbral.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de detecciones espurias en imagenes sin hojas o con objetos de color similar.
- No hay informacion sobre sesgos del dataset (composicion por especie, fondo, condiciones de captura).
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene revisar las condiciones de Ultralytics si se reutilizan pesos preentrenados de YOLOv8, cuya licencia original es AGPL-3.0 o Enterprise.
- Proyecto academico con cero descargas y sin mantenimiento documentado; no recomendado como dependencia critica en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nadijfer/YOLOv8n-Leaf-Freshness
- Ultralytics YOLOv8 (documentacion): https://docs.ultralytics.com/models/yolov8/
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Universitas Brawijaya, Facultad de Ciencias de la Computacion: https://filkom.ub.ac.id/
