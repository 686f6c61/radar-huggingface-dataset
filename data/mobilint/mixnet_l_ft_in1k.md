# mobilint/mixnet_l_ft_in1k

## Resumen

`mobilint/mixnet_l_ft_in1k` es una conversión a formato MXQ del conocido clasificador de imágenes MixNet-L, originalmente publicado por Ross Wightman en la biblioteca `timm` (PyTorch Image Models) y entrenado sobre ImageNet-1k. El modelo lo redistribuye Mobilint, fabricante de aceleradores de inferencia (familia Aries-RB), con el objetivo de ofrecer un checkpoint listo para ejecutarse en su toolchain y hardware propietarios.

MixNet es una familia de redes convolucionales que combina convoluciones depthwise de distintos tamaños de kernel (3x3, 5x5 y 7x7) en cada bloque, buscando un mejor compromiso entre precisión y coste computacional que MobileNetV3 o EfficientNet. La variante `l` (large) es la de mayor capacidad de la familia, con aproximadamente 7,3 millones de parámetros.

Su relevancia es acotada: no es un modelo nuevo ni un lanzamiento de frontera, sino un artefacto de despliegue para quien vaya a ejecutar clasificación de imágenes en aceleradores Mobilint. Para el resto de usuarios, el checkpoint original de `timm` es la referencia canónica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixNet-L (CNN con convoluciones depthwise mixtas 3x3/5x5/7x7) |
| Parametros totales | no disponible en la informacion proporcionada (MixNet-L de timm: ~7,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | MXQv7 compilado; modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (20 641 913 bytes, SHA-256 `0f5f685db372a7daee3b1213238dea5c82296f4c19c389dd5c231d791ed23550`) |

## Arquitectura y entrenamiento

El modelo es un MixNet-L estándar de `timm`, una CNN de clasificación de imágenes con 1 000 clases de salida (ImageNet-1k). La innovación de MixNet respecto a MobileNetV3 consiste en sustituir la convolución depthwise única por un bloque "mixed depthwise convolution" que concatena kernels de 3x3, 5x5 y 7x7 en el mismo mapa de canales, repartiendo los canales entre los distintos tamaños. Esto amplía el campo receptivo efectivo sin aumentar proporcionalmente los FLOPs.

El entrenamiento original es el de `timm` (`mixnet_l.ft_in1k`), es decir, preentrenamiento y fine-tuning sobre ImageNet-1k con las recetas de aumento de datos y optimización de la biblioteca. La model card no documenta el número de tokens/épocas, la composición exacta del pipeline de aumentos ni si hubo destilación o técnicas adicionales; esos datos deben consultarse en la documentación de `timm`.

La conversión realizada por Mobilint compila el checkpoint al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-c456f368`) con esquema de inferencia `all` y cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) orientados a distintos niveles de paralelismo o agrupación en el acelerador.

## Capacidades

- Clasificación de imágenes en 1 000 categorías de ImageNet-1k (top-1 de 0,78542 sobre las 50 000 muestras de validación).
- Inferencia compilada para el runtime de Mobilint (`library_name: mobilint`), con modos de ejecución `single`, `multi`, `global4` y `global8`.
- Extracción de características intermedias: al ser una CNN de `timm`, puede usarse como backbone congelado para tareas downstream (detección, segmentación, recuperación de imágenes), aunque la model card no documenta esta vía.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador puro de visión.
- No hay modo "thinking", visión generativa, audio ni ninguna capacidad multimodal más allá de la entrada de imagen.

## Casos de uso

- Moderación de contenido en pipelines de subida de imágenes: el modelo clasifica la imagen en una de las 1 000 clases de ImageNet y, combinado con una lista de clases prohibidas, permite filtrar contenido en el punto de entrada con un coste de inferencia bajo (20 MB de peso compilado).
- Etiquetado automático de catálogos de producto: para inventarios de comercio electrónico con categorías alineadas con ImageNet (animales, vehículos, utensilios, ropa), el modelo sirve como primer nivel de clasificación antes de un modelo específico de dominio.
- Clasificación en el borde (edge) sobre aceleradores Mobilint: el formato MXQv7 y los modos `global4`/`global8` están pensados para ejecutarse en hardware Aries-RB, útil en cámaras inteligentes o dispositivos industriales con presupuesto de cómputo y memoria reducido.
- Filtrado previo en sistemas de visión documental: descartar o enrutar imágenes que no son documentos antes de pasarlas a un OCR, reduciendo el coste del pipeline posterior.
- Backbone congelado para transfer learning ligero: al ser una CNN de ~7 M de parámetros, se puede congelar y entrenar una cabeza lineal sobre un dataset propio pequeño cuando no se dispone de GPU de gran capacidad.
- Benchmarking y validación de toolchains de compilación: el repositorio incluye el JSON de release check con hashes de datos y de toolchain, lo que lo convierte en una referencia reproducible para verificar que una nueva versión del compilador de Mobilint mantiene la precisión (retención del 99,445 % del top-1).
- Detección de duplicados o similitud de imágenes: usando las características de la penúltima capa como embedding para búsqueda por similitud en catálogos o archivos fotográficos.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| mixnet_l_ft_in1k (MXQv7, Mobilint) | ImageNet-1k val (50 000 muestras) | Top-1 accuracy | 0,78542 |
| mixnet_l_ft_in1k (MXQv7, Mobilint) | ImageNet-1k val | Retencion respecto al checkpoint original | 99,445 % |

El protocolo de evaluación es `imagenet/imagenet-top1@1` sobre el conjunto `imagenet/val/all-50000`, con hashes de anotaciones y de lista de muestras registrados en el JSON de release check. No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 20 641 913 bytes (~19,7 MiB), por lo que el peso en memoria es muy reducido; el consumo real depende del runtime y del modo de ejecución.
- GPU recomendadas: el modelo está compilado para el runtime de Mobilint y los aceleradores Aries-RB; no se documenta soporte para GPU NVIDIA/AMD en esta model card.
- Cabe en GPU de consumo: no aplica en el formato distribuido (MXQv7 no es un formato estándar de PyTorch/ONNX ejecutable directamente en CUDA). Para usar el modelo en GPU convencional habría que recurrir al checkpoint original de `timm`.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`) con los modos `single`, `multi`, `global4` y `global8`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mixnet_l_ft_in1k (Mobilint, MXQv7) | ~7,3 M (no confirmado en la ficha) | Imagen 224x224 (estandar timm) | 0,78542 (medido en release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| mixnet_l.ft_in1k (timm original) | ~7,3 M | Imagen 224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, safetensors/PyTorch |
| MobileNetV3-Large (timm) | ~5,5 M | Imagen 224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face / timm |
| EfficientNet-B0 (timm) | ~5,3 M | Imagen 224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face / timm |

La comparativa cuantitativa con alternativas no puede completarse con los datos disponibles: la ficha solo aporta la métrica del propio modelo. La diferencia práctica frente al checkpoint de `timm` es el formato (MXQv7 frente a PyTorch/safetensors) y el runtime objetivo (aceleradores Mobilint frente a CPU/GPU estándar).

## Limitaciones y advertencias

- Es un clasificador cerrado de 1 000 clases de ImageNet-1k: no detecta objetos fuera de ese vocabulario ni localiza bounding boxes; para detección o segmentación haría falta otra cabeza o arquitectura.
- Riesgo de sesgo heredado de ImageNet-1k: el dataset tiene una distribución demográfica y geográfica sesgada, y las clases están desbalanceadas. Las predicciones pueden ser poco fiables en dominios alejados de ImageNet (imágenes médicas, satelitales, industriales).
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de confianza excesiva: la salida softmax puede asignar probabilidades altas a clases incorrectas en imágenes fuera de distribución. Se recomienda umbral de confianza y validación en el dominio objetivo.
- La licencia Apache-2.0 cubre el código de `timm` y, según la model card, el checkpoint declara también Apache-2.0. No se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k), por lo que el uso comercial de los pesos debe revisarse con cautela si el producto es sensible a las condiciones de ImageNet.
- El formato MXQv7 es propietario de Mobilint: no se puede cargar con `torch.load`, `onnxruntime` ni otras herramientas estándar. La portabilidad está limitada al runtime de Mobilint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-15: es un artefacto reciente y poco validado por la comunidad.
- No se documentan métricas de calibración, robustez frente a perturbaciones ni comportamiento en imágenes de distinta resolución a la de entrenamiento.
- El tamaño del repo se reporta como 0.0 GB, lo que sugiere que el peso puede no estar realmente alojado en el repositorio de Hugging Face o que la medición no se ha actualizado; conviene verificar la descarga antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/mixnet_l_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mixnet_l.ft_in1k/tree/fac2d620f00998711ba2b8c4f2f83424d5345f29
- Model card original de timm: https://huggingface.co/timm/mixnet_l.ft_in1k/blob/fac2d620f00998711ba2b8c4f2f83424d5345f29/README.md
- Repositorio de codigo timm: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mixnet_l_ft_in1k
