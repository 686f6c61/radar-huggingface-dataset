# abuzarmahmood/autoIF-vessel-maskrcnn

## Resumen

autoIF-vessel-maskrcnn es un modelo de segmentación de instancias basado en Mask R-CNN, especializado en la detección y delineado de vasos sanguíneos en cortes histológicos de tejido cardíaco teñidos con tricrómico de Masson. Lo desarrolla abuzarmahmood como parte de la pipeline autoIF del laboratorio Pulakat, orientada a la cuantificación semiautomática de alto rendimiento de fibrosis intersticial (IF). El modelo actúa como etapa de exclusión: segmenta los vasos para que el colágeno perivascular pueda restarse antes de medir la fibrosis, evitando así sobreestimar la IF en regiones próximas a vasos.

Técnicamente se trata de un `maskrcnn_resnet50_fpn` de torchvision, inicializado con pesos COCO y afinado sobre 427 ROIs de 706 x 706 píxeles a 0,9904 µm/píxel. Solo se reemplazan las cabezas de predicción de cajas y máscaras para dos clases (fondo y vaso), y se entrena toda la red durante 90 épocas con SGD, con el checkpoint final correspondiente a la época de menor pérdida de validación (época 8).

Es relevante por su carácter abierto (licencia CC-BY-4.0) y por documentar con detalle su rendimiento, incluida la variabilidad entre semillas, algo poco habitual en modelos de segmentación histológica de nicho. No obstante, su alcance es estrecho: ratas Zucker Diabetic Fatty y Wistar, tinción tricrómico de Masson y un escáner Aperio CS concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mask R-CNN (`torchvision` `maskrcnn_resnet50_fpn`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 706 x 706 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `state_dict` de PyTorch (checkpoint `.pth`/`.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estándar de torchvision `maskrcnn_resnet50_fpn`: backbone ResNet-50 con Feature Pyramid Network, RPN para propuestas de región y cabezas de clasificación, regresión de cajas y predicción de máscaras. La normalización usa `FrozenBatchNorm2d` y se mantienen tres capas del backbone entrenables (valor por defecto de torchvision con pesos preentrenados). La inicialización parte de `MaskRCNN_ResNet50_FPN_Weights.COCO_V1` para backbone, FPN, RPN y cabezas; únicamente se sustituyen los predictores de cajas y máscaras, reinicializados para 2 clases, y después se afina la red completa.

El entrenamiento usó SGD con momento 0,9, weight decay 5e-4, batch size 4, LR máximo 0,01 (0,005 escalado linealmente desde batch 2) y recorte de norma de gradiente a 10. El schedule combina warmup lineal por iteración durante la primera época (desde el 0,1 % del LR máximo) y decaimiento coseno hasta cero a lo largo de 90 épocas. La semilla del checkpoint depositado es 0 y se entrenó en una NVIDIA L4; el split train/validación está fijado por semilla 0 en todas las ejecuciones. En inferencia se conservan instancias con score > 0,7 (umbral elegido por barrido sobre todas las imágenes etiquetadas, incluidas las de entrenamiento) y se combinan mediante OR píxel a píxel. La entrada son ROIs de 706 x 706 px a 0,9904 µm/píxel (downsample 4x de escaneos a 0,2476 µm/píxel).

## Capacidades

- Segmentación de instancias de vasos (lumen y pared) en imágenes histológicas de tejido cardíaco teñido con tricrómico de Masson.
- Salida de máscaras binarias por instancia más cajas delimitadoras y puntuaciones de confianza.
- Detección a nivel de imagen: distingue ROIs con vaso de ROIs sin vaso (80,1 % de detección en imágenes con vaso; 89,1 % de rechazo correcto en imágenes sin vaso, sobre el conjunto completo).
- Umbralización configurable por score para ajustar el compromiso entre sensibilidad y falsos positivos.
- Integración como etapa de preprocesado en una pipeline de cuantificación de fibrosis (exclusión de colágeno perivascular).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Cuantificación de fibrosis intersticial en estudios cardíacos: el modelo segmenta los vasos y permite restar el colágeno perivascular antes de medir la IF, evitando sobreestimaciones en regiones próximas a vasos.
- Análisis de cohorts de roedores en investigación cardiovascular: procesamiento por lotes de ROIs de 706 x 706 px procedentes de escaneos Aperio CS de secciones de ratas ZDF y Wistar.
- Automatización de pipelines histológicas de alto rendimiento: sustituye la delineación manual de vasos en cientos de ROIs, reduciendo el tiempo de anotación.
- Control de calidad y triaje: la puntuación de confianza y la detección a nivel de imagen permiten marcar ROIs dudosas para revisión humana antes de la cuantificación.
- Reproducibilidad de estudios: al publicarse el `state_dict` y la receta de entrenamiento, otros grupos pueden reentrenar o verificar resultados sobre datos propios con la misma arquitectura.
- Docencia y desarrollo de métodos: sirve como referencia de fine-tuning de Mask R-CNN sobre datos histológicos con muy pocas clases y dataset pequeño (427 imágenes de entrenamiento).
- Generación de máscaras de vasos para análisis morfométrico posterior (área de lumen, grosor de pared), siempre con validación en el dominio de aplicación.

## Benchmarks y rendimiento

Evaluación sobre 534 ROIs etiquetadas (341 con vaso, 193 sin vaso) frente a la máscara unión de todos los anotadores. Las 534 incluyen las 427 de entrenamiento, por lo que se ofrece también la columna de validación reservada (107 imágenes, 60 con vaso).

| Mediana por imagen | Todas (534) | Con vaso (341) | Validación reservada (107) | Validación con vaso (60) |
|---|---|---|---|---|
| Dice | 0,805 | 0,685 | 0,755 | 0,635 |
| IoU | 0,674 | 0,521 | 0,607 | 0,466 |
| Exactitud por píxel | 0,992 | 0,986 | 0,991 | 0,983 |

Detección a nivel de imagen: de 341 imágenes con vaso, el modelo predijo vaso en 273 (80,1 %; 269 con solapamiento y 4 mal localizados) y falló en 68; de 193 sin vaso, acertó en 172 (89,1 %) con 21 falsos positivos. En el split reservado: 46 de 60 con vaso detectadas y 40 de 47 sin vaso correctas. La separación de confianza (margen de puntuación de píxeles de vaso sobre fondo) fue 0,73 de media (mediana 0,77) en las 269 imágenes correctamente detectadas.

Para contexto, la concordancia entre pares de anotadores en estos datos alcanza una Dice mediana de 0,57 (4 anotadores, 303 imágenes multietiquetadas; medianas por par de 0,49 a 0,77). El manuscrito reporta Dice e IoU solo sobre imágenes con solapamiento no nulo (n = 269 de 534; Dice mediana 0,751, IoU mediana 0,602).

Variabilidad entre semillas (misma receta y split, semillas 0, 1 y 2, RTX A6000): Dice mediana sobre imágenes correctamente detectadas de 0,682, 0,684 y 0,691 (media 0,685, DE 0,005); IoU mediana de 0,517, 0,519 y 0,527 (media 0,521, DE 0,005). La detección varió más: 39, 49 y 46 de 60 imágenes reservadas con vaso detectadas (65-82 %), con 6, 11 y 7 falsos positivos entre las 47 sin vaso, y época de menor pérdida de validación 26, 11 y 13. El checkpoint depositado (Dice reservada 0,669, IoU 0,503, 46 de 60 detectadas, mejor época 8) queda dentro o cerca de este rango.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un Mask R-CNN ResNet-50 FPN en FP32 suele requerir del orden de 4-8 GB para lotes pequeños de 706 x 706 px, pero esta cifra no está confirmada en la información proporcionada.
- GPU de entrenamiento documentadas: NVIDIA L4 (checkpoint depositado) y NVIDIA RTX A6000 (experimentos de semillas).
- GPU recomendadas: cualquier GPU con al menos ~8 GB de VRAM para inferencia en FP32; A100/H100 no son necesarias para este tamaño de modelo.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no se aportan medidas específicas.
- Despliegue: PyTorch + torchvision nativo; el checkpoint es un `state_dict` que requiere reconstruir la arquitectura exactamente como en la pipeline. No se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (este último no aplica a visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoIF-vessel-maskrcnn | Mask R-CNN ResNet-50 FPN | Segmentación de vasos en histología cardíaca | 706 x 706 px | CC-BY-4.0 | Hugging Face |
| Mask R-CNN COCO (torchvision) | Mask R-CNN ResNet-50 FPN | Segmentación de instancias genérica | variable | BSD-3-Clause | torchvision |
| Cellpose / modelos de segmentación celular | U-Net / variantes | Segmentación de células y núcleos | variable | BSD-3-Clause (según versión) | GitHub / pip |
| HoVer-Net y similares (histología) | Encoder multi-rama | Segmentación y clasificación de núcleos | parches variables | MIT / otras | GitHub |

No se dispone de comparaciones cuantitativas publicadas frente a estos modelos en la información proporcionada; la comparativa es cualitativa y basada en categoría y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: solo caracterizado en secciones cardíacas de ratas ZDF hembra y Wistar hembra y macho, teñidas con tricrómico de Masson y escaneadas en Aperio CS. No se ha evaluado en otras especies, tinciones, escáneres u órganos.
- Herramienta de investigación, no dispositivo diagnóstico; no apta para uso clínico.
- Rendimiento modesto en validación reservada: Dice mediana de 0,635 e IoU de 0,466 en imágenes con vaso, con 14 de 60 vasos no detectados y 7 falsos positivos de 47 en imágenes sin vaso.
- Umbral de score 0,7 elegido por barrido sobre todas las imágenes etiquetadas, incluidas las de entrenamiento, lo que puede inflar ligeramente el rendimiento aparente.
- Variabilidad entre semillas apreciable en detección (65-82 % en validación reservada); diferencias menores que ese margen no deben interpretarse como mejoras metodológicas.
- Riesgo de falsos positivos y negativos en ROIs con vasos pequeños, mal teñidos o con artefactos de escaneo; se recomienda revisión humana en contextos críticos.
- La exactitud por píxel (0,98-0,99) está dominada por el fondo y no refleja la calidad de la segmentación de vasos; usar Dice e IoU.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se ofrece garantía ni soporte; verificar condiciones de la pipeline autoIF asociada.
- No se documentan sesgos demográficos ni de otro tipo más allá de la limitación de especie y sexo del dataset.
- El checkpoint requiere reconstruir la arquitectura exacta (`maskrcnn_resnet50_fpn` con cabezas de 2 clases); no es un modelo autocontenido listo para `pipeline()` sin código adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abuzarmahmood/autoIF-vessel-maskrcnn
- Repositorio autoIF: https://github.com/pulakatlab/autoIF
- Pesos COCO de referencia (torchvision): https://pytorch.org/vision/stable/models/generated/torchvision.models.detection.maskrcnn_resnet50_fpn.html
