# mobilint/YOLO26x-seg

## Resumen

YOLO26x-seg es la variante de segmentación de instancias de mayor tamaño de la familia YOLO26 de Ultralytics, publicada en el Hub de Hugging Face por mobilint como modelo cuantizado y compilado para su plataforma de aceleración ARIES-RB. El modelo original es un detector-segmentador de una sola etapa que produce máscaras por instancia además de cajas delimitadoras, y esta versión concreta se distribuye en formato MXQv7 (formato propietario de mobilint) junto con artefactos ONNX derivados del modelo base Ultralytics/YOLO26.

El interés de esta publicación es doble: por un lado, ofrece una implementación lista para desplegar en hardware ARIES-RB con modos de ejecución `single`, `multi`, `global4` y `global8`; por otro, documenta de forma verificable la retención de precisión tras la cuantización, con un mAP50-95 de 0,45802 sobre COCO val2017 (5000 muestras) y una retención del 99,65 % respecto al modelo de referencia. Es, por tanto, un ejemplo de ficha reproducible orientada a despliegue en producción más que a investigación de arquitecturas.

La relevancia actual radica en que la segmentación de instancias en el borde requiere compromisos agresivos entre tamaño, latencia y precisión; esta ficha permite evaluar si la variante `x` cuantizada mantiene suficiente calidad para tareas de visión por computador en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector-segmentador de una etapa, familia Ultralytics); variante cuantizada `asym-min16` compilada a MXQv7 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | Cuantización asimétrica `asym-min16` (según metadatos del release check); artefactos ONNX y MXQv7 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint) y ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO26 de Ultralytics, un modelo de detección y segmentación de instancias de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras por instancia. Esta publicación no es un entrenamiento nuevo, sino una cuantización y compilación del modelo base `Ultralytics/YOLO26` mediante el toolchain de mobilint (hash `2ce0bc8a4676`), con variante de cuantización `asym-min16` y esquema de inferencia `all`.

Los datos de entrenamiento del modelo base no se detallan en la información disponible; la evaluación se realiza sobre COCO val2017 (5000 muestras) con el protocolo `coco/coco-mask-map@1`. El release check 1.5.1 (run `20261205T091501Z-8e303734`) reporta un mAP50-95 de 0,45802 y una retención del 99,65 % respecto al modelo sin cuantizar, lo que indica que la cuantización introduce una pérdida mínima de precisión. El artefacto MXQv7 ocupa 72 979 234 bytes (aproximadamente 73 MB) con SHA-256 `49168d5d4fa9704e56cbec46a22fc645517dce0432b08e9c34eb3b357550a65b`.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto además de cajas delimitadoras.
- Detección de objetos: capacidad implícita del cabezal de detección de YOLO26.
- Ejecución en modos `single`, `multi`, `global4` y `global8` sobre la plataforma ARIES-RB.
- Inferencia en formato MXQv7 y ONNX, orientada a despliegue en hardware de mobilint.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.
- No se documentan capacidades de visión-lenguaje ni modos de razonamiento.

## Casos de uso

- Segmentación de instancias en el borde: el modelo puede ejecutarse en hardware ARIES-RB con los modos `single`/`multi`/`global4`/`global8` para segmentar objetos en flujos de vídeo o imágenes fijas con latencia controlada, gracias a su tamaño compacto (73 MB en MXQv7).
- Control de calidad industrial: segmentar piezas y defectos en líneas de fabricación para medir áreas, contar objetos y detectar anomalías morfológicas, aprovechando la máscara por instancia que ofrece el cabezal de segmentación.
- Análisis de imágenes médicas o biológicas: segmentación de células, tejidos o estructuras en imágenes de microscopía, donde la precisión de máscara (mAP50-95 de 0,45802 en COCO) es el criterio principal.
- Automoción y robótica: percepción de escena con segmentación de peatones, vehículos y obstáculos para sistemas de asistencia o navegación, integrando el modelo ONNX en pipelines de inferencia existentes.
- Agricultura de precisión: segmentación de cultivos, malas hierbas o frutos en imágenes aéreas o de campo, con despliegue en dispositivos embebidos.
- Procesamiento de documentos y retail: segmentación de productos en estanterías o extracción de regiones de interés en imágenes de catálogo, usando las máscaras para recortes y conteo automático.
- Integración en pipelines ONNX: al distribuirse también en ONNX, el modelo puede ejecutarse con runtimes estándar (ONNX Runtime, TensorRT) en servidores o GPUs consumer para prototipado y validación antes de portar a ARIES-RB.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (máscara) | 0,45802 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091501Z-8e303734` |
| Retención de mAP50-95 | 99,65 % | COCO val2017 | Respecto al modelo de referencia sin cuantizar |

No se han publicado resultados de benchmarks adicionales (por ejemplo, latencia o throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa aproximadamente 73 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) y en dispositivos embebidos con acelerador ARIES-RB.
- GPU recomendadas: hardware ARIES-RB de mobilint para los modos `single`, `multi`, `global4` y `global8`; para la variante ONNX, cualquier GPU con soporte de ONNX Runtime o TensorRT (A100, H100, RTX 4090, RTX 3060, etc.).
- Cabe en GPU consumer: sí, dado el tamaño reducido del artefacto cuantizado.
- Opciones de despliegue: runtime de mobilint para MXQv7; ONNX Runtime, TensorRT o similar para los artefactos ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26x-seg (esta ficha) | no disponible | no aplica | mAP50-95 0,45802 en COCO val2017 | AGPL-3.0 | Hugging Face (mobilint) |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Hugging Face / GitHub Ultralytics |
| Otras variantes YOLO26 (n/s/m/l) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos de benchmarks frente a alternativas como YOLOv8-seg, YOLO11-seg o Mask R-CNN en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el código fuente derivado; revisar implicaciones legales antes de producción.
- Modelo puramente de visión: no soporta texto, idiomas ni tareas de razonamiento; no debe evaluarse con criterios de LLM.
- Riesgo de alucinación en el sentido de falsos positivos o máscaras imprecisas en escenas con oclusión, objetos pequeños o clases poco representadas en COCO.
- Precisión limitada: mAP50-95 de 0,45802 es moderado; para aplicaciones críticas puede requerir fine-tuning o modelos de mayor capacidad.
- Dependencia de la plataforma ARIES-RB para los modos `single`/`multi`/`global4`/`global8`; fuera de ese hardware debe usarse la variante ONNX.
- El formato MXQv7 es propietario de mobilint; la portabilidad fuera de su toolchain depende de los artefactos ONNX.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento del modelo base.
- El repositorio tiene un tamaño de 0,8 GB, aunque el artefacto MXQv7 principal ocupa unos 73 MB; verificar qué otros ficheros se incluyen antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26x-seg
- Repositorio de artefactos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO26x_seg
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLO26
