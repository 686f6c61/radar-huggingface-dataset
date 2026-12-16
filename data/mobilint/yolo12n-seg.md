# mobilint/YOLO12n-seg

## Resumen

YOLO12n-seg es un modelo de segmentación de instancias basado en la arquitectura YOLOv12 en su variante "n" (nano), publicado por Mobilint en Hugging Face como un artefacto cuantizado y compilado en formato MXQv7 para su acelerador Aries-RB. El modelo original proviene del repositorio de código abierto de YOLOv12 (sunsmarterjie/yolov12) y este paquete es una redistribución optimizada para el despliegue en el hardware de Mobilint.

El modelo resuelve tareas de segmentación de instancias sobre imágenes, produciendo máscaras por objeto con sus categorías correspondientes. La relevancia de esta publicación reside en que Mobilint distribuye el modelo ya compilado y verificado (release check 1.5.1) con métricas reproducibles sobre COCO val2017 (mAP50-95 de 0,32165), lo que permite integrarlo directamente en pipelines de inferencia sobre el acelerador Aries-RB sin necesidad de recompilar.

El repositorio ocupa 0,0 GB y el artefacto principal en formato MXQv7 pesa 7.685.484 bytes (aproximadamente 7,3 MB), coherente con un modelo nano cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv12 (variante nano), detección y segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | cuantización incluida en el formato MXQv7; detalles no disponibles |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); tags indican también ONNX |

## Arquitectura y entrenamiento

YOLO12n-seg deriva de YOLOv12, un detector y segmentador de instancias de la familia YOLO. La variante "n" (nano) es la de menor tamaño de la familia, orientada a inferencia de baja latencia. El modelo produce máscaras de instancia además de las cajas y clases habituales en detección.

No se han publicado en la información disponible detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o épocas, ni si se emplearon técnicas de ajuste fino específicas. El artefacto distribuido por Mobilint es una versión cuantizada y compilada del modelo original, con una retención de mAP50-95 del 99,02 % respecto al modelo de referencia tras la compilación. El campo `base_model_relation: quantized` confirma que se trata de una versión cuantizada del modelo base.

## Capacidades

- Segmentación de instancias sobre imágenes: genera máscaras por objeto con su clase correspondiente.
- Detección de objetos implícita en el pipeline de segmentación (cajas y categorías).
- Inferencia en el acelerador Aries-RB de Mobilint en cuatro modos de núcleo: `single`, `multi`, `global4` y `global8`.
- Formato compilado listo para despliegue en el hardware de Mobilint, sin recompilación.
- Soporte ONNX según las etiquetas del repositorio.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni multilingüismo, al ser un modelo puramente visual.

## Casos de uso

- Segmentación de objetos en imágenes de producción: el modelo puede procesar imágenes y devolver máscaras por instancia con mAP50-95 de 0,32165 sobre COCO, adecuado para tareas de conteo y localización de objetos en escenas cotidianas.
- Automatización industrial con visión: integrado en el acelerador Aries-RB, permite inspección de piezas o detección de defectos en cadenas de producción con latencia baja propia de un modelo nano.
- Análisis de imágenes en dispositivos edge: el tamaño reducido del artefacto (7,3 MB) y su compilación para hardware específico lo hacen apto para despliegue en dispositivos con recursos limitados.
- Preprocesado para pipelines de visión artificial: las máscaras generadas pueden alimentar etapas posteriores como seguimiento de objetos, medición de áreas o clasificación de regiones.
- Prototipado de aplicaciones de segmentación: al estar disponible en ONNX y en formato MXQv7, permite validar flujos de segmentación antes de escalar a modelos mayores.
- Investigación en visión por computador: sirve como referencia reproducible con métricas verificadas (release check 1.5.1, run 20261205T091459Z-c5df31af) sobre COCO val2017.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (máscaras) | 0,32165 | COCO val2017 (5000 muestras) | Release check 1.5.1, run 20261205T091459Z-c5df31af |
| Retención de mAP50-95 | 99,02 % | COCO val2017 | Respecto al modelo de referencia tras compilación |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP50, latencia o throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 pesa 7,3 MB, lo que sugiere requisitos muy reducidos, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; la ejecución está orientada al hardware Aries-RB.
- Opciones de despliegue: librería `mobilint` (según `library_name`), con modos de núcleo `single`, `multi`, `global4` y `global8`; también se distribuye en ONNX según las etiquetas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO12n-seg (Mobilint) | no disponible | no aplica | mAP50-95 0,32165 en COCO val2017 | AGPL-3.0 | Hugging Face, formato MXQv7 y ONNX |
| YOLOv12 (original, sunsmarterjie) | no disponible | no aplica | no disponible en esta ficha | no disponible en esta ficha | GitHub |
| Otras variantes YOLO-seg | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos distribuidos puede requerir liberar el código fuente, por lo que debe revisarse antes de integrarlo en producción.
- Riesgo de alucinación en segmentación: como todo modelo de visión, puede producir máscaras incorrectas o falsos positivos en escenas con oclusión, objetos pequeños o clases poco representadas en COCO.
- Rendimiento moderado: un mAP50-95 de 0,32165 es propio de un modelo nano; no es adecuado para aplicaciones que requieran alta precisión.
- Dependencia de hardware: el artefacto MXQv7 está compilado para el acelerador Aries-RB de Mobilint; fuera de ese hardware habría que recurrir a la versión ONNX o al modelo original.
- Sin información sobre sesgos: no se han publicado análisis de sesgos ni de robustez frente a dominios fuera de COCO.
- Sin soporte multilingüe ni de texto: es un modelo exclusivamente visual.
- Documentación escasa: la model card no detalla parámetros, datos de entrenamiento ni condiciones de uso recomendadas.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO12n-seg
- Repositorio original de YOLOv12: https://github.com/sunsmarterjie/yolov12
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO12n_seg
