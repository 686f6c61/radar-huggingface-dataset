# Masa84/household-object-classifier

## Resumen

Household object crop classifier (v1) es un clasificador de recortes de imagen publicado por el usuario Masa84 en Hugging Face. No es un detector de objetos: actúa como una capa de verificación que recibe propuestas de recorte generadas por un detector externo (por ejemplo, D-FINE-N) o por atributos manuales de la mano, y decide si el recorte corresponde a una de 59 clases de objetos domésticos, a `other_object`, a `background` o a `empty_hand`, o bien lo rechaza como incierto.

El modelo se basa en el backbone torchvision MobileNetV3-Large preentrenado en ImageNet y ajustado sobre recortes de objetos. Genera 62 logits (59 clases domésticas más tres categorías de rechazo) y se distribuye en formato ONNX (opset 17, FP32, 16,3 MB) con entrada de 224x224 RGB NCHW normalizada con media y desviación de ImageNet. Incluye una regla de decisión calibrada con temperatura 0,884 y dos umbrales configurables.

Su relevancia radica en su enfoque de reconocimiento de conjunto abierto (open-set) orientado a tecnología asistencial: en lugar de forzar una etiqueta para cualquier recorte, prioriza la precisión sobre la cobertura y devuelve estados explícitos (`accepted_high`, `accepted`, `uncertain`, `unknown_object`, `no_object`, `invalid_crop`). El autor lo describe explícitamente como un prototipo de investigación, con macro-F1 de 0,572 en el conjunto de test, por debajo del nivel de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (torchvision, preentrenado en ImageNet y ajustado en recortes de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es ONNX FP32 de 16,3 MB; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imagen; etiquetas en inglés) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (opset 17, FP32) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3-Large como backbone de visión, preentrenado en ImageNet y posteriormente ajustado sobre recortes de objetos. La salida es una capa de clasificación de 62 logits: 59 clases de objetos domésticos (entre ellas `mobile_phone`, `computer_mouse`, `computer_keyboard`, `clock`, `cup_mug`, `handbag_small_bag`, `backpack`, `remote_control`, `chair`, `sofa`, `hat`, `umbrella`, `footwear`, `sandwich`, `bread`, `suitcase` y `bed`), más las categorías de rechazo `other_object`, `background` y `empty_hand`.

El entrenamiento utilizó fotografías de internet, no grabaciones de cámara doméstica. El preprocesado (recorte cuadrado alrededor de la caja con un 0,15 de contexto por lado, relleno y redimensionado bilineal con Pillow a 224x224) se encapsula en `inference/preprocess.py`, y la inferencia no requiere PyTorch en tiempo de ejecución. La regla de decisión está calibrada con un parámetro de temperatura de 0,884 ajustado en un split de calibración independiente, y umbrales de aceptación (p >= 0,89) y alta confianza (p >= 0,99) definidos en `config/thresholds.json`. El ajuste de temperatura, según el autor, empeoró ligeramente la calibración (ECE 0,021 a 0,032) en el conjunto de test.

## Capacidades

- Clasificación de recortes de imagen en 62 categorías: 59 clases de objetos domésticos más `other_object`, `background` y `empty_hand`.
- Rechazo de conjunto abierto: distingue categorías desconocidas de objetos inesperados mediante `unknown_object`, `no_object`, `uncertain` e `invalid_crop`.
- Decisión calibrada con umbrales configurables que permiten operar en modo conservador (mayor precisión, menor cobertura).
- Preprocesado integrado para cajas delimitadoras en píxeles de fotograma, con margen de contexto configurable.
- Inferencia sobre ONNX Runtime sin dependencia de PyTorch en producción.
- Soporte de propuestas por detector (por ejemplo, D-FINE-N) o por región manual (recortes de mano).
- No es un detector: no localiza objetos ausentes de las propuestas de entrada.
- No dispone de generación de texto, tool calling, modo de razonamiento, visión más allá de clasificación, audio ni capacidades de agente.

## Casos de uso

- Filtro de verificación en pipelines de detección de objetos domésticos: el detector propone cajas y el clasificador confirma o rechaza cada recorte antes de emitir una etiqueta, reduciendo falsos positivos del detector.
- Tecnología asistencial para personas con discapacidad visual: con cámara montada en gafas o móvil, el sistema propone objetos cercanos a la mano y el clasificador solo anuncia los que superan el umbral `accepted_high` (96,1 % de precisión en esa banda), evitando anunciar falsos positivos.
- Control de inventario o asistencia en tareas del hogar: reconocimiento de clases concretas como `cup_mug`, `remote_control`, `computer_keyboard` o `mobile_phone` en escenas captadas por cámara fija.
- Clasificación de recortes en conjuntos de datos etiquetados manualmente: validar o descartar recortes para revisión posterior, aprovechando la categoría `uncertain` para derivar a revisión humana.
- Detección de intrusión de objetos no deseados: el uso de `unknown_object` y de la tasa de rechazo de categorías desconocidas (94,3 % en 228 muestras) permite señalar objetos fuera del conjunto soportado.
- Filtro de fondos y manos vacías en aplicaciones de escena: rechaza el 99,7 % de fondos y el 100 % de manos vacías, útil para depurar entradas antes de módulos de mayor coste.
- Evaluación de robustez de prototipos de visión en robótica doméstica: servir de capa de abstención en entornos con detecciones ruidosas, dado que acepta degradar cobertura (31,3 %) para mantener precisión (89,6 %).

## Benchmarks y rendimiento

Conjunto de test: 4809 recortes extraídos de imágenes COCO val2017 con cajas ground-truth y una segunda ejecución con jitter de cajas.

| Metrica | Test | Test, cajas con jitter | Split de desarrollo |
|---|---|---|---|
| top-1 accuracy | 0,648 | 0,627 | 0,661 |
| top-3 accuracy | 0,840 | 0,825 | 0,855 |
| macro-F1 (62 salidas) | 0,572 | 0,545 | 0,615 |
| macro-F1 (solo clases domésticas) | 0,563 | 0,536 | 0,610 |
| macro precision / recall | 0,523 / 0,679 | no disponible | no disponible |
| weighted-F1 | 0,651 | no disponible | 0,659 |
| ECE antes/después de temperature scaling | 0,021 / 0,032 | no disponible | 0,035 / 0,021 |

Clases seleccionadas (test):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|---|
| `mobile_phone` | 0,65 | 0,69 | 0,67 | 62 |
| `computer_mouse` | 0,72 | 0,94 | 0,82 | 36 |
| `computer_keyboard` | 0,80 | 0,89 | 0,84 | 62 |
| `clock` | 0,65 | 0,80 | 0,72 | 70 |
| `cup_mug` | 0,73 | 0,60 | 0,66 | 158 |
| `handbag_small_bag` | 0,51 | 0,44 | 0,47 | 111 |
| `backpack` | 0,55 | 0,65 | 0,60 | 98 |
| `remote_control` | 0,46 | 0,59 | 0,52 | 44 |

Rechazo y punto de operación (test, umbrales accept >= 0,89, high confidence >= 0,99):

| Medida | Valor |
|---|---|
| Cobertura de recortes de clases domésticas etiquetados | 31,3 % |
| Precisión entre recortes aceptados | 89,6 % |
| Precisión entre alta confianza (cobertura 5,0 %) | 96,1 % |
| Categorías desconocidas rechazadas (n=228) | 94,3 % |
| Fondos rechazados (n=700) | 99,7 % |
| Manos vacías rechazadas (n=213) | 100,0 % |
| Categorías `other_object` sin etiqueta doméstica (n=900) | 95,1 % |

Subgrupos (test):

| Subgrupo | n | top-1 | Cobertura | Precision entre aceptados |
|---|---|---|---|---|
| size_small | 754 | 0,621 | 0,296 | 0,937 |
| size_medium | 1108 | 0,670 | 0,317 | 0,972 |
| size_large | 1134 | 0,698 | 0,322 | 0,942 |
| near_hand_proxy | 377 | 0,663 | 0,332 | 0,976 |
| on_person_proxy | 801 | 0,639 | 0,305 | 0,955 |
| occlusion_proxy | 1665 | 0,696 | 0,326 | 0,956 |
| indoor_scene | 2535 | 0,658 | 0,296 | 0,943 |
| source_coco | 2108 | 0,681 | 0,314 | 0,953 |
| source_lvis | 888 | 0,639 | 0,313 | 0,950 |

Confusiones más frecuentes (test):

| Verdadero | Predicho | Conteo |
|---|---|---|
| `other_object` | `chair` | 29 |
| `other_object` | `clock` | 22 |
| `other_object` | `hat` | 22 |
| `chair` | `sofa` | 20 |
| `other_object` | `backpack` | 20 |
| `other_object` | `umbrella` | 20 |
| `other_object` | `footwear` | 20 |
| `sandwich` | `bread` | 19 |
| `handbag_small_bag` | `backpack` | 18 |
| `other_object` | `handbag_small_bag` | 18 |
| `other_object` | `suitcase` | 17 |
| `other_object` | `bed` | 17 |

En propuestas reales del detector D-FINE-N (600 imágenes de desarrollo, entrada 512x512, score >= 0,35) se reportaron 1827 detecciones que coincidieron con un objeto doméstico. El autor advierte que estas imágenes pertenecen a COCO train2017, sobre las que D-FINE-N fue entrenado, por lo que los números del detector son optimistas.

## Requisitos de hardware

- El artefacto ONNX FP32 ocupa 16,3 MB, por lo que el modelo cabe holgadamente en memoria de cualquier CPU o GPU moderna.
- Inferencia en CPU con ONNX Runtime viable; el ejemplo de uso configura un hilo (`threads=1`).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (A100, H100, RTX 4090, RTX 3090, incluso GPU integradas) sin requisitos particulares de VRAM; el modelo no requiere GPU dedicada.
- Cabe en GPUs de consumo (RTX 4090, RTX 3080, GTX 1660, etc.) y en dispositivos de borde, dado su tamaño.
- Opciones de despliegue: ONNX Runtime (principal), con conversión posible a otros runtimes ONNX en función del soporte de MobileNetV3; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias de inferencia: onnxruntime, numpy, opencv-python-headless y pillow.

## Comparativa con modelos similares

No se han identificado alternativas comparables en la información proporcionada. Como referencias de la misma familia de tarea (clasificadores ligeros de imagen), podrían considerarse MobileNetV3-Large estándar de torchvision, EfficientNet-B0 o ResNet-18, pero el autor no ha publicado comparativas y no se dispone de cifras comparables en la documentación disponible.

| Modelo | Backbone | Clases | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Household object crop classifier v1 (este) | MobileNetV3-Large | 62 (59 domésticas + 3 rechazo) | 16,3 MB ONNX | CC-BY-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de prototipo de investigación: el autor declara explícitamente que la precisión está muy por debajo del nivel de producción y que el modelo no ha sido validado en un hogar real.
- Macro-F1 de 0,572 en el test, por debajo de 0,6 para varias clases domésticas (`handbag_small_bag` 0,47, `remote_control` 0,52, `backpack` 0,60).
- Entrenado con fotografías de internet, no con grabaciones de cámara doméstica; puede degradarse en condiciones reales de captura (iluminación, ángulo, movimiento).
- Modo conservador: solo el 31,3 % de los recortes de clases domésticas reciben etiqueta; la mayoría termina como `uncertain`, lo que exige mecanismos de agregación temporal o de revisión posterior.
- No es un detector: depende de las propuestas de entrada; las cajas sesgadas o imprecisas reducen la precisión (top-1 baja de 0,648 a 0,627 con jitter).
- Riesgo de confusión entre clases domésticas y `other_object` (por ejemplo, `other_object` clasificado como `chair`, `clock`, `hat`, `backpack`, `umbrella`, `footwear`, `suitcase` o `bed`).
- Riesgo de confusión intra-clase: `chair` frente a `sofa`, `sandwich` frente a `bread`, `handbag_small_bag` frente a `backpack`.
- Calibración: el ajuste de temperatura empeoró el ECE en test (de 0,021 a 0,032) y los umbrales se seleccionaron para 93 %/98 % de precisión, pero la precisión entre aceptados en test resultó ser 89,6 %.
- Los subgrupos `near_hand`, `on_person` y `occlusion` son proxies geométricos derivados de keypoints y solapamiento de cajas en COCO, no etiquetas reales de «sostenido» u «ocluido».
- Los resultados con D-FINE-N provienen de imágenes de COCO train2017 sobre las que el detector fue entrenado, por lo que son optimistas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución, pero impone obligación de compartir obras derivadas bajo la misma licencia (copyleft); revisar implicaciones antes de integrar en productos propietarios.
- Idiomas de las etiquetas: inglés; el modelo no gestiona entrada de texto ni idiomas.
- No adecuado para aplicaciones críticas sin validación adicional en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Masa84/household-object-classifier
- Repositorio de evaluaciones y métricas por clase: `evaluation/per_class_metrics.json`, `evaluation/classification_report.csv`, `evaluation/confusion_matrix.png` (incluidos en el repositorio del modelo)
- Script de ejemplo: `inference/example.py` y `inference/predict.py` en el repositorio
- Configuración de umbrales: `config/thresholds.json` en el repositorio
- Detector externo mencionado: `ustc-community/dfine-nano-coco` (Hugging Face transformers)
- No se han proporcionado otros enlaces (papers, blogs, demos) en la información disponible.
