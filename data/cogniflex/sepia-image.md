# cogniflex/sepia-image

## Resumen

Sepia Image es un clasificador de imágenes desarrollado por Cogniflex que estima la probabilidad de que una imagen haya sido generada por IA. Se presenta como el modelo de imagen principal del proyecto Cogniflex y está pensado para tareas de detección de contenido sintético y deepfakes. Está disponible en Hugging Face bajo licencia Apache 2.0 y se distribuye con la librería timm en formato safetensors.

El modelo parte del backbone PE-Core ViT-B/16 de timm y se ha afinado sobre 142.146 imágenes de fuentes con licencias permisivas, combinando imágenes reales e imágenes generadas por distintos sistemas (Midjourney v6, FLUX, DALL-E 3, Nano Banana, entre otros). Con 92,9 millones de parámetros y un tamaño de repositorio de 0,2 GB, ofrece una AUROC de 0,959 en el benchmark propio del autor sobre 16.616 imágenes no vistas durante el entrenamiento.

Su relevancia actual radica en que la detección de imágenes sintéticas se ha vuelto un problema operativo para plataformas, medios y equipos de moderación, y Sepia Image declara resultados competitivos frente a detectores como Smaug o Community Forensics 384, además de mantener la AUROC entre 0,952 y 0,961 tras recompresión JPEG, redimensionado, recorte o capturas de pantalla simuladas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) basado en PE-Core, fine-tuned; clasificación binaria con una única salida (logit "AI") |
| Parámetros totales | 92.887.297 (93M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen redimensionada a 224x224 sin recorte) |
| Tipos de cuantización | No disponible (pesos safetensors de 186 MB; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería timm) |

## Arquitectura y entrenamiento

Sepia Image es un Vision Transformer ViT-B/16 con patch size 16, inicializado desde `timm/vit_pe_core_base_patch16_224.fb` y afinado como clasificador binario. La imagen completa se redimensiona a 224x224 sin recorte y el modelo produce un único logit para la clase "AI"; dos valores de `config.json` (`logit_scale` y `logit_bias`) convierten ese logit en una probabilidad calibrada mediante sigmoide. No hay cabezas auxiliares ni etapas de detección de rostros.

El ajuste se realizó sobre 142.146 imágenes procedentes exclusivamente de fuentes con licencias permisivas (CC0, CC BY, CDLA-Permissive, Apache 2.0 y MIT). Las imágenes sintéticas provienen de Community Forensics, Frontier Synthetic Images 2026, Midjourney v6, FLUX-Reason-6M, DALL-E 3 y conjuntos de Nano Banana; las reales, de CommonCatalog CC BY, Open Images, PD12M, Megalith CC0, StockImages-CC0, dibujos de Openclipart y capturas de sitios web. Se entrenaron todas las capas con AdamW y decaimiento de learning rate por capa durante 2,5 épocas de 100.000 muestras, con clases balanceadas y aumentos de datos consistentes en recortes aleatorios, redimensionado, recompresión y cambios de color. Los casi duplicados de las imágenes del benchmark se eliminaron del conjunto de entrenamiento. El código de entrenamiento está publicado en el repositorio `cogniflex-ai/training`, carpeta `image_v2/`.

## Capacidades

- Clasificación binaria de imágenes: estima la probabilidad de que una imagen haya sido generada por IA.
- Detección de imágenes sintéticas y deepfakes, según las etiquetas declaradas en el Hub.
- Salida calibrada: el logit se transforma en probabilidad mediante `logit_scale` y `logit_bias` definidos en `config.json`.
- Robustez declarada frente a recompresión JPEG, reducción a la mitad del tamaño, recorte y capturas de pantalla simuladas (AUROC entre 0,952 y 0,961).
- Inferencia en CPU: 315 ms de mediana (p50) por forward pass en 2 hilos.
- Integración nativa con timm y Hugging Face Hub (`timm.create_model("hf-hub:cogniflex/sepia-image@v1.0", pretrained=True)`).
- No dispone de generación de texto, tool calling, capacidades de agente, multilingües ni modalidades de audio o vídeo.

## Casos de uso

- Moderación de contenido en plataformas: el clasificador permite filtrar automáticamente imágenes subidas por usuarios y marcar las que superen un umbral de probabilidad de IA antes de la revisión humana, con una AUROC de 0,959 sobre el benchmark del autor.
- Verificación editorial y periodística: un medio puede ejecutar el modelo sobre imágenes recibidas de agencias o lectores para obtener una señal probabilística de autenticidad como paso previo a la verificación manual.
- Detección de deepfakes en flujos de confianza e identidad: se puede integrar en pipelines de onboarding o verificación de documentos para señalar imágenes sospechosas de síntesis, aunque la salida es una señal probabilística y no una prueba.
- Investigación en detección de contenido sintético: el benchmark `sepia-image-bench` y el código de entrenamiento permiten reproducir y comparar experimentos con otros detectores.
- Clasificación por lotes en entornos sin GPU: con 315 ms por imagen en CPU a 2 hilos y pesos de 186 MB, es viable procesar archivos o colecciones de imágenes en servidores modestos.
- Enriquecimiento de datasets: etiquetar automáticamente grandes colecciones de imágenes con su probabilidad de ser sintéticas para construir o depurar conjuntos de datos de entrenamiento.
- Sistemas de alerta temprana en redes sociales: el modelo se entrenó y evaluó con slices específicos de Reddit, Tumblr y Bluesky (AUROC 0,951-0,955), lo que encaja con la monitorización de imágenes compartidas en redes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark `cogniflex/sepia-image-bench` (16.616 imágenes no usadas en entrenamiento, normalizadas con el mismo recorte aleatorio, tamaño y calidad JPEG para evitar que las propiedades del archivo delaten el origen). Las métricas del model-index figuran como no verificadas.

| Slice | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| Todos (16.616 imágenes) | 0,959 | 66,2% | 83,6% |
| Core (7.866): 18 generadores nunca vistos en entrenamiento | 0,973 | 77,5% | 89,1% |
| Wild (3.943): Reddit | 0,955 | 62,3% | 84,8% |
| Social (4.245): Reddit, Tumblr, Bluesky | 0,951 | 48,0% | 79,1% |
| Fresh (562): modelos actuales emparejados con fotos reales | 0,854 | 39,1% | 57,3% |

Comparativa con otros detectores (muestra fija de 6.097 imágenes del benchmark):

| Detector | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| sepia-image v1.0 | 0,953 | 67,8% | 82,0% |
| sepia-image-lite v1.0 | 0,929 | 49,4% | 75,2% |
| Smaug (abacusai) | 0,902 | 57,3% | 73,3% |
| sienna-image v2.0 | 0,878 | 32,5% | 55,9% |
| Community Forensics 384 | 0,819 | 28,1% | 46,2% |
| sienna-image v1.0 | 0,581 | 3,5% | 9,7% |

Calibración con umbral 0,5 sobre el 20% del benchmark reservado para calibración:

| Archivos | Imágenes reales marcadas | Imágenes de IA detectadas |
|---|---:|---:|
| Originales | 9,0% | 91,1% |
| Normalizados como en el benchmark | 10,6% | 90,5% |

## Requisitos de hardware

- VRAM estimada: entorno a 0,2 GB de pesos en safetensors (186 MB); la inferencia a 224x224 de un ViT-B/16 en precisión completa requiere aproximadamente 0,4-0,5 GB de VRAM en lotes pequeños, aunque el autor no publica cifras exactas de VRAM. Dato no disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; dado el tamaño, no necesita aceleradores de centro de datos. El autor no publica recomendaciones específicas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1060, RTX 3060, RTX 4090), aunque el dato no está documentado explícitamente.
- CPU: el autor reporta 315 ms de mediana (p50) por forward pass en 2 hilos. La variante sepia-image-lite lo reduce a 96 ms y sienna-image v2.0 a 45 ms.
- Opciones de despliegue: timm con PyTorch como vía documentada; el resto de servidores de inferencia (vLLM, Ollama, TGI, llama.cpp) no están documentados por el autor.
- Throughput: no disponible; solo se publica la latencia mediana por llamada en CPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Peso | CPU p50 | AUROC | TPR@5%FPR | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| sepia-image v1.0 | PE-Core ViT-B/16 | 93M | 186 MB | 315 ms | 0,959 | 83,6% | Apache 2.0 |
| sepia-image-lite v1.0 | PE-Core ViT-S/16 | 23M | 47 MB | 96 ms | 0,938 | 77,1% | No disponible |
| sienna-image v2.0 | ResNet-18 | 11M | 22 MB | 45 ms | 0,888 | 58,3% | No disponible |
| sienna-image v1.0 | 2 x ResNet-18 | 2 x 11M | 90 MB | 45 ms | 0,588 | 10,6% | No disponible |
| Smaug | No disponible | No disponible | No disponible | No disponible | 0,902 | 73,3% | No disponible |
| Community Forensics 384 | No disponible | No disponible | No disponible | No disponible | 0,819 | 46,2% | No disponible |

El dato de latencia de sienna-image v1.0 en la tabla del autor (45 ms) no incluye el detector de rostros que necesita. Las licencias de los modelos comparables no aparecen en la información disponible, salvo la de sepia-image.

## Limitaciones y advertencias

- La salida es una señal probabilística, no una prueba de que una imagen sea real o generada; no debe usarse como único criterio en decisiones automatizadas con consecuencias.
- Las imágenes de generadores más recientes se detectan peor: en el slice Core, los casos más difíciles son FLUX.2 Klein (AUROC 0,88), Recraft v3 (0,92) y Nano Banana Pro (0,93).
- El benchmark se usó para seleccionar entre ejecuciones de entrenamiento, de modo que los resultados sobre imágenes fuera del benchmark pueden ser algo inferiores.
- Con umbral 0,5 y una mezcla equilibrada, se marcan como IA aproximadamente un 9-10,6% de imágenes reales; en entornos donde la mayoría de imágenes son reales conviene aplicar un umbral más estricto.
- El modelo es un clasificador de imágenes: no procesa texto ni idiomas, por lo que las etiquetas multilingües no aplican.
- No se documentan sesgos específicos (demográficos, por estilo, etc.) ni análisis de subgrupos más allá de los slices Wild, Social y Fresh del benchmark.
- El licenciamiento Apache 2.0 permite uso comercial, pero el autor no documenta garantías ni análisis de cumplimiento; conviene revisar las licencias de los datasets de origen (todos permisivos según la model card).
- La model card está parcialmente truncada en la sección de limitaciones (termina abruptamente), por lo que podrían existir advertencias adicionales no visibles.
- No se documentan cuantizaciones oficiales ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/sepia-image
- Variante lite: https://huggingface.co/cogniflex/sepia-image-lite
- Variante sienna-image: https://huggingface.co/cogniflex/sienna-image
- Dataset de entrenamiento: https://huggingface.co/datasets/cogniflex/sepia-image-train
- Benchmark: https://huggingface.co/datasets/cogniflex/sepia-image-bench
- Repositorio de entrenamiento: https://github.com/cogniflex-ai/training
- Proyecto Cogniflex: https://github.com/cogniflex-ai
- Modelo base: https://huggingface.co/timm/vit_pe_core_base_patch16_224.fb
- Detector comparable Smaug: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Detector comparable Community Forensics 384: https://huggingface.co/OwensLab/commfor-model-384
