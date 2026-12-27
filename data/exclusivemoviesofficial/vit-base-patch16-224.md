# ExclusiveMoviesOfficial/vit-base-patch16-224

## Resumen
Este repositorio contiene una copia de los pesos de `google/vit-base-patch16-224`, el Vision Transformer de tamano base de Google Research, republicada por EXCLUSIVE MOVIES LTD. Segun la propia model card, todos los archivos compartidos con el repositorio original (salvo la tarjeta) son identicos byte a byte, verificado por sha256 el 2026-12-09, y la organizacion no ha entrenado, ajustado ni evaluado el modelo.

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet: es un encoder tipo BERT que divide la imagen en parches de 16x16, los proyecta linealmente y anade un token CLS para la prediccion. Con 86.567.656 parametros y entrada fija de 224x224, es relevante como referencia clasica de vision por computador, base para fine-tuning y extraccion de caracteristicas, y como ejemplo de reempaquetado de pesos con cambio de licencia que conviene auditar antes de usarlo en produccion.

La model card declara que la licencia subyacente es `apache-2.0`, mientras que los metadatos del Hub asignan `proprietary-exclusive-movies-ltd`; esta discrepancia es el punto critico de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base), encoder transformer con parches de 16x16 |
| Parametros totales | 86.567.656 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica: secuencia fija de 197 tokens (196 parches + CLS) a resolucion 224x224 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | `other` / `proprietary-exclusive-movies-ltd` en metadatos; la model card declara `apache-2.0` como licencia del modelo fuente |
| Formato de pesos | safetensors, PyTorch, TensorFlow y JAX |
| Tarea / pipeline | image-classification |
| Resolucion de entrada | 224x224, normalizacion media (0.5, 0.5, 0.5) y desviacion (0.5, 0.5, 0.5) |
| Datasets | ImageNet-21k (preentrenamiento), ImageNet-1k (fine-tuning) |
| Tamano del repositorio | 1.4 GB |
| Descargas / likes | 193 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-06 / 2026-12-25 |

## Arquitectura y entrenamiento
Vision Transformer base: un encoder transformer al estilo BERT que recibe la imagen como una secuencia de parches fijos de 16x16 resueltos linealmente, con un token CLS al inicio y embeddings posicionales absolutos antes de pasar por las capas del encoder. La representacion final del token CLS se usa como vector de la imagen completa para clasificacion o extraccion de caracteristicas. Los pesos proceden de la conversion del repositorio timm (Ross Wightman) desde JAX a PyTorch.

Segun la model card del autor original, el modelo se preentreno de forma supervisada en ImageNet-21k (14 millones de imagenes, 21.843 clases) y se ajusto en ImageNet-1k (1 millon de imagenes, 1.000 clases), ambos a 224x224. El entrenamiento se realizo en TPUv3 (8 nucleos) con batch size de 4096, warmup de 10.000 pasos y, para ImageNet, recorte de gradiente por norma global 1. No se documentan RLHF, DPO ni tecnicas de alineacion, ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k mediante la cabeza lineal sobre el token CLS.
- Extraccion de caracteristicas visuales para downstream: congelar el encoder y anadir una capa lineal para tareas etiquetadas propias.
- Fine-tuning completo o parcial sobre nuevos dominios de imagen, ya que el repositorio publica pesos en safetensors, PyTorch, TensorFlow y JAX.
- Inferencia reproducible con `ViTImageProcessor` y `ViTForImageClassification` de Transformers.
- Entrada fija de 224x224: cualquier otra resolucion debe redimensionarse.
- No soporta texto, tool calling, function calling, agentes, razonamiento multi-paso, idiomas, audio, vision generativa ni modo de razonamiento explicito.

## Casos de uso
- Clasificacion automatica de imagenes en catalogos: el modelo devuelve logits sobre 1.000 clases de ImageNet utiles como taxonomia generica para moderar, etiquetar o enrutar imagenes antes de un revisor humano.
- Extraccion de embeddings para busqueda visual por similitud: usando la salida del token CLS (768 dimensiones, no confirmado en la informacion proporcionada) se pueden indexar imagenes y recuperar vecinos cercanos con un motor vectorial.
- Fine-tuning para verticales concretas: con un dataset etiquetado propio se sustituye la cabeza de 1.000 clases por una de N clases y se ajusta el encoder, aprovechando que los pesos base son los del ViT-Base original.
- Screening de imagenes en pipelines de datos: como filtro previo y barato (86,5 millones de parametros, entrada 224x224) para descartar imagenes irrelevantes antes de modelos mas costosos.
- Docencia y reproduccion de resultados: sirve como baseline para replicar las tablas 2 y 5 del paper de ViT en tareas de clasificacion de imagen.
- Integracion en servicios con Transformers o TF: al existir pesos en PyTorch, TensorFlow y JAX, puede servirse via un endpoint HTTP con FastAPI o un contenedor de inferencia.
- Auditoria de licencias y procedencia en organizaciones: como caso de estudio de un reempaquetado que mantiene los pesos pero cambia los metadatos de licencia, obligando a revisar el origen.

## Benchmarks y rendimiento
La model card no publica resultados numericos de benchmarks; remite a las tablas 2 y 5 del paper de ViT (arxiv:2010.11929), y senala que el mejor rendimiento de fine-tuning se obtiene a mayor resolucion (384x384).

| Benchmark | Resultado | Fuente |
|---|---|---|
| ImageNet-1k (top-1) | no disponible en la informacion proporcionada (remite a tablas 2 y 5 del paper) | model card |
| Fine-tuning a 384x384 | no disponible en la informacion proporcionada | model card |

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 350 MB solo de pesos (86,5 millones de parametros x 4 bytes) mas activaciones de las 197 posiciones de secuencia; con fp16/bf16 baja a unos 175 MB de pesos.
- Cabe en practicamente cualquier GPU consumer: GTX 1060, RTX 3060, RTX 4090; tambien en CPU para lotes pequenos.
- GPUs de datacenter (A100, H100) solo justifican su uso para fine-tuning con lotes grandes o para procesar millones de imagenes.
- El entrenamiento original se hizo en TPUv3 (8 nucleos) con batch size de 4096; el fine-tuning en una sola GPU consumer es viable si se reduce el batch.
- Opciones de despliegue: Transformers con PyTorch, TensorFlow o JAX; exportacion a ONNX para servidores de inferencia; no se mencionan integraciones con vLLM, llama.cpp u Ollama, que no aplican a un encoder de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 1.4 GB, que incluye los pesos en cuatro formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExclusiveMoviesOfficial/vit-base-patch16-224` (este repo) | 86.567.656 | 224x224 fijo, 197 tokens | Clasificacion ImageNet-1k | `other` / `proprietary-exclusive-movies-ltd` en metadatos; la card declara `apache-2.0` del fuente | Hub, 193 descargas |
| `google/vit-base-patch16-224` (origen) | 86.567.656 | 224x224 fijo, 197 tokens | Clasificacion ImageNet-1k | `apache-2.0` | Hub |
| `google/vit-base-patch16-384` | no disponible en la informacion proporcionada | 384x384 | Clasificacion ImageNet-1k | no disponible en la informacion proporcionada | Hub |
| Otras variantes ViT de timm / Google Research | no disponible en la informacion proporcionada | 224x224 o 384x384 | Clasificacion | no disponible en la informacion proporcionada | GitHub, Hub |

El dato objetivo es que los pesos son identicos a los del repositorio de Google; la diferencia practica es exclusivamente la licencia declarada y la identidad del publicador.

## Limitaciones y advertencias
- Discrepancia de licencia: los metadatos del Hub indican `other / proprietary-exclusive-movies-ltd`, mientras que la model card afirma `apache-2.0` como licencia del modelo fuente. En produccion hay que resolver esta ambiguedad por escrito antes de redistribuir o usar comercialmente el repositorio; la via segura es descargar el original `google/vit-base-patch16-224`.
- El publicador no ha entrenado, ajustado ni evaluado el modelo; ninguna afirmacion de rendimiento se respalda desde este repositorio, solo desde el origen.
- Clasificacion limitada a las 1.000 clases de ImageNet-1k: fuera de esa taxonomia las predicciones no son significativas; para nuevas clases hace falta fine-tuning.
- Entrada fija a 224x224; las imagenes de alta resolucion pierden detalle al redimensionarse y el paper indica que el fine-tuning a 384x384 mejora los resultados.
- Sesgos conocidos de ImageNet-21k/1k en la seleccion de clases y en la representacion de categorias (no cuantificados en la informacion proporcionada).
- Riesgo de alucinacion / falsa confianza: el modelo siempre devuelve una de las 1.000 clases con una distribucion de probabilidad; no existe una clase "desconocida", por lo que hay que aplicar umbrales sobre la confianza.
- Sin capacidades de texto, multimodalidad, agentes ni razonamiento; no debe usarse como VLM.
- No hay informacion sobre cuantizacion, latencia ni throughput verificados.
- El repositorio ocupa 1.4 GB por incluir pesos en varios formatos, lo que puede no ser necesario si solo se usa safetensors.

## Enlaces
- Repositorio en el Hub: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224
- Fuente original: https://huggingface.co/google/vit-base-patch16-224
- Revision citada del original: `3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3`
- Documento de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Paper de ViT: https://arxiv.org/abs/2010.11929
- Paper referenciado adicionalmente (arxiv:2006.03677): https://arxiv.org/abs/2006.03677
- Repositorio de Google Research (vision_transformer): https://github.com/google-research/vision_transformer
- Repositorio de timm (conversion de pesos): https://github.com/rwightman/pytorch-image-models
- Documentacion de ViT en Transformers: https://huggingface.co/transformers/model_doc/vit.html
- ImageNet: http://www.image-net.org/ y reto ILSVRC 2012: http://www.image-net.org/challenges/LSVRC/2012/
- Imagenes de ejemplo del widget: https://huggingface.co/datasets/mishig/sample_images/resolve/main/tiger.jpg
