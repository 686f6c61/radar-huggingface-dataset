# muscgab/manga-layout-experiments

## Resumen

Manga Layout Experiments es un repositorio de modelos de referencia orientados a la deteccion de elementos estructurales en paginas de manga: texto, efectos sonoros (onomatopeyas), bocadillos y paneles. Lo desarrolla el usuario muscgab y se publica bajo el paraguas de Hugging Face con la etiqueta de pipeline object-detection. El repositorio agrupa dos variantes con pesos y runtimes separados: DINO-CPT Manga Layout, que devuelve cajas delimitadoras con puntuaciones, y R34 x R41, que ademas genera una mascara de glifos a nivel de pagina.

El modelo se construye sobre facebook/dinov3-vitb16-pretrain-lvd1689m (un ViT-B/16 de DINOv3) y sobre mayocream/koharu-layout-highres, y se afina con los conjuntos hal-utokyo/Manga109-s y mayocream/manga109-segmentation. Su relevancia practica esta en automatizar tareas de preprocesado para traduccion, catalogacion y digitalizacion de manga, donde la deteccion fiable de texto y bocadillos es un paso previo obligatorio.

El repositorio ocupa 0,6 GB y esta etiquetado como experimental ("experiments"), con 57 descargas y 3 likes en el momento de la consulta. No hay informacion publicada sobre idiomas soportados ni sobre el numero exacto de parametros del cabezal de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos basado en backbone ViT-B/16 (DINOv3, facebook/dinov3-vitb16-pretrain-lvd1689m) con cabezal de deteccion; variante R34 x R41 anade salida de mascara de glifos |
| Parametros totales | no disponible (repo de 0,6 GB; el backbone ViT-B/16 ronda los 86 M, pero el total del detector no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la deteccion de texto es independiente del idioma, pero no se declara) |
| Licencia | per-model-licenses (DINO-CPT bajo licencia DINOv3; R34 x R41 bajo Apache 2.0), con NOTICE de atribucion |
| Formato de pesos | safetensors; config.json en la raiz para DINO-CPT |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer de vision (ViT-B/16 de DINOv3, preentrenado en LVD-1689M) y anade un cabezal de deteccion de objetos que produce cajas y puntuaciones para cuatro clases: texto, onomatopeyas, bocadillos y paneles. La variante R34 x R41 incorpora ademas una rama de segmentacion que genera una mascara de glifos a nivel de pagina completa, lo que permite separar el texto del ruido visual del fondo.

El ajuste fino se realiza sobre Manga109-s (anotaciones de paginas de manga japones) y manga109-segmentation. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). El modelo base secundario es mayocream/koharu-layout-highres, lo que sugiere una inicializacion o destilacion desde un detector de layout previo. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Deteccion de cajas delimitadoras con puntuacion para texto, efectos sonoros, bocadillos y paneles en paginas de manga.
- Segmentacion de glifos a nivel de pagina (solo en la variante R34 x R41), util para aislar caracteres del fondo.
- Procesamiento de imagenes de pagina completa, no de recortes aislados.
- Salida compatible con pipelines de object-detection (pipeline_tag: object-detection).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No se declaran capacidades multilingues explicitas ni modo thinking, vision adicional o audio.

## Casos de uso

- Preprocesado para traduccion automatica de manga: el detector localiza bocadillos y texto para recortarlos y enviarlos a un OCR o a un traductor; la mascara de glifos de R34 x R41 ayuda a limpiar el fondo antes del OCR.
- Catalogacion y busqueda de paginas: extraer cajas de paneles y bocadillos permite indexar paginas por estructura y facilitar la busqueda visual en archivos grandes.
- Deteccion de onomatopeyas para edicion: identificar efectos sonoros permite aplicarles un tratamiento tipografico diferenciado en procesos de remaquetado o localizacion.
- Segmentacion de paneles para reflow digital: las cajas de panel sirven para reordenar la lectura en visores adaptativos o en formatos web.
- Control de calidad de escaneos: comparar las cajas detectadas con las esperadas permite detectar paginas mal escaneadas, rotadas o con elementos cortados.
- Extraccion de mascaras de glifos para limpieza de fondos: la salida de R34 x R41 facilita eliminar texto de imagenes para reutilizar el arte en nuevas ediciones.
- Investigacion en analisis de documentos manga: servir como linea base reproducible sobre Manga109-s para comparar detectores de layout.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|---|
| DINO-CPT Manga Layout | box AP | 78,88 % | 722 paginas de validacion |
| R34 x R41 | box AP | 78,16 % | mismas 722 paginas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de texto, al no ser un modelo de lenguaje. Tampoco se aportan metricas de segmentacion (IoU, Dice) para la mascara de glifos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con un backbone ViT-B/16 y un repo de 0,6 GB, la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos en precision FP16.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para inferencia por lotes pequenos; A100 o H100 solo si se procesan lotes grandes de paginas en paralelo.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060/4090 y equivalentes.
- Opciones de despliegue: carga via PyTorch y Transformers (libreria declarada: pytorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Manga Layout Experiments (DINO-CPT) | Detector de objetos (ViT-B/16) | no disponible | no aplica | 78,88 % box AP | DINOv3 |
| Manga Layout Experiments (R34 x R41) | Detector + segmentacion de glifos | no disponible | no aplica | 78,16 % box AP | Apache 2.0 |
| mayocream/koharu-layout-highres | Detector de layout manga | no disponible | no aplica | no disponible | no disponible |
| Detectores genericos tipo YOLO/DETR afinados en manga | Detector de objetos | variable | no aplica | no disponible | variable |

No se dispone de datos publicados que permitan una comparacion cuantitativa con alternativas fuera del propio repositorio.

## Limitaciones y advertencias

- Es un repositorio experimental; el autor lo etiqueta como "experiments" y no garantiza estabilidad de API ni de pesos.
- La licencia es mixta: DINO-CPT hereda la licencia DINOv3 (revisar terminos para uso comercial) y R34 x R41 es Apache 2.0; es obligatorio consultar el NOTICE antes de desplegar.
- No se declaran sesgos conocidos, pero el entrenamiento sobre Manga109-s puede sobrerrepresentar estilos y generos del manga japones y fallar en otros estilos (webtoon, comic occidental, manga experimental).
- Riesgo de falsos positivos y negativos en paginas con tramas densas, texto sobre fondos complejos o bocadillos no convencionales; no hay metricas de robustez publicadas.
- No es un modelo de lenguaje: no genera texto ni responde a instrucciones; cualquier uso conversacional requerira un pipeline externo.
- No se documentan limitaciones de contexto ni de idioma porque no aplican, pero tampoco se garantiza el rendimiento en idiomas distintos del japones.
- El rendimiento reportado (78,88 % box AP) procede de 722 paginas de validacion del propio autor; no hay validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/muscgab/manga-layout-experiments
- Guia de inferencia DINO-CPT: https://huggingface.co/muscgab/manga-layout-experiments/blob/main/dino-cpt/USAGE.md
- Guia de inferencia R34 x R41: https://huggingface.co/muscgab/manga-layout-experiments/blob/main/r34-r41/USAGE.md
- Aviso de licencias: https://huggingface.co/muscgab/manga-layout-experiments/blob/main/NOTICE
- Modelo base DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Modelo base Koharu layout: https://huggingface.co/mayocream/koharu-layout-highres
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Dataset de segmentacion: https://huggingface.co/datasets/mayocream/manga109-segmentation
