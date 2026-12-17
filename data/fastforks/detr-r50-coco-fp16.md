# fastforks/detr-r50-coco-fp16

## Resumen

`fastforks/detr-r50-coco-fp16` es una conversión del checkpoint original de DETR (Detection Transformer) con backbone ResNet-50, publicado por Facebook Research, realizada por el proyecto FastForks. No es un modelo nuevo: es una optimización de inferencia que pliega 53 capas BatchNorm y mantiene las cabezas de cajas y clases en FP32, sin reentrenamiento alguno. El resultado es un archivo de pesos en FP16 de 83,68 MB frente a los 166,62 MB del original.

DETR es un detector de objetos end-to-end que combina un backbone convolucional ResNet-50 con un encoder-decoder Transformer y un mecanismo de object queries que predice conjuntos de detecciones sin necesidad de anchors ni NMS. El modelo fue entrenado sobre COCO y se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha es acotada: se trata de un artefacto de inferencia para el runtime FastForks, con validación bit a bit frente al FP16 original en una RTX 5060 Ti, pero sin model card descriptiva de capacidades, sin benchmarks publicados y sin pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR: backbone ResNet-50 + encoder-decoder Transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (con cabezas de cajas y clases en FP32); el original en FP32 esta disponible por separado |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin interfaz de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (archivo `detr-r50-coco-fp16.safetensors`, 83,68 MB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al DETR original: un backbone ResNet-50 extrae caracteristicas de la imagen, un encoder Transformer las procesa con self-attention global y un decoder Transformer con object queries aprende a predecir un conjunto fijo de detecciones (clase y caja) de forma end-to-end. El entrenamiento original se realizo sobre COCO; esta conversión no incluye reentrenamiento ni ajuste fino.

La innovación técnica de esta versión es exclusivamente de despliegue: se pliegan 53 capas BatchNorm en las convoluciones previas, se mantienen las cabezas `bbox_embed` y `class_embed` en FP32 para preservar precisión numérica y se empaquetan las proyecciones query, key y value. El autor documenta que, tras separar las proyecciones empaquetadas, los 530 tensores originales coinciden con los tensores convertidos por el publicador (Meta/Transformers) en forma, dtype y SHA-256. La validación en RTX 5060 Ti reporta coincidencia bit a bit con la ejecución FP16 original en los modos `portable` (300 tensores, 1 llamada de referencia) y `kernels` (301 tensores, 2 llamadas de referencia).

## Capacidades

- Detección de objetos end-to-end sobre imágenes (clases y cajas del conjunto COCO).
- Predicción de conjuntos de detecciones sin anchors ni post-procesado NMS.
- Inferencia en FP16 con cabezas de regresión y clasificación en FP32.
- Requiere un loader de FastForks que lea los metadatos de plegado; no es un checkpoint estándar de `transformers`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Detección de objetos en pipelines de visión por computador: el modelo devuelve cajas y clases COCO directamente, lo que permite integrarlo en tareas de conteo, localización y filtrado de imágenes sin NMS adicional.
- Prototipado de sistemas de vigilancia o análisis de escenas: al ser un detector end-to-end con 83,68 MB en FP16, cabe en GPUs de gama media y permite iterar rápidamente sobre umbrales de confianza y clases objetivo.
- Preprocesado para modelos multimodal: usar las detecciones como regiones de interés antes de pasar recortes a un modelo de captioning o VQA.
- Automatización de inventario o control de calidad industrial: detección de categorías COCO (personas, vehículos, objetos comunes) en imágenes de cámara fija con latencia baja en FP16.
- Evaluación comparativa de runtimes: el artefacto sirve como caso de prueba reproducible (SHA-256 documentado) para validar loaders FP16 y kernels CUDA frente al checkpoint original.
- Investigación sobre eficiencia de inferencia: permite medir el ahorro de memoria (166,62 MB a 83,68 MB) y verificar equivalencia numérica bit a bit en hardware consumer como la RTX 5060 Ti.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la validación de equivalencia bit a bit frente al FP16 original en RTX 5060 Ti, sin valores de mAP ni latencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 83,68 MB en FP16, por lo que el consumo de VRAM vendrá dominado por activaciones y el runtime.
- GPU recomendadas: no disponible; el autor valida en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, al menos en RTX 5060 Ti según la validación publicada.
- Opciones de despliegue: runtime FastForks con loader que lea los metadatos de plegado; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias de reproducción: PyTorch 2.14.1+cu130, kernels CUDA y las herramientas fijadas de FastForks (commit `0432b01e2f2acfe6705d1c9f8a892da156bfe70f`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/detr-r50-coco-fp16 | no disponible | no disponible | validación bit a bit frente a FP16 original; sin mAP publicado | Apache-2.0 | Hugging Face, runtime FastForks |
| facebook/detr-resnet-50 (Transformers) | no disponible | no disponible | checkpoint de referencia del publicador | Apache-2.0 | Hugging Face, librería Transformers |
| DETR original (Facebook Research, `.pth`) | no disponible | no disponible | checkpoint FP32 de referencia | Apache-2.0 | dl.fbaipublicfiles.com |

## Limitaciones y advertencias

- No es un modelo nuevo ni reentrenado: hereda sesgos y limitaciones del DETR original entrenado en COCO.
- Riesgo de alucinación en el sentido de detecciones falsas o clases confundidas, propio de cualquier detector; no hay métricas publicadas para cuantificarlo.
- El archivo requiere un loader de FastForks que interprete los metadatos de plegado; no es cargable directamente con `transformers` sin conversión.
- Las cabezas `bbox_embed` y `class_embed` se mantienen en FP32 de forma deliberada; mezclar precisiones debe respetarse para reproducir la validación.
- Para precisión completa debe usarse el archivo original FP32.
- No se declaran idiomas ni pipeline en Hugging Face; el repo tiene 0 descargas y 0 likes, sin señales de adopción.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución indicada en el archivo NOTICE.
- No hay información sobre latencia, throughput ni consumo de VRAM en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/detr-r50-coco-fp16
- Checkpoint original DETR: https://dl.fbaipublicfiles.com/detr/detr-r50-e632da11.pth
- Repositorio DETR de Facebook Research: https://github.com/facebookresearch/detr/blob/29901c51d7fe8712168b8d0d64351170bc0f83e0/README.md#license
- Versión Transformers de Meta: https://huggingface.co/facebook/detr-resnet-50/raw/1d5f47bd3bdd2c4bbfa585418ffe6da5028b4c0b/README.md
- Herramientas FastForks: https://github.com/kleinicke/fastforks/tree/0432b01e2f2acfe6705d1c9f8a892da156bfe70f/tools
