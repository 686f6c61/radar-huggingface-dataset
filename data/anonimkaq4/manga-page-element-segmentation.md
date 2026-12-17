# anonimkaq4/manga-page-element-segmentation

## Resumen

El modelo `anonimkaq4/manga-page-element-segmentation` es un modelo de segmentacion de instancias basado en YOLO11 (Ultralytics) especializado en paginas de manga. Lo desarrolla el usuario anonimkaq4 y resuelve un problema concreto de vision por computador: detectar y segmentar de forma simultanea tres tipos de elementos en una pagina de manga, a saber, personajes (`character`), paneles o marcos (`frame`) y bocadillos de dialogo (`speech_bubble`). Cada deteccion devuelve mascara de instancia, caja delimitadora, etiqueta de clase y puntuacion de confianza.

El checkpoint recomendado es `snapshots/yolo11m_1024_synthetic_mangaseg/best.safetensors`, derivado de `yolo11m-seg.pt` y entrenado durante 33 epocas. Se evaluo a 1024 px sobre 784 paginas reservadas de MangaSeg/Manga109-s, obteniendo un Mask mAP50 de 0,8689 y un Mask mAP50-95 de 0,6620. El repositorio ocupa 0,3 GB e incluye tambien variantes YOLO11s y YOLO11m mas antiguas para comparacion.

Su relevancia actual radica en que cubre un pipeline tipico de analisis de comics (segmentacion de paneles, localizacion de personajes y aislamiento de bocadillos para OCR) en un unico modelo ligero, desplegable en GPU de consumo, con pesos en formato safetensors y arquitectura YOLO11 estandar de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), tarea de instance segmentation; base `yolo11m-seg` en el checkpoint recomendado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de inferencia recomendada 1024 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | other (sujeta a las licencias de Ultralytics, MangaSeg y Manga109-s) |
| Formato de pesos | safetensors (solo pesos; arquitectura en YAML y nombres de clase en metadatos del safetensors) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante de segmentacion de instancias (`yolo11m-seg` y `yolo11s-seg`), una red de deteccion de una sola etapa con rama de prediccion de mascaras. Los ficheros `.safetensors` almacenan unicamente los pesos; la arquitectura se describe mediante los YAML `yolo11m-seg.yaml` y `yolo11s-seg.yaml`, y los nombres de clase se guardan en los metadatos del safetensors. Las clases son `0: character`, `1: frame` y `2: speech_bubble`.

El entrenamiento combina tres fuentes de datos: un dataset sintetico de segmentacion de paginas de manga (`anonimkaq4/synthetic-manga-page-segmentation-sharded`), Manga109-s (`hal-utokyo/Manga109-s`) y MangaSeg (`MS92/MangaSegmentation`). El checkpoint recomendado se entreno 33 epocas a partir de `yolo11m-seg.pt`; existen tambien snapshots YOLO11m (epoca 15) y YOLO11s (epoca 18). No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de RLHF/DPO (no aplicables a un modelo de vision). La innovacion principal es la combinacion de un detector-segmentador YOLO11 ligero con anotaciones especificas de manga para tres clases de alto valor practico.

## Capacidades

- Segmentacion de instancias de tres clases: `character` (personaje visible), `frame` (panel o marco de manga) y `speech_bubble` (bocadillo de dialogo).
- Devuelve por cada objeto mascara de instancia, caja delimitadora, etiqueta de clase y puntuacion de confianza.
- Segmentacion de paneles para dividir una pagina en marcos antes de analisis de orden de lectura o procesamiento por panel.
- Localizacion de personajes para recorte, analisis de composicion o edicion consciente de personajes.
- Deteccion de bocadillos para enviar regiones de dialogo a OCR o excluirlas del procesamiento de ilustracion.
- Inferencia configurable en resolucion (recomendado 1024 px) y umbral de confianza (ejemplo del autor con `conf=0.25`).
- Integracion con la libreria Ultralytics (`YOLO(config, task="segment")`) y carga de pesos con `safetensors`.
- No dispone de capacidades linguisticas, tool calling, agentes ni modo de razonamiento (es un modelo de vision puro).

## Casos de uso

- Digitalizacion y traduccion de manga: el modelo segmenta los bocadillos (`speech_bubble`, Mask mAP50 de 0,9908) para recortar las regiones de dialogo y pasarlas a un motor de OCR; la alta precision en esta clase lo hace adecuado para pipelines de traduccion automatica.
- Extraccion de paneles para lectura guiada: la clase `frame` (Mask mAP50 de 0,8427) permite dividir una pagina en paneles y alimentar un sistema de orden de lectura o de presentacion panel a panel en lectores digitales.
- Analisis de composicion y personajes: la clase `character` (Mask mAP50 de 0,7731) sirve para localizar personajes, medir su presencia por panel o generar recortes para estudios de estilo y composicion.
- Edicion y retoque asistido: al excluir las regiones de bocadillo del procesamiento de ilustracion, se pueden aplicar filtros, reescalado o colorizacion solo al arte sin alterar el texto.
- Indexacion y busqueda de paginas: generar metadatos estructurados (numero de paneles, personajes y bocadillos por pagina) para catalogar colecciones y habilitar busquedas por estructura de pagina.
- Preprocesado para modelos posteriores: usar las mascaras como entrada de modelos de descripcion de escenas, clasificacion de genero o deteccion de dialogue para tareas de vision-lenguaje sobre comics.
- Control de calidad en escaneo: detectar paginas mal segmentadas o con paneles incompletos comparando el numero y area de paneles detectados frente a umbrales esperados.

## Benchmarks y rendimiento

Resultados del checkpoint recomendado (`snapshots/yolo11m_1024_synthetic_mangaseg/best.safetensors`), evaluado a 1024 px sobre 784 paginas reservadas de MangaSeg/Manga109-s:

| Checkpoint | Modelo base | Epoca | Mask mAP50 | Mask mAP50-95 |
|---|---|---:|---:|---:|
| `yolo11m_1024_synthetic_mangaseg/best.safetensors` (recomendado) | `yolo11m-seg.pt` | 33 | 0,8689 | 0,6620 |
| `yolo11m_1024_b2/manga-yolo11m-seg-validation-best.safetensors` | `yolo11m-seg.pt` | 15 | 0,8742 | 0,6078 |
| `yolo11s_1024_b8/manga-yolo11s-seg-validation-best.safetensors` | `yolo11s-seg.pt` | 18 | 0,8649 | 0,5895 |

Desglose por clase del checkpoint recomendado:

| Clase | Mask mAP50 | Mask mAP50-95 |
|---|---:|---:|
| `character` | 0,7731 | 0,5829 |
| `frame` | 0,8427 | 0,5164 |
| `speech_bubble` | 0,9908 | 0,8867 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,3 GB y el modelo base es YOLO11m-seg, por lo que la inferencia a 1024 px es viable en GPU de consumo con varios GB de VRAM (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo, cabe en GPUs consumer tipo RTX 3060/4070/4090 y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, al tratarse de un YOLO11m-seg ligero; el autor no publica requisitos minimos concretos.
- Opciones de despliegue: Ultralytics (`YOLO(config, task="segment")`), con pesos cargados desde safetensors; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia interna, el propio repositorio incluye tres checkpoints comparables entre si (YOLO11m recomendado, YOLO11m epoca 15 y YOLO11s epoca 18), cuyos resultados se recogen en la tabla de benchmarks. No se han publicado comparaciones frente a otros modelos de segmentacion de manga en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento se apoya en Manga109-s y MangaSeg, por lo que el rendimiento puede degradarse en estilos de manga no representados en esos datasets.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de instancias, especialmente en la clase `character` (Mask mAP50-95 de 0,5829) y en `frame` (Mask mAP50-95 de 0,5164).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni idiomas, solo imagenes.
- Restricciones de licencia: la licencia es `other` y el modelo se entreno con anotaciones MangaSeg derivadas de Manga109-s. El repositorio no incluye ni concede derechos sobre las imagenes originales de Manga109-s ni sobre las anotaciones MangaSeg. Es obligatorio revisar y cumplir las licencias de MangaSeg, Manga109-s y Ultralytics antes de usar los datasets subyacentes, publicar imagenes o resultados derivados, redistribuir el checkpoint o usarlo comercialmente. Si se usan imagenes de MangaSeg o resultados visuales derivados, debe incluirse el credito "Copyrighted by Minshan Xie".
- Caveats para produccion: los `.safetensors` contienen solo pesos; es necesario descargar tambien el YAML de arquitectura y reconstruir los nombres de clase desde los metadatos del safetensors. El autor recomienda inferencia a 1024 px, lo que condiciona el coste computacional. No se documentan requisitos de hardware, latencias ni cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anonimkaq4/manga-page-element-segmentation
- Dataset sintetico: https://huggingface.co/datasets/anonimkaq4/synthetic-manga-page-segmentation-sharded
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Dataset MangaSeg: https://huggingface.co/datasets/MS92/MangaSegmentation
- Paper MangaSeg (CVPR 2025): Xie, Minshan; Lin, Jian; Liu, Hanyuan; Li, Chengze; Wong, Tien-Tsin, "Advancing Manga Analysis: Comprehensive Segmentation Annotations for the Manga109 Dataset"
- Paper Manga109 (IEEE MultiMedia 2020): Aizawa, Kiyoharu et al., "Building a Manga Dataset Manga109 with Annotations for Multimedia Applications", doi:10.1109/MMUL.2020.2987895
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
