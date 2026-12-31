# ExclusiveMoviesOfficial/vit-base-patch16-224

## Resumen

`ExclusiveMoviesOfficial/vit-base-patch16-224` es una republicación de los pesos de `google/vit-base-patch16-224`, un Vision Transformer (ViT) de tamano base (86,5 millones de parametros) especializado en clasificacion de imagenes. El modelo original lo desarrollo Google Research y esta disponible en Hugging Face; esta copia la publica EXCLUSIVE MOVIES LTD y, segun su propia model card, no ha sido entrenada, ajustada ni evaluada por esa organizacion: los ficheros de pesos son identicos byte a byte a los del repositorio de origen (`google/vit-base-patch16-224`, revision `3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3`).

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet. Preentrenado sobre ImageNet-21k (14 millones de imagenes, 21.843 clases) y afinado sobre ImageNet-2012 (1 millon de imagenes, 1.000 clases), procesa imagenes de 224x224 px divididas en parches de 16x16. Es relevante como encoder visual ligero y como base para fine-tuning en tareas de vision (extraccion de caracteristicas, clasificacion de dominio especifico), con un coste de inferencia bajo que permite ejecutarlo en GPU de consumo.

Conviene advertir de una discrepancia documental relevante: los metadatos del Hub y la cabecera de la model card declaran `license: other` con `license_name: proprietary-exclusive-movies-ltd`, mientras que el texto de la propia model card afirma que la licencia aplicable es `apache-2.0`, heredada del modelo fuente. Para uso comercial hay que verificar la licencia en el repositorio de origen antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), encoder tipo BERT con parches de 16x16 y embeddings posicionales absolutos; tamano base |
| Parametros totales | 86.567.656 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision: secuencia de 196 parches de 16x16 para entradas de 224x224, mas token [CLS]) |
| Tipos de cuantizacion | No disponible (pesos en safetensors FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | No aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | Discrepancia documental: metadatos y cabecera indican `other` / `proprietary-exclusive-movies-ltd`; el texto de la model card indica `apache-2.0` heredada de `google/vit-base-patch16-224` |
| Formato de pesos | safetensors (repo de 1,4 GB; tambien con soporte declarado de PyTorch, TensorFlow y JAX) |

Datos adicionales del repositorio: pipeline `image-classification`, 201 descargas, 1 like, creado el 6 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

ViT base con parches de 16x16: cada imagen de 224x224 se divide en 196 parches, que se proyectan linealmente, se concatenan con un token [CLS] y se suman a embeddings posicionales absolutos antes de pasar por el encoder Transformer. La representacion final del token [CLS] sirve como vector global de la imagen y sobre ella se coloca una capa lineal para clasificacion. El modelo expone 1.000 clases de salida correspondientes a ImageNet-1k.

El entrenamiento es el del modelo original de Google Research (Dosovitskiy et al., 2020): preentrenamiento supervisado en ImageNet-21k (14 millones de imagenes, 21.843 clases) y ajuste fino en ImageNet-2012 (1 millon de imagenes, 1.000 clases), todo a 224x224. El preentrenamiento se realizo en TPUv3 (8 nucleos), con batch de 4096, warmup de 10.000 pasos y recorte de gradiente a norma global 1 en el ajuste sobre ImageNet. El preprocesado reescala a 224x224 y normaliza los canales RGB con media y desviacion tipica de 0,5. No se documenta RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo. Los pesos proceden de la conversion a PyTorch realizada por Ross Wightman desde el repositorio `timm`, a partir de los originales en JAX.

Esta copia concreta no introduce cambios de arquitectura ni de entrenamiento: la propia model card indica que los 6 ficheros compartidos con el repositorio de origen son identicos por sha256 y LFS object ids.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (pipeline `image-classification`).
- Extraccion de caracteristicas visuales: la salida del token [CLS] o de la capa de parches puede usarse como embedding para clasificacion downstream con una capa lineal (segun indica la model card).
- Base para fine-tuning en tareas de vision con dominios propios.
- Separacion de segmentos en imagenes de forma implicita: los parches de 16x16 permiten cierta localizacion aproximada de objetos, pero no existe entrenamiento para tareas de deteccion documentado en la model card.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje.
- No dispone de modo thinking, audio ni video; solo vision en imagen estatica.

## Casos de uso

- Moderacion de contenido automatica en plataformas de video y cine: clasificar fotogramas extraidos de peliculas en las 1.000 clases de ImageNet para filtrar escenas no aptas; el coste por imagen es bajo (86,5 M de parametros) y permitiria procesar miles de fotogramas por segundo en GPU modernas.
- Catalogo y etiquetado de bibliotecas de imagenes: preetiquetar automaticamente fotos con las clases ImageNet y usar esas etiquetas como semilla en un flujo de revision humana.
- Filtrado previo en pipelines de datos: usar el logits para descartar imagenes que no pertenezcan a un grupo de clases esperado (por ejemplo, separar material no visual en un dataset de entrenamiento).
- Clasificador de dominio especifico tras fine-tuning: reutilizar el encoder como inicializacion y entrenar una capa lineal para deteccion de defectos, indumentaria o productos, aprovechando que la representacion visual se ha preentrenado sobre 14 millones de imagenes.
- Busqueda visual por similitud: extraer el vector del token [CLS] para indexar imagenes y recuperarlas por vecino mas cercano en un motor de base vectorial.
- Defectos en inspeccion industrial: ajuste fino del encoder con imagenes de linea de produccion para clasificar piezas correctas y defectuosas en tiempo real en GPU de consumo.
- Demos y validacion educativa: ejemplo de referencia de ViT en Hugging Face para comparar enfoques convolucionales frente a transformers en tares de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de resultados propias: remite a las tablas 2 y 5 del paper original (arXiv:2010.11929) para las metricas de evaluacion del modelo base, y no se aportan cifras concretas de exactitud para esta copia.

## Requisitos de hardware

- VRAM estimada en inferencia FP32: aproximadamente 0,35 GB para los 86,5 M de parametros (86.567.656 x 4 bytes), mas activaciones; el repo de 1,4 GB incluye los pesos en varios formatos.
- En FP16/BF16, el peso baja a unos 0,17 GB, con lo que cabe en cualquier GPU de consumo con margen amplio.
- GPU recomendadas: cualquier NVIDIA moderna es suficiente; para entrenamiento de grandes lotes se recomiendan A100 u H100 para Tensor Cores y memoria amplia; en consumo, RTX 3060, RTX 4090 o equivalentes cubren con holgura.
- Cabe en GPU de consumo: si, en practicamente toda GPU NVIDIA con 4 GB o mas de VRAM, y tambien en CPU para cargas pequenas o por lotes.
- Opciones de despliegue: transformers (ejemplo `ViTImageProcessor` + `ViTForImageClassification` en la model card), exportacion a ONNX o TensorRT, o el stack `timm` del que proceden los pesos. No se documenta en la model card soporte especifico de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles (no se publican mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Clasificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/vit-base-patch16-224 | ViT base (encoder) | 86,5 M | Imagen 224x224 (196 parches) | 1.000 clases ImageNet-1k | Discrepancia: `other` / `proprietary-exclusive-movies-ltd` en metadatos frente a `apache-2.0` en el texto de la card | Hugging Face (copia de google/vit-base-patch16-224) |
| google/vit-base-patch16-224 (original) | ViT base | 86,5 M | Imagen 224x224 | 1.000 clases ImageNet-1k | Apache 2.0 segun la model card de origen | Hugging Face, repositorio `timm` |
| google/vit-base-patch16-224-in21k | ViT base preentrenado | 86,5 M | Imagen 224x224 | Sin cabecera de 1.000 clases (embeddings) | Apache 2.0 | Hugging Face |
| Otros modelos de vision para clasificacion (ResNet, ConvNeXt, DeiT) | CNN o ViT alternativos | No disponible en la informacion proporcionada | Imagen 224x224 | 1.000 clases ImageNet-1k en sus variantes afinadas | No disponible | No disponible en la informacion proporcionada |

El dato diferencial mas relevante frente al original es exclusivamente la licencia declarada en esta copia: los pesos son identicos. No existen en la informacion proporcionada cifras comparativas de precision entre estos modelos.

## Limitaciones y advertencias

- Sesgos: al estar entrenado en ImageNet-21k e ImageNet-1k, hereda los sesgos del dataset y de su taxonomia de clases; el modelo solo puede predecir las 1.000 etiquetas del vocabulario de ImageNet, con nombres de clases propios de ese conjunto.
- Riesgo de alucinacion en clasificacion (es decir, predicciones seguras pero erroneas): el modelo siempre devuelve un argmax entre 1.000 clases incluso cuando la imagen no pertenece a ninguna de ellas; no ofrece una clase de rechazo por defecto.
- Limitaciones de resolucion: el modelo esta entrenado a 224x224; la model card indica que los mejores resultados de fine-tuning se obtienen con resolucion superior (384x384). Detalles finos pueden perderse tras el reescalado.
- Limitaciones de idioma: no aplica, pero tampoco hay capacidades linguisticas; el modelo no genera texto ni razona.
- Restricciones de licencia: la cabecera y los metadatos del Hub indican `other` con `proprietary-exclusive-movies-ltd`, mientras que el texto de la model card afirma `apache-2.0`. Hay que resolver esa discrepancia consultando el repositorio de origen antes de cualquier uso comercial o de redistribucion.
- Origen de los pesos: la propia model card aclara que esta organizacion no entrenó, ajustó ni evaluo el modelo, y que las afirmaciones de entrenamiento y evaluacion son de los autores originales; conviene citar el repositorio de Google y el paper para atribucion.
- La model card original la escribió el equipo de Hugging Face, no los autores de ViT, que no elaboraron model card propia.
- Desviacion de datos de entrenamiento: la model card original documenta los datos de entrenamiento, pero no se aportan analisis de calidad, composicion ni filtrado del conjunto ImageNet.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Informe de procedencia fichero a fichero: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Paper original ViT (Dosovitskiy et al.): https://arxiv.org/abs/2010.11929
- Referencia arXiv adicional listada en tags: https://arxiv.org/abs/2006.03677
- Repositorio de codigo original: https://github.com/google-research/vision_transformer
- Repositorio `timm` (origen de la conversion de pesos): https://github.com/rwightman/pytorch-image-models
- Documentacion de ViT en transformers: https://huggingface.co/transformers/model_doc/vit.html
- Pipeline de datos JAX de ViT: https://github.com/google-research/vision_transformer/blob/master/vit_jax/input_pipeline.py
- ImageNet-21k: http://www.image-net.org/
- ImageNet-2012 (ILSVRC2012): http://www.image-net.org/challenges/LSVRC/2012/
- Indice de modelos ViT en Hugging Face: https://huggingface.co/models?search=google/vit
