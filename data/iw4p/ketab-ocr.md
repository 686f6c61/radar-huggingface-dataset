# iw4p/ketab-ocr

## Resumen

Ketab OCR es un reconocedor óptico de caracteres (OCR) especializado en texto persa (farsi) impreso, desarrollado por el usuario iw4p. Se trata de un modelo pequeño y ligero: 5,6 millones de parámetros, distribuido en formato ONNX, que recibe como entrada la imagen de una única línea de texto y devuelve la cadena Unicode correspondiente. Su diseño prioriza la velocidad y la ejecución en CPU, alcanzando aproximadamente 50 líneas por segundo en la CPU de un portátil Apple M4, lo que lo hace apto para entornos sin GPU.

El modelo resuelve un problema concreto: la digitalización de libros y documentos impresos en persa, un idioma con escasa cobertura en las herramientas OCR generalistas. Frente a soluciones como Tesseract, EasyOCR o PaddleOCR, el autor reporta tasas de error de carácter notablemente inferiores en conjuntos de prueba públicos de texto persa moderno y de libros antiguos. La versión actual del repositorio incluye dos variantes (`v3` y `v4`) con fortalezas distintas según el tipo de material.

El proyecto se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 0,1 GB, e incluye tanto los pesos ONNX para inferencia como pesos en safetensors para reentrenamiento. Está pensado como una pieza de un pipeline OCR mayor: el modelo no realiza segmentación de páginas ni detección de líneas, por lo que debe integrarse con un paso previo de layout y segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para reconocimiento de texto en línea; detalles no publicados) |
| Parametros totales | 5,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de una línea de texto; sin contexto de secuencia documentado) |
| Tipos de cuantizacion | no disponible (se distribuye directamente en ONNX) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`models/<version>.onnx`) y safetensors (`pytorch/<version>.safetensors`) |

## Arquitectura y entrenamiento

La información publicada no detalla la arquitectura interna del modelo más allá de su naturaleza como reconocedor de líneas de texto y su empaquetado en ONNX. Se sabe que opera sobre una imagen de una sola línea con texto oscuro sobre fondo claro, recorta automáticamente los márgenes en blanco sobrantes (comportamiento desactivable con `crop=False`) y emite texto Unicode. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, por lo que estos puntos quedan como no disponibles.

Sí se documenta el proceso de ajuste fino: el repositorio incluye el script `train/finetune.py`, que parte de los pesos `pytorch/<version>.safetensors` y genera un modelo `.onnx` cargable por la librería. El autor indica que ningún par imagen-etiqueta de los conjuntos de prueba empleados en los benchmarks se utilizó para entrenamiento, y que se excluyeron 396 líneas de OpenITI cuyo texto aparecía en el corpus de entrenamiento, lo que sugiere un cuidado explícito por evitar contaminación entre train y test.

## Capacidades

- Reconocimiento de texto impreso persa (farsi) a partir de la imagen de una línea, con salida en Unicode.
- Procesamiento por lotes de varias líneas mediante `read_many`, útil para canalizar páginas segmentadas.
- Recorte automático de márgenes en blanco para normalizar la entrada.
- Dos variantes con perfiles diferenciados: `v3` optimizada para impresión moderna y números; `v4` optimizada para fuentes mixtas y libros antiguos.
- Ejecución en CPU sin GPU, con un rendimiento aproximado de 50 líneas por segundo en un Apple M4.
- Interfaz de línea de comandos (`ketab-ocr line1.png line2.png --version v3`) además de la API de Python.
- No soporta escritura manual, ni segmentación de páginas, ni detección de layout, ni tool calling, ni razonamiento multi-paso.

## Casos de uso

- Digitalización de libros impresos en persa: tras segmentar cada página en líneas con una herramienta de layout, el modelo reconoce cada línea y permite reconstruir el texto completo; la variante `v4` está pensada específicamente para libros antiguos con fuentes mixtas.
- Procesamiento de documentos administrativos y formularios persas: la variante `v3`, con mejor rendimiento en números, resulta adecuada para extraer importes, fechas y códigos de documentos escaneados.
- Construcción de corpus textuales para investigación lingüística: el bajo coste computacional (CPU, 5,6 M de parámetros) permite procesar grandes volúmenes de escaneos en servidores sin GPU.
- Digitalización de prensa histórica y archivos: el modelo cubre texto impreso de libros y documentos, aunque no cabeceras decorativas ni caligrafía, por lo que conviene combinarlo con revisión humana en esas zonas.
- Indexación y búsqueda full-text sobre archivos escaneados: el texto reconocido puede alimentar un motor de búsqueda o un pipeline de recuperación de información en persa.
- Integración en aplicaciones de accesibilidad o traducción: el texto extraído de una imagen puede enviarse a un sistema de traducción o síntesis de voz, con el modelo actuando como primer eslabón del pipeline.
- Ajuste fino sobre dominios propios: gracias al script de fine-tuning y a los pesos safetensors, una organización puede adaptar el modelo a su tipografía o colección documental concreta y desplegarlo en ONNX.

## Benchmarks y rendimiento

Tasa de error de carácter en porcentaje (menor es mejor) sobre conjuntos de prueba públicos. En negrita, el mejor resultado de cada columna.

| Modelo | Arshasb | IDPL-PFOD | OpenITI | OpenITI (sin signos vocálicos) |
|---|---:|---:|---:|---:|
| `v3` (este repo) | **0,08** | 4,18 | 6,07 | 3,99 |
| `v4` (este repo) | 0,14 | **3,95** | 6,71 | 3,71 |
| ParisaOCR | 0,48 | 5,47 | **4,77** | **2,58** |
| Microscopy | 0,38 | 5,26 | 6,45 | 4,89 |
| Tesseract (fas) | 1,36 | 16,22 | 11,24 | 9,77 |
| EasyOCR | – | – | 12,25 | 10,96 |
| PaddleOCR v5 | – | – | 13,96 | 13,37 |

Notas sobre los conjuntos: Arshasb contiene 5.382 líneas (excluidas las de solo número de página); IDPL-PFOD, 5.799 líneas (excluidas las marcadas como cortadas en el borde); OpenITI emplea 2.258 de sus 2.777 líneas, con 196 imágenes cortadas y 62 etiquetas con letras intercambiadas descartadas. El modelo persa de Kraken no se incluye porque fue entrenado sobre OpenITI.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no necesarias. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa frente a CPU dado el tamaño del modelo.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,1 GB y el modelo tiene 5,6 M de parámetros.
- Opciones de despliegue: ONNX Runtime a través de la librería `ketab-ocr` (instalable con `pip install ketab-ocr`), o carga directa del archivo `.onnx` con cualquier runtime compatible con ONNX.
- Latencia y throughput: aproximadamente 50 líneas por segundo en la CPU de un Apple M4, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | CER en OpenITI |
|---|---|---|---|---|---|
| Ketab OCR `v3` | 5,6 M | persa | Apache 2.0 | ONNX, safetensors | 6,07 |
| ParisaOCR | no disponible | persa | no disponible | no disponible | 4,77 |
| Tesseract (fas) | no disponible | persa (entre muchos) | Apache 2.0 | no disponible | 11,24 |
| EasyOCR | no disponible | multilingüe | Apache 2.0 | PyTorch | 12,25 |
| PaddleOCR v5 | no disponible | multilingüe | Apache 2.0 | PaddlePaddle | 13,96 |

Ketab OCR destaca por su tamaño reducido y su ejecución en CPU, con un rendimiento muy superior a las herramientas generalistas en texto persa moderno. ParisaOCR obtiene mejores resultados en OpenITI (especialmente ignorando signos vocálicos), mientras que Ketab OCR domina en Arshasb e IDPL-PFOD. Los datos de parámetros y licencia de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce texto impreso; no soporta escritura manual.
- Procesa una única línea por imagen: requiere un paso previo de segmentación de páginas y detección de líneas.
- No incluye análisis de layout ni segmentación de página.
- No se ha evaluado en cabeceras decorativas ni caligrafía, que quedan fuera de los benchmarks.
- La variante `v4` tiene un problema conocido: un cero dibujado como círculo pequeño puede leerse como ۵.
- El rendimiento en OpenITI es inferior al de ParisaOCR, y las etiquetas de ese conjunto omiten signos vocálicos, lo que penaliza a los modelos que sí los leen.
- Solo cubre el idioma persa; no hay soporte multilingüe documentado.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento en dominios distintos del impreso.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los conjuntos de datos empleados en el ajuste fino si se redistribuye un modelo derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iw4p/ketab-ocr
- Repositorio de código: https://github.com/iw4p/ketab-ocr
- Script de ajuste fino: https://github.com/iw4p/ketab-ocr#train-on-your-own-data
