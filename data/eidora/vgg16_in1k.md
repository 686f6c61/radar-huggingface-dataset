# EIDORA/VGG16_IN1k

## Resumen

VGG16_IN1k es un paquete ONNX publicado por EIDORA que expone VGG-16 como extractor de embeddings de imagen en lugar de como clasificador de ImageNet. El modelo subyacente es la red convolucional VGG-16 de Simonyan y Zisserman (2014), en su variante `IMAGENET1K_V1` de TorchVision, entrenada desde cero sobre ImageNet-1K para clasificación supervisada en 1.000 categorías. EIDORA no reentrena los pesos: toma el checkpoint de clasificación y devuelve la activación de la segunda capa totalmente conectada tras ReLU, un vector de 4.096 dimensiones por imagen.

El interés practico es disponer de un extractor de caracteristicas "clasico" listo para produccion en formato ONNX (opset 17) con preprocesado integrado, de modo que se puedan comparar caracteristicas densas de una CNN totalmente conectada frente a embeddings de pooling o de transformers visuales. El paquete declara proveedores de ejecucion CUDA, CoreML y CPU, y una entrada fija de 224 x 224 pixeles.

Conviene subrayar que no es un modelo generativo ni multimodal: no hay texto, no hay tokenizador y no hay ventana de contexto linguistica. Es una pieza de infraestructura para pipelines de similitud y recuperacion visual, con un peso de repositorio de unos 0,5 GB y un uso declarado orientado a fotografias de archivo, reproducciones e imagenes de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional con filtros 3 x 3 repetidos (VGG-16) |
| Parametros totales | no disponible (VGG-16 canonico: ~138 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 224 x 224 px) |
| Tipos de cuantizacion | no disponible (pesos en float32; el paquete no declara variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; sin capacidades linguisticas) |
| Licencia | `other` (codigo TorchVision BSD-3-Clause; los pesos preentrenados y los datos de ImageNet no quedan resueltos por esa licencia) |
| Formato de pesos | ONNX, opset 17; entrada `pixel_values` float32 `[batch, 3, 224, 224]`; salida `embedding` float32 `[batch, 4096]` |
| Dimension del embedding | 4.096 (segunda capa FC tras ReLU) |
| Normalizacion de salida | L2; comparacion por similitud coseno |
| Preprocesado | Redimensionar lado corto a 256, recorte central 224 x 224, interpolacion bilineal, NCHW, truncado de redondeo |
| Normalizacion de pixeles | Escala 0,00392156862745098; media [0,485, 0,456, 0,406]; desviacion [0,229, 0,224, 0,225] |
| Proveedores de ejecucion declarados | CUDA, CoreML, CPU |
| Version del paquete | 0.2.0 (EIDORA minimo 0.1.0) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

VGG-16 es una red convolucional profunda que apila bloques de convoluciones 3 x 3 con stride 1 y padding 1, intercalando max-pooling 2 x 2, y termina en tres capas totalmente conectadas. EIDORA interviene en la cabeza: en lugar de devolver las probabilidades de las 1.000 clases de ImageNet, expone la segunda capa FC despues de ReLU, de 4.096 dimensiones, que actua como descriptor global de la imagen. El paquete incluye el preprocesado (redimensionado, recorte central, conversion a RGB, fondo negro para transparencias y normalizacion por media y desviacion) dentro del flujo de ejecucion, de modo que el usuario solo aporta ficheros de imagen.

No hay entrenamiento nuevo declarado: los pesos son el checkpoint `IMAGENET1K_V1` de TorchVision, entrenado desde cero con la receta simplificada de esa libreria sobre ImageNet-1K para clasificacion supervisada. Es importante no confundirlo con la variante `IMAGENET1K_FEATURES`, que es un checkpoint distinto. No se documentan fases de RLHF, DPO ni ajuste contrastivo: el espacio de embeddings hereda las caracteristicas de una red entrenada para clasificar, no para recuperacion, lo que condiciona su comportamiento en tareas de similitud.

## Capacidades

- Extraccion de embeddings de imagen: un vector float32 de 4.096 dimensiones por imagen, pensado para comparacion mediante similitud coseno tras normalizacion L2.
- Procesamiento por lotes: el tensor de entrada admite dimension `batch` en `pixel_values`, con salida `[batch, 4096]`.
- Preprocesado integrado: orientacion EXIF aplicada, conversion a RGB, transparencias sobre fondo negro, redimensionado y normalizacion automaticos.
- Formatos de entrada admitidos: JPEG, PNG, BMP, GIF, TIFF y WebP; solo se lee el primer fotograma de imagenes animadas y la primera pagina de imagenes multipagina.
- Controles avanzados de preparacion: modo de redimensionado, interpolacion, posicion del recorte, tamano del lado corto y fondo de transparencia, con los valores por defecto preservados.
- Ejecucion en CUDA, CoreML y CPU segun el runtime instalado, el sistema operativo y el hardware.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni audio. No es un modelo multimodal ni linguistico.

## Casos de uso

- Busqueda visual en archivos fotograficos: indexar un fondo documental calculando el embedding de 4.096 dimensiones de cada imagen y recuperar las mas cercanas por similitud coseno; el preprocesado integrado evita construir un pipeline propio de normalizacion.
- Deteccion de duplicados y reproducciones: comparar fotografias de archivo con reproducciones o copias para agrupar variantes de una misma imagen, aprovechando que el modelo esta pensado para material de archivo y objetos.
- Linea base en experimentos de representacion visual: usar la salida FC2 como referencia "clasica" frente a caracteristicas de pooling o de transformers visuales en un estudio comparativo de descriptores.
- Clasificacion por vecino mas cercano: construir un indice de embeddings sobre un conjunto etiquetado y asignar etiquetas por k-NN, sin reentrenar la red.
- Agrupamiento y exploracion de colecciones: reducir dimensionalidad del embedding y agrupar imagenes para revision manual de lotes, sin inferir autoría, fecha ni procedencia a partir de los grupos.
- Recuperacion dentro de una aplicacion de escritorio o movil: el paquete declara CoreML y CPU como proveedores, lo que permite ejecucion local en equipos sin GPU dedicada para colecciones moderadas.
- Filtrado previo en pipelines de catalogacion: descartar imagenes casi identicas antes de un paso de anotacion humana o de un modelo mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (mAP, recall@k), de clasificacion lineal sobre el embedding ni comparaciones cuantitativas con otros extractores.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia de orden de magnitud, VGG-16 en float32 ocupa del orden de medio gigabyte de pesos, coherente con el tamano del repositorio de 0,5 GB; el consumo real depende del tamano de lote y del runtime.
- GPU recomendadas: no disponible. El paquete declara CUDA como proveedor, pero no especifica modelos de GPU ni memoria minima.
- GPU de consumo: no hay datos publicados que confirmen que quepa en tarjetas consumer concretas; el modelo es una CNN de 2014 con capas FC grandes, historicamente mas costosa en memoria y computo que arquitecturas posteriores.
- Opciones de despliegue: ONNX Runtime con los proveedores CUDA, CoreML o CPU; la aplicacion EIDORA como entorno de ejecucion (version minima 0.1.0, paquete 0.2.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/VGG16_IN1k | no disponible (VGG-16 canonico ~138 M) | 224 x 224 px | 4.096 dim, L2 | `other` (BSD-3-Clause en codigo; pesos sin resolver) | ONNX en Hugging Face |
| torchvision vgg16 (`IMAGENET1K_V1`) | ~138 M (referencia externa) | 224 x 224 px | clasificador de 1.000 clases | BSD-3-Clause para el codigo | PyTorch via torchvision |
| torchvision vgg16 (`IMAGENET1K_FEATURES`) | ~138 M (referencia externa) | 224 x 224 px | caracteristicas de pooling | BSD-3-Clause para el codigo | PyTorch via torchvision |
| Extractores tipo ResNet o ViT | no disponible | variable | variable | variable | no disponible |

La comparacion se limita a las variantes de la propia familia VGG-16 de TorchVision, que son las unicas referenciadas en la informacion disponible. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Los pesos se entrenaron para clasificacion en ImageNet-1K, no para similitud de archivo; la model card advierte explicitamente que las caracteristicas no se ajustaron para ese fin.
- Riesgo de interpretacion erronea: la similitud en el espacio de embeddings no establece sujeto, autoria, fecha ni procedencia compartidos. La propia documentacion pide inspeccionar las imagenes originales antes de sacar conclusiones.
- La calidad de la imagen afecta a la similitud: bordes, fondos, danos y calidad de reproduccion pueden alterar los resultados; conviene recortar detalles individuales cuando deban compararse por separado.
- El recorte central de 224 x 224 puede excluir la parte relevante de la imagen si el encuadre no esta centrado; los controles avanzados permiten ajustarlo, pero cambiar los valores modifica los embeddings y rompe la comparabilidad con indices ya construidos.
- Solo se procesa el primer fotograma de imagenes animadas y la primera pagina de documentos multipagina; el resto debe exportarse como ficheros independientes.
- No admite PDF ni otros formatos documentales: hay que convertir las paginas a imagen antes de la inferencia.
- Licencia ambigua para uso comercial: el paquete declara `license: other`; la licencia BSD-3-Clause de TorchVision cubre el codigo, pero no resuelve por si sola los terminos de los pesos preentrenados ni de los datos de ImageNet. Es necesario revisar las condiciones del checkpoint original antes de redistribuir.
- La red es grande y puede resultar poco practica en hardware limitado, segun la propia model card.
- El modelo no tiene capacidades linguisticas ni multimodales; no debe emplearse en tareas de texto, razonamiento o agentes.
- La lista de proveedores de ejecucion declarados no implica que cada uno haya sido probado; depende del runtime, del sistema operativo y del hardware instalados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/VGG16_IN1k
- Configuracion del paquete: https://huggingface.co/EIDORA/VGG16_IN1k/blob/main/config.yaml
- Paper de referencia (VGG): https://arxiv.org/abs/1409.1556
- Checkpoint de origen en TorchVision: https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.vgg16.html
- Pesos preentrenados `IMAGENET1K_V1`: https://download.pytorch.org/models/vgg16-397923af.pth
- Receta de entrenamiento de TorchVision: https://github.com/pytorch/vision/tree/main/references/classification#alexnet-and-vgg
- Sitio web de EIDORA: https://www.eidora.org/
