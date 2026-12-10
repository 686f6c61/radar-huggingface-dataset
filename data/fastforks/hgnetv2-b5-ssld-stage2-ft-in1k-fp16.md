# fastforks/hgnetv2-b5-ssld-stage2-ft-in1k-fp16

## Resumen

hgnetv2-b5-ssld-stage2-ft-in1k-fp16 es una conversión optimizada del checkpoint `timm/hgnetv2_b5.ssld_stage2_ft_in1k`, un clasificador de imágenes basado en la arquitectura HGNetV2 (High-Performance GPU Network v2) preentrenado con el método SSLD (Self-Supervised Learning Distillation) y ajustado en ImageNet-1k. El modelo original es mantenido por el equipo de `timm` (PyTorch Image Models) y deriva de la familia de arquitecturas desarrollada por PaddlePaddle para su suite PaddleClas. Esta versión concreta ha sido publicada por `fastforks`, un proyecto de herramientas de conversión y despliegue de pesos.

El cambio principal respecto al checkpoint original es doble: por un lado, se han plegado (fold) 130 capas BatchNorm dentro de las convoluciones o capas lineales inmediatamente anteriores, eliminando esas capas del grafo; por otro, se ha convertido el modelo de float32 a float16 manteniendo en float32 aquellos tensores sensibles (estadísticas de normalización, embeddings, tensores de dimensión 0 o 1 y matrices que float16 alteraría de forma significativa). El resultado es un archivo de 79,2 MB frente a los 158,7 MB del original, es decir, aproximadamente la mitad del tamaño.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un avance en capacidades, sino de un artefacto de despliegue que busca reducir el uso de memoria y el coste de inferencia en GPU manteniendo la salida idéntica al original. Es útil para quienes integran clasificación de imágenes en producción con restricciones de VRAM o latencia y quieren evitar el coste de plegar BatchNorm y castear a float16 en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (red convolucional, familia PaddleClas/timm) |
| Parametros totales | no disponible (el repo pesa 0,1 GB; el archivo safetensors, 79,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | float16 (con 132 de 263 tensores en float16 y el resto en float32); no se ofrecen otras variantes en este repo |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo `hgnetv2-b5-ssld-stage2-ft-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un HGNetV2 en su variante B5, una red convolucional diseñada para clasificación de imágenes de alto rendimiento en GPU. El sufijo `ssld_stage2_ft_in1k` indica que el checkpoint pasó por el pipeline de destilación autosupervisada SSLD (Self-Supervised Learning Distillation) de PaddleClas y posteriormente fue ajustado fino (fine-tuning) sobre ImageNet-1k. No se dispone en la información proporcionada del número exacto de parámetros, del número de tokens de entrenamiento (no aplica, es visión) ni de la composición detallada del dataset más allá de ImageNet-1k para el ajuste final.

La innovación técnica de esta versión concreta no está en el entrenamiento, sino en la conversión. Se plegaron 130 capas BatchNorm en float32 mediante la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y sus tensores se eliminaron del archivo (quedan listados en los metadatos `fastforks_folded_bn`). Después se aplicó un casteo selectivo a float16: 132 de 263 tensores flotantes pasaron a float16, mientras que las estadísticas de normalización, embeddings de posición/token, tensores de dimensión 0 o 1 y matrices con riesgo de desbordamiento (|x| > 65504) o error relativo > 1e-3 se mantuvieron en float32. La conversión es determinista y está verificada: la salida es idéntica a la del original en modo portable y kernels, con errores medios/máximos de logits de 0,001353/0,006633 (portable) y 0,001462/0,006859 (kernels), dentro de los límites de la golden test (0,008/0,033).

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1.000 clases) con la cabeza de clasificación del checkpoint original.
- Extracción de características visuales a partir de las activaciones intermedias de la red convolucional.
- Inferencia en float16 sobre CUDA con salida byte-idéntica al modelo float32 original (verificado).
- Carga directa como safetensors estándar mediante `load_state_dict`, con casteo automático de los tensores float16 al dtype del modelo.
- Integración con el runner de fastforks en modo portable y kernels (incluye copias de kernels repackeadas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión y clasificación.

## Casos de uso

- Clasificación de imágenes en producción con restricciones de VRAM: al ocupar 79,2 MB en float16, el modelo cabe holgadamente en GPUs de consumo y permite desplegar varios clasificadores en paralelo en una sola tarjeta, algo inviable con el checkpoint float32 de 158,7 MB en entornos muy ajustados.
- Etiquetado automático de datasets de imágenes: se puede usar como primer filtro para preetiquetar grandes volúmenes de imágenes con las 1.000 clases de ImageNet antes de una revisión humana, reduciendo el coste de anotación.
- Moderación de contenido visual por categoría: clasificación rápida de imágenes subidas por usuarios para detectar categorías prohibidas o fuera de política, aprovechando la latencia baja del modelo en float16.
- Extracción de embeddings para búsqueda visual: usar las activaciones de las capas finales como representación vectorial para indexar y recuperar imágenes similares en un motor de búsqueda interno.
- Preprocesamiento en pipelines de visión por computador: servir como backbone congelado para tareas downstream (detección, segmentación) cuando se necesita un extractor de características ligero y con licencia permisiva.
- Prototipado e investigación en entornos con GPU modesta: al reducir a la mitad el peso en memoria, permite experimentar con fine-tuning o evaluación en tarjetas de gama media sin renunciar a la fidelidad numérica del original.
- Despliegue en dispositivos edge con CUDA: el tamaño reducido y la compatibilidad con float16 lo hacen adecuado para inferencia en Jetson u otras plataformas embebidas con soporte CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de verificación de la conversión (error de logits frente al original), no métricas de precisión sobre ImageNet-1k ni comparativas con otros modelos.

| Modo | Error medio / máximo de logits (este archivo) | Error medio / máximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,001353 / 0,006633 (límite 0,008 / 0,033) | 0,001353 / 0,006633 | idéntica | PASS |
| kernels | 0,001462 / 0,006859 (límite 0,008 / 0,033) | 0,001462 / 0,006859 | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (el archivo pesa 79,2 MB; con activaciones y overhead de runtime, el consumo típico se mantiene en el rango de cientos de MB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y float16; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en cualquier tarjeta NVIDIA moderna (RTX 3060 en adelante) e incluso en GPUs de gama baja con suficiente memoria.
- Opciones de despliegue: el runner de fastforks (modos portable y kernels); como safetensors estándar se puede cargar con PyTorch/timm tras sustituir las BatchNorm plegadas por `torch.nn.Identity()`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2-b5-ssld-stage2-ft-in1k-fp16 (este) | HGNetV2-B5, float16 con BN plegadas | no disponible (archivo 79,2 MB) | no aplica | Apache-2.0 | Hugging Face (fastforks) |
| timm/hgnetv2_b5.ssld_stage2_ft_in1k | HGNetV2-B5, float32 | no disponible (archivo 158,7 MB) | no aplica | Apache-2.0 | Hugging Face (timm) |
| Otras variantes HGNetV2 de timm (p. ej. b2) | HGNetV2, float32 | no disponible | no aplica | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de rendimiento (accuracy en ImageNet-1k) ni de parámetros totales en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes, no un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoría.
- La conversión a float16 y el plegado de BatchNorm son cambios estructurales: sin fastforks, es obligatorio reemplazar cada BatchNorm listada en `fastforks_folded_bn` por `torch.nn.Identity()` antes de `load_state_dict`; una BatchNorm inicializada por defecto no es la identidad (divide por sqrt(1 + eps)) y produciría salidas incorrectas.
- El modelo está limitado a las 1.000 clases de ImageNet-1k; no cubre categorías fuera de ese vocabulario sin reentrenamiento de la cabeza.
- Riesgo de sesgos y alucinación: los sesgos del dataset ImageNet-1k (desequilibrios de clase, representación geográfica y cultural) se heredan del checkpoint original; no hay evaluación de sesgos en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo original permanecen con sus autores; la conversión float16 es de los mantenedores de fastforks, que no están afiliados a los autores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente más allá de la verificación del propio autor.
- No se documentan limitaciones de idioma porque el modelo no procesa texto; la fila de idiomas queda como no disponible por no aplicar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fastforks/hgnetv2-b5-ssld-stage2-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/hgnetv2_b5.ssld_stage2_ft_in1k/tree/1321384995445be1032080fb612996dcf7c5fc81
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Herramienta de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Licencia upstream (PaddleClas): https://github.com/PaddlePaddle/PaddleClas/blob/HEAD/LICENSE
- Evidencia de licencia en timm: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
