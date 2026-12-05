# kenantabak/yolo26s-indoor-furniture-detection-tr

## Resumen

El modelo `yolo26s-indoor-furniture-detection-tr` es un detector de objetos en tiempo real desarrollado por Kenan Tabak sobre la arquitectura YOLO26 Small de Ultralytics, entrenado específicamente para identificar mobiliario de interior (sofás, mesas y sillas) en imágenes de 640 × 640 píxeles. Se distribuye a través de Hugging Face con la librería Ultralytics y está pensado para aplicaciones de robótica de interior y visión por computador en contextos de habla turca e inglesa.

El modelo resuelve una tarea acotada de detección con tres clases (`Sofa`, `Table`, `Chair`) y un peso muy reducido de 18,5 MB, lo que lo hace apto para despliegue en dispositivos con recursos limitados. Su relevancia actual radica en que combina un rendimiento declarado muy alto en la métrica mAP@50 (99,49 %) con formatos de exportación listos para producción (PyTorch, ONNX y TFLite), aunque los resultados publicados presentan inconsistencias internas que conviene revisar antes de adoptarlo.

La ficha se basa exclusivamente en la información publicada en la model card y en el model-index del autor; los datos no verificados se señalan como tales y los que no aparecen se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 Small (`yolo26s`, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 640 × 640 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch, ONNX y TFLite; no se detallan cuantizaciones) |
| Idiomas soportados | tr, en (etiquetas y documentación) |
| Licencia | CC BY 4.0 (pesos); framework Ultralytics bajo AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), ONNX (`best.onnx`), TFLite (`best.tflite`) |
| Tarea | Detección de objetos (object-detection) |
| Clases | 3 (`Sofa`, `Table`, `Chair`) |
| Resolución de entrada | 640 × 640 px |
| Tamaño de pesos | 18,5 MB |
| Dataset de entrenamiento | İç Mekan Sandalye, Koltuk ve Masa Mobilya Tespiti (3 Sınıf), v1.0, tipo `evren-grade-a` |
| Entrenamiento | 50 épocas, mejor época 49; 0,056 GPU-horas en 1× NVIDIA H200 / A100; optimizador auto con Cosine LR y AMP |
| Descargas en Hugging Face | 167 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 Small de Ultralytics, una familia de detectores de una sola etapa orientada a inferencia en tiempo real. La entrada se estandariza a 640 × 640 píxeles y la salida es un conjunto de cajas delimitadoras con clase y confianza para las tres categorías de mobiliario. No se documentan en la model card detalles sobre el backbone, la cabeza de detección ni innovaciones internas específicas de YOLO26 (por ejemplo, mecanismos de atención o asignación de etiquetas), por lo que esos aspectos quedan como no disponibles.

El entrenamiento se realizó sobre el dataset `İç Mekan Sandalye, Koltuk ve Masa Mobilya Tespiti (3 Sınıf)` (versión 1.0, catalogado como `evren-grade-a`), con 50 épocas, optimizador automático, programación Cosine LR y precisión mixta automática (AMP). El coste declarado es de 0,056 GPU-horas en una NVIDIA H200 o A100. No se indica el número de imágenes del dataset, la composición de clases ni si hubo aumentación de datos o fases de ajuste fino adicionales.

## Capacidades

- Detección de objetos en tiempo real para tres clases de mobiliario de interior: sofá, mesa y silla.
- Procesamiento de imágenes RGB a resolución fija de 640 × 640 píxeles con umbrales configurables de confianza (`conf`) e IoU (`iou`).
- Exportación a PyTorch, ONNX y TFLite, lo que permite despliegue en servidor, edge y dispositivos móviles.
- Integración nativa con la librería Ultralytics mediante la clase `YOLO`, con API de Python y CLI.
- Soporte de etiquetas y documentación en turco e inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento; se trata de un detector puro, no de un modelo generativo.

## Casos de uso

- Robótica de interior: un robot móvil puede usar el modelo para localizar sofás, mesas y sillas en tiempo real y planificar trayectorias de navegación evitando obstáculos, gracias a su reducido tamaño (18,5 MB) y a la exportación ONNX/TFLite para cómputo en el propio robot.
- Inventario automatizado de mobiliario: a partir de fotografías de viviendas u oficinas, el modelo permite contar y clasificar sofás, mesas y sillas para tasaciones, seguros o gestión de activos.
- Asistencia a personas con discapacidad visual: integrado en una aplicación móvil con TFLite, puede describir la presencia y posición de mobiliario en el entorno cercano del usuario.
- Domótica y hogar inteligente: un sistema de cámaras puede detectar la presencia de muebles para ajustar la iluminación, la climatización o activar rutinas de limpieza con robots aspiradora.
- Verificación de montaje o entrega de muebles: el modelo puede comprobar en una imagen si los elementos esperados (mesa, sillas, sofá) están presentes y correctamente colocados tras una entrega o instalación.
- Análisis de imágenes de catálogo inmobiliario: procesamiento por lotes de fotografías de anuncios para etiquetar automáticamente el mobiliario incluido y mejorar la búsqueda y filtrado.
- Control de calidad en fabricación de muebles: detección de piezas en líneas de producción para verificar la presencia y posición de componentes antes del empaquetado.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y de la model card del autor y no están verificados (`verified: false`). Se reproducen tal cual, incluidas las discrepancias internas.

| Metrica | Valor declarado | Notas |
|---|---|---|
| mAP@50 (%) | 99,49 | Coincide con la model card |
| mAP@50-95 (%) | 0,00 en model-index; 82,67 en la model card | Discrepancia entre ambas fuentes |
| F1 Score (%) | 65,31 | Coincide en ambas fuentes |
| Precision (%) | 96,71 | Solo en la model card |
| Recall (%) | 99,33 | Solo en la model card |
| Mejor época | 49 / 50 | Solo en la model card |

Rendimiento por clase declarado en la model card:

| Clase | AP@50 | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Sofa | 99,50 % | 94,42 % | 100,00 % | 97,13 % |
| Table | 99,46 % | 99,78 % | 97,126 % | 98,79 % |
| Chair | 0,00 % | 0,00 % | 0,00 % | 0,00 % |

No se han publicado comparaciones con otros modelos en la información disponible. Las cifras por clase sugieren que la clase `Chair` no obtuvo detecciones válidas en la validación, lo que contradice el mAP@50 global del 99,49 % y el F1 del 65,31 %; conviene tratar estos resultados con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un peso de 18,5 MB y entrada de 640 × 640, el consumo es muy bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; el autor cita NVIDIA H200 o A100 para el entrenamiento (0,056 GPU-horas), pero para inferencia son suficientes GPUs de gama media o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos unos pocos GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090); también es viable en CPU y en dispositivos móviles mediante TFLite.
- Opciones de despliegue: Ultralytics (Python/CLI), ONNX Runtime, TensorFlow Lite; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se publican mediciones de FPS ni de latencia por imagen.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la información disponible. Como referencia cualitativa, podría compararse con otros detectores de la familia YOLO (por ejemplo, YOLOv8 o YOLO11 en variantes small) y con detectores genéricos como Faster R-CNN o DETR, pero no se dispone de datos de rendimiento de este modelo frente a ellos en la documentación proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-indoor-furniture-detection-tr | no disponible | 640 × 640 px | mAP@50 99,49 % (no verificado) | CC BY 4.0 (pesos) / AGPL-3.0 (framework) | Hugging Face |
| Alternativas YOLO small | no disponible | 640 × 640 px típico | no disponible | AGPL-3.0 (Ultralytics) | GitHub / Hugging Face |
| Detectores genéricos (Faster R-CNN, DETR) | no disponible | variable | no disponible | variable | variable |

## Limitaciones y advertencias

- El modelo está entrenado únicamente para tres clases de mobiliario de interior; no detecta otros objetos ni generaliza a categorías no vistas.
- La clase `Chair` aparece con AP@50, precision y recall del 0,00 % en la tabla por clase de la model card, lo que indica que probablemente no funciona para sillas pese al mAP global declarado.
- Existe una discrepancia entre el mAP@50-95 del model-index (0,00) y el de la model card (82,67); los resultados no están verificados y deben validarse de forma independiente.
- El F1 declarado (65,31 %) es notablemente inferior a la precision (96,71 %) y al recall (99,33 %) reportados, lo que resulta incoherente y sugiere errores en el cálculo o en la transcripción de métricas.
- Riesgo de alucinación: como detector, puede producir falsos positivos en imágenes con mobiliario ambiguo, oclusiones o iluminación adversa; no se documentan análisis de robustez.
- Limitaciones de idioma: las etiquetas y la documentación están en turco e inglés; no se garantiza el rendimiento en otros contextos lingüísticos o culturales.
- Restricciones de licencia: los pesos se publican bajo CC BY 4.0 (uso comercial permitido con atribución), pero el framework Ultralytics YOLO26 está bajo AGPL-3.0, lo que puede imponer obligaciones de copyleft al software que lo integre; conviene revisar la compatibilidad antes de un despliegue comercial.
- No se documentan sesgos demográficos ni geográficos del dataset de entrenamiento, ni el número de imágenes, por lo que se desconoce su representatividad.
- Para producción se recomienda validar el modelo en el dominio objetivo y comprobar especialmente la detección de sillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-indoor-furniture-detection-tr
- Página del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u19979974710e/ic-mekan-mobilya-tespiti
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/ic-mekan-sandalye-koltuk-ve-masa-mobilya-tespiti-3-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catálogo de datasets de visión por computador en turco: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
