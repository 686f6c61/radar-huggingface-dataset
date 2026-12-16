# mobilint/YOLOv5s-seg

## Resumen

YOLOv5s-seg es la variante de segmentación de instancias del modelo YOLOv5 en su tamano "small", desarrollado originalmente por Ultralytics y redistribuido por Mobilint en formato cuantizado MXQ para su plataforma de aceleración ARIES-RB. El modelo resuelve la tarea de segmentación de instancias: detecta objetos en una imagen y genera una máscara binaria por cada instancia detectada, no solo bounding boxes.

Mobilint publica este artefacto como parte de su catálogo de modelos compilados para su toolchain propietaria (versión 1.5.1), con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. El paquete pesa aproximadamente 9,4 MB (9.367.742 bytes) y se distribuye como un único fichero MXQv7 con hash SHA-256 verificable.

Es relevante porque permite ejecutar segmentación de instancias en hardware de borde de Mobilint con una retención de precisión declarada del 99,21 % respecto al modelo de referencia, lo que facilita integrar YOLOv5s-seg en pipelines de visión por computador en producción sin reentrenar ni recalibrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLOv5s-seg, detector de una etapa con cabeza de segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 (formato cuantizado propietario de Mobilint); no se detalla el esquema numérico exacto |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (fichero único de 9.367.742 bytes); el modelo base Ultralytics/YOLOv5 se distribuye en PyTorch, pero el artefacto publicado aquí es MXQ |

## Arquitectura y entrenamiento

YOLOv5s-seg es una red convolucional de una etapa (single-stage detector) de la familia YOLOv5 de Ultralytics. La variante "s" (small) reduce el número de canales y bloques respecto a las variantes m, l y x. Sobre la cabeza de detección estándar (que predice clases y bounding boxes) añade una rama de prototipos de máscara y una cabeza de coeficientes que, combinadas, producen una máscara por instancia. La arquitectura emplea CSPDarknet como backbone, PANet como neck y anchor-based heads.

Mobilint no documenta en la model card los datos de entrenamiento, el número de tokens ni el proceso de ajuste (RLHF/DPO no aplica a un modelo de visión). El modelo base es Ultralytics/YOLOv5, entrenado sobre COCO (y potencialmente otros datasets no declarados). La contribución de Mobilint es la compilación y cuantización a MXQv7 para su toolchain, con evaluación sobre COCO val2017 (5.000 muestras) bajo el protocolo `coco/coco-mask-map@1`.

## Capacidades

- Segmentación de instancias: detecta objetos y genera una máscara binaria por instancia.
- Detección de objetos con bounding boxes y clases (COCO, 80 categorías en el modelo base).
- Ejecución en modos `single`, `multi`, `global4` y `global8` sobre la plataforma ARIES-RB de Mobilint.
- Inferencia sobre imágenes individuales o por lotes (según el modo seleccionado).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo "thinking" ni de componentes de audio o lenguaje.

## Casos de uso

- Segmentación de objetos en líneas de producción: el modelo genera máscaras por instancia para contar, medir área o clasificar piezas en cinta transportadora, aprovechando el bajo peso (9,4 MB) y la ejecución en hardware de borde.
- Análisis de imágenes médicas o de laboratorio: separación de células u objetos en campos microscópicos mediante máscaras de instancia, con la ventaja de que el modelo cabe en dispositivos embebidos.
- Automoción y robótica de borde: detección y segmentación de obstáculos o peatones en tiempo real en plataformas con acelerador ARIES-RB, donde el formato MXQ evita la sobrecarga de un runtime PyTorch completo.
- Agricultura de precisión: segmentación de frutos, hojas o malas hierbas en imágenes de dron o cámara fija, usando el modo `multi` para procesar lotes.
- Videovigilancia y conteo de personas: segmentación de instancias para conteo y seguimiento en cámaras IP, con la ventaja de que el modelo es lo bastante pequeno para ejecutarse en el propio dispositivo.
- Prototipado de pipelines de visión: uso como baseline cuantizado para comparar precisión frente al YOLOv5s-seg original antes de desplegar en producción, gracias a la retención declarada del 99,21 % en mAP50-95.

## Benchmarks y rendimiento

Evaluación declarada por Mobilint sobre COCO val2017 (5.000 muestras), release check 1.5.1, run `20261205T091500Z-66bd73d5`, toolchain `2ce0bc8a4676`:

| Metrica | Valor |
|---|---|
| mAP50-95 (máscara) | 0,30749 |
| Retención de mAP50-95 respecto al modelo de referencia | 99,21 % |
| Protocolo | coco/coco-mask-map@1 |
| Conjunto de evaluación | coco/val2017/all |

No se han publicado en la información disponible resultados de benchmarks adicionales (mAP50, precisión por clase, latencia o throughput).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El fichero MXQ ocupa 9,4 MB, por lo que el modelo es muy ligero y cabe en cualquier acelerador de borde o GPU consumer.
- GPU recomendadas: el artefacto está compilado para la plataforma ARIES-RB de Mobilint; no se declara compatibilidad con GPU NVIDIA genéricas en el formato MXQ.
- Cabe en GPU consumer: sí, por tamano (9,4 MB), aunque el formato MXQ requiere el runtime de Mobilint; para ejecución en GPU estándar habría que usar el modelo base Ultralytics/YOLOv5 en PyTorch.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`) sobre ARIES-RB; para el modelo base, Ultralytics YOLOv5 con PyTorch, ONNX Runtime, TensorRT o exportación a otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mAP máscara) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5s-seg (Mobilint, MXQ) | no disponible | n/a | 0,30749 mAP50-95 en COCO val2017 | GPL-3.0 | Hugging Face (mobilint/YOLOv5s-seg) |
| YOLOv5s-seg (Ultralytics, PyTorch) | no disponible | n/a | referencia (retención del 99,21 % respecto a esta) | GPL-3.0 | GitHub Ultralytics, PyTorch Hub |
| YOLOv8s-seg (Ultralytics) | no disponible | n/a | no disponible en esta ficha | GPL-3.0 | GitHub Ultralytics |
| Mask R-CNN (ResNet-50) | no disponible | n/a | no disponible en esta ficha | MIT (según implementación) | Detectron2, torchvision |

No se dispone de datos comparativos detallados de los modelos alternativos en la información proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial de este modelo implica obligaciones copyleft sobre el software derivado; conviene revisar la compatibilidad con el producto antes de desplegar.
- El artefacto está en formato MXQv7 y depende del runtime y hardware de Mobilint (ARIES-RB); no es portable a GPU NVIDIA, CPU o Apple Silicon sin volver al modelo base.
- Sesgos conocidos: los heredados del modelo base Ultralytics/YOLOv5 entrenado sobre COCO (sesgo hacia clases y contextos presentes en COCO, menor rendimiento en dominios no cubiertos).
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de falsos positivos y máscaras imprecisas en objetos pequenos, ocluidos o con bordes ambiguos.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente textual).
- Caveats para producción: la retención del 99,21 % se declara solo para mAP50-95 sobre COCO val2017; no se documentan métricas por clase ni comportamiento en dominios distintos de COCO. La cuantización MXQ puede degradar la precisión en objetos pequenos o clases poco representadas.
- El modelo se publica con 17 descargas y 0 likes en el momento de la ficha; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5s-seg
- Repositorio de modelos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv5s_seg
- Repositorio Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
- Modelo base: Ultralytics/YOLOv5 (referenciado en la model card)
