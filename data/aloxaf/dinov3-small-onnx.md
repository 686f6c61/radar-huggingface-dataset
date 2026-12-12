# aloxaf/dinov3-small-onnx

## Resumen

DINOv3 ViT-S/16 es un modelo de extraccion de caracteristicas visuales desarrollado originalmente por Meta, entrenado con autosupervision sobre el dataset LVD-1689M. Esta ficha cubre la exportacion a ONNX realizada por el usuario aloxaf, publicada en Hugging Face, que convierte el checkpoint ViT-S/16 de DINOv3 en un grafo ONNX opset 18 ejecutable en CPU con FP32 sin cuantizar. No es un modelo afinado ni una variante entrenada de nuevo: se trata del mismo checkpoint original, reempaquetado para inferencia portable.

El interes practico de esta exportacion reside en que elimina la dependencia de PyTorch y del codigo de referencia de Meta para desplegar el extractor de caracteristicas en entornos de produccion ligeros. El modelo recibe imagenes RGB de 224x224 y devuelve tokens de parche normalizados, sin la clase CLS ni los cuatro tokens de registro, lo que simplifica su uso en pipelines de recuperacion visual, clustering o indexacion semantica de imagenes.

La relevancia actual es limitada pero concreta: DINOv3 es una familia de referencia en representaciones visuales autosupervisadas, y disponer de una version ONNX con batch dinamico validada en CPU permite integrarla en servicios sin GPU. El repositorio ocupa 0,3 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16), autosupervisado tipo DINOv3 |
| Parametros totales | no disponible (la model card no indica el recuento; ViT-S/16 ronda 21-22 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224 pixeles) |
| Tipos de cuantizacion | no disponible (la exportacion es FP32 sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | ONNX (opset 18), FP32; ejecutable con ONNX Runtime |
| Entrada | `pixel_values`, float32 `[batch, 3, 224, 224]`, batch dinamico, tamano espacial fijo |
| Salida | `patch_tokens`, float32 `[batch, 196, 384]`, tokens de parche normalizados (excluye CLS y 4 tokens de registro) |
| Preprocesado previsto | RGB, redimensionar lado corto a 256 con interpolacion bicubica, recorte central a 224, normalizacion media/std de ImageNet |
| Tamano del repositorio | 0,3 GB |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer de tamano pequeno con parches de 16x16 (ViT-S/16) entrenado por Meta con el metodo DINOv3, un enfoque autosupervisado que no requiere etiquetas y que produce representaciones densas de alta calidad. El entrenamiento original se realizo sobre LVD-1689M, un corpus de imagenes a gran escala. La model card de esta exportacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste adicionales; esa informacion corresponde al modelo original de Meta, no a este repositorio.

La exportacion a ONNX preserva la arquitectura del transformer pero elimina las cabezas auxiliares y expone unicamente los tokens de parche. Con 224x224 de entrada y parches de 16x16 se generan 196 tokens (14x14), cada uno de 384 dimensiones. El grafo no incluye la capa de pooling: el autor indica que, para obtener la representacion espacial probada, hay que reorganizar los tokens como 14x14, aplicar average pooling adaptativo a 4x4 y normalizar L2 cada una de las 16 celdas resultantes. La validacion numerica se realizo con ONNX Runtime 1.28 y CPUExecutionProvider en batches de 1, 8 y 3, con las versiones de dependencias y checksums registrados en `source.json`.

Existe ademas una variante experimental, `dinov3-small-blank-centered.onnx`, que modifica unicamente el sesgo final de normalizacion (`norm.bias`, 384 escalares) restando la media de las caracteristicas agrupadas 4x4 de controles totalmente negros y totalmente blancos. El autor advierte explicitamente de que la equivalencia numerica con el checkpoint parcheado no demuestra mejoras generales de calidad en recuperacion.

## Capacidades

- Extraccion de caracteristicas visuales densas: genera 196 tokens de 384 dimensiones por imagen, utiles para similitud, clustering y recuperacion.
- Representacion espacial: los tokens se pueden reorganizar en una rejilla 14x14 y agrupar para obtener descriptores locales.
- Batch dinamico: el eje de batch es variable, lo que permite procesar lotes de distinto tamano sin reexportar.
- Inferencia en CPU: validado con ONNX Runtime y CPUExecutionProvider, sin necesidad de GPU.
- No incluye generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No incluye vision-lenguaje: no acepta prompts de texto ni produce descripciones.
- No incluye pooling en el grafo: el consumidor debe implementar el postprocesado.

## Casos de uso

- Busqueda visual por similitud: indexar un catalogo de imagenes extrayendo los tokens de parche, agruparlos a 4x4 y comparar con distancia coseno para recuperar imagenes visualmente parecidas sin entrenar un modelo propio.
- Deduplicacion de imagenes: calcular descriptores globales a partir de los tokens y detectar duplicados o casi duplicados en grandes repositorios, aprovechando el batch dinamico para procesar lotes.
- Clustering y organizacion de archivos multimedia: agrupar fotos o fotogramas por contenido visual para etiquetado asistido o curacion de datasets.
- Deteccion de cambios en video o vigilancia: extraer caracteristicas por fotograma y comparar representaciones espaciales entre instantes para localizar regiones alteradas, dado que la salida conserva estructura 14x14.
- Preprocesado para pipelines de vision downstream: usar los tokens como entrada congelada de clasificadores ligeros o cabezas de deteccion, evitando ejecutar un backbone PyTorch completo.
- Despliegue en entornos sin GPU: servir el extractor en contenedores CPU con ONNX Runtime para aplicaciones de moderacion de imagenes, catalogacion o analisis por lotes.
- Control de calidad en generacion de imagen o video: comparar la representacion de fotogramas generados con la de referencias para medir consistencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta validacion numerica de la exportacion (equivalencia con el checkpoint original en batches 1, 8 y 3 con ONNX Runtime 1.28), no metricas de calidad como ImageNet k-NN, linear probe o retrieval.

## Requisitos de hardware

- VRAM: no aplica en la configuracion validada; la exportacion esta pensada para CPU en FP32.
- GPU: no se documenta una ruta GPU validada; al ser ONNX podria ejecutarse con CUDAExecutionProvider o TensorRT, pero no hay datos de rendimiento en la informacion disponible.
- CPU: suficiente para inferencia; el modelo ViT-S/16 es pequeno y el repositorio ocupa 0,3 GB.
- GPU de consumo: no disponible la confirmacion de que quepa o se haya probado en RTX 4090 u otras; por tamano del modelo es plausible, pero no esta documentado.
- Despliegue: ONNX Runtime con CPUExecutionProvider (validado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| aloxaf/dinov3-small-onnx (esta ficha) | no disponible | 224x224 fija, batch dinamico | 196x384 tokens de parche | ONNX FP32 | DINOv3 License | Exportacion CPU, sin pooling en grafo |
| facebook/dinov3-vits16-pretrain-lvd1689m | no disponible | configurable | tokens y CLS | PyTorch | DINOv3 License | Modelo original de Meta, requiere PyTorch |
| Otros extractores ViT-S/16 ONNX | no disponible | variable | variable | ONNX | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion cuantitativa de calidad frente a alternativas no esta disponible, ya que no se publican benchmarks en la informacion consultada.

## Limitaciones y advertencias

- No es un modelo generativo ni multimodal: no procesa texto, audio ni instrucciones; solo extrae caracteristicas de imagen.
- El tamano espacial de entrada es fijo en 224x224; no admite resoluciones variables sin reexportar el grafo.
- El preprocesado previsto difiere del valor por defecto de Meta: usa redimensionado del lado corto a 256 con recorte central a 224 en lugar del redimensionado completo a 256; mezclar ambos preprocesados degrada la comparabilidad.
- El pooling no esta incluido en el grafo ONNX; omitirlo o aplicarlo de forma distinta al descrito cambia la representacion y los resultados de recuperacion.
- La variante blank-centered es experimental y su autor no garantiza mejoras de calidad; debe tratarse con cautela en produccion.
- Riesgo de sesgos: al ser un modelo autosupervisado sobre un corpus web a gran escala, puede heredar sesgos de representacion del dataset LVD-1689M; la model card no documenta evaluaciones de sesgo.
- Licencia DINOv3 License (no estandar): es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no son las de una licencia permisiva habitual.
- El repositorio no registra descargas ni validacion por parte de la comunidad; conviene verificar los checksums de `source.json` antes de confiar en la exportacion.
- No hay garantias de soporte ni mantenimiento por parte de Meta sobre esta exportacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aloxaf/dinov3-small-onnx
- Modelo original de Meta: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Implementacion oficial: https://github.com/facebookresearch/dinov3
- Redistribucion en ModelScope citada como origen del checkpoint: https://modelscope.cn/models/ciqiangxu/DINOv3
