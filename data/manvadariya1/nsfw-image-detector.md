# manvadariya1/nsfw-image-detector

## Resumen

NSFW Image Detector V2.1 es un clasificador de imágenes ViT-Small (patch 16, resolución 384) afinado por el usuario manvadariya1 para moderación de contenido. Recibe una imagen fija y devuelve una etiqueta binaria (SFW o NSFW) junto con una puntuación de logit. Su principal atractivo es que se distribuye en versiones cuantizadas INT8 en ONNX y GGUF que caben por debajo de 25 MB y se ejecutan íntegramente en CPU sin salida a red, lo que permite moderación offline en entornos con requisitos de privacidad o sin GPU.

El modelo parte de `timm/vit_small_patch16_384.augreg_in21k_ft_in1k`, un ViT-Small preentrenado en ImageNet-21k, y añade una cabeza de clasificación personalizada que combina la rama global CLS con evidencia de parches de los bloques 4, 8 y 12 mediante atención y top-8 pooling. El entrenamiento se realizó sobre el dataset LSPD (418.570 imágenes deduplicadas) con 1.200 pasos de refinamiento. La versión evaluada reporta un AUROC de 0,9824 (INT8) y 0,9830 (FP32) sobre 34.954 imágenes de test.

Es relevante ahora porque propone un formato GGUF propio con arquitectura `nsfwvit21` y un cargador personalizado, algo inusual para un clasificador de visión, y porque documenta de forma transparente el umbral de decisión, las métricas y las fuentes de datos de validación y test. La licencia es research-use-only, lo que restringe su uso comercial directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small, patch 16, 384×384) con cabeza de clasificación personalizada (gate aprendido sobre CLS + parches de bloques 4, 8 y 12, attention + top-8 pooling) |
| Parámetros totales | 22.033.551 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija 384×384, hasta 80 megapíxeles de imagen de origen en CLI) |
| Tipos de cuantización | INT8 (ONNX y GGUF), FP16 (GGUF), FP32 (GGUF) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | research-use-only (license: other) |
| Formato de pesos | ONNX, GGUF (arquitectura `nsfwvit21`), PyTorch tensors en GGUF FP16/FP32 |

## Arquitectura y entrenamiento

El modelo se basa en ViT-Small Patch16 a 384×384 con una rejilla de parches de 24×24. Sobre esa columna vertebral se añadió una cabeza de clasificación que fusiona la representación global CLS con evidencia local extraída de los bloques 4, 8 y 12 mediante mecanismos de atención y top-8 pooling, combinados por un gate aprendido. El preprocesado aplicado por el cargador incluye corrección de orientación EXIF, conversión a RGB, redimensionado bicúbico de fotograma completo a 384×384 y normalización por canal con media y desviación estándar de 0,5.

Los datos de entrenamiento provienen de LSPD: 418.570 imágenes deduplicadas en la partición inicial. La versión V2.1 refinó V2 con lotes repartidos de forma equilibrada entre dibujos seguros, otras imágenes seguras, ilustraciones explícitas y otro contenido NSFW. De 50.000 dibujos LSPD, 46.253 superaron la comprobación de duplicados y 26.393 recibieron además una predicción segura de Marqo, subconjunto que fue el único elegible para el refinamiento de dibujos. El entrenamiento duró 1.200 pasos y el checkpoint publicado es el paso 1.000, el primero en alcanzar el mejor recall de validación sobre un subconjunto de selección de 4.096 imágenes. No se documenta RLHF ni DPO.

## Capacidades

- Clasificación binaria de imágenes en SFW o NSFW con puntuación de logit (sigmoid aplicada).
- Detección de desnudos y contenido sexual en imágenes fijas.
- Inferencia offline en CPU mediante ONNX Runtime con la versión INT8.
- Inferencia en GPU con las versiones FP16 y FP32 (PyTorch, preferentemente CUDA).
- Carga de GGUF con un cargador propio que reconstruye el grafo ONNX y verifica su SHA-256 en el caso INT8.
- Procesado de imágenes de hasta 80 megapíxeles en la interfaz de línea de comandos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de visión).
- No es compatible con llama.cpp, Ollama ni la carga automática de Transformers para la arquitectura `nsfwvit21`.

## Casos de uso

- Moderación de contenido en plataformas de imágenes: el modelo puede integrarse como filtro previo en un pipeline de subida para marcar imágenes NSFW antes de su publicación, con inferencia en CPU y latencia baja gracias al tamaño de 24,5 MB en INT8.
- Moderación offline en entornos aislados: al no requerir red ni GPU, encaja en despliegues air-gapped o en dispositivos con requisitos estrictos de privacidad donde las imágenes no pueden salir del equipo.
- Filtrado de datasets de entrenamiento: permite limpiar corpus de imágenes antes de entrenar otros modelos, separando contenido seguro de NSFW con un umbral configurable (sigmoid ≥ 0,9831624364635271 por defecto).
- Clasificación por lotes en servidores sin GPU: la versión INT8 ONNX con ONNX Runtime en CPU permite procesar grandes volúmenes de imágenes en infraestructura convencional.
- Investigación en moderación de contenido: los formatos FP16 y FP32 sirven como referencias para estudiar calibración de umbrales y comparar el impacto de la cuantización (el AUROC cae de 0,98304 a 0,98241 entre FP32 e INT8).
- Integración en aplicaciones de escritorio o móviles: el tamaño reducido de los ficheros INT8 (24,5 MB) permite empaquetar el detector dentro de aplicaciones locales que validan imágenes antes de mostrarlas.
- Evaluación comparativa de detectores: al publicar matrices de confusión, intervalos y fuentes de test separadas, sirve como referencia para benchmarks de moderación frente a alternativas como Marqo.

## Benchmarks y rendimiento

Evaluación sobre 34.954 imágenes de test (22.688 NSFW y 12.266 SFW). La clase positiva es NSFW y el umbral de decisión es sigmoid(logit) ≥ 0,9831624364635271.

| Variante | Precision | Recall | Accuracy | AUROC | Tasa de falsos positivos |
|---|---:|---:|---:|---:|---:|
| INT8 | 97,005 % | 91,934 % | 92,922 % | 0,98241 | 5,250 % |
| FP16 | 97,229 % | 91,855 % | 93,014 % | 0,98304 | 4,843 % |
| FP32 | 97,228 % | 91,846 % | 93,008 % | 0,98304 | 4,843 % |

En el conjunto de test, la versión INT8 omitió 1.830 ejemplos NSFW y marcó 644 ejemplos seguros. De 5.475 dibujos seguros de DeepGHS, 419 fueron marcados. Como referencia del proyecto, el detector V2 INT8 anterior marcó 1.520 dibujos y Marqo marcó 680 con sus umbrales de validación previos. El umbral se seleccionó sobre 34.872 imágenes de validación con predicciones FP32, maximizando recall por encima de 88,97 % con una cota inferior de Wilson al 95 % de precisión superior a 95,37 %; la precisión y el recall de validación resultantes fueron 95,66 % y 93,26 %. Las métricas FP32 y FP16 se obtuvieron con PyTorch en GPU; las INT8 con ONNX Runtime en CPU a batch 1.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las variantes (el fichero FP32 pesa 88,1 MB y el INT8 24,5 MB).
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes FP16 y FP32; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con CUDA; la variante INT8 está pensada para CPU y no requiere GPU.
- Opciones de despliegue: ONNX Runtime en CPU (INT8 ONNX, recomendado para uso offline), cargador GGUF propio con ONNX Runtime (INT8 GGUF) o con PyTorch (FP16/FP32 GGUF). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación INT8 se realizó en CPU a batch 1.
- Dependencias de referencia: Python 3.12, gguf 0.19.0, onnx 1.19.1, torch 2.8.0, torchvision 0.23.0 y timm 1.0.22.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSFW Image Detector V2.1 (este) | 22,0 M | Imagen 384×384 | AUROC 0,9824 (INT8) / 0,9830 (FP32); accuracy 92,9 % | research-use-only | ONNX, GGUF, PyTorch |
| Marqo nsfw-image-detection-384 | no disponible | Imagen 384×384 | 680 dibujos seguros marcados en el test del proyecto (vs. 419 de este modelo) | no disponible | Hugging Face |
| NSFW Image Detector V2 INT8 (versión anterior) | no disponible | Imagen 384×384 | 1.520 dibujos seguros marcados en el test del proyecto | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni licencia de las alternativas en la información proporcionada; la comparación se limita a las mediciones del propio proyecto sobre el conjunto de test.

## Limitaciones y advertencias

- Licencia research-use-only: no se permite uso comercial directo sin revisar los términos de atribución enlazados en la model card.
- El umbral de decisión está fijado en sigmoid(logit) ≥ 0,9831624364635271 y la puntuación no está calibrada; un score de 0,98 queda por debajo del umbral.
- La precisión depende de la prevalencia del contenido NSFW en el conjunto evaluado.
- El conjunto de test influyó en desarrollos anteriores del proyecto, por lo que se necesita un benchmark independiente y revisado para establecer generalización.
- El filtro de refinamiento de dibujos solo admitió ejemplos en los que Marqo coincidía como seguro, lo que puede favorecer casos que Marqo ya maneja bien.
- La tasa de falsos positivos en dibujos seguros es notable: 419 de 5.475 dibujos seguros de DeepGHS fueron marcados como NSFW.
- La arquitectura GGUF `nsfwvit21` es personalizada: no funciona con llama.cpp, Ollama ni la carga automática de Transformers; requiere el cargador incluido.
- El modelo es un clasificador de visión sin capacidades lingüísticas, de razonamiento ni de tool calling.
- No se documentan sesgos específicos más allá de los derivados del dataset LSPD y de las fuentes de validación y test.

## Enlaces

- Hugging Face: https://huggingface.co/manvadariya1/nsfw-image-detector
- Modelo base: https://huggingface.co/timm/vit_small_patch16_384.augreg_in21k_ft_in1k
- Alternativa Marqo: https://huggingface.co/Marqo/nsfw-image-detection-384
- Licencia y atribución: https://huggingface.co/manvadariya1/nsfw-image-detector#research-use-and-attribution
