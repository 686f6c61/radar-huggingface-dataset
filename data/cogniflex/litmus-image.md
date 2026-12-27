# cogniflex/litmus-image

## Resumen

Sienna Image es un clasificador de imágenes binario desarrollado por Cogniflex que estima la probabilidad de que una imagen haya sido generada por inteligencia artificial. Se trata del modelo más pequeño y rápido de la familia Cogniflex, pensado como línea base: un ResNet-18 de 11,2 millones de parámetros afinado desde `timm/resnet18.a1_in1k` que produce un único logit ("AI") convertible en probabilidad calibrada mediante los parámetros `logit_scale` y `logit_bias` de su `config.json`.

El modelo se entrenó sobre 142.146 imágenes de fuentes con licencias permisivas (CC0, CC BY, CDLA-Permissive, Apache-2.0 y MIT), combinando corpus de imágenes sintéticas (Community Forensics, Frontier Synthetic Images 2026, FLUX-Reason-6M, entre otros) con bancos de imágenes reales. Su relevancia radica en que ofrece detección de imágenes IA en CPU con 45 ms de latencia p50 (dos hilos), aunque con una precisión notablemente inferior a los otros modelos de la familia (AUROC 0,888 frente a 0,959 de Sepia Image).

La versión publicada es la v2.0, que simplifica la arquitectura respecto a la v1.0 (un único ResNet-18 en lugar de dos, sin detector facial) y obtiene casi toda su mejora de un cambio en los datos de entrenamiento. El modelo se distribuye como `litmus-image` en versiones anteriores; el nombre antiguo redirige al actual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN, `timm/resnet18.a1_in1k`) |
| Parámetros totales | 11.186.625 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, entrada 224x224) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (v2.0); `.pth` en v1.0 |
| Tarea | image-classification (detección de imágenes generadas por IA) |
| Librería | timm |
| Tamaño del repositorio | 0,1 GB |
| Resolución de entrada | 224x224 (redimensionado completo, sin recorte) |

## Arquitectura y entrenamiento

El modelo es un ResNet-18 estándar de la librería `timm`, afinado desde el checkpoint `timm/resnet18.a1_in1k`. Recibe la imagen completa redimensionada a 224x224 sin recorte y devuelve un único logit correspondiente a la clase "AI"; la probabilidad calibrada se obtiene aplicando `sigmoid(logit * logit_scale + logit_bias)` con los valores de `config.json`. La v2.0 elimina el detector facial que requería la v1.0 (compuesta por dos ResNet-18, `general.pth` y `faces.pth`), unificando la inferencia en un solo pase.

El entrenamiento se realizó sobre 142.146 imágenes de fuentes con licencias permisivas (CC0, CC BY, CDLA-Permissive, Apache-2.0, MIT), procedentes de datasets como Community Forensics, Frontier Synthetic Images 2026, Midjourney v6, FLUX-Reason-6M, PD12M, megalith-cc0, StockImages-CC0 y Sepia Image Train. No se ha documentado en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un clasificador visual.

## Capacidades

- Clasificación binaria de imágenes: devuelve un logit escalar ("AI") convertible en probabilidad calibrada.
- Detección de imágenes generadas por IA de múltiples generadores (18 generadores no vistos en entrenamiento en el slice Core del benchmark).
- Detección de deepfakes, según las etiquetas del repositorio.
- Robustez frente a recompresión JPEG, redimensionado a la mitad, recorte y capturas de pantalla simuladas (AUROC entre 0,870 y 0,890 en esas condiciones).
- Inferencia en CPU muy rápida (45 ms p50 en dos hilos), adecuada para pipelines de alto volumen.
- No soporta tool calling, agentes, generación de texto, razonamiento ni capacidades multilingües.

## Casos de uso

- Moderación de contenido en plataformas UGC: filtrar en la fase de ingesta imágenes sospechosas de ser sintéticas; con 45 ms por imagen en CPU se puede aplicar a grandes volúmenes sin GPU.
- Línea base en un pipeline de detección: usar Sienna Image como primera etapa rápida y derivar solo los casos ambiguos a Sepia Image o Sepia Image Lite para mejorar precisión con coste controlado.
- Verificación de autenticidad en flujos de periodismo ciudadano: marcar imágenes recibidas por canales de aportación antes de revisión humana, usando un umbral estricto para limitar falsos positivos.
- Auditoría de catálogos de stock: detectar imágenes sintéticas en bancos de imágenes antes de su publicación o indexación.
- Investigación y benchmarking: servir como referencia reproducible (11M parámetros, 22 MB de pesos) para comparar detectores y estudiar la sensibilidad de los clasificadores a la distribución de entrenamiento.
- Despliegue en dispositivos con recursos limitados: el tamaño de pesos (22 MB) y la latencia en CPU permiten embeber el modelo en servicios sin GPU o en entornos edge, siempre que se acepte su tasa de falsos positivos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el benchmark Sepia Image, sobre 16.616 imágenes no usadas en entrenamiento:

| Slice | AUROC | TPR@1% FPR | TPR@5% FPR |
|---|---:|---:|---:|
| Todos (16.616) | 0,888 | 33,2% | 58,3% |
| Core (7.866): 18 generadores no vistos | 0,909 | 42,8% | 66,8% |
| Wild (3.943): Reddit | 0,899 | 36,7% | 62,1% |
| Social (4.245): Reddit, Tumblr, Bluesky | 0,859 | 20,0% | 45,4% |
| Fresh (562): modelos actuales emparejados con reales | 0,740 | 12,8% | 27,8% |

Comparativa con otros detectores (muestra fija de 6.097 imágenes):

| Detector | AUROC | TPR@1% FPR | TPR@5% FPR |
|---|---:|---:|---:|
| sepia-image v1.0 | 0,953 | 67,8% | 82,0% |
| sepia-image-lite v1.0 | 0,929 | 49,4% | 75,2% |
| Smaug | 0,902 | 57,3% | 73,3% |
| sienna-image v2.0 | 0,878 | 32,5% | 55,9% |
| Community Forensics 384 | 0,819 | 28,1% | 46,2% |
| sienna-image v1.0 | 0,581 | 3,5% | 9,7% |

Calibración a umbral 0,5 sobre el 20% del benchmark reservado: con archivos originales marca como falsos positivos el 18,0% de imágenes reales y detecta el 78,9% de imágenes IA; con la normalización del benchmark, 20,0% y 81,5% respectivamente. El benchmark también se usó para seleccionar runs de entrenamiento, por lo que los resultados en otras imágenes pueden ser algo inferiores.

## Requisitos de hardware

- VRAM: no requiere GPU; con 11,2 millones de parámetros y ~22 MB de pesos, el modelo cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) con uso de memoria mínimo.
- CPU: 45 ms p50 por pase en dos hilos (según el autor), lo que permite ~22 imágenes por segundo por proceso.
- Despliegue: librería `timm` con `timm.create_model(f"hf-hub:{repo}@v2.0", pretrained=True)`; exportable a otros formatos estándar (ONNX, TorchScript) mediante herramientas de PyTorch, aunque no se documenta en la model card.
- Atención a la versión: la v1.0 requiere dos modelos y un detector facial; la v2.0 no.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Pesos | Latencia CPU p50 | AUROC | TPR@5% FPR |
|---|---|---:|---:|---:|---:|---:|
| sepia-image v1.0 | PE-Core ViT-B/16 | 93M | 186 MB | 315 ms | 0,959 | 83,6% |
| sepia-image-lite v1.0 | PE-Core ViT-S/16 | 23M | 47 MB | 96 ms | 0,938 | 77,1% |
| sienna-image v2.0 | ResNet-18 | 11M | 22 MB | 45 ms | 0,888 | 58,3% |
| sienna-image v1.0 | 2x ResNet-18 | 2x 11M | 90 MB | 45 ms* | 0,588 | 10,6% |
| Smaug | no disponible | no disponible | no disponible | no disponible | 0,902 (muestra 6.097) | 73,3% (muestra 6.097) |
| Community Forensics 384 | no disponible | no disponible | no disponible | no disponible | 0,819 (muestra 6.097) | 46,2% (muestra 6.097) |

\* Sin el detector facial que necesita la v1.0.

## Limitaciones y advertencias

- Falsos positivos: a umbral 0,5 marca como IA alrededor de una quinta parte de las imágenes reales (18,0–20,0% según el autor). En escenarios con mayoría de imágenes reales es obligatorio usar un umbral más estricto.
- Rendimiento inferior a los modelos de la propia familia: el autor recomienda usar Sepia Image o Sepia Image Lite cuando la precisión importe (AUROC 0,959/0,938 frente a 0,888).
- Rendimiento degradado en imágenes generadas por modelos actuales: en el slice Fresh el AUROC cae a 0,740 y el TPR@5% FPR a 27,8%.
- Sesgo de selección del benchmark: los datos de prueba se usaron también para elegir entre entrenamientos, lo que puede inflar las métricas.
- Calibración específica: las probabilidades asumen una mezcla equilibrada de reales e IA; no son directamente interpretables en distribuciones desequilibradas sin recalibrar.
- Dependencia de propiedades del archivo: sin normalización (recorte aleatorio, redimensionado y recompresión JPEG) las propiedades del archivo separan reales y IA con AUROC 0,994, lo que envenena la evaluación; en producción conviene controlar estas variables.
- Idiomas: no aplica (modelo visual), pero no hay información sobre sesgos demográficos ni distribución de contenido de entrenamiento más allá de las fuentes citadas.
- Licencia Apache-2.0: permite uso comercial, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/litmus-image (redirige a `cogniflex/sienna-image`)
- Versión v2.0: https://huggingface.co/cogniflex/sienna-image/tree/v2.0
- Versión v1.0: https://huggingface.co/cogniflex/sienna-image/tree/v1.0
- Sepia Image: https://huggingface.co/cogniflex/sepia-image
- Sepia Image Lite: https://huggingface.co/cogniflex/sepia-image-lite
- Benchmark: https://huggingface.co/datasets/cogniflex/sepia-image-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/cogniflex/sepia-image-train
- GitHub de Cogniflex: https://github.com/cogniflex-ai
- Modelo base: https://huggingface.co/timm/resnet18.a1_in1k
- Smaug AI Image Detector: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Community Forensics 384: https://huggingface.co/OwensLab/commfor-model-384
