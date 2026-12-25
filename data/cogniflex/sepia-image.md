# cogniflex/sepia-image

## Resumen

Sepia Image es un clasificador de imágenes desarrollado por el equipo Cogniflex que estima la probabilidad de que una imagen haya sido generada por inteligencia artificial. Se trata de la pieza principal del sistema de detección de imágenes de Cogniflex, un proyecto de código abierto alojado en GitHub, y está pensado como señal de análisis forense para moderación de contenido, verificación de autenticidad y estudios de procedencia de imágenes.

Técnicamente es un ViT-B/16 (93 millones de parámetros) ajustado fino a partir del backbone `timm/vit_pe_core_base_patch16_224.fb`. Produce un único logit ("AI") que, tras aplicar la escala y el sesgo de calibración indicados en `config.json`, se convierte en una probabilidad calibrada. En su benchmark propio (16.616 imágenes) alcanza un AUROC de 0,959 y un TPR del 83,6 % con un 5 % de falsos positivos, con una inversión en CPU de 315 ms por pasada en dos hilos.

Es relevante ahora porque la detección de imágenes sintéticas se ha vuelto crítica para plataformas, medios y verificadores, y este modelo se publica con licencia Apache 2.0, pocos requisitos de hardware (186 MB de pesos) y un benchmark reproducible con normalización previa de recortes, tamaño y calidad JPEG que evita que las métricas dependan de artefactos de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (PE-Core, timm) |
| Parametros totales | 92.887.297 (~93 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 224x224 px, 1 imagen) |
| Tipos de cuantizacion | no disponible de forma explícita; pesos safetensors de 186 MB compatibles con cuantización estándar en timm/PyTorch |
| Idiomas soportados | no disponible (modelo de visión, sin salida textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

Sepia Image es un ViT-B/16 (parches de 16x16 sobre 224x224 px, 12 capas) inicializado desde el backbone PE-Core de Meta y ajustado fino por Cogniflex. La entrada es la imagen completa redimensionada a 224x224 sin recorte, con un único logit de salida correspondiente a la clase "AI"; la probabilidad calibrada se obtiene aplicando `logit_scale` y `logit_bias` desde `config.json`. El entrenamiento se realizó sobre 142.146 imágenes de fuentes con licencias permisivas únicamente (CC0, CC BY, CDLA-Permissive, Apache-2.0, MIT).

El conjunto de entrenamiento combina imágenes AI procedentes de Community Forensics, Frontier Synthetic Images 2026, Midjourney v6, FLUX-Reason-6M, DALL-E 3 y Nano Banana sets, junto con imágenes reales de CommonCatalog CC BY, Open Images, PD12M, Megalith CC0, StockImages-CC0, dibujos de Openclipart y capturas de pantalla. Se entrenaron todas las capas con AdamW y layer-wise learning rate decay durante 2,5 épocas de 100.000 muestras, con clases balanceadas y aumentación aleatoria (recortes, redimensionado, recompresión y cambios de color). Se eliminaron de los datos de entrenamiento los duplicados cercanos a las imágenes del benchmark.

## Capacidades

- Clasificación binaria de imágenes en un único logit: probabilidad de que la imagen haya sido generada por IA.
- Detección de imágenes generadas con modelos recientes no vistos en entrenamiento (18 generadores en la partición Core del benchmark).
- Robustez frente a recompresión JPEG, redimensionado a la mitad, recortes y capturas de pantalla simuladas (AUROC entre 0,952 y 0,961 tras estas transformaciones según el autor).
- Calibración probabilística con parámetros `logit_scale` y `logit_bias` incluidos en el repositorio.
- Funciona con la librería `timm` (`hf-hub:cogniflex/sepia-image@v1.0`) y con pesos cargables mediante `huggingface_hub`.
- Inferencia en CPU viable: 315 ms de mediana en dos hilos.
- No soporta tool calling, agentes, generación de texto, visión descriptiva ni capacidades multilingües: es un clasificador de imagen.

## Casos de uso

- Moderación de contenido en plataformas: puntuar automáticamente las imágenes subidas por usuarios y aplicar umbrales estrictos (por ejemplo, 1 % de FPR exige revisión manual) para reducir la carga de revisores humanos.
- Verificación periodística de autenticidad: generar una señal probabilística que oriente al redactor o al fact-checker antes de la verificación manual, sabiendo que no constituye prueba concluyente.
- Análisis forense de archivos en archivos históricos: filtrar grandes volúmenes de imágenes (catálogos, repositorios) priorizando las que presentan mayor probabilidad de ser sintéticas para revisión posterior.
- Control de procedencia en marketplaces de stock y bancos de imágenes: etiquetar automáticamente imágenes candidatas a ser generadas por IA antes de publicarlas en catálogo, usando un umbral más estricto dado que la proporción de imágenes reales suele ser alta.
- Investigación académica sobre detección de deepfakes e imágenes sintéticas: reproducir el benchmark `cogniflex/sepia-image-bench` y comparar con otros detectores (Smaug, Community Forensics 384).
- Integración en pipelines de datos de entrenamiento: filtrar posibles imágenes sintéticas contaminantes en datasets antes de usarlos para entrenar otros modelos.
- Priorización en sistemas de alerta temprana en redes sociales: procesar en CPU las imágenes de un flujo (315 ms por pasada) y escalar a GPU las de puntuación intermedia para revisión humana.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index; no verificados por el Hub.

| Slice | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| All (16.616 imágenes) | 0,959 | 66,2 % | 83,6 % |
| Core (7.866): 18 generadores no vistos en entrenamiento | 0,973 | 77,5 % | 89,1 % |
| Wild (3.943): Reddit | 0,955 | 62,3 % | 84,8 % |
| Social (4.245): Reddit, Tumblr, Bluesky | 0,951 | 48,0 % | 79,1 % |
| Fresh (562): modelos actuales emparejados con fotos reales | 0,854 | 39,1 % | 57,3 % |

Comparativa con otros detectores sobre una muestra fija de 6.097 imágenes del benchmark (declarada por el autor):

| Detector | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| sepia-image v1.0 | 0,953 | 67,8 % | 82,0 % |
| sepia-image-lite v1.0 | 0,929 | 49,4 % | 75,2 % |
| Smaug (Abacus.AI) | 0,902 | 57,3 % | 73,3 % |
| Community Forensics 384 | 0,819 | 28,1 % | 46,2 % |
| sienna-image v1.0 | 0,581 | 3,5 % | 9,7 % |

Umbral de 0,5 con la calibración del modelo (20 % del benchmark reservado para calibración):

| Archivos | Imágenes reales marcadas | Imágenes AI detectadas |
|---|---:|---:|
| Originales | 9,0 % | 91,1 % |
| Normalizados como en el benchmark | 10,6 % | 90,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~93 M parámetros, ~372 MB de pesos) y ~186 MB en pesos de 16 bits.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con latencia muy baja. En servidores, A100 o H100 no aportan valor práctico frente a una GPU media por el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM; también en CPU.
- Opciones de despliegue: `timm` + PyTorch (vía `hf-hub:cogniflex/sepia-image@v1.0`), `huggingface_hub` para descargar pesos, e integración con el servidor de inferencia del repositorio Cogniflex. No se documentan exportaciones a ONNX, GGUF ni despliegue con vLLM, Ollama o TGI.
- Latencia y throughput: 315 ms de mediana por pasada en CPU con 2 hilos; la versión lite tarda 96 ms en CPU con 23 M de parámetros; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Pesos | CPU p50 | AUROC | TPR@5%FPR | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| sepia-image v1.0 | PE-Core ViT-B/16 | 93 M | 186 MB | 315 ms | 0,959 | 83,6 % | Apache-2.0 |
| sepia-image-lite v1.0 | PE-Core ViT-S/16 | 23 M | 47 MB | 96 ms | 0,938 | 77,1 % | no disponible |
| sienna-image v1.0 | 2 x ResNet-18 | 2 x 11 M | 90 MB | 45 ms (sin detector de caras) | 0,588 | 10,6 % | no disponible |
| Smaug (Abacus.AI) | no disponible | no disponible | no disponible | no disponible | 0,902 | 73,3 % | no disponible |
| Community Forensics 384 | no disponible | no disponible | no disponible | no disponible | 0,819 | 46,2 % | no disponible |

Los valores de AUROC y TPR@5%FPR de Smaug, Community Forensics 384 y sienna-image proceden de la tabla comparativa del autor sobre la submuestra de 6.097 imágenes, no de sus respectivas model cards.

## Limitaciones y advertencias

- La salida es una señal probabilística, no prueba de que una imagen sea real o generada.
- Las imágenes de los generadores más recientes se detectan peor: en la partición Core, FLUX.2 Klein obtiene AUROC 0,88, Recraft v3 0,92 y Nano Banana Pro 0,93.
- Los falsos positivos más frecuentes son fotos de stock y de estudio muy retocadas, pinturas digitales y cómics.
- Las imágenes editadas parcialmente o manipuladas no fueron objetivo de entrenamiento, por lo que su detección no está garantizada.
- Los umbrales calibrados asumen una mezcla equilibrada de imágenes reales y AI; en entornos donde predominan las imágenes reales hay que aplicar umbrales más estrictos para controlar el porcentaje de falsos positivos (al 0,5 ya se marcan entre el 9 % y el 10,6 % de imágenes reales).
- La partición Fresh (modelos actuales emparejados con fotos reales) muestra un rendimiento sustancialmente inferior (AUROC 0,854, TPR@5%FPR 57,3 %).
- El benchmark se utilizó para seleccionar entre ejecuciones de entrenamiento, por lo que el rendimiento en imágenes fuera del conjunto puede ser algo inferior.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero los datasets de entrenamiento imponen sus propias obligaciones de atribución en origen (CC BY, CDLA-Permissive).
- Modelo recién publicado (25 de diciembre de 2026) con 0 descargas y 0 likes en el Hub: no existe validación independiente de las métricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/sepia-image
- Versión lite: https://huggingface.co/cogniflex/sepia-image-lite
- Versión sienna-image: https://huggingface.co/cogniflex/sienna-image
- Repositorio Cogniflex (código en `model/image_v2`): https://github.com/duckysmacky/cogniflex
- Dataset de entrenamiento: https://huggingface.co/datasets/cogniflex/sepia-image-train
- Dataset del benchmark: https://huggingface.co/datasets/cogniflex/sepia-image-bench
- Dataset Community Forensics: https://huggingface.co/datasets/OwensLab/CommunityForensics
- Dataset Frontier Synthetic Images 2026: https://huggingface.co/datasets/Thermostatic/frontier-synthetic-images-2026
- Dataset FLUX-Reason-6M: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Dataset CommonCatalog CC BY: https://huggingface.co/datasets/common-canvas/commoncatalog-cc-by
- Dataset PD12M: https://huggingface.co/datasets/Spawning/PD12M
- Dataset Megalith CC0: https://huggingface.co/datasets/Spawning/megalith-cc0
- Dataset StockImages-CC0: https://huggingface.co/datasets/KoalaAI/StockImages-CC0
- Modelo base PE-Core ViT-B/16: https://huggingface.co/timm/vit_pe_core_base_patch16_224.fb
- Detector Smaug (comparativa): https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Detector Community Forensics 384 (comparativa): https://huggingface.co/OwensLab/commfor-model-384
