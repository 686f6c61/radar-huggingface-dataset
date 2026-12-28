# cogniflex/sepia-image-lite

## Resumen

Sepia Image Lite es un clasificador de imágenes desarrollado por Cogniflex que estima la probabilidad de que una imagen haya sido generada por inteligencia artificial. Es la variante reducida del modelo Sepia Image: emplea un backbone PE-Core ViT-S/16 de aproximadamente 23 millones de parámetros, lo que lo hace apto para ejecución en CPU y en entornos con recursos limitados.

El modelo aborda una tarea de detección de imágenes sintéticas y deepfakes, orientada a moderación de contenido, verificación de autenticidad y filtrado en plataformas. Se distribuye bajo licencia Apache 2.0 en formato safetensors y mediante la librería timm, con un repositorio de tamaño reducido (0,0 GB según los metadatos del Hub) y un pipeline de clasificación de imágenes.

Su relevancia reciente radica en el contexto de proliferación de generadores de imágenes de alta calidad: el modelo se entrenó exclusivamente con datos de fuentes de licencia permisiva (CC0, CC BY, CDLA-Permissive, Apache-2.0, MIT) y se evaluó con un protocolo que normaliza las propiedades de fichero (recorte, tamaño y calidad JPEG) para evitar que los artefactos de compresión artificialicen los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) PE-Core ViT-S/16, parche 16, resolución de entrada 384 (según backbone base), clasificación a 224x224 |
| Parametros totales | 23.440.513 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato safetensors de precisión estándar; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (tarea de clasificación visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería timm) |

## Arquitectura y entrenamiento

El modelo se basa en un Vision Transformer de la familia PE-Core, concretamente el backbone `timm/vit_pe_core_small_patch16_384.fb` con aproximadamente 23 millones de parámetros (la variante ViT-S del modelo completo de 93M). La imagen completa se redimensiona a 224x224 sin recorte y se procesa para producir un único logit correspondiente a la clase "AI"; la probabilidad calibrada se obtiene mediante dos valores de `config.json` (`logit_scale` y `logit_bias`) aplicados sobre el logit.

El ajuste fino se realizó sobre 142.146 imágenes procedentes exclusivamente de fuentes de licencia permisiva. Las imágenes generadas por IA provienen de Community Forensics, Frontier Synthetic Images 2026, Midjourney v6, FLUX-Reason-6M, DALL-E 3 y conjuntos de Nano Banana; las imágenes reales, de CommonCatalog CC BY, Open Images, PD12M, Megalith CC0, StockImages-CC0, dibujos de Openclipart y capturas de sitios web. Se entrenaron todas las capas con AdamW y decaimiento de tasa de aprendizaje por capas durante 2,5 épocas de 100.000 muestras, con clases balanceadas y aumento de datos consistente en recortes aleatorios, redimensionado, recompresión y cambios de color. Se eliminaron cuasi-duplicados de las imágenes del benchmark del conjunto de entrenamiento. El código está disponible en el repositorio `cogniflex-ai/training`, bajo `image_v2/`.

## Capacidades

- Clasificación binaria de imágenes: devuelve la probabilidad de que una imagen sea generada por IA (detección de imagen sintética).
- Detección de deepfakes, según las etiquetas del modelo (`deepfake-detection`).
- Inferencia ligera en CPU: un paso forward tarda 96 ms con 2 hilos en el p50 según la model card.
- Salida calibrada: un logit único transformado en probabilidad mediante `logit_scale` y `logit_bias` de la configuración.
- Robustez a transformaciones de imagen: el AUROC se mantiene entre 0,933 y 0,947 tras recompresión JPEG, reducción a la mitad, recorte o captura de pantalla simulada.
- Integración con timm y Hugging Face Hub (`hf-hub:cogniflex/sepia-image-lite`).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión descriptiva ni multilingüismo.

## Casos de uso

- Moderación de contenido en foros y redes sociales: el modelo puede etiquetar imágenes sospechosas de ser sintéticas en flujos de subida antes de su publicación, con inferencia en CPU (96 ms por imagen) suficiente para picos de tráfico moderados.
- Verificación en plataformas de noticias y medios: como señal probabilística adicional en revisiones editoriales de fotografías recibidas, dado que el modelo está calibrado para una mezcla equilibrada y permite umbrales ajustables según la prevalencia de imágenes reales.
- Filtrado en marketplaces de stock y bancos de imágenes: para detectar imágenes de contribuidores que no cumplan las políticas de contenido original, integrándose en el pipeline de ingestión previo a la publicación.
- Investigación en detección de contenido sintético: el modelo sirve como línea base rápida y como comparador en experimentos, gracias a su licencia permisiva y a su reducido tamaño (23M de parámetros).
- Autenticación en aplicaciones de revisión forense preliminar: triaje de lotes de imágenes sospechosas antes de enviarlas a herramientas más pesadas o a revisión humana, aprovechando el bajo coste de inferencia en CPU.
- Monitorización de campañas de desinformación visual: clasificación por lotes de imágenes recopiladas de fuentes abiertas para priorizar casos de análisis, con tolerancia a compresión JPEG, recortes y capturas de pantalla.
- Integración en herramientas de escritorio y móviles: al ser un ViT-S con 47 MB de pesos y ejecutable en CPU, puede embeberse en clientes de escritorio para comprobaciones locales sin depender de un servicio en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark `cogniflex/sepia-image-bench` (16.616 imágenes no usadas en entrenamiento). Son datos aportados por el modelo, no verificados de forma independiente (`verified: false` en el model-index).

### Benchmark principal (todas las particiones)

| Slice | AUROC | TPR@1% FPR | TPR@5% FPR |
|---|---:|---:|---:|
| Todos (16.616 imágenes) | 0,938 | 51,9% | 77,1% |
| Core (7.866): 18 generadores no vistos en entrenamiento | 0,954 | 69,2% | 83,2% |
| Wild (3.943): Reddit | 0,938 | 48,8% | 78,9% |
| Social (4.245): Reddit, Tumblr, Bluesky | 0,926 | 22,7% | 70,4% |
| Fresh (562): modelos actuales emparejados con fotos reales | 0,796 | 18,7% | 48,4% |

### Comparativa con otros detectores (muestra fija de 6.097 imágenes)

| Detector | AUROC | TPR@1% FPR | TPR@5% FPR |
|---|---:|---:|---:|
| Sepia Image v1.0 | 0,953 | 67,8% | 82,0% |
| Sepia Image Lite v1.0 | 0,929 | 49,4% | 75,2% |
| Smaug (abacusai) | 0,902 | 57,3% | 73,3% |
| Sienna Image v2.0 | 0,878 | 32,5% | 55,9% |
| Community Forensics 384 | 0,819 | 28,1% | 46,2% |
| Sienna Image v1.0 | 0,581 | 3,5% | 9,7% |

### Umbral y calibración (20% del benchmark fuera de calibración, umbral 0,5)

| Ficheros | Imágenes reales marcadas | Imágenes de IA detectadas |
|---|---:|---:|
| Originales | 15,4% | 89,8% |
| Normalizados como en el benchmark | 16,7% | 89,7% |

## Requisitos de hardware

- Inferencia en CPU viable: 96 ms por forward pass en p50 con 2 hilos, según la model card.
- Memoria estimada: pesos de aproximadamente 47 MB (23M de parámetros en precisión estándar); la VRAM adicional para activaciones a 224x224 es reducida, aunque no se publica una cifra exacta.
- Cabe en cualquier GPU de consumo y en equipos sin GPU: el modelo está diseñado para ejecutarse en CPU por su tamaño.
- Despliegue: integración nativa con `timm` y `huggingface_hub`; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje, no aplicables a este clasificador).
- Latencia: 96 ms en CPU (2 hilos); no se publica throughput para GPU.
- Se recomienda usar el modelo completo Sepia Image (93M de parámetros, 315 ms en CPU) cuando la precisión importa más que la velocidad.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Pesos | CPU p50 | AUROC | TPR@5% FPR | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Sepia Image v1.0 | PE-Core ViT-B/16 | 93M | 186 MB | 315 ms | 0,959 | 83,6% | Apache 2.0 |
| Sepia Image Lite v1.0 | PE-Core ViT-S/16 | 23M | 47 MB | 96 ms | 0,938 | 77,1% | Apache 2.0 |
| Sienna Image v2.0 | ResNet-18 | 11M | 22 MB | 45 ms | 0,888 | 58,3% | no disponible |
| Sienna Image v1.0 | 2 x ResNet-18 | 2 x 11M | 90 MB | 45 ms* | 0,588 | 10,6% | no disponible |
| Smaug AI Image Detector | no disponible | no disponible | no disponible | no disponible | 0,902 | 73,3% | no disponible |
| Community Forensics 384 | no disponible | no disponible | no disponible | no disponible | 0,819 | 46,2% | no disponible |

\* Sin el detector de rostros necesario. Los valores de AUROC y TPR@5% FPR para Smaug, Community Forensics 384 y los modelos Sepia proceden de la tabla comparativa del autor sobre una muestra de 6.097 imágenes.

## Limitaciones y advertencias

- La salida es una señal probabilística, no una prueba de que la imagen sea real o generada.
- Las imágenes de los generadores más recientes se detectan con menor frecuencia: en la partición "Core", los casos más difíciles fueron FLUX.2 Klein (AUROC 0,80), Recraft v3 (0,88) y GPT Image 2 (0,93).
- La partición "Fresh" (modelos actuales emparejados con fotos reales) obtiene el peor rendimiento: AUROC 0,796, TPR@1% FPR 18,7% y TPR@5% FPR 48,4%.
- El benchmark se utilizó también para seleccionar entre ejecuciones de entrenamiento, por lo que los resultados en otras imágenes pueden ser algo inferiores.
- Calibración para una mezcla equilibrada de imágenes reales y de IA: en el umbral 0,5 se marcan aproximadamente el 15-17% de imágenes reales. Cuando la mayoría de las imágenes sean reales, debe usarse un umbral más estricto.
- Sin las normalizaciones del benchmark (recorte, tamaño y calidad JPEG), las propiedades del fichero por sí solas separan casi perfectamente los originales (AUROC 0,994), lo que puede distorsionar la utilidad de las puntuaciones en condiciones no controladas.
- La model card se interrumpe en la sección de limitaciones; el contenido completo de esa sección no está disponible en la información proporcionada.
- No se documentan sesgos específicos ni cobertura idiomática (la tarea es de clasificación visual), por lo que estos datos son no disponibles.
- Aunque la licencia es Apache 2.0 y permite uso comercial, no se documentan restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/sepia-image-lite
- Modelo completo Sepia Image: https://huggingface.co/cogniflex/sepia-image
- Modelo Sienna Image: https://huggingface.co/cogniflex/sienna-image
- Modelo base: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
- Dataset de entrenamiento: https://huggingface.co/datasets/cogniflex/sepia-image-train
- Dataset de benchmark: https://huggingface.co/datasets/cogniflex/sepia-image-bench
- Repositorio de código de entrenamiento: https://github.com/cogniflex-ai/training
- Detector Smaug (comparativa): https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Community Forensics 384 (comparativa): https://huggingface.co/OwensLab/commfor-model-384
