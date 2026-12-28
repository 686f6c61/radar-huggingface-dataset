# cogniflex/sienna-image

## Resumen

Sienna Image es un clasificador de imágenes de Cogniflex diseñado para estimar la probabilidad de que una imagen haya sido generada por IA. Se trata de la variante más pequeña y rápida de la familia, pensada como línea base: un ResNet-18 de 11,19 millones de parámetros afinado a partir de `timm/resnet18.a1_in1k`, con ficheros de pesos de 22 MB en safetensors y una sola pasada sobre la imagen redimensionada a 224x224.

La versión v2.0 sustituye el enfoque original de dos modelos (uno para caras y otro para imágenes generales, además de un detector de caras) por un único ResNet-18 reentrenado con más datos y sin necesidad de detección facial previa. En el benchmark Sepia Image alcanza un AUROC de 0,888, pero con una tasa alta de falsos positivos: en torno al 18-20 % de imágenes reales se marcan como AI. Por eso la propia model card recomienda usar Sepia Image o Sepia Image Lite cuando la precisión sea crítica.

Su interés radica en el coste operativo: 22 MB de pesos, 45 ms de latencia p50 en CPU con dos hilos y una licencia Apache-2.0 sobre datos de entrenamiento exclusivamente permisivos (CC0, CC BY, CDLA-Permissive, Apache-2.0, MIT), lo que lo hace apto para filtrado de gran volumen en pipelines donde el margen de error es tolerable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 (timm), fine-tuned desde `timm/resnet18.a1_in1k` |
| Parametros totales | 11.186.625 (11M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según timm; no se documenta cuantización específica) |
| Idiomas soportados | no disponible (modelo de visión, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` y `config.json` (v2.0); v1.0 usa `general.pth` y `faces.pth` |
| Librería | timm |
| Tamaño del repo | 0,1 GB |
| Salida | 1 logit ("AI"), calibrado con `logit_scale` y `logit_bias` de `config.json` |
| Versión actual | v2.0 (22 MB, 45 ms p50 CPU con 2 hilos) |

## Arquitectura y entrenamiento

El modelo es un ResNet-18 estándar de timm, afinado desde los pesos de ImageNet (`timm/resnet18.a1_in1k`). La entrada se redimensiona completa a 224x224 sin recorte (a diferencia de otros clasificadores que usan center crop) y produce un único logit que se convierte en probabilidad calibrada aplicando `sigmoid(logit * logit_scale + logit_bias)`.

La v2.0 se entrenó sobre 142.146 imágenes procedentes únicamente de fuentes con licencia permisiva (CC0, CC BY, CDLA-Permissive, Apache-2.0, MIT). Los conjuntos AI incluyen Community Forensics, Frontier Synthetic Images 2026, Midjourney v6, FLUX-Reason-6M y DALL-E; los conjuntos reales incluyen commoncatalog-cc-by, PD12M, megalith-cc0 y StockImages-CC0, además del propio conjunto `cogniflex/sepia-image-train`. La arquitectura es idéntica a la de la v1.0, por lo que la mejora de AUROC (de 0,588 a 0,888) proviene casi por completo de los datos de entrenamiento y de eliminar el detector facial. Los datos de RLHF/DPO no aplican en un clasificador discriminativo.

## Capacidades

- Clasificación binaria de imágenes: salida única con la probabilidad de ser generada por IA.
- Detección de imágenes sintéticas de generadores modernos (Midjourney v6, FLUX, DALL-E, entre otros presentes en el entrenamiento).
- Robustez a transformaciones comunes: el AUROC se mantiene entre 0,870 y 0,890 tras recompresión JPEG, reducción a la mitad de tamaño, recorte o captura de pantalla simulada.
- Evaluado sobre imágenes de redes sociales (Reddit, Tumblr, Bluesky) y sobre generadores no vistos en entrenamiento (división Core con 18 generadores nunca vistos).
- Funciona sin detector de caras: una sola pasada sobre la imagen completa.
- Inferencia en CPU viable (45 ms p50 con 2 hilos).
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá de la clasificación.
- No hay etiquetas think ni modo razonamiento: es un clasificador directo.

## Casos de uso

- Moderación de contenido en plataformas: filtrado de primera pasada de imágenes subidas por usuarios, clasificando en lotes con umbral estricto para derivar las candidatas a una revisión humana o a un detector más caro como Sepia Image. Su coste de 45 ms por imagen en CPU permite procesar decenas de miles de imágenes por hora en hardware modesta.
- Triage en pipelines de verificación de prensa: cuando llega una avalancha de imágenes de un evento, Sienna Image permite priorizar las que tienen mayor probabilidad de ser sintéticas y solo esas pasan a análisis forense detallado o a revisión editorial.
- Detección de deepfakes en redes sociales con foco en volumen: la división Social del benchmark (AUROC 0,859) muestra un rendimiento razonable sobre imágenes de Reddit, Tumblr y Bluesky, útil para barridos masivos donde el recall perfecto no es requisito.
- Filtrado de datasets para entrenamiento de modelos generativos: descartar imágenes sintéticas de un repositorio antes de usarlas como datos reales de entrenamiento, evitando contaminación por generadores conocidos.
- Clasificación de catálogos de stock: el modelo está entrenado con PD12M, megalith-cc0 y StockImages-CC0, por lo que puede auditar catálogos de fotografías de stock para detectar entradas generadas por IA que se presentan como fotografías reales.
- Control de calidad en agregadores de contenido: marcar automáticamente como "posible IA" las imágenes de un feed para que el usuario vea la etiqueta; con un umbral calibrado estricto (por ejemplo, probabilidad > 0,9) se reduce el coste de falsos positivos.
- Investigación en detección de IA: línea base rápida para comparar nuevos detectores en el benchmark Sepia Image, dado que su rendimiento está documentado por divisiones y versiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark Sepia Image (16.616 imágenes fuera de entrenamiento, con recorte, tamaño y calidad JPEG aleatorizados para evitar que las propiedades del fichero delaten el origen):

| División | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| All (16.616 imágenes) | 0,888 | 33,2% | 58,3% |
| Core (7.866): 18 generadores no vistos en entrenamiento | 0,909 | 42,8% | 66,8% |
| Wild (3.943): Reddit | 0,899 | 36,7% | 62,1% |
| Social (4.245): Reddit, Tumblr, Bluesky | 0,859 | 20,0% | 45,4% |
| Fresh (562): modelos actuales emparejados con fotos reales | 0,740 | 12,8% | 27,8% |

Comparativa con otros detectores sobre una muestra fija de 6.097 imágenes del benchmark:

| Detector | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| sepia-image v1.0 | 0,953 | 67,8% | 82,0% |
| sepia-image-lite v1.0 | 0,929 | 49,4% | 75,2% |
| Smaug | 0,902 | 57,3% | 73,3% |
| sienna-image v2.0 | 0,878 | 32,5% | 55,9% |
| Community Forensics 384 | 0,819 | 28,1% | 46,2% |
| sienna-image v1.0 | 0,581 | 3,5% | 9,7% |

Calibración con umbral 0,5 sobre el 20 % del benchmark reservado para calibración: con imágenes originales se marcan como AI el 18,0 % de las reales y se detectan el 78,9 % de las AI; con las imágenes normalizadas igual que en el benchmark, el 20,0 % de las reales y el 81,5 % de las AI.

## Requisitos de hardware

- VRAM estimada: muy baja; con pesos safetensors de 22 MB, en torno a 0,1-0,2 GB para inferencia fp32 por lote pequeño. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren; el modelo está optimizado para CPU (45 ms p50 con dos hilos). Cualquier GPU consumer (GTX 1650 en adelante, RTX 3060, RTX 4090) lo ejecuta sin cuello de botella.
- CPU: opción principal; con dos hilos, aproximadamente 22 imágenes por segundo por proceso.
- Despliegue: biblioteca timm con `torch` y `huggingface_hub`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador CNN de 22 MB).
- Latencia: 45 ms p50 por forward en CPU (2 hilos); el coste en GPU sería de pocos milisegundos por lote.
- Throughput: no disponible fuera de la latencia p50 documentada.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Tamaño de pesos | CPU p50 | AUROC (benchmark) | TPR@5%FPR | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| sepia-image v1.0 | PE-Core ViT-B/16 | 93M | 186 MB | 315 ms | 0,959 (0,953 en muestra fija) | 83,6% | no especificada en la información disponible |
| sepia-image-lite v1.0 | PE-Core ViT-S/16 | 23M | 47 MB | 96 ms | 0,938 (0,929 en muestra fija) | 77,1% | no especificada en la información disponible |
| sienna-image v2.0 | ResNet-18 | 11M | 22 MB | 45 ms | 0,888 (0,878 en muestra fija) | 58,3% | Apache-2.0 |
| sienna-image v1.0 | 2 x ResNet-18 | 22M | 90 MB | 45 ms sin detector facial | 0,588 (0,581 en muestra fija) | 10,6% | Apache-2.0 |
| Smaug-AI-Image-Detector | no disponible | no disponible | no disponible | no disponible (descrito como lento) | 0,902 (0,902 en muestra fija) | 73,3% | no disponible |
| Community Forensics 384 | no disponible | no disponible | no disponible | no disponible | 0,819 (0,819 en muestra fija) | 46,2% | no disponible |

Sienna Image es la opción más rápida y ligera de la familia Cogniflex, pero con un coste claro en exactitud frente a Sepia Image (0,888 frente a 0,959 de AUROC) y frente a Smaug (0,902 en muestra fija). Solo supera con claridad al modelo original Community Forensics 384 y a la versión v1.0 de sí mismo.

## Limitaciones y advertencias

- Falsos positivos elevados: con el umbral 0,5 calibrado para mezcla equilibrada, marca como AI en torno al 20 % de imágenes reales (18,0 % en originales y 20,0 % en normalizadas). En escenarios donde la mayoría de las imágenes son reales, ese ratio genera más ruido que señal.
- Recomendación explícita del autor: usar Sepia Image o Sepia Image Lite cuando importe la precisión; Sienna Image se conserva como línea base.
- El rendimiento cae de forma notable en la división Fresh (AUROC 0,740) con modelos generadores actuales emparejados con fotos reales: el modelo tiene dificultades con generadores muy recientes que no estaban en los datos de entrenamiento.
- Sobreajuste al benchmark: el conjunto de evaluación se usó también para seleccionar entre ejecuciones de entrenamiento, por lo que los resultados sobre imágenes nuevas pueden ser algo inferiores a los publicados.
- Dependencia de la normalización: la calibración (logit_scale y logit_bias) presupone un redimensionado a 224x224 sin recorte y un preprocesamiento concreto; aplicar otra pipeline puede degradar las probabilidades.
- No se documentan sesgos por grupo demográfico, sesgos culturales ni idioma, ya que el modelo no procesa texto; tampoco se ha publicado un análisis de equidad sobre subpoblaciones del benchmark.
- Licencia Apache-2.0 sobre los pesos y entrenamiento exclusivamente sobre datos permisivos, lo que facilita el uso comercial; sin embargo, la documentación no incluye cláusulas específicas de responsabilidad sobre falsos positivos en producción.
- No hay detección de imágenes parcialmente sintéticas (ediciones localizadas con IA sobre fotos reales) documentada: el entrenamiento y la evaluación son a nivel de imagen completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/sienna-image
- Repositorio GitHub de Cogniflex: https://github.com/cogniflex-ai
- Sepia Image: https://huggingface.co/cogniflex/sepia-image
- Sepia Image Lite: https://huggingface.co/cogniflex/sepia-image-lite
- Versión v2.0: https://huggingface.co/cogniflex/sienna-image/tree/v2.0
- Versión v1.0: https://huggingface.co/cogniflex/sienna-image/tree/v1.0
- Dataset de benchmark Sepia Image: https://huggingface.co/datasets/cogniflex/sepia-image-bench
- Dataset de entrenamiento Sepia Image: https://huggingface.co/datasets/cogniflex/sepia-image-train
- Modelo base: https://huggingface.co/timm/resnet18.a1_in1k
- Detector comparado Smaug: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Detector comparado Community Forensics 384: https://huggingface.co/OwensLab/commfor-model-384
