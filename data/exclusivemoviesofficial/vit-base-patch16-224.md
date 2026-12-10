# ExclusiveMoviesOfficial/vit-base-patch16-224

## Resumen

El modelo `ExclusiveMoviesOfficial/vit-base-patch16-224` es una republicacion de los pesos de `google/vit-base-patch16-224`, el Vision Transformer base de Google presentado en el articulo "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale" (Dosovitskiy et al., 2020). Se trata de un encoder transformer tipo BERT adaptado a vision: la imagen se divide en parches de 16x16 pixeles que se embeben linealmente como tokens, se anade un token [CLS] y embeddings posicionales absolutos, y el conjunto pasa por una pila de capas de atencion. El modelo esta preentrenado de forma supervisada en ImageNet-21k (14 millones de imagenes, 21.843 clases) y afinado en ImageNet-1k (1 millon de imagenes, 1.000 clases) a resolucion 224x224.

La relevancia de esta ficha es doble. Por un lado, documenta el clasico ViT-Base/16, un estandar de facto para clasificacion de imagenes y extraccion de caracteristicas visuales, con 86,5 millones de parametros y un peso de repositorio de 1,4 GB. Por otro, advierte de que esta copia concreta no ha sido entrenada, afinada ni evaluada por su publicador (EXCLUSIVE MOVIES LTD.): segun la propia model card, los ficheros de pesos son byte a byte identicos a los del repositorio original de Google, verificados por sha256. Es decir, el valor tecnico reside en el modelo original; este repositorio es un espejo.

El modelo resuelve el problema de clasificacion de imagenes en 1.000 categorias y sirve como extractor de caracteristicas visuales para tareas downstream (deteccion, segmentacion, retrieval, clasificacion custom). No es un modelo generativo ni multimodal: no produce texto, no razona y no soporta tool calling. Su contexto es visual (una imagen por inferencia) y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), encoder transformer tipo BERT con parches de 16x16 |
| Parametros totales | 86.567.656 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (una imagen de 224x224 por inferencia; 196 parches + token [CLS]) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en fp32; compatible con cuantizacion post-entrenamiento via PyTorch, pero no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin), TensorFlow y JAX/Flax |

## Arquitectura y entrenamiento

El modelo es un transformer encoder puro (sin decoder) con 12 capas, 12 cabezas de atencion y dimension oculta 768, el tamano "base" de la familia ViT. La imagen de entrada de 224x224 se divide en 196 parches de 16x16 que se proyectan linealmente a 768 dimensiones; se antepone un token [CLS] y se suman embeddings posicionales absolutos aprendidos. La clasificacion se realiza con una cabeza lineal sobre el estado final del token [CLS]. El preentrenamiento fue supervisado (no autosupervisado como en BERT) sobre ImageNet-21k, con batch size 4096, warmup de 10.000 pasos, gradient clipping con norma global 1 y resolucion 224, sobre TPUv3 (8 nucleos). Posteriormente se afino en ImageNet-1k. Los pesos de este repositorio fueron convertidos originalmente de JAX a PyTorch por Ross Wightman (timm) y luego replicados por Hugging Face y, finalmente, por EXCLUSIVE MOVIES LTD. sin modificacion alguna.

No hay innovaciones tecnicas adicionales en esta copia: no hay RLHF, DPO, decodificacion especulativa, atencion lineal ni modo thinking. Es el ViT original de 2020. La unica particularidad del repositorio es la verificacion de procedencia: la model card declara que 6 ficheros comparados por sha256 y los LFS object ids de los shards de pesos coinciden con el repositorio fuente en la revision `3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet (etiquetas en ingles).
- Extraccion de caracteristicas visuales: el estado del token [CLS] (768 dimensiones) sirve como embedding global de imagen para tareas downstream.
- Fine-tuning con cabeza lineal sobre el encoder congelado o completo para clasificacion custom.
- Procesamiento de una imagen por inferencia a resolucion 224x224; sin soporte nativo de video, audio ni texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en sentido estricto: las etiquetas de salida son terminos de ImageNet en ingles.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad especial mas alla de la clasificacion.

## Casos de uso

- Clasificacion automatica de imagenes en produccion: dado un pipeline de imagenes (por ejemplo, fotos de producto), el modelo devuelve la clase ImageNet mas probable y su distribucion de logits, util para enrutado o filtrado previo. Es adecuado por su tamano contenido (86,5 M de parametros) y su licencia permisiva.
- Extraccion de embeddings para busqueda visual: usar el estado [CLS] como vector de 768 dimensiones para indexar imagenes en una base vectorial y hacer retrieval por similitud coseno. El modelo es un backbone clasico para este fin.
- Fine-tuning para clasificacion de dominios especificos: con un dataset etiquetado pequeno, se anade una capa lineal sobre el token [CLS] y se afina el encoder; el preentrenamiento en ImageNet-21k reduce la necesidad de datos.
- Moderacion de contenido visual: clasificar imagenes en categorias predefinidas (por ejemplo, mediante fine-tuning sobre clases propias) para detectar contenido no deseado en plataformas.
- Control de calidad industrial: clasificacion de defectos en imagenes de fabricacion tras un fine-tuning con pocas muestras por clase, aprovechando la representacion preentrenada.
- Baseline academico y comparacion de arquitecturas: usar el ViT-Base/16 como referencia estandar en experimentos de vision, ya que sus pesos son reproducibles y su procedencia esta verificada por hash.
- Preprocesado en pipelines de datos: etiquetado automatico masivo de imagenes no anotadas para generar datasets de entrenamiento iniciales (weak labeling).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 2 y 5 del articulo original (arXiv:2010.11929) para los resultados de evaluacion, pero no incluye cifras concretas en el texto proporcionado. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 350 MB solo para pesos (86,5 M de parametros x 4 bytes), mas activaciones; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- VRAM estimada en fp16: aproximadamente 175 MB para pesos; cuantizacion a int8 no documentada por el autor pero tecnicamente viable.
- GPU recomendadas: cualquier GPU moderna; para throughput alto, A100, H100 o L4. Para desarrollo, RTX 4090, RTX 3090, RTX 3060 o incluso CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: PyTorch con Transformers (`ViTForImageClassification`), TensorFlow, JAX/Flax, ONNX Runtime, TorchScript. No hay soporte nativo documentado en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del batch. Para un modelo de este tamano, la inferencia por imagen suele ser del orden de milisegundos en GPU moderna, pero no se aporta cifra verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/vit-base-patch16-224 (esta copia) | 86,5 M | 224x224, 196 parches | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 (original) | 86,5 M | 224x224, 196 parches | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face |
| google/vit-large-patch16-224 | no disponible en la informacion | 224x224 | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face |
| ResNet-50 (referencia CNN clasica) | no disponible en la informacion | 224x224 | Clasificacion ImageNet-1k | no disponible en la informacion | Amplia |

La comparativa se limita a senalar que esta copia es funcionalmente identica al original de Google, con la salvedad de que el publicador no ofrece garantias propias ni evaluacion independiente. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Esta copia no ha sido entrenada, afinada, evaluada ni modificada por EXCLUSIVE MOVIES LTD.; las afirmaciones de entrenamiento y benchmark son de los autores originales y deben verificarse en el repositorio fuente.
- Sesgos conocidos: hereda los sesgos de ImageNet-21k e ImageNet-1k, incluyendo desequilibrios de clase, sesgos geograficos y culturales en las imagenes de entrenamiento, y una taxonomia de 1.000 clases que no cubre muchos conceptos del mundo real.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre devuelve una de las 1.000 clases con una probabilidad, incluso ante imagenes fuera de distribucion; puede asignar clases incorrectas con alta confianza.
- Limitaciones de contexto e idioma: solo procesa imagenes de 224x224 (o reescaladas a esa resolucion); no maneja texto, audio ni video. Las etiquetas estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, el publicador de esta copia no anade garantias.
- Caveat para produccion: al ser un espejo sin evaluacion propia, conviene verificar la integridad de los pesos (sha256) y preferir el repositorio original de Google para trazabilidad y soporte.
- El modelo no es adecuado para tareas generativas, razonamiento, codigo ni agentes; usarlo fuera de clasificacion o extraccion de caracteristicas dara resultados pobres.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224
- Modelo original: https://huggingface.co/google/vit-base-patch16-224
- Model card de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Articulo original: https://arxiv.org/abs/2010.11929
- Repositorio de Google Research: https://github.com/google-research/vision_transformer
- Repositorio timm (conversion de pesos): https://github.com/rwightman/pytorch-image-models
- Documentacion de Transformers para ViT: https://huggingface.co/transformers/model_doc/vit.html
- Dataset ImageNet: http://www.image-net.org/
- Dataset ImageNet-21k: http://www.image-net.org/
