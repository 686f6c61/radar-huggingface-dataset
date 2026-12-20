# abdulla34h/smoke-yolov8m-7ch-t3

## Resumen

`abdulla34h/smoke-yolov8m-7ch-t3` es un modelo de visión por computador publicado en Hugging Face por el usuario `abdulla34h`, distribuido en formato ONNX y con licencia MIT. El nombre del repositorio indica que se trata de una variante de la familia YOLOv8 en su tamaño "m" (medium) adaptada a 7 canales de entrada ("7ch"), lo que sugiere una modificación de la primera capa convolucional respecto al YOLOv8 estándar de 3 canales RGB. El sufijo "smoke" apunta a un modelo orientado a la detección de humo, aunque la model card no lo confirma.

La relevancia de esta ficha es limitada: el repositorio no incluye descripción funcional, métricas, dataset de entrenamiento ni instrucciones de uso. Con 0 descargas y 0 likes, y un tamaño de 0,1 GB, se trata de un artefacto experimental o de un volcado de pruebas más que de un modelo listo para producción. Cualquier evaluación debe partir de la inspección directa del grafo ONNX y de la validación empírica por parte del usuario.

Se documenta aquí todo lo verificable a partir de los metadatos disponibles, marcando explícitamente como "no disponible" los campos que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (familia YOLOv8, detección de objetos en una etapa); modificada a 7 canales de entrada segun el nombre del repositorio |
| Parametros totales | no disponible (YOLOv8m de referencia ronda los 25,9 M, pero no se confirma para esta variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en ONNX, sin variantes cuantizadas publicadas |
| Idiomas soportados | no disponible (no aplica a tareas de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El nombre del repositorio indica una arquitectura YOLOv8 en escala "m", un detector de objetos de una etapa basado en una red troncal CSPDarknet con cuello PAN-FPN y cabecera de detección desacoplada. La peculiaridad "7ch" implica que la primera convolución acepta 7 canales en lugar de los 3 habituales (RGB), lo que es coherente con entradas multiespectrales o con la concatenación de canales adicionales (por ejemplo, máscaras, mapas de profundidad o bandas no visibles). El sufijo "t3" no está documentado y podría referirse a una versión de entrenamiento, a un umbral o a un identificador interno del autor.

No hay información sobre el dataset de entrenamiento, el número de épocas, las técnicas de aumento de datos, la función de pérdida empleada ni si se partió de pesos preentrenados en COCO. Tampoco se documenta el procedimiento de exportación a ONNX (opset, tamaño de entrada dinámico o fijo, nombres de tensores de entrada y salida). Sin esta información, la reproducibilidad del entrenamiento no es posible y la integración requiere inspeccionar el propio fichero ONNX.

## Capacidades

- Detección de objetos en imágenes (cajas delimitadoras y clases), heredada de la arquitectura YOLOv8, condicionada a que el modelo haya sido entrenado para ello.
- Entrada de 7 canales, lo que permite alimentar el modelo con datos multiespectrales o con canales auxiliares concatenados, según la intención del autor.
- Ejecución en formato ONNX, compatible con ONNX Runtime, TensorRT y otros motores de inferencia.
- Posible detección de humo, si el prefijo "smoke" del nombre refleja la clase objetivo; no confirmado en la model card.
- No se documenta soporte de segmentación, pose, clasificación, tool calling, agentes ni capacidades multilingües (no aplican a un detector de objetos).

## Casos de uso

- Detección temprana de humo en vigilancia ambiental: si el modelo está entrenado para la clase humo, podría desplegarse en cámaras fijas para disparar alertas tempranas en entornos forestales o industriales, ejecutando el ONNX en un dispositivo de borde.
- Procesamiento de imágenes multiespectrales: la entrada de 7 canales permite combinar bandas visibles e infrarrojas en aplicaciones agrícolas o de teledetección, donde los detectores RGB estándar descartan información relevante.
- Integración en pipelines de visión con ONNX Runtime: el formato ONNX facilita su inclusión en servicios de inferencia en C++, Python o .NET sin depender de PyTorch en producción.
- Prototipado rápido de detectores personalizados: sirve como plantilla para experimentar con modificaciones de la primera capa en YOLOv8 y comparar el impacto en precisión y latencia.
- Despliegue en dispositivos de borde con TensorRT: el tamaño de 0,1 GB del repositorio es compatible con GPUs de consumo y con plataformas embebidas con aceleración (Jetson), siempre que la entrada de 7 canales se adapte al pipeline de cámara.
- Validación de modelos experimentales en investigación: útil como caso de estudio sobre cómo documentar (o no) artefactos ONNX en Hugging Face y sobre los riesgos de publicar pesos sin model card descriptiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; para un YOLOv8m en FP32 se sitúa aproximadamente entre 1 y 2 GB de VRAM, y en FP16 por debajo de 1 GB, pero estos valores son estimaciones de la familia YOLOv8m y no mediciones de esta variante.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090) para inferencia; A100 o H100 solo serían necesarias para entrenamiento o lotes muy grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna con 2 GB o más de VRAM, dado el tamaño del repositorio (0,1 GB).
- Opciones de despliegue: ONNX Runtime (CPU y GPU), TensorRT, OpenVINO, DirectML; no se distribuyen pesos PyTorch, por lo que no aplica cargarlo directamente con la librería `ultralytics` sin conversión previa.
- Latencia y throughput estimados: no disponible; dependerá del tamaño de entrada definido en el ONNX, del hardware y del backend de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abdulla34h/smoke-yolov8m-7ch-t3 | no disponible (familia YOLOv8m, ~25,9 M de referencia) | no aplica | 7 canales | MIT | ONNX en Hugging Face |
| YOLOv8m (Ultralytics) | ~25,9 M | no aplica | 3 canales RGB | AGPL-3.0 / licencia comercial | Pesos PyTorch y exportaciones ONNX oficiales |
| YOLOv8s (Ultralytics) | ~11,2 M | no aplica | 3 canales RGB | AGPL-3.0 / licencia comercial | Pesos PyTorch y exportaciones ONNX oficiales |
| RT-DETR (variantes) | no disponible | no aplica | 3 canales RGB | Apache-2.0 (según variante) | Pesos en Hugging Face y repositorios oficiales |

La ventaja diferencial de esta variante es la entrada de 7 canales y una licencia MIT más permisiva que la AGPL de Ultralytics, a cambio de una documentación inexistente y de la ausencia de métricas publicadas.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre dataset, clases, métricas ni procedimiento de entrenamiento, lo que impide evaluar su fiabilidad.
- No se confirma que el modelo detecte humo pese al prefijo "smoke"; el nombre puede ser un identificador de experimento.
- La entrada de 7 canales obliga a adaptar cualquier pipeline estándar de cámara RGB (que entrega 3 canales), añadiendo preprocesado específico.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: sin métricas de precisión y recall publicadas, no hay garantía de comportamiento en producción.
- Licencia MIT: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar que los pesos no deriven de un entrenamiento con datos o código con restricciones incompatibles.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El sufijo "t3" y el opset de exportación ONNX no están documentados; puede haber incompatibilidades con versiones concretas de ONNX Runtime o TensorRT.
- No apto para aplicaciones críticas de seguridad (detección de incendios, vigilancia) sin una validación exhaustiva previa con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/abdulla34h/smoke-yolov8m-7ch-t3
- Repositorio oficial de Ultralytics YOLOv8 (arquitectura base): https://github.com/ultralytics/ultralytics
- Documentación de ONNX Runtime: https://onnxruntime.ai/
