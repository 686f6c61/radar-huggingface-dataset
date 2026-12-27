# finetunes/dinov2_s-seed_15-cifar10

## Resumen

`finetunes/dinov2_s-seed_15-cifar10` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo (*full fine-tune*) de `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica la organización `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (*predictive multiplicity*).

El modelo tiene 22.064.266 parámetros en total (backbone ViT-small de DINOv2 más una nueva cabeza de clasificación lineal) y un tamaño de repositorio de 0,1 GB. Se distribuye en formato `safetensors` bajo licencia Apache 2.0 y es compatible con la librería `transformers` y con el pipeline `image-classification`.

Su relevancia es doble: por un lado, alcanza un 98,63 % de precisión y macro F1 en el *split* de test de CIFAR-10 con un entrenamiento de apenas 3,2 minutos en una GPU de consumo; por otro, la publicación de logits (`eval_logits.npy`) y de embeddings de la penúltima capa (`eval_embeddings.npy`) junto con la trazabilidad completa de semillas, versiones y hardware lo convierte en un artefacto útil para investigación en reproducibilidad y variabilidad entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-small) de DINOv2 con cabeza de clasificación lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones en la model card) |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tipo ViT-small preentrenado con DINOv2 (`facebook/dinov2-small`, revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`). Durante el fine-tuning se conserva todo el backbone y se añade una nueva cabeza de clasificación lineal para las 10 clases de CIFAR-10. La entrada se procesa a 224 px: en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y *flip* horizontal; en evaluación, redimensionado a 256 px y recorte central.

El entrenamiento se realizó sobre el *split* `train` de `uoft-cs/cifar10` (revisión `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó en `test`. Hiperparámetros: 3 épocas, batch 64, AdamW con lr 2e-05, *weight decay* 0,05 (no aplicado a sesgos ni capas de normalización), *warmup* del 10 % seguido de *cosine decay*, recorte de gradiente 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

Un detalle técnico relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), que se carga por defecto si el paquete `kernels` está instalado. Su *forward pass* coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados idénticos bit a bit a la usada en esta ejecución. Los algoritmos deterministas estaban activados, y solo se espera igualdad bit a bit en la misma GPU y el mismo *stack* de software. La semilla de fine-tuning empleada es 15 (inicialización de la cabeza, aumento de datos, *dropout* y orden de los datos), con *commit* del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Extracción de representaciones: al ser un backbone DINOv2, las características internas pueden reutilizarse para tareas de visión como recuperación, agrupamiento o *transfer learning*, aunque no se documentan métricas para ello.
- Compatible con el pipeline `image-classification` de `transformers`.
- Publica logits por ejemplo de test (`eval_logits.npy`) y la entrada de la última capa lineal en float16 (`eval_embeddings.npy`) en el orden del *dataset*, lo que permite análisis de calibración, incertidumbre y multiplicidad predictiva.
- No dispone de generación de texto, razonamiento, código, matemáticas, *tool calling*, capacidades de agente, multilingüismo ni modo de razonamiento.

## Casos de uso

- Investigación en multiplicidad predictiva y reproducibilidad: la serie de 20 semillas con idéntico backbone, datos e hiperparámetros permite comparar predicciones y logits entre ejecuciones y medir el desacuerdo entre modelos igual de válidos.
- Prototipado rápido de clasificadores de imagen de bajo coste: con 3,2 minutos de entrenamiento en una GPU de consumo y 22 M de parámetros, sirve como línea base para conjuntos de datos de 10 clases antes de invertir en modelos mayores.
- Referencia académica para CIFAR-10: el 98,63 % de precisión en test con un fine-tune completo de DINOv2-small constituye un punto de comparación documentado y trazable.
- Integración en un servicio de clasificación de imágenes de baja latencia: el tamaño del repositorio (0,1 GB) y el formato safetensors permiten cargarlo con `transformers` en una CPU o en una GPU modesta sin cuantización adicional.
- Análisis de incertidumbre y calibración: los logits por ejemplo permiten ajustar temperatura, calcular entropía predictiva o detectar entradas fuera de distribución en las 10 clases de CIFAR.
- Extracción de *embeddings* para búsqueda o agrupamiento: la salida de la penúltima capa en float16 se puede usar como representación densa de imágenes de 224 px.
- Auditoría de pipelines de entrenamiento reproducible: el repositorio incluye código de entrenamiento, configuración y `uv.lock` en `training/`, además de las versiones exactas de `accelerate`, `datasets`, `huggingface-hub`, `numpy`, `scikit-learn`, `torch` y `transformers`.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, sin verificación independiente (*verified*: false):

| Conjunto | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9863 | No |
| uoft-cs/cifar10 | test | Macro F1 | 0,9863 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Parámetros totales: 22.064.266; en pesos fp32 esto equivale a unos 88 MB, y a unos 44 MB en fp16 o bf16, coherente con el tamaño de repositorio de 0,1 GB.
- VRAM estimada para inferencia: ligeramente por encima de los pesos (del orden de 100-200 MB en fp32 o bf16, más el *overhead* de activaciones de ViT-small a 224 px), cifra orientativa no publicada por el autor.
- Entrenamiento observado: 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y bf16. Cabe sin problema en GPU de consumo de 16 GB o incluso menos.
- GPU recomendadas: cualquier GPU moderna de consumo, como la RTX 5070 Ti utilizada por el autor; no se documentan pruebas en A100 u H100.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el modelo es compatible con *endpoints* de Hugging Face (etiqueta `endpoints_compatible`). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/dinov2_s-seed_15-cifar10 | 22,06 M | Imagen 224x224 px | 98,63 % acc, 98,63 % macro F1 (no verificado) | Apache 2.0 | Hugging Face, `transformers` |
| facebook/dinov2-small | ~22 M | Imagen 224x224 px | No disponible (modelo base preentrenado, no específico de CIFAR-10) | Apache 2.0 | Hugging Face, `transformers` |
| Otras ejecuciones de la misma serie (`seed 0-19`) | 22,06 M | Imagen 224x224 px | Métricas individuales no disponibles en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros clasificadores de CIFAR-10 comparables en la información proporcionada. La comparación con `facebook/dinov2-small` no es estrictamente equivalente, ya que el modelo base no incluye cabeza de clasificación de 10 clases ni fue entrenado sobre CIFAR-10.

## Limitaciones y advertencias

- Sesgos: no se documenta ningún análisis de sesgos ni de rendimiento por clase o por subgrupo; el macro F1 agregado (0,9863) no permite descartar diferencias entre clases.
- Riesgo de alucinación: no aplica en sentido generativo, pero el clasificador puede asignar con confianza alta una de las 10 clases a imágenes fuera de la distribución CIFAR-10; no se documenta calibración.
- Dominio limitado: el modelo está especializado en las 10 clases de CIFAR-10, con imágenes pequeñas y de baja resolución reescaladas a 224 px; su uso en otras tareas de visión requiere reentrenamiento o reutilización del backbone.
- Idioma: no hay componente textual; los idiomas no son aplicables.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y con las cláusulas de patentes estándar; el modelo base `facebook/dinov2-small` también es Apache 2.0.
- Métricas no verificadas: `verified` es `false` en el `model-index`; los valores de precisión y macro F1 son declaraciones del autor.
- Reproducibilidad condicionada: la igualdad bit a bit solo es de esperar en el mismo modelo de GPU y con el mismo *stack* de software; el kernel GELU del Hub puede introducir diferencias de gradiente de hasta ~1e-6 en float32 y variaciones en los resultados si se desactiva con `USE_HUB_KERNELS=0`.
- Formato exclusivo: solo se distribuyen pesos en `safetensors` para `transformers`; no hay versiones cuantizadas ni formatos alternativos.
- Poca tracción: 0 descargas y 0 *likes* en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_15-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activación del Hub: https://huggingface.co/kernels-community/activation
