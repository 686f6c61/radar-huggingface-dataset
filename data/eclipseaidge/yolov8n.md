# EclipseAidge/YOLOv8n

## Resumen

YOLOv8n en formato ONNX es una conversión del modelo de detección de objetos YOLOv8n de Ultralytics, preentrenado sobre el conjunto COCO y exportado a ONNX el 8 de diciembre de 2026 por el usuario EclipseAidge. No se trata de un modelo de lenguaje, sino de un detector de objetos de la familia YOLO (variante "n", la más pequeña de la gama YOLOv8), pensado para inferencia en tiempo real en dispositivos con recursos limitados.

El modelo conserva los pesos originales de Ultralytics sin modificar; el único cambio respecto al checkpoint original es la conversión a ONNX, un formato de grafo de cómputo portable que permite ejecutar la inferencia con runtimes como ONNX Runtime, OpenVINO o TensorRT, sin necesidad de PyTorch. Esto lo hace relevante para despliegues en producción en CPU, GPU o aceleradores de borde, y para pipelines que requieren portabilidad entre frameworks.

La ficha se basa únicamente en la información disponible en el repositorio de Hugging Face: la model card es mínima y no incluye métricas, arquitectura detallada ni datos de entrenamiento más allá de la mención a COCO. Cualquier dato no presente se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia YOLO de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene el export ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

YOLOv8n es la variante más pequeña de la familia YOLOv8 de Ultralytics, una arquitectura de detección de objetos de una sola etapa basada en una red troncal convolucional con cuello de agregación de características y cabecera de predicción sin anclas (anchor-free). La "n" indica el tamaño nano de la familia, orientado a máxima eficiencia computacional. No se dispone en la información proporcionada de detalles sobre el número exacto de capas, canales o parámetros totales.

El modelo fue preentrenado por Ultralytics sobre el conjunto de datos COCO (detección de objetos en imágenes naturales, 80 clases). La conversión a ONNX se realizó el 8 de diciembre de 2026 y, según la model card, los pesos no se modificaron respecto al modelo original. No se documenta en el repositorio si hubo entrenamiento adicional, destilación o ajuste fino tras la conversión, ni se detallan hiperparámetros, número de épocas o composición exacta del dataset más allá de la referencia a COCO.

## Capacidades

- Detección de objetos en imágenes: identificación y localización de las 80 clases de COCO (personas, vehículos, animales, objetos cotidianos, etc.) con cajas delimitadoras.
- Inferencia en tiempo real: al ser la variante nano, está optimizada para latencias bajas en CPU, GPU y dispositivos de borde.
- Ejecución portable mediante ONNX: compatible con ONNX Runtime, OpenVINO, TensorRT, DirectML y otros backends que consumen grafos ONNX.
- Procesamiento de imagen individual o por lotes (según el runtime utilizado).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni tool calling, al no ser un modelo de lenguaje.
- No dispone de capacidades multilingües ni de visión-lenguaje (no genera descripciones textuales de imágenes).
- Capacidades especiales: no disponible (la model card no menciona modos adicionales como segmentación, pose o clasificación; solo detección).

## Casos de uso

- Vigilancia y análisis de vídeo en tiempo real: el modelo puede procesar fotogramas consecutivos en un dispositivo de borde (por ejemplo, una Jetson o una CPU moderna) para detectar personas, vehículos u objetos en escenas de tráfico o seguridad, gracias a su reducido coste computacional como variante nano.
- Automatización de inventario y comercio minorista: detección de productos en estanterías o cámaras de tienda para conteo automático y alertas de reposición, aprovechando la portabilidad de ONNX para desplegar en hardware variado sin dependencias de PyTorch.
- Control de calidad industrial: inspección de piezas en líneas de producción para detectar defectos o elementos faltantes, integrando el grafo ONNX en un pipeline de visión por computador existente basado en ONNX Runtime.
- Sistemas de ayuda a la conducción (ADAS) en prototipos: detección de peatones, vehículos y señales en vídeo embarcado, donde el bajo consumo de la variante nano permite ejecutar en placas con GPU integrada o aceleradores dedicados.
- Análisis de imágenes aéreas o de drones: detección de objetos en capturas de dron para agricultura, búsqueda y rescate o monitorización medioambiental, con inferencia en el propio dispositivo para reducir el ancho de banda de transmisión.
- Investigación y prototipado en visión por computador: uso como línea base rápida en experimentos de detección de objetos, gracias a la disponibilidad del export ONNX y a la licencia AGPL-3.0 que permite uso académico y de código abierto.
- Integración en aplicaciones de escritorio o web mediante ONNX Runtime Web o DirectML, para detección de objetos en el navegador o en aplicaciones nativas sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (mAP), latencia ni throughput, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de la variante nano de YOLOv8 y un export ONNX, el requisito típico es reducido (del orden de cientos de MB), pero no se documenta en el repositorio.
- GPU recomendadas: no disponible en la información proporcionada. Por la naturaleza del modelo (nano, ONNX), es apto para GPU de consumo y aceleradores de borde, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño de la variante nano y el formato ONNX, es esperable que sí, pero no se confirma en la ficha.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), OpenVINO, TensorRT, DirectML y otros runtimes compatibles con ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n (este repositorio, ONNX) | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face (EclipseAidge/YOLOv8n) |
| YOLOv8n original (Ultralytics) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Repositorio de Ultralytics |
| Otras variantes YOLOv8 (s, m, l, x) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Repositorio de Ultralytics |
| Otros detectores ONNX de una etapa (p. ej. SSD, RetinaNet) | no disponible | no aplica | no disponible | variable | variable |

No se dispone en la información proporcionada de datos comparativos de rendimiento ni de especificaciones de los modelos alternativos; la comparativa se limita a la licencia y a la disponibilidad.

## Limitaciones y advertencias

- Licencia AGPL-3.0: implica obligaciones de copyleft fuerte. El uso comercial o la distribución de productos derivados puede requerir la publicación del código fuente o la adquisición de una licencia comercial de Ultralytics. Es un caveat crítico para producción.
- Modelo de visión, no de lenguaje: no procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado sobre COCO, es esperable el sesgo propio de ese dataset (predominio de escenas cotidianas, clases desbalanceadas), pero no se confirma en la ficha.
- Riesgo de alucinación: no aplica en el sentido de LLM; sí existe riesgo de falsos positivos y falsos negativos en detección, no cuantificado en el repositorio.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin texto).
- Caveat de conversión: la model card indica que los pesos no se modificaron respecto al original, pero no se documenta la versión exacta de Ultralytics ni el proceso de export (opset, dynamic shapes), lo que puede afectar a la reproducibilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa del export.
- Tamaño del repo de 0.0 GB según la información disponible: dato anómalo que sugiere que el archivo de pesos podría no estar presente o no haberse indexado correctamente; conviene verificar antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/EclipseAidge/YOLOv8n
- Licencia de Ultralytics: https://ultralytics.com/license
- Repositorio de Ultralytics (referencia del modelo original): no disponible en la información proporcionada
- Paper de YOLOv8: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
