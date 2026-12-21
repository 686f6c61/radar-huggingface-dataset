# gooner-dan/jav-act-classifier

## Resumen

`gooner-dan/jav-act-classifier` es un clasificador de imagenes multietiqueta disenado para etiquetar fotogramas individuales de video para adultos. Lo desarrolla el usuario de Hugging Face `gooner-dan` y se distribuye como un adaptador LoRA mas una cabeza lineal sobre el backbone `timm/vit_large_patch16_dinov3.lvd1689m` (DINOv3 ViT-L/16), que no se incluye en el repositorio y debe descargarse por separado. El modelo predice 14 clases de actos y posiciones sexuales explicitas, ademas de las clases `not_sex` y `other`.

El modelo resuelve un problema concreto de clasificacion de contenido NSFW: la categorizacion automatica de fotogramas de video para adultos con fines de indexacion, filtrado, moderacion o analisis de bibliotecas. Se entrenó mediante LoRA (rango 16 en cada capa lineal de los ultimos 8 bloques) mas una cabeza lineal, durante 8 epocas en bf16, sobre 12.311 fotogramas etiquetados manualmente por el autor.

Es relevante porque demuestra un caso de uso muy especifico de adaptacion de un backbone de vision de ultima generacion (DINOv3) a una tarea sensible mediante LoRA de bajo coste (8,5 MB de pesos por cabeza), con dos variantes: una para video con mosaico censurado y otra para video ya decensurado. La licencia DINOv3 del backbone condiciona su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (DINOv3) con adaptador LoRA y cabeza lineal |
| Parametros totales | no disponible (backbone ViT-L/16 externo; LoRA + cabeza: 8,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; recorte de 224x384) |
| Tipos de cuantizacion | bf16 (por defecto); FP8 opcional (solo CUDA) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | dinov3-license (licencia DINOv3 de Meta) |
| Formato de pesos | `.pt` (checkpoint PyTorch con `torch.load`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes basado en un Vision Transformer ViT-L/16 de la familia DINOv3 (`timm/vit_large_patch16_dinov3.lvd1689m`), que actua como backbone congelado o parcialmente adaptado. Sobre el backbone se aplica un adaptador LoRA de rango 16 en cada capa lineal de los ultimos 8 bloques, cuyos deltas se fusionan en las capas lineales (`W + scale * B @ A`). La cabeza lineal se aplica sobre las caracteristicas `[CLS, mean]` extraidas del recorte central (224x384) promediado con su reflejo horizontal, estandarizadas con la media (`mu`) y desviacion (`sd`) almacenadas en el checkpoint.

El entrenamiento consistio en fine-tuning LoRA mas cabeza lineal durante 8 epocas en bf16, con perdida de entropia cruzada binaria (multietiqueta) y ponderacion positiva por clase. Los datos son 12.311 fotogramas etiquetados por el autor (dataset v13) para la cabeza principal. La variante decensurada se entrenó sobre los mismos fotogramas, pero cada uno sustituido por una copia demosaiced generada con el modo de imagen fija de Jasna (inpainting con Stable Diffusion 1.5, modelo `sd-15-jav`), mas 1.417 fotogramas que ya estaban decensurados en origen. No se especifica el numero de tokens ni la composicion completa del conjunto de datos.

Una innovacion destacable es la existencia de dos cabezas especializadas: `frame_act_head.pt` para video con mosaico censurado y `frame_act_head_decensored.pt` para video cuyo mosaico ya fue eliminado, cada una optimizada para el tipo de fotograma sobre el que fue entrenada.

## Capacidades

- Clasificacion de imagenes multietiqueta: 14 clases independientes con sigmoide (no softmax), por lo que un fotograma puede activar varias clases a la vez (por ejemplo, una posicion mas `3p`).
- Clases de salida: `bj`, `cowgirl`, `doggy`, `fingering`, `handjob`, `missionary`, `not_sex`, `other`, `side`, `standing`, `titjob`, `cunnilingus`, `3p`, `footjob`.
- Soporte de video mediante procesamiento fotograma a fotograma (tag `video-frames`).
- Dos variantes de cabeza: para video con mosaico y para video decensurado.
- Cuantizacion FP8 opcional para activaciones (solo CUDA).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision sin componente textual).

## Casos de uso

- Indexacion y etiquetado automatico de bibliotecas de video para adultos: el modelo etiqueta cada fotograma con las clases activas, permitiendo construir metadatos y permitir busquedas por tipo de acto o posicion en colecciones privadas.
- Moderacion y filtrado de contenido: integrado en un pipeline que muestrea fotogramas de video subido por usuarios, el clasificador permite detectar y marcar contenido explicito para aplicar politicas de moderacion o restricciones de acceso.
- Segmentacion temporal de videos: aplicando el clasificador a fotogramas consecutivos se pueden localizar los tramos de un video que contienen cada acto, generando capitulos o marcas de tiempo.
- Investigacion sobre contenido para adultos: analisis cuantitativo de la distribucion de practicas en corpus de video, con fines academicos o de estudios de medios, siempre sobre material legalmente poseido.
- Control de calidad en pipelines de decensurado: la cabeza decensurada permite verificar que el proceso de eliminacion de mosaico no ha degradado la clasificacion de actos en los fotogramas restaurados.
- Sistemas de recomendacion: las etiquetas multietiqueta por fotograma alimentan un motor de recomendacion de contenido para adultos basado en preferencias del usuario.
- Deteccion de contenido no sexual en video para adultos: las clases `not_sex` y `other` permiten separar fotogramas sin acto de los que si lo contienen, util para recortar o resumir videos.

## Benchmarks y rendimiento

Evaluacion en split de validacion held-out agrupado por video para `frame_act_head.pt`: **mAP 0.917, top-1 accuracy 0.903**.

Precision media (AP) por clase:

| Clase | AP |
|---|---|
| bj | 0.979 |
| cowgirl | 0.942 |
| doggy | 0.985 |
| fingering | 0.901 |
| handjob | 0.904 |
| missionary | 0.963 |
| not_sex | 0.838 |
| other | 0.820 |
| side | 0.964 |
| standing | 0.980 |
| titjob | 0.959 |
| cunnilingus | 0.941 |
| 3p | 0.951 |
| footjob | 0.709 |

Comparativa de recetas en 531 fotogramas LTX-demosaiced (gemelos reales de fotogramas con mosaico de peliculas no vistas en entrenamiento):

| Metrica | Receta decensurada | Receta principal (mosaico) |
|---|---|---|
| LTX twins: mAP / top-1 | 0.856 / 0.955 | 0.839 / 0.938 |
| Mismos 531 fotogramas con mosaico: mAP | 0.881 | 0.901 |
| Split de validacion propio: mAP | 0.913 | 0.917 |

En las clases dificiles (`fingering`, `handjob`, `other`) la cabeza decensurada mejora entre 0,05 y 0,09 AP sobre fotogramas LTX y empeora en medida similar sobre fotogramas con mosaico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone ViT-L/16 en bf16 requiere del orden de varios GB, mas los 8,5 MB del adaptador y la cabeza.
- GPU recomendadas: no disponible; el modelo usa bf16 y FP8 opcional (solo CUDA), lo que sugiere GPUs NVIDIA con soporte bf16 (Ampere o superior).
- Cabe en GPU consumer: previsiblemente si en GPUs con suficiente VRAM para ViT-L/16 en bf16 (por ejemplo, RTX 3090/4090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga directa con `torch.load(..., weights_only=False)` y la libreria `timm`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia estructural, el modelo se apoya en `timm/vit_large_patch16_dinov3.lvd1689m` (DINOv3 ViT-L/16), pero no se dispone de datos de rendimiento de alternativas de clasificacion NSFW para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Contenido NSFW/18+: el modelo clasifica material para adultos y sus nombres de clase son explicitos; solo debe usarse con material que el usuario este legalmente autorizado a poseer y procesar.
- Etiquetas subjetivas: las etiquetas reflejan el juicio de una sola persona, lo que introduce sesgo de anotador.
- Salidas no calibradas: se entrenó con ponderacion positiva por clase, por lo que un valor de 0,5 es un umbral razonable pero no una probabilidad real; conviene ajustar umbrales por clase.
- Multietiqueta sin normalizacion: las 14 salidas no suman 1; no aplicar softmax ni argmax salvo que se quiera una unica mejor conjetura.
- `not_sex` y `other` son clases ordinarias, no "ninguna de las anteriores"; un fotograma sin acto puede puntuar bajo en las 14 clases.
- Clases con pocos positivos en evaluacion: `footjob` (AP 0.709) y `cunnilingus` (3 positivos en los gemelos LTX) tienen estimaciones poco fiables.
- Dependencia del backbone: el backbone no se incluye y su licencia DINOv3 aplica; como derivado, debe leerse antes de reutilizar los pesos.
- La cabeza decensurada se entrenó con datos sinteticos (SD 1.5 inpainting) pero se evalua con restauracion LTX, lo que puede introducir desajuste de dominio.
- La cabeza decensurada empeora ligeramente sobre fotogramas con mosaico respecto a la cabeza principal.
- No hay informacion sobre sesgos demograficos, de genero o de representacion del contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gooner-dan/jav-act-classifier
- Backbone DINOv3 ViT-L/16: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
