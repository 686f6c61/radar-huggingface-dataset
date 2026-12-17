# ExclusiveMoviesOfficial/vit-base-patch16-224

## Resumen

`ExclusiveMoviesOfficial/vit-base-patch16-224` es una réplica de los pesos de `google/vit-base-patch16-224`, el Vision Transformer (ViT) de tamano base publicado por Google Research. El repositorio lo mantiene la organizacion ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), que segun su propia model card no ha entrenado, ajustado ni evaluado el modelo: se limita a republicar los ficheros originales, que son identicos byte a byte a los de la fuente (verificado por sha256 en seis ficheros).

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet. Se trata de un transformer encoder tipo BERT que divide la imagen en parches de 16x16 pixeles, los proyecta linealmente y anade un token [CLS] para la tarea de clasificacion. Cuenta con 86,5 millones de parametros y una resolucion de entrada fija de 224x224 pixeles.

Su relevancia es la de un baseline clasico de vision por computador: es pequeno, rapido, bien documentado y con licencia Apache 2.0, lo que lo hace util como extractor de caracteristicas o como punto de partida para fine-tuning. No es un modelo generativo ni multimodal: no procesa texto ni genera respuestas, solo produce logits sobre las 1.000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), transformer encoder tipo BERT con parches de 16x16 |
| Parametros totales | 86.567.656 (~86,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es una imagen de 224x224 px, equivalente a 196 parches + 1 token [CLS] = 197 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No aplica (modelo de vision); el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, PyTorch, TensorFlow y JAX (tags del Hub); repo de 1,4 GB |
| Resolucion de entrada | 224x224 pixeles, normalizacion RGB con media y desviacion 0,5 |
| Tarea (pipeline) | `image-classification` |
| Numero de clases | 1.000 (ImageNet-1k) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ViT presentada en el paper *An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale* (Dosovitskiy et al., 2020). La imagen se divide en una rejilla de parches de 16x16 pixeles que se incrustan linealmente, se les suma un embedding posicional absoluto y se antepone un token [CLS]. La secuencia resultante pasa por un encoder transformer estandar; la representacion final del token [CLS] se utiliza como vector de la imagen completa para clasificacion o para extraccion de caracteristicas.

El preentrenamiento se realizo de forma supervisada sobre ImageNet-21k (14 millones de imagenes, 21.843 clases) a 224x224, seguido de un fine-tuning sobre ImageNet-2012 (ILSVRC2012: 1 millon de imagenes, 1.000 clases) tambien a 224x224. Segun la model card, el entrenamiento se llevo a cabo en TPUv3 (8 nucleos) con batch size de 4096, warmup de 10.000 pasos y gradient clipping con norma global 1. Los pesos publicados en este repositorio proceden de la conversion de JAX a PyTorch realizada por Ross Wightman en el repositorio `timm`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (salida de logits por clase).
- Extraccion de caracteristicas visuales: la ultima capa oculta del token [CLS] sirve como embedding de imagen para tareas posteriores.
- Base para fine-tuning: se puede anadir una capa lineal sobre el encoder para clasificacion en dominios propios.
- Entrada de imagen unica a resolucion fija 224x224; no soporta texto, audio ni video.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente.
- No es un modelo multilingue ni genera texto: no tiene capacidades linguisticas.

## Casos de uso

- Clasificacion generica de imagenes: uso directo del modelo para asignar una de las 1.000 clases de ImageNet a una fotografia, mediante `ViTForImageClassification` y `ViTImageProcessor` de la libreria `transformers`.
- Etiquetado automatico de catalogos: procesar lotes de imagenes de producto o archivo fotografico para preetiquetarlas con categorias de ImageNet antes de una revision humana.
- Extractor de caracteristicas para busqueda visual: obtener el embedding del token [CLS] para indexar imagenes y construir un sistema de recuperacion por similitud coseno.
- Fine-tuning en dominios especificos: reemplazar la cabeza de clasificacion por una nueva capa lineal y ajustar el modelo sobre un dataset propio (por ejemplo, defectos industriales o especies locales) con un coste computacional bajo gracias a sus 86,6 M de parametros.
- Filtrado y moderacion de contenido: clasificar imagenes entrantes en categorias amplias para descartar o priorizar contenido antes de un analisis mas profundo.
- Baseline de investigacion en vision: comparar arquitecturas o tecnicas de aumento de datos contra un ViT base conocido y reproducible, con pesos identicos a los de Google.
- Prototipado en entornos con recursos limitados: al ser un modelo pequeno y con soporte en PyTorch, TensorFlow y JAX, permite ejecutar inferencia en CPU o en GPU de gama media para pruebas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 2 y 5 del paper original de ViT para los resultados de evaluacion, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 350 MB para los pesos (86,6 M de parametros x 4 bytes) mas el overhead de activaciones; en fp16/bf16 baja a unos 175 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para un modelo de este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (PyTorch, TensorFlow y JAX), `timm` (los pesos originales proceden de ahi), exportacion a ONNX y despliegue con servidores de inferencia estandar; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT-base-patch16-224 (este repo) | 86,6 M | 224x224 | 1.000 (ImageNet-1k) | Apache 2.0 | Hugging Face (copia de google/vit-base-patch16-224) |
| google/vit-base-patch16-224 | 86,6 M | 224x224 | 1.000 | Apache 2.0 | Hugging Face (repositorio original) |
| google/vit-large-patch16-224 | ~307 M (segun paper) | 224x224 | 1.000 | Apache 2.0 | Hugging Face |
| ResNet-50 (referencia CNN) | ~25 M | 224x224 | 1.000 | Apache 2.0 (implementaciones) | Amplia disponibilidad |

La comparativa detallada de rendimiento entre estas alternativas no esta disponible en la informacion proporcionada; la model card indica que aumentar el tamano del modelo mejora los resultados y que el fine-tuning a 384x384 ofrece los mejores valores.

## Limitaciones y advertencias

- El repositorio es una copia no modificada de `google/vit-base-patch16-224`: no aporta mejoras, fine-tuning ni evaluacion propia; cualquier afirmacion sobre rendimiento debe contrastarse en el repositorio original.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: el modelo siempre devuelve una de las 1.000 clases de ImageNet, incluso ante imagenes fuera de dominio, sin mecanismo de abstenccion.
- Sesgos conocidos: los sesgos heredados de ImageNet-21k e ImageNet-1k (desequilibrio de clases, sesgos geograficos y culturales del dataset) no estan documentados en la informacion disponible.
- Limitacion de dominio: solo reconoce las 1.000 clases de ImageNet; para cualquier otra categoria requiere fine-tuning.
- Resolucion fija de 224x224: imagenes de mayor resolucion deben redimensionarse, lo que puede perder detalle en objetos pequenos.
- Sin capacidades de texto, generacion, razonamiento ni agentes; no es adecuado para tareas de lenguaje.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- El campo de idiomas del Hub figura como no disponible, aunque es irrelevante al no ser un modelo linguistico.
- El autor del repositorio (EXCLUSIVE MOVIES LTD) no asume responsabilidad sobre las afirmaciones de entrenamiento y evaluacion, que corresponden a los autores originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224
- Repositorio original: https://huggingface.co/google/vit-base-patch16-224
- Ficha de procedencia del republicador: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Paper de ViT: https://arxiv.org/abs/2010.11929
- Paper de referencia adicional (tag arxiv:2006.03677): https://arxiv.org/abs/2006.03677
- Repositorio de Google Research: https://github.com/google-research/vision_transformer
- Repositorio timm de Ross Wightman: https://github.com/rwightman/pytorch-image-models
- Documentacion de ViT en transformers: https://huggingface.co/transformers/model_doc/vit.html
- ImageNet-21k: http://www.image-net.org/
- ImageNet ILSVRC2012: http://www.image-net.org/challenges/LSVRC/2012/
