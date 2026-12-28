# adambarbato/moji-detect-rfdetr

## Resumen

Moji Detect - RF-DETR es un detector de regiones de texto para manga y comic desarrollado por adambarbato, con este repositorio como variante Apache-2.0 de uso comercial amigable. Está entrenado sobre RF-DETR Large (familia DETR con backbone DINOv2) y clasifica cada region detectada en cinco categorias: burbujas de dialogo, cajas de narracion, texto diegetico, texto libre y efectos de sonido (SFX). Forma parte de la cadena de herramientas del proyecto Yatta, una utilidad de traduccion de manga en preparacion, y se distribuye como fichero ONNX autocontenido de 115,9 MB con entrada RGB de 704x704.

El modelo resuelve la localizacion de texto en paginas de manga monocromo y a color en una unica pasada directa, algo relevante porque los pipelines clasicos de deteccion de texto suelen fallar en SFX estilizados, texto libre y carteles diegeticos. El autor lo presenta como una alternativa a modelos en dominio como Magi o Koharu, con mayor cobertura de pagina completa y tiempos de 18,3 a 25,8 ms por pagina en una RTX 5090, segun sus mediciones zero-shot sobre PopManga, PSImera y mayocream/manga-layout.

Su relevancia practica reside en la licencia Apache-2.0 combinada con un export ONNX ligero: permite integrar la etapa de deteccion de texto en herramientas comerciales de traduccion o indexacion de comics sin dependencias de frameworks pesados, aunque la clasificacion de categorias se plantea como secundaria respecto a la precision de localizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Large (detector basado en DETR con backbone DINOv2, inferencia ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 704x704 RGB) |
| Tipos de cuantizacion | no disponible (se distribuye export ONNX en precision original y checkpoint PyTorch) |
| Idiomas soportados | no disponibles (detecta regiones de texto, sin transcripcion ni reconocimiento de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, fichero unico de 115,9 MB), checkpoint PyTorch (`pytorch/checkpoint_best_ema.pth` con EMA y optimizador eliminado) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos RF-DETR Large, una arquitectura de la familia DETR (transformer con prediccion de cajas en una sola pasada, sin necesidad de anchors ni de NMS obligatorio, aunque el pipeline aplica NMS configurable). El backbone es DINOv2, red de vision auto-supervisada de Meta. El modelo se exporta a ONNX en opset 17 con entrada de 704x704 píxeles en RGB y devuelve detecciones para cinco clases.

No se han publicado en la informacion disponible detalles sobre volumen de datos de entrenamiento, composicion del dataset, proceso de anotacion ni uso de tecnicas de RLHF o DPO (no aplicables directamente a un detector). Si se indica que el modelo fue entrenado para Yatta y que se evalua de forma 100% zero-shot en conjuntos publicos sin solapamiento SHA-256 con los datos de entrenamiento. El repositorio incluye un `config.json` con metadatos de arquitectura, parametros de preprocesado (media, tamano de entrada), mapa de clases y presets de umbrales de postprocesado.

## Capacidades

- Deteccion de regiones de texto en paginas de manga monocromo y comic a color en una sola pasada.
- Clasificacion en cinco categorias: `bubble` (burbujas de dialogo, pensamiento y narracion), `box` (cajas rectangulares de narracion y capitulos), `diegetic` (texto dentro del mundo ficcional: carteles, pantallas, etiquetas), `free` (dialogo sin borde, titulos, anotaciones marginales) y `sfx` (efectos de sonido y onomatopeyas estilizadas).
- Exportacion ONNX con `onnxruntime` o `onnxruntime-gpu`, sin necesidad de instalar PyTorch en produccion.
- Postprocesado configurable mediante presets (`recommended` e `high_precision`) con umbrales por clase y NMS IoU.
- Integracion con `adambarbato/fukidashi-mask` (licencia MIT) para generar mascaras precisas de burbujas y colas a partir de las cajas `bubble`.
- No realiza OCR ni traduccion: solo entrega cajas delimitadoras y etiquetas de clase.

## Casos de uso

- Traduccion automatica de manga: el detector localiza las regiones de texto en cada pagina y las entrega ordenadas al modulo OCR y al traductor en un flujo tipo Yatta; los 704x704 píxeles de entrada permiten procesar paginas completas sin recortes que rompan el contexto de lectura.
- Digitalizacion e indexacion de bibliotecas de comics: procesar lotes de paginas en un pipeline ONNX en CPU o GPU para generar un indice de donde aparece texto, útil en busqueda por contenido o en la reconstruccion de archivos de texto solo.
- Sistemas de lectura accesible: detectar y clasificar las burbujas para reordenar el texto en un sentido de lectura y enviarlo a un lector de pantalla o a una capa de texto superpuesta en un visor.
- Preprocesado para OCR especializado en manga: recortar automaticamente solo las cajas `bubble`, `box` y `free` antes de aplicar un modelo de reconocimiento, evitando falsos positivos por fondos con tramas o degradados.
- Investigacion sobre layout de comics: utilizar las categorias `diegetic`, `free` y `sfx` para estudiar la estructura narrativa o la distribucion de recursos estilisticos en corpus, con la precision de localizacion reportada en PopManga y mayocream/manga-layout.
- Creacion de datasets anotados: generar propuestas automaticas de cajas sobre imagenes nuevas para revision humana en herramientas de etiquetado, acelerando la construccion de corpus propios.
- Filtrado de contenido en plataformas de publicacion de comic: detectar texto embebido en imagenes antes de moderar o clasificar una pagina, junto a un clasificador posterior de categoria.

## Benchmarks y rendimiento

Los resultados publicados por el autor proceden de evaluacion 100% zero-shot sobre tres conjuntos publicos (`PopManga`, `PSImera` y `mayocream/manga-layout`) y se comparan con DEIMv2 (variante no comercial del mismo proyecto), `ogkalu`, Magi en dominio y Koharu en dominio.

| Metrica y conjunto | RF-DETR (este modelo) | DEIMv2 (variante no comercial) | Magi (en dominio) | ogkalu | Otros |
|---|---|---|---|---|---|
| Cobertura de pagina completa `PopManga`, Cov@0.85 / Cov@0.70 | 90,3% / 95,2% | 90,7% / 96,2% | 81,7% / 89,5% | 83,3% / 84,9% | no disponible |
| SFX, texto libre y carteles `PopManga` (5.050 cajas), Cov@0.85 / Cov@0.70 | 73,0% / 85,5% | 74,8% / 89,5% | 55,5% | 43,6% | Koharu 42,1%; comic-text-detector 7,2% |
| Cajas `sfx` `mayocream/manga-layout` (186 cajas), Cov@0.85 / Cov@0.70 | 67,2% / 66,1% | no disponible | no disponible | no disponible | Koharu 43,6% |
| F1 dedicado de clase `sfx` (zero-shot) | 67,5 | 64,2 | no disponible | no disponible | Koharu 58,5 F1 |
| AP@50:95 `bubble + box` en `mayocream/manga-layout` | 57,6 | 64,2 | no disponible | 48,1 | no disponible |
| AP@50:95 en `PSImera` (manga japones) | 74,2 | 75,1 | no disponible | no disponible | no disponible |
| Latencia por pagina (RTX 5090) | 18,3–25,8 ms; 3,3x–4,7x mas rapido que las referencias | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto en la informacion disponible, ya que se trata de un modelo de deteccion visual.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; el ONNX ocupa 115,9 MB y la inferencia sobre una imagen de 704x704 cabria con holgura en cualquier GPU con 2-4 GB de VRAM, aunque no se han publicado mediciones de consumo.
- GPU recomendadas: RTX 5090 para las latencias publicadas (18,3–25,8 ms por pagina). Por tamano, deberia funcionar en RTX 3060/4060/4090, A100 y H100 con `onnxruntime-gpu`.
- Cabe en GPU de consumo: si, con `onnxruntime-gpu`; tambien hay soporte de CPU con `onnxruntime` (sin cifras de latencia publicadas).
- Opciones de despliegue: `onnxruntime` / `onnxruntime-gpu` con el snippet de `hf_hub_download`, ONNX Runtime Server o cualquier runtime compatible con ONNX; tambien se incluye checkpoint PyTorch EMA para reexportar o reajustar. No hay informacion sobre despliegue en vLLM, llama.cpp, Ollama ni TGI (son runtimes de lenguaje, no aplicables a este detector).
- Latencia y throughput: unicamente se reportan los 18,3–25,8 ms/pagina en RTX 5090 del apartado de benchmarks.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Licencia | Contexto / entrada | Rendimiento zero-shot (PopManga Cov@0.85 / Cov@0.70) | Disponibilidad |
|---|---|---|---|---|---|---|
| Moji Detect RF-DETR (este modelo) | RF-DETR Large + DINOv2 | 5 | Apache-2.0 | 704x704 RGB | 90,3% / 95,2% | ONNX + PyTorch, 0,3 GB |
| Moji Detect DEIMv2 (`adambarbato/moji-detect-deimv2`) | DEIMv2 | 5 | no comercial segun la model card | no disponible | 90,7% / 96,2% | disponible en Hugging Face |
| Magi | no disponible | no disponible | no disponible | no disponible | 81,7% / 89,5% (evaluado en dominio) | no disponible en la informacion |
| ogkalu | no disponible | no disponible | no disponible | no disponible | 83,3% / 84,9% | no disponible en la informacion |
| Koharu | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| comic-text-detector | no disponible | no disponible | no disponible | no disponible | no disponible (7,2% en SFX de PopManga) | no disponible en la informacion |

Las cifras de DEIMv2 son superiores en todas las metricas reportadas, pero esta modelo se presenta como la variante Apache-2.0 apta para uso comercial, frente a la licencia no comercial de la alternativa.

## Limitaciones y advertencias

- Clasificacion de categorias secundaria: la model card advierte explicitamente de que el modelo se entreno pensando en la localizacion y que conviene emparejarlo con un clasificador mayor (por ejemplo, un LLM) para etiquetar con precision las regiones detectadas.
- Evaluacion zero-shot y sin cifras de sesgos: no se han publicado analisis de sesgo por estilo artistico, demografia ni tipo de publicacion; las cifras de rendimiento son del propio autor y proceden de tres conjuntos publicos.
- Sin datos de entrenamiento: se desconocen el volumen de paginas, las fuentes y el equilibrio entre clases, lo que limita estimar riesgos de dominio (webtoon chino, manhwa vertical, comics europeos).
- Riesgo de falsos positivos en texturas: no hay informacion sobre tasas de error por escena; los presets `high_precision` existen precisamente para reducir falsos positivos, a costa de cobertura.
- Sin OCR ni multilingue: el modelo no transcribe ni identifica idioma, por lo que no sirve por si solo para traduccion; la fila de idiomas de la model card esta vacia.
- Dependencia de Python y ONNX en el quickstart: el codigo de ejemplo se corta en la model card tras la parte de preprocesado, por lo que la implementacion completa de postprocesado (NMS, conversion de cajas) debe reconstruirse a partir de `config.json`.
- Licencia: Apache-2.0 con implicaciones permisivas, pero el autor vincula la variante no comercial a otro repositorio (DEIMv2); conviene verificar la licencia de ese otro modelo si se plantea su uso.
- Sin garantias de produccion: no hay tests publicados, ni versionado semantico del export ONNX, ni informacion sobre calibracion de umbrales para dominios distintos al manga/comic.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adambarbato/moji-detect-rfdetr
- Variante no comercial (DEIMv2): https://huggingface.co/adambarbato/moji-detect-deimv2
- Mascaras de burbujas (MIT): https://huggingface.co/adambarbato/fukidashi-mask
- Informe completo de benchmarks (enlazado en la model card como `BENCHMARKS.md`): https://huggingface.co/adambarbato/moji-detect-rfdetr/blob/main/BENCHMARKS.md
- Fuentes de las imagenes de ejemplo: https://www.pixiv.net/en/artworks/147414319, https://www.pixiv.net/en/artworks/145660964, https://www.pixiv.net/en/artworks/153022463, https://www.pixiv.net/en/artworks/141883291
