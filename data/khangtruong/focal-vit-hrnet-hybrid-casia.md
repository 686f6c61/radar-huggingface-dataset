# KhangTruong/focal-vit-hrnet-hybrid-casia

## Resumen

focal-vit-hrnet-hybrid-casia es un modelo de segmentación de imágenes orientado a la detección de imágenes sintéticas y manipuladas (synthetic-image-detection y diffusion-detection). Lo publica el usuario KhangTruong en Hugging Face bajo licencia Apache 2.0 y se distribuye como un checkpoint de PyTorch para la librería sid-unet. El nombre sugiere una arquitectura híbrida que combina un backbone de tipo Vision Transformer con un cabezal de segmentación HRNet, aunque la model card no detalla la composición exacta de la red.

El modelo resuelve una tarea de segmentación binaria a nivel de píxel: localizar las regiones de una imagen que han sido generadas o manipuladas digitalmente. Se entrenó y evaluó sobre el dataset Tampered-Images-Combined-Dataset-Fake y se validó con el protocolo MVSS-v1 sobre un conjunto de 17.929 muestras. El checkpoint activo es la versión v1, con solo 3 épocas de entrenamiento y un mejor score de validación de 0,5373.

Es relevante ahora porque la detección de contenido sintético es un problema creciente en verificación de medios, moderación de plataformas y análisis forense digital. Aun así, sus métricas agregadas son modestas (IoU medio de 0,2639) y el rendimiento es muy desigual entre subconjuntos, lo que limita su uso en producción sin un reentrenamiento o ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida ViT + HRNet con cabezal sid-unet (según nomenclatura del repo; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch .pt; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), checkpoint_best.pt |
| Tarea | Segmentación de imágenes (image-segmentation) |
| Tamaño del repositorio | 2,7 GB |
| Descargas | 36 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. El nombre del modelo indica una combinación de un backbone de tipo Vision Transformer (ViT) con un módulo HRNet, ensamblados bajo la librería sid-unet, orientada a segmentación. El checkpoint publicado corresponde a `outputs/RUN/default/checkpoints/checkpoint_best.pt` y se entrenó durante un total de 3 épocas, seleccionándose el mejor modelo en la época 3 con un score de validación de 0,5373.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o aumentación específica. La evaluación se realizó con el protocolo MVSS-v1 sobre el dataset KhangTruong/Tampered-Images-Combined-Dataset-Fake, que agrega subconjuntos como CASIA_V1, CASIA_V2, COCO_Inpaint, CocoGlide, Columbia_Gray, Coverage, HiFi_IFDL e IMD2020. El entrenamiento tan corto (3 épocas) sugiere un modelo en fase temprana de desarrollo más que un artefacto listo para producción.

## Capacidades

- Segmentación de imágenes a nivel de píxel para localizar regiones manipuladas o generadas sintéticamente.
- Detección de manipulaciones de tipo inpainting y de imágenes generadas por difusión (según los tags del repo).
- Evaluación sobre datasets forenses clásicos (CASIA, Columbia, Coverage, IMD2020).
- Salida de máscara de segmentación binaria compatible con el pipeline `image-segmentation`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad texto-imagen.
- No se documentan capacidades multilingües (no es un modelo de lenguaje).
- No se documenta modo thinking ni decodificación especulativa.

## Casos de uso

- Verificación de medios en redacción: usar el modelo para generar una máscara de las zonas sospechosas de una imagen y que un periodista revise manualmente las regiones marcadas antes de publicar. Adecuado por su salida a nivel de píxel, aunque requiere validación humana por su IoU moderado.
- Análisis forense digital: integrar el modelo como primer filtro en un pipeline que priorice imágenes sospechosas para análisis pericial posterior. Su AUROC de 0,6332 lo hace útil solo como señal preliminar.
- Moderación de contenido en plataformas: detectar imágenes manipuladas subidas por usuarios y derivarlas a revisión. La especificidad de 0,8835 reduce falsos positivos en regiones limpias, lo que ayuda a no saturar la cola de revisión.
- Investigación académica en detección de deepfakes e imágenes sintéticas: servir como baseline reproducible para comparar nuevas arquitecturas sobre el protocolo MVSS-v1.
- Detección de inpainting en imágenes de producto: identificar retoques en fotos de catálogo o marketplace, usando la máscara para señalar zonas alteradas.
- Dataset curation y etiquetado asistido: generar máscaras preliminares sobre grandes colecciones de imágenes para acelerar el etiquetado humano en proyectos de forense visual.
- Pruebas de robustez de detectores: emplear el checkpoint como referencia en experimentos de adversarial robustness frente a nuevas técnicas de generación.

## Benchmarks y rendimiento

Resultados de la evaluación cruzada sobre el protocolo eval_mvss_v1_protocol (17.929 muestras):

| Metrica | Valor |
|---|---|
| Loss | 0,6320 |
| IoU medio | 0,2639 (IC 95%: 0,2587–0,2692) |
| Dice / F1 | 0,3206 |
| AUROC a nivel de píxel | 0,6332 |
| Pixel accuracy | 0,8274 |
| Precision | 0,3317 |
| Recall | 0,4307 |
| Specificity | 0,8835 |

Desglose por subconjunto:

| Sub-dataset | IoU | Dice/F1 | AUROC | Pixel acc | Precision | Recall | Specificity | Muestras |
|---|---|---|---|---|---|---|---|---|
| CASIA_V1 | 0,7135 | 0,7845 | 0,9376 | 0,9563 | 0,7324 | 0,9144 | 0,9607 | 920 |
| CASIA_V2 | 0,8074 | 0,8675 | 0,9780 | 0,9792 | 0,8218 | 0,9734 | 0,9827 | 1000 |
| COCO_Inpaint | 0,0285 | 0,0488 | 0,4942 | 0,8498 | 0,0482 | 0,0952 | 0,8932 | 2000 |
| CocoGlide | 0,4342 | 0,5284 | 0,7256 | 0,7880 | 0,5904 | 0,5700 | 0,8811 | 507 |
| Columbia_Gray | 0,9516 | 0,9666 | 0,9764 | 0,9787 | 0,9642 | 0,9703 | 0,9825 | 180 |
| Coverage | 0,5010 | 0,5834 | 0,8276 | 0,8903 | 0,5359 | 0,7421 | 0,9131 | 100 |
| HiFi_IFDL | 0,3219 | 0,3918 | 0,6699 | 0,6963 | 0,4579 | 0,5338 | 0,8060 | 2000 |
| IMD2020 | 0,0301 | 0,0507 | 0,5515 | 0,8525 | 0,0330 | 0,2424 | 0,8605 | 2000 |
| IMD2020_RealLife | 0,4906 | 0,5895 | 0,8963 | 0,9165 | 0,5150 | 0,8667 | 0,9259 | 1000 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,7 GB, lo que sugiere un checkpoint de ese orden; la VRAM necesaria dependerá del tamaño de imagen de entrada y del batch, no documentados.
- GPU recomendadas: no disponible. Por el tipo de arquitectura (ViT + HRNet para segmentación), una GPU con al menos 8–16 GB de VRAM es un punto de partida razonable, pero no está confirmado por el autor.
- Compatibilidad con GPU de consumo: probable en GPUs tipo RTX 3060/4060 en adelante, aunque no verificado.
- Opciones de despliegue: al ser un checkpoint PyTorch para sid-unet, el despliegue natural es mediante PyTorch nativo y la propia librería sid-unet. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros detectores de imágenes sintéticas (por ejemplo, TruFor, PSCC-Net u otros segmentadores forenses), ni sus métricas sobre el mismo protocolo.

## Limitaciones y advertencias

- Rendimiento muy desigual: el IoU cae a 0,0285 en COCO_Inpaint y a 0,0301 en IMD2020, lo que indica fallo casi total en esos dominios pese al buen resultado en CASIA_V1/V2 y Columbia_Gray.
- Solo 3 épocas de entrenamiento: el modelo parece estar en una fase temprana; no hay garantía de convergencia ni de robustez fuera del protocolo evaluado.
- Métricas agregadas modestas: IoU medio de 0,2639 y Dice de 0,3206; la precisión de 0,3317 implica una proporción alta de falsos positivos a nivel de píxel.
- Riesgo de sobreajuste a los datasets de entrenamiento (CASIA, Columbia) y bajo rendimiento en inpainting moderno y difusión.
- No se documentan sesgos conocidos, pero al ser un detector visual puede heredar sesgos de los datasets forenses empleados.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo (3 épocas, métricas bajas) desaconseja su uso en producción sin validación adicional.
- No se documentan límites de resolución de imagen, idiomas ni requisitos de preprocesado.
- Ausencia de model card detallada: no hay información sobre composición del dataset, hiperparámetros ni proceso de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/KhangTruong/focal-vit-hrnet-hybrid-casia
- Dataset de evaluación: https://huggingface.co/datasets/KhangTruong/Tampered-Images-Combined-Dataset-Fake
- Librería sid-unet: no disponible (no se proporciona enlace en la información)
- Paper, blog o demo: no disponible
