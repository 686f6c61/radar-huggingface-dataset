# dronefreak/bdd100k-semseg-deeplabv3-resnet18

## Resumen

DeepLabV3 con encoder ResNet-18 afinado para segmentación semántica de escenas de conducción sobre las 19 clases de BDD100K. Lo publica el usuario de Hugging Face dronefreak, partiendo de pesos preentrenados en Cityscapes del repositorio realtime-semantic-segmentation-pytorch de zh320 y afinándolos con su propia herramienta BDD100K-Toolkit sobre 6.996 imágenes del conjunto de entrenamiento.

El modelo resuelve la asignación de clase por píxel en fotogramas de dashcam (calzada, acera, edificio, muro, valla, poste, semáforo, señal, vegetación, terreno, cielo, persona, ciclista, coche, camión, autobús, tren, moto y bicicleta). Con 15,9 millones de parámetros y un peso de repositorio de 0,1 GB, es un modelo pensado para inferencia ligera y despliegue en entornos con recursos limitados, no para competir en precisión con backbones grandes.

Su relevancia ahora es práctica: el afinado eleva el mIoU de validación de 43,41 (pesos Cityscapes de partida) a 62,05, y llega a 62,05 mIoU con solo 15,9 M de parámetros, por encima de DeepLabV3+ ResNet-50 (59,99) y FPN ResNet-18 (58,53) en la misma comparativa del autor. La licencia de los pesos es Apache-2.0, aunque el uso del dataset BDD100K subyacente está restringido a fines educativos, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con encoder ResNet-18 y decodificador ASPP |
| Parametros totales | 15.916.755 (15,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1824 x 1024 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0 (pesos); el dataset BDD100K tiene restricciones propias |
| Formato de pesos | safetensors + config.json (carga con segmentation_models_pytorch) |

Otros datos relevantes: librería `segmentation-models-pytorch`, pipeline `image-segmentation`, tamaño del repositorio 0,1 GB. Archivos incluidos: `model.safetensors`, `config.json`, `metrics.json` (puntuaciones y matriz de confusión) y `assets/`.

## Arquitectura y entrenamiento

DeepLabV3 (Chen et al., 2017, arXiv:1706.05587) con backbone ResNet-18 y decodificador ASPP (Atrous Spatial Pyramid Pooling) para capturar contexto multiescala mediante convoluciones dilatadas. El modelo produce logits sobre 19 clases (IDs 0 a 18) a resolución de entrada de 1824 x 1024 píxeles, con normalización ImageNet (media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225]). En inferencia, los logits se interpolan bilinealmente al tamaño original de la imagen y se toma `argmax` por píxel.

El entrenamiento se hizo con BDD100K-Toolkit sobre 6.996 imágenes, 50 épocas (mejor época: 30), batch de 8, optimizador Adam con tasa de aprendizaje fija de 1e-4, pérdida de entropía cruzada y sin aumento de datos. No se menciona RLHF, DPO ni ningún otro ajuste por preferencias humanas, algo esperable en un modelo de segmentación. Punto de partida: pesos preentrenados en Cityscapes de zh320 (realtime-semantic-segmentation-pytorch), lo que explica la mejora de 43,41 a 62,05 mIoU.

## Capacidades

- Segmentación semántica densa por píxel sobre 19 clases de escena de conducción (road, sidewalk, building, wall, fence, pole, traffic light, traffic sign, vegetation, terrain, sky, person, rider, car, truck, bus, train, motorcycle, bicycle).
- Entrada de imagen RGB con relación de aspecto 16:9 (1824 x 1024) típica de fotogramas de dashcam.
- Salida directa de IDs de clase (0-18) más logits, lo que permite posprocesado, umbralización o fusión con otros modelos.
- Inferencia en PyTorch con `torch.inference_mode()`, sin dependencias de servidores externos.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni texto, ni audio, ni visión generalista más allá de la segmentación entrenada.
- No se documenta modo de pensamiento ni etiquetas especiales de ningún tipo.

## Casos de uso

- Análisis offline de vídeos de flota: segmentar fotogramas de dashcam para generar máscaras de calzada, vehículos y peatones y calcular métricas de ocupación de carril o distancia a obstáculos. El modelo es ligero (15,9 M de parámetros) y funciona en CPU o GPU de gama baja.
- Etiquetado asistido para nuevos datasets: preanotar píxeles con las 19 clases y revisar manualmente solo las regiones de baja confianza, reduciendo el coste de anotación respecto a partir de cero.
- Prototipado de sistemas ADAS en investigación: evaluar pipelines de percepción con un modelo de referencia rápido antes de invertir en arquitecturas mayores como SegFormer.
- Detección de zonas transitables: extraer las clases road, sidewalk y terrain para validar mapas de navegabilidad o comprobar la coherencia con mapas HD.
- Preprocesado para modelos posteriores: usar la segmentación como máscara para aislar vehículos o peatones antes de alimentar un detector o un modelo de estimación de profundidad.
- Análisis de visibilidad y meteorología en cámaras de tráfico: cuantificar la fracción de píxeles de cielo frente a vegetación o edificios como señal aproximada de condiciones de escena.
- Monitorización de entornos urbanos: medir la proporción de acera, vegetación y cielo en imágenes de cámaras fijas para estudios de espacio público (con las cautelas de licencia del dataset).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), en porcentaje, sobre 998 imágenes de validación de BDD100K a altura de entrada 1024, escala única y sin volteo horizontal:

| Modelo | mIoU | Category mIoU | fIoU | Pixel accuracy |
|---|---:|---:|---:|---:|
| Antes (pesos Cityscapes) | 43,41 | 73,31 | 78,81 | 87,16 |
| DeepLabV3 ResNet-18 (este modelo) | 62,05 | 84,19 | 88,29 | 93,49 |

Nota del autor: el split oficial de validación tiene 1.000 imágenes; se descartan dos (`80a9e37d-e4548ac1`, `9342e334-33d167eb`) porque sus máscaras no encajan con las imágenes. La mejor época se eligió sobre estas mismas imágenes, por lo que las puntuaciones pueden ser ligeramente optimistas.

Desglose por clase (IoU / precisión / recall):

| ID | Clase | IoU | Precision | Recall |
|---:|---|---:|---:|---:|
| 0 | road | 95,05 | 97,25 | 97,67 |
| 1 | sidewalk | 65,72 | 82,04 | 76,76 |
| 2 | building | 85,58 | 91,07 | 93,43 |
| 3 | wall | 31,85 | 60,54 | 40,20 |
| 4 | fence | 48,98 | 69,87 | 62,10 |
| 5 | pole | 54,45 | 74,91 | 66,59 |
| 6 | traffic light | 59,13 | 78,91 | 70,23 |
| 7 | traffic sign | 56,65 | 78,57 | 67,00 |
| 8 | vegetation | 86,92 | 92,78 | 93,23 |
| 9 | terrain | 48,73 | 68,63 | 62,70 |
| 10 | sky | 95,35 | 97,31 | 97,93 |
| 11 | person | 72,23 | 84,91 | 82,87 |
| 12 | rider | 47,07 | 78,18 | 54,19 |
| 13 | car | 90,31 | 94,09 | 95,74 |
| 14 | truck | 51,84 | 75,52 | 62,32 |
| 15 | bus | 76,81 | 90,41 | 83,62 |
| 16 | train | 0,00 | 0,00 | 0,00 |
| 17 | motorcycle | 55,54 | 80,21 | 64,36 |
| 18 | bicycle | 56,79 | 73,45 | 71,46 |

La clase `train` es muy rara: aparece en solo 7 de estas imágenes, lo que explica su 0,00 de IoU.

Model zoo comparativo del autor (todas afinadas con BDD100K-Toolkit y evaluadas sobre las mismas imágenes):

| Modelo | mIoU | Antes | Category mIoU | Pixel accuracy | Params | Altura de entrada |
|---|---:|---:|---:|---:|---:|---:|
| SegFormer B3 | 66,95 | 54,59 | 86,59 | 94,47 | 47,2 M | 736 |
| SegFormer B2 | 66,25 | 50,97 | 85,98 | 94,32 | 27,4 M | 736 |
| DeepLabV3 ResNet-18 | 62,05 | 43,41 | 84,19 | 93,49 | 15,9 M | 1024 |
| DeepLabV3+ ResNet-18 | 61,13 | 45,25 | 83,91 | 93,14 | 12,3 M | 1024 |
| DeepLabV3+ ResNet-50 | 59,99 | ninguno | 83,73 | 93,53 | 26,7 M | 1024 |
| FPN ResNet-18 | 58,53 | 41,85 | 82,23 | 92,67 | 13,0 M | 1024 |

No hay datos de benchmarks generales de visión (ImageNet, ADE20K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible un dato publicado; con 15,9 M de parámetros y entrada de 1824 x 1024 píxeles, un cálculo razonable ronda los 2-4 GB en FP32, pero el autor no lo documenta, así que no se puede confirmar.
- GPU recomendadas: no disponibles de forma explícita; un modelo de este tamaño corre sin problema en GPU de gama media y en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.), aunque no hay confirmación oficial del autor.
- Opciones de despliegue: `segmentation-models-pytorch` con `smp.from_pretrained` y `torch.inference_mode()` es el método documentado. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Categoría: segmentación semántica de escenas de conducción con backbone ligero. Alternativas en la misma comparativa del autor:

| Modelo | Params | mIoU (BDD100K val) | Antes | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| DeepLabV3 ResNet-18 (este) | 15,9 M | 62,05 | 43,41 | Apache-2.0 (pesos) | Hugging Face |
| DeepLabV3+ ResNet-18 | 12,3 M | 61,13 | 45,25 | no disponible en esta ficha | comparativa del autor |
| DeepLabV3+ ResNet-50 | 26,7 M | 59,99 | ninguno | no disponible | comparativa del autor |
| FPN ResNet-18 | 13,0 M | 58,53 | 41,85 | no disponible | comparativa del autor |
| SegFormer B2 | 27,4 M | 66,25 | 50,97 | no disponible | comparativa del autor |
| SegFormer B3 | 47,2 M | 66,95 | 54,59 | no disponible | comparativa del autor |

Este modelo gana en mIoU a las variantes DeepLabV3+ y FPN del mismo rango de parámetros, y pierde frente a SegFormer B2 y B3, que tienen el doble y el triple de parámetros respectivamente. El detalle clave es la altura de entrada: 1024 en este modelo frente a 736 en los SegFormer, por lo que la comparación no es estrictamente homogénea.

## Limitaciones y advertencias

- Sesgos conocidos: el conjunto BDD100K tiene una distribución sesgada hacia escenas de conducción de Estados Unidos, con mayor presencia de día que de noche y clases muy desequilibradas (train aparece en 7 de 998 imágenes). El autor solo muestra un ejemplo de día y noche, sin análisis formal de sesgos.
- Riesgo de alucinación: no aplica en el sentido habitual de texto, pero sí hay riesgo de segmentación erronea en clases raras o mal representadas (wall con IoU 31,85, rider con 47,07, train con 0,00, truck con 51,84, terrain con 48,73). Estas clases no son fiables en producción.
- Limitaciones de contexto e idioma: modelo de visión sin componente textual; no hay idiomas que evaluar.
- Restricciones de licencia: los pesos son Apache-2.0, pero el dataset BDD100K que se usó para afinar es gratuito solo para uso educativo, de investigación y sin ánimo de lucro. El autor pide citar BDD100K y el paper del método; hay que revisar si el uso comercial derivado cumple la licencia del dataset.
- Caveat de evaluación: la mejor época se seleccionó sobre las mismas imágenes de validación que se usan para reportar, así que las cifras son ligeramente optimistas. Los resultados los declara el autor y no están verificados por terceros.
- Sin aumento de datos durante el entrenamiento: el rendimiento ante condiciones meteorológicas adversas, iluminación nocturna o cambios de cámara no está documentado.
- El repositorio tiene 0 descargas y 0 likes; no existe comunidad de usuarios ni soporte.
- El conjunto de validación se reduce a 998 imágenes por dos máscaras con desajuste de tamaño, por lo que las cifras no son directamente comparables con las de la model card oficial de BDD100K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3-resnet18
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Herramienta de entrenamiento: https://github.com/dronefreak/bdd100k-toolkit
- Repositorio de pesos base (zh320, realtime-semantic-segmentation-pytorch): https://github.com/zh320/realtime-semantic-segmentation-pytorch
- Paper DeepLabV3: https://arxiv.org/abs/1706.05587
- Biblioteca segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- Demo visual (vídeo en el repo): https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3-resnet18/resolve/main/assets/demo_banner.mp4
- Póster de la demo: https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3-resnet18/resolve/main/assets/demo_banner_poster.jpg
- Paper BDD100K (Citación proporcionada en la model card): Yu, Fisher et al., "BDD100K: A Diverse Driving Dataset for Heterogeneous Multitask Learning", CVPR 2020.
