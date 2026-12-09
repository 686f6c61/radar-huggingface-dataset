# KhangTruong/focal-v2-image-relative-casia

## Resumen

focal-v2-image-relative-casia es un modelo de segmentación de imágenes orientado a la detección de imágenes sintéticas y manipuladas (synthetic-image-detection y diffusion-detection). Lo desarrolla el usuario KhangTruong y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema concreto: localizar a nivel de píxel las regiones de una imagen que han sido generadas o alteradas por procesos de difusión o edición, devolviendo una máscara de segmentación en lugar de una simple etiqueta binaria.

Técnicamente se apoya en la librería sid-unet y en una arquitectura de tipo ViT-HRNet (según la nomenclatura del checkpoint `focal_vit_hrnet_image_relative_casia`), implementada en PyTorch y empaquetada con pesos en formato `.pt`. El repositorio ocupa 2,7 GB y la versión activa es la `v1`, entrenada durante 3 épocas con una mejor puntuación de validación de 0,6643.

Su relevancia actual es acotada pero específica: se trata de un checkpoint de investigación con muy poca tracción (30 descargas, 0 likes) y resultados de validación cruzada mixtos. Resulta útil como referencia para experimentos de detección de deepfakes visuales y manipulación de imágenes, pero no está pensado como solución lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-HRNet (sid-unet), según nombre del checkpoint |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, checkpoint `checkpoint_best.pt`) |

## Arquitectura y entrenamiento

El modelo se presenta como un checkpoint de segmentación construido sobre la librería sid-unet, con una columna vertebral de tipo ViT (Vision Transformer) combinada con un cabezal HRNet para la predicción densa de máscaras. La nomenclatura `image_relative_casia` sugiere un preentrenamiento o ajuste fino orientado a la detección de manipulaciones de imagen, con especial énfasis en el conjunto CASIA (CASIA V1 y V2), que son datasets clásicos de detección de falsificaciones de imagen.

El entrenamiento consta únicamente de 3 épocas, lo que se refleja en la mejor puntuación de validación de 0,6643. No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables directamente en un modelo de visión). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La información disponible sobre el proceso de entrenamiento es, por tanto, muy limitada.

## Capacidades

- Segmentación de imágenes a nivel de píxel para localizar regiones sintéticas o manipuladas.
- Detección de imágenes generadas por difusión (diffusion-detection) y de manipulaciones de tipo inpainting o edición.
- Salida de máscara binaria de segmentación, evaluable con métricas como IoU, Dice/F1, AUROC y precisión de píxel.
- Especialización en datasets de falsificación de imagen (CASIA V1, CASIA V2, Columbia, Coverage, IMD2020, entre otros).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No incorpora modo de razonamiento explícito (thinking mode), visión multimodal de entrada-salida ni audio.

## Casos de uso

- Detección de imágenes manipuladas en verificación de contenido: el modelo puede generar una máscara que señale las zonas alteradas de una imagen, útil en flujos de moderación de contenido donde se necesita localización y no solo una etiqueta binaria.
- Análisis forense de imágenes: en un pipeline de peritaje digital, la máscara de segmentación permite a un analista revisar visualmente qué regiones han sido marcadas como sintéticas, apoyándose en la precisión de píxel de 0,8333 reportada.
- Investigación en detección de deepfakes visuales: sirve como checkpoint de referencia para comparar arquitecturas ViT-HRNet frente a otros detectores en tareas de segmentación de manipulaciones.
- Evaluación de robustez de datasets de falsificación: el modelo se puede usar para medir qué subconjuntos de un dataset (por ejemplo, CASIA V2 con IoU 0,8942) son más fáciles o difíciles de detectar.
- Prototipado de sistemas de verificación de autenticidad de imágenes en medios: integrado en una etapa de preprocesado que marque imágenes sospechosas antes de una revisión humana.
- Benchmarking interno de modelos de segmentación de manipulación: dado que la model card publica matrices de evaluación cruzada con métricas detalladas, el checkpoint es útil como baseline reproducible en experimentos académicos, siempre que se acepte su limitada calidad en subconjuntos como COCO_Inpaint (IoU 0,0201).

## Benchmarks y rendimiento

Los resultados publicados corresponden a una evaluación cruzada sobre el protocolo `eval_mvss_v1_protocol` con el dataset `KhangTruong/Tampered-Images-Combined-Dataset-Fake` (17.929 muestras en el split `cross_test`).

| Métrica | Valor global | IC 95% |
|---|---|---|
| Loss | 0,6294 | no disponible |
| IoU | 0,2755 | [0,2699, 0,2811] (±0,0056) |
| Dice / F1 | 0,3248 | no disponible |
| AUROC | 0,6301 | no disponible |
| Pixel Accuracy | 0,8333 | no disponible |
| Precision | 0,3443 | no disponible |
| Recall | 0,4152 | no disponible |
| Specificity | 0,8910 | no disponible |

Desglose por sub-dataset (extracto de los datos disponibles):

| Sub-dataset | IoU | Dice / F1 | AUROC | Pixel Acc | Precision | Recall | Specificity | Muestras |
|---|---|---|---|---|---|---|---|---|
| CASIA_V1 | 0,8234 | 0,8741 | 0,9590 | 0,9798 | 0,8526 | 0,9340 | 0,9840 | 920 |
| CASIA_V2 | 0,8942 | 0,9306 | 0,9833 | 0,9887 | 0,9126 | 0,9748 | 0,9918 | 1000 |
| COCO_Inpaint | 0,0201 | 0,0347 | 0,4869 | 0,8622 | 0,0375 | 0,0652 | 0,9086 | 2000 |
| CocoGlide | 0,4180 | 0,4976 | 0,7001 | 0,7833 | 0,5773 | 0,5201 | 0,8800 | 507 |
| Columbia_Gray | 0,9540 | 0,9682 | 0,9783 | 0,9813 | 0,9685 | 0,9685 | 0,9880 | 180 |
| Coverage | 0,5446 | 0,6243 | 0,8536 | 0,9061 | 0,5698 | 0,7811 | 0,9261 | 100 |
| HiFi_IFDL | 0,3259 | 0,3864 | 0,6605 | 0,6859 | 0,4448 | 0,5288 | 0,7921 | 2000 |
| IMD2020 | 0,0317 | 0,0524 | 0,5464 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El tamaño del repositorio (2,7 GB) sugiere pesos de varios cientos de millones de parámetros, pero no se especifica el número exacto.
- GPU recomendadas: no disponible. Por el uso de ViT-HRNet y PyTorch, se puede inferir que requiere una GPU con al menos varios GB de VRAM, pero no se aporta una recomendación concreta.
- Compatibilidad con GPU de consumo: no confirmada. No se indica si cabe en una RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: el modelo se carga con la librería sid-unet y pesos `.pt` de PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras arquitecturas de detección de imágenes sintéticas ni con checkpoints de la misma familia. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Rendimiento muy desigual entre sub-datasets: el IoU global de 0,2755 es bajo, y en subconjuntos como COCO_Inpaint (IoU 0,0201) e IMD2020 (IoU 0,0317) el modelo prácticamente no detecta las regiones manipuladas.
- Entrenamiento muy corto: solo 3 épocas, lo que limita la madurez del checkpoint y su generalización.
- Sesgo hacia los datasets de entrenamiento: el alto rendimiento en CASIA V1/V2 y Columbia_Gray contrasta con el bajo rendimiento en datasets de difusión, lo que sugiere sobreajuste a manipulaciones clásicas.
- Riesgo de falsos negativos en imágenes generadas por difusión modernas, dado el bajo AUROC en COCO_Inpaint (0,4869) y HiFi_IFDL (0,6605).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la model card no incluye cláusulas adicionales.
- Tracción mínima: 30 descargas y 0 likes, sin evidencia de validación independiente por parte de la comunidad.
- No apto para producción sin una evaluación adicional sobre el dominio objetivo, dado el bajo IoU global y la falta de documentación sobre el proceso de entrenamiento.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de visión entrenado sobre datasets de falsificación, puede heredar los sesgos de dichos conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/KhangTruong/focal-v2-image-relative-casia
- Dataset de evaluación: https://huggingface.co/datasets/KhangTruong/Tampered-Images-Combined-Dataset-Fake
- Librería sid-unet: no disponible (no se proporciona enlace en la información)
