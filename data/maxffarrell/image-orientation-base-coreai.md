# maxffarrell/image-orientation-base-coreai

## Resumen

`maxffarrell/image-orientation-base-coreai` es la conversion no oficial al formato Apple Core AI del clasificador `tinylens/image-orientation-base`, un modelo de 85,7 millones de parametros basado en el backbone DINOv2 ViT-B/14 que estima la rotacion en sentido horario de una imagen respecto a la orientacion vertical correcta. La tarea es de clasificacion en cuatro clases discretas (0, 90, 180 y 270 grados) sobre una unica imagen RGB de entrada; el modelo no modifica la imagen, solo devuelve probabilidades.

El interes practico de esta ficha no esta en la arquitectura (que es un ViT estandar preentrenado por Meta AI y reutilizado por tinylens) sino en el empaquetado: el autor ha exportado los pesos a un grafo fijo de Core AI para ejecutar inferencia nativa en macOS con el runtime `coreai-core`. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo original y del backbone.

Es relevante para desarrolladores que necesiten corregir la orientacion de fotografias en pipelines de procesado de imagen en macOS sin depender de Python puro ni de frameworks de servidor, aunque con la advertencia de que el modelo solo cubre giros de 90 grados exactos y no detecta espejado ni inclinaciones arbitrarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-B/14) con cabeza de clasificacion de 4 clases |
| Parametros totales | 85,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | no disponible; la model card indica que la conversion no aplica cuantizacion |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | grafo Core AI (`Orientation.aimodel`), exportado desde checkpoint PyTorch |
| Tamano del repositorio | 0,3 GB |
| Entrada | float32 [1, 3, 224, 224], RGB en [0, 1], redimensionado bicubico con padding centrado a (128, 128, 128) |
| Salida | 4 puntuaciones tras softmax para 0, 90, 180 y 270 grados en sentido horario |
| Normalizacion | ImageNet y softmax integradas en el grafo convertido |
| Modelo base | tinylens/image-orientation-base (revision c508847e4f7747f8799eea1a6ed802e4fb740536) |
| Backbone | timm/vit_base_patch14_dinov2.lvd142m (Meta AI, Apache 2.0) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes construido sobre DINOv2 ViT-B/14, un Vision Transformer de 85,7 millones de parametros con parches de 14x14 y preentrenamiento auto-supervisado de Meta AI. La cabeza de clasificacion proyecta el embedding global del token CLS a cuatro logits, uno por cada rotacion cardinal. La entrada se fija a 224x224 con redimensionado bicubico preservando el aspecto y padding centrado en gris (128, 128, 128); la normalizacion ImageNet y la softmax estan embebidas en el grafo exportado.

La model card de esta conversion no documenta el entrenamiento del modelo original: no indica numero de tokens, composicion del dataset, ni si hubo ajuste fino con datos sinteticos o reales. Tampoco menciona tecnicas de RLHF o DPO, lo cual es coherente con un clasificador. La conversion a Core AI se realizo con `coreai-torch 0.4.4`, `torch 2.16.0`, `torchvision 0.29.2` y `timm 1.0.32`; el convertidor advierte que la version de PyTorch es mas reciente que su rango probado. La validacion numerica comparo 32 entradas sinteticas que cubren las cuatro rotaciones: coincidencia de prediccion top-1 en 32/32 y diferencia maxima absoluta de probabilidad de 0,00000209 o menos. Esa validacion comprueba unicidad numerica frente al checkpoint PyTorch, no rendimiento de la tarea.

## Capacidades

- Clasificacion de orientacion de imagen en cuatro clases discretas: 0, 90, 180 y 270 grados en sentido horario respecto a la vertical.
- Entrada de imagen RGB unica con preprocesado fijo (224x224, bicubico, padding centrado, normalizacion ImageNet).
- Salida de probabilidades calibradas por softmax, apta para umbralizar y descartar casos de baja confianza.
- Ejecucion nativa en macOS mediante el runtime `coreai-core`, con script `predict.py` incluido en el repositorio.
- No modifica la imagen: solo estima el angulo; la correccion (rotar en sentido antihorario el angulo predicho) la debe aplicar el consumidor.
- No detecta espejado (flip horizontal o vertical) ni inclinaciones arbitrarias distintas de multiplos de 90 grados.
- Sin soporte de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Normalizacion de galerias fotograficas en macOS: un script local que recorre un directorio, aplica la orientacion EXIF una vez y luego consulta al modelo para corregir las imagenes cuyo EXIF falta o es incorrecto, rotando en sentido antihorario el angulo predicho.
- Ingesta de documentos escaneados: detectar paginas que entran giradas 90 o 180 grados en un pipeline de OCR antes de pasarlas al motor de reconocimiento, reduciendo fallos de lectura.
- Revision previa en herramientas de edicion: ofrecer al usuario una sugerencia de rotacion con nivel de confianza en lugar de aplicarla automaticamente, dejando la decision final al operador.
- Catalogacion de lotes de imagenes de producto: clasificar orientacion para homogeneizar miniaturas en un CMS o marketplace antes de generar derivados redimensionados.
- Filtrado de calidad en datasets de vision: marcar imagenes con orientacion sospechosa o de baja confianza para revision manual antes de incorporarlas a un conjunto de entrenamiento.
- Aplicacion de escritorio con inferencia local: integrar el grafo Core AI en una app macOS para orientar fotos sin enviar datos a la nube, aprovechando que el runtime es nativo de Apple.
- Preprocesado en pipelines de fotografia aerea o de escaneo movil: como paso de normalizacion cuando las capturas llegan con rotaciones de 90 grados por el sensor, siempre que no se espere manejar inclinaciones arbitrarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion de equivalencia numerica frente al checkpoint PyTorch original: coincidencia top-1 en 32/32 entradas sinteticas (cubriendo las cuatro rotaciones) y diferencia maxima absoluta de probabilidad de 0,00000209 o menos. No hay cifras de precision, recall ni exactitud sobre conjuntos reales en esta ficha; la model card remite a la del modelo original `tinylens/image-orientation-base` para benchmarks de la tarea y datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por tamano (85,7 millones de parametros, repositorio de 0,3 GB), un grafo en precision nativa ocuparia del orden de unos cientos de MB, pero no se especifica el formato numerico exacto del grafo exportado.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta empaquetado para el runtime Apple Core AI y se ha probado en macOS 27.3.1 con Python 3.12 y `coreai-core 1.0.0`. Requiere un sistema Apple compatible.
- Cabe en hardware consumer: si, en equipos Apple con macOS compatible segun la model card; no se documenta soporte en GPU NVIDIA ni en CPU x86.
- Opciones de despliegue: ejecucion local con `coreai-core==1.0.0` y el script `predict.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles. La entrada es fija (1x3x224x224), lo que facilita el batching, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxffarrell/image-orientation-base-coreai | 85,7 M | Clasificacion de orientacion (4 clases) | Imagen 224x224 fija | Apache 2.0 | Hugging Face, formato Core AI |
| tinylens/image-orientation-base | 85,7 M | Clasificacion de orientacion (4 clases) | Imagen 224x224 fija | Apache 2.0 | Hugging Face, checkpoint PyTorch |
| timm/vit_base_patch14_dinov2.lvd142m | 85,7 M | Backbone de vision (sin cabeza de orientacion) | Imagen, resolucion configurable | Apache 2.0 | Hugging Face / timm |
| Otros clasificadores de orientacion | no disponible | Clasificacion de orientacion | no disponible | no disponible | no disponible |

La comparativa relevante es frente al modelo original: esta version es funcionalmente identica en precision numerica (32/32 coincidencias en la validacion) y se diferencia solo en el empaquetado (grafo fijo, normalizacion y softmax integradas, sin trazas locales) y en el runtime objetivo (Apple Core AI en lugar de PyTorch). No se dispone de datos de otros clasificadores de orientacion para comparar rendimiento.

## Limitaciones y advertencias

- Solo cubre rotaciones de 0, 90, 180 y 270 grados; no detecta espejado ni inclinaciones arbitrarias.
- Puede equivocarse incluso con confianza alta en escenas abstractas, texto rotado, tomas cenitales y personas tumbadas, segun advierte la model card.
- La salida es una sugerencia de revision, no una correccion automatica fiable; conviene conservar los originales y aplicar umbrales de confianza.
- Requiere aplicar la orientacion EXIF una vez antes de la clasificacion; si se aplica dos veces o se omite, la prediccion puede ser incorrecta.
- Dependencia fuerte de plataforma: probado en macOS 27.3.1 con Python 3.12 y `coreai-core 1.0.0`; el runtime Python exige un sistema Apple compatible.
- La conversion se hizo con una version de PyTorch (2.16.0) mas nueva que el rango probado por el convertidor, segun la advertencia registrada.
- La validacion publicada comprueba solo equivalencia numerica con el checkpoint PyTorch, no exactitud de la tarea.
- No hay datos de sesgos, composicion del dataset de entrenamiento ni evaluacion multilingue o multicultural en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion; hay que conservar los avisos de tinylens y de Meta AI (DINOv2) segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxffarrell/image-orientation-base-coreai
- Modelo original: https://huggingface.co/tinylens/image-orientation-base
- Atribucion y licencia del modelo original: https://huggingface.co/tinylens/image-orientation-base#license-and-attribution
- Backbone DINOv2 en timm: https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m
