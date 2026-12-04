# kenantabak/yolo26s-face-mask-compliance-detection-tr

## Resumen

YOLO26s Face Mask Compliance Detection TR es un modelo de detección de objetos basado en la arquitectura YOLO26s (variante small, resolución de entrada 640x640) entrenado para identificar rostros y evaluar el uso de mascarilla en imágenes de espacios públicos e instalaciones cerradas. Lo desarrolla el usuario kenantabak y se distribuye bajo licencia Apache 2.0, con pesos en dos formatos: PyTorch (`best.pt`, 18,47 MB) y ONNX (`best.onnx`, 36,29 MB) validado para inferencia en CPU y despliegue web.

El modelo resuelve una tarea acotada de visión por computador: la verificación de cumplimiento de normativas de mascarilla en entornos controlados (accesos, transporte, recintos). Su relevancia práctica reside en la ligereza (18,47 MB en PyTorch) y en la disponibilidad de un grafo ONNX con forma de entrada fija `float32 [1, 3, 640, 640]` y salida `[1, 6, 8400]`, lo que facilita su integración en pipelines de inferencia sin dependencia de PyTorch.

No es un modelo de lenguaje ni un transformer generativo: es un detector de objetos convolucional con 6 canales de salida (4 coordenadas de caja más 2 clases, presumiblemente rostro con mascarilla y rostro sin mascarilla). La información disponible no detalla la composición del dataset ni el proceso de entrenamiento más allá del hardware empleado (1x NVIDIA H200) y la plataforma EVREN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos convolucional, entrada 640x640) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye float32 en ONNX y pesos PyTorch sin cuantizar) |
| Idiomas soportados | tr, en (etiquetas y documentación; la tarea es visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, 18,47 MB) y ONNX (`best.onnx`, 36,29 MB) |

## Arquitectura y entrenamiento

La arquitectura es YOLO26s, la variante small de la familia YOLO26, un detector de objetos de una sola etapa con entrada de 640x640 píxeles. La salida del grafo ONNX tiene forma `[1, 6, 8400]`, lo que corresponde a 8400 predicciones (rejilla típica de YOLO a varias escalas) con 6 valores por predicción: 4 para la caja delimitadora y 2 para las clases. Esto confirma una tarea de detección de dos clases, coherente con un esquema de rostro con mascarilla frente a rostro sin mascarilla.

El entrenamiento se realizó en la plataforma EVREN sobre 1x NVIDIA H200. La model card no especifica el número de tokens (no aplica), el volumen de imágenes, la composición del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos o destilación. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de la arquitectura YOLO26. No hay información sobre el proceso de anotación ni sobre la procedencia de las imágenes de espacios públicos e instalaciones cerradas.

## Capacidades

- Detección de rostros en imágenes de espacios públicos e instalaciones cerradas.
- Clasificación de cumplimiento de uso de mascarilla sobre cada rostro detectado (dos clases en la salida).
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- Despliegue web y en entornos con recursos limitados gracias al tamaño reducido del grafo ONNX.
- Procesamiento de imágenes a resolución fija 640x640 con normalización a float32.
- Soporte de dos idiomas en documentación y etiquetas (turco e inglés); la tarea en sí es independiente del idioma.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un detector de objetos.

## Casos de uso

- Control de acceso en instalaciones: el modelo se integra en la cámara de entrada para verificar en tiempo real si las personas portan mascarilla antes de permitir el paso, usando la salida `[1, 6, 8400]` para localizar cada rostro y su clase.
- Monitorización de cumplimiento en transporte público: despliegue en cámaras de vagones o marquesinas para generar estadísticas agregadas de uso de mascarilla por franja horaria, aprovechando la inferencia en CPU sobre ONNX.
- Auditoría de normativas sanitarias en recintos cerrados: procesamiento por lotes de imágenes archivadas para estimar tasas de cumplimiento y detectar áreas con baja adhesión.
- Aplicación web de verificación: al ser un ONNX de 36,29 MB, puede ejecutarse en el navegador o en un servidor modesto para comprobar una imagen subida por el usuario y devolver el resultado de cumplimiento.
- Sistemas de alerta temprana en edificios: integración con el pipeline de videovigilancia existente para emitir avisos cuando se detecten rostros sin mascarilla en zonas restringidas.
- Investigación en visión por computador aplicada a salud pública: uso como línea base reproducible (mAP@50 de 93,52 %) para comparar detectores ligeros en tareas de cumplimiento normativo.
- Prototipado rápido en dispositivos edge: el tamaño reducido del modelo PyTorch (18,47 MB) permite experimentar en entornos con poca memoria antes de exportar a ONNX para producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 | 93,52 % |
| mAP@50-95 | 70,20 % |
| Peso PyTorch (`best.pt`) | 18,47 MB |
| Peso ONNX (`best.onnx`) | 36,29 MB |
| Forma de entrada ONNX | float32 [1, 3, 640, 640] |
| Forma de salida ONNX | [1, 6, 8400] |

No se han publicado resultados comparativos con otros modelos ni métricas de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el grafo ONNX de 36,29 MB; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo se entrenó en 1x NVIDIA H200, pero la inferencia no requiere ese hardware.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch nativo, y exportación a otros runtimes compatibles con ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otras variantes de YOLO26 ni con detectores alternativos de cumplimiento de mascarilla. Como referencia estructural, cabría comparar con otras variantes de la familia YOLO26 (n, m, l, x) y con detectores ligeros de la familia YOLOv8/YOLO11, pero no se han publicado métricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s Face Mask Compliance TR | no disponible | no aplica | 93,52 % | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al tratarse de un detector de rostros, es probable que existan sesgos de rendimiento según tono de piel, género, edad, iluminación y oclusión, pero la model card no aporta análisis de equidad.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección y clasificación de mascarilla, especialmente en condiciones de baja iluminación u oclusiones parciales.
- Limitaciones de contexto o idioma: la tarea es visual e independiente del idioma; las etiquetas y la documentación están en turco e inglés. No se especifica el dominio exacto de entrenamiento, por lo que el rendimiento fuera de espacios públicos e instalaciones cerradas puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías. No se documentan restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación externa. No se han publicado métricas de latencia, ni curvas de precisión-recall, ni matrices de confusión. La forma de salida `[1, 6, 8400]` requiere post-procesado (NMS y decodificación de cajas) que no se documenta en la model card. Se recomienda validar el modelo en el dominio objetivo antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-face-mask-compliance-detection-tr
- Página del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/01a224c0-a6f8-7620-a764-533b25bf702e
- Plataforma EVREN: https://evren.ssyz.org.tr
