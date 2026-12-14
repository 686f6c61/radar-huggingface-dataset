# ExclusiveMoviesOfficial/vit-base-patch16-224

## Resumen

El modelo `ExclusiveMoviesOfficial/vit-base-patch16-224` es una implementación del Vision Transformer (ViT) base con parches de 16x16 y resolución de entrada de 224x224, publicado en Hugging Face por el usuario ExclusiveMoviesOfficial. Se trata de la arquitectura ViT-B/16 original descrita en el paper "An Image is Worth 16x16 Words" (arXiv:2010.11929) y preentrenada sobre ImageNet-21k y afinada sobre ImageNet-1k, tal como indica la model card asociada.

El modelo resuelve tareas de clasificación de imágenes (image-classification) y se distribuye con pesos en formato PyTorch, TensorFlow, JAX y safetensors. Cuenta con aproximadamente 86,5 millones de parámetros, lo que lo sitúa en la gama media de los transformers de visión y lo hace viable en GPUs de consumo para inferencia.

Su relevancia actual es limitada: se trata de una repetición de un checkpoint ampliamente disponible (google/vit-base-patch16-224) con muy poca tracción en el Hub (42 descargas, 0 likes) y con acceso restringido (gated). Resulta útil como referencia canónica de la arquitectura ViT-B/16 o para reproducir experimentos, pero no aporta mejoras técnicas respecto al original de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer encoder con parches 16x16 |
| Parámetros totales | 86.567.656 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 px, 196 parches + token CLS) |
| Tipos de cuantización | no disponible (pesos en fp32; admite cuantización estándar a int8/fp16 vía herramientas externas) |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin), TensorFlow, JAX |

## Arquitectura y entrenamiento

ViT-B/16 es un transformer encoder puro aplicado a visión: la imagen de 224x224 se divide en 196 parches de 16x16 píxeles, cada uno proyectado linealmente a un embedding de dimensión 768, al que se añade un token CLS y embeddings posicionales aprendidos. El encoder consta de 12 capas con 12 cabezas de atención (dimensión de 768, MLP de 3072), y la clasificación se realiza mediante una cabeza lineal sobre el token CLS. No hay convoluciones ni sesgos inductivos locales más allá del parcheo.

El preentrenamiento sigue el esquema original del paper: preentrenamiento supervisado sobre ImageNet-21k (14 millones de imágenes, ~21.000 clases) y posterior fine-tuning sobre ImageNet-1k (1,3 millones de imágenes, 1.000 clases) a resolución 224x224. Los tags del repositorio referencian los datasets `imagenet-1k` e `imagenet-21k` y los papers arXiv:2010.11929 (ViT) y arXiv:2006.03677 (augreg, relacionado con el entrenamiento con aumento de datos y regularización). No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineación (no aplicables en clasificación de imágenes).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de features visuales (representaciones del token CLS o de parches) para tareas downstream como detección, segmentación o recuperación.
- Fine-tuning sobre datasets de clasificación personalizados.
- Inferencia en PyTorch, TensorFlow y JAX gracias a la disponibilidad multi-framework de los pesos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Clasificación de imágenes en producción: desplegar el modelo como clasificador de 1.000 categorías con una capa lineal final, útil para etiquetado automático de catálogos o moderación de contenido visual básica.
- Extracción de embeddings visuales: usar la salida del token CLS como vector de 768 dimensiones para búsqueda por similitud, clustering o sistemas de recomendación visual.
- Fine-tuning sobre dominios específicos: reentrenar la cabeza de clasificación (o el modelo completo) sobre datasets médicos, industriales o de satélite cuando se dispone de pocos datos y se parte de features preentrenadas en ImageNet-21k.
- Baseline en investigación: servir como referencia canónica de ViT-B/16 para comparar nuevas arquitecturas de visión en papers y experimentos.
- Control de calidad industrial: clasificación de defectos en líneas de fabricación mediante fine-tuning sobre imágenes de producto.
- Preprocesado en pipelines multimodales: generar descripciones de clase o features visuales que alimenten un modelo de lenguaje en un sistema VLM casero.
- Docencia y prototipado: ejemplo didáctico de transformer aplicado a visión por su tamaño manejable y su disponibilidad multi-framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no incluye métricas de exactitud top-1/top-5 sobre ImageNet-1k ni sobre otros datasets. Como referencia externa, el checkpoint original google/vit-base-patch16-224 reporta 77,9% de exactitud top-1 en ImageNet-1k, pero este dato corresponde al modelo de Google y no se puede atribuir a este repositorio sin verificación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~350 MB de pesos (86,5 M de parámetros × 4 bytes) más activaciones; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada en fp16: ~175 MB de pesos; cuantizado a int8, ~90 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers (PyTorch/TF/JAX), Optimum, ONNX Runtime, TorchScript, TensorRT, y servicios gestionados de Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; en una RTX 4090 se espera un throughput de varios cientos de imágenes por segundo con lotes moderados, pero no se ha verificado para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ExclusiveMoviesOfficial/vit-base-patch16-224 | 86,5 M | 224x224 px | apache-2.0 | Gated en HF |
| google/vit-base-patch16-224 | 86,5 M | 224x224 px | apache-2.0 | Abierto en HF |
| google/vit-base-patch16-224-in21k | 86,5 M | 224x224 px | apache-2.0 | Abierto en HF |
| facebook/deit-base-patch16-224 | 86,5 M | 224x224 px | apache-2.0 | Abierto en HF |
| openai/clip-vit-base-patch16 | ~150 M (visión+texto) | 224x224 px | MIT | Abierto en HF |

La comparativa se limita a parámetros, entrada y licencia porque no hay datos de rendimiento publicados para este checkpoint concreto. Frente a las alternativas, la única diferencia relevante es el acceso restringido y la menor tracción comunitaria.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que complica la automatización de pipelines.
- Repositorio con muy poca validación comunitaria (42 descargas, 0 likes): no hay garantía de que los pesos coincidan con el checkpoint original de Google ni de que el fine-tuning se haya reproducido correctamente.
- Sesgos heredados de ImageNet: el modelo refleja los sesgos de clase, geográficos y culturales del dataset de entrenamiento.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitación de resolución: la entrada está fijada a 224x224 px; imágenes de mayor resolución requieren redimensionado y pueden perder detalle.
- No procesa texto ni audio; no es un modelo multimodal generativo.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar que los pesos derivados de ImageNet-21k/1k cumplan las condiciones de uso de dichos datasets en el contexto de producción.
- Al ser una réplica de un modelo ampliamente disponible, no aporta ventajas técnicas frente a google/vit-base-patch16-224, que además es de acceso abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224
- Paper ViT (arXiv:2010.11929): https://arxiv.org/abs/2010.11929
- Paper AugReg (arXiv:2006.03677): https://arxiv.org/abs/2006.03677
- Checkpoint original de Google: https://huggingface.co/google/vit-base-patch16-224
- Checkpoint preentrenado en ImageNet-21k: https://huggingface.co/google/vit-base-patch16-224-in21k
- Documentación de Transformers para ViT: https://huggingface.co/docs/transformers/model_doc/vit
