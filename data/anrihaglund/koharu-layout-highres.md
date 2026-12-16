# anrihaglund/koharu-layout-highres

## Resumen

Koharu Layout HighRes es un modelo de segmentación de instancias basado en RF-DETR (familia RF-DETR Seg 2XL) desarrollado por anrihaglund para el proyecto Koharu. Su tarea es el análisis de maquetación de páginas de manga: predice cajas delimitadoras y máscaras de instancia para cuatro clases (texto, onomatopeyas, bocadillos y viñetas). No realiza OCR ni determina el orden de lectura.

El modelo es una evolución de `koharu-layout-rfdetr-seg-2xl-1152` y se ha afinado en dos etapas con resoluciones de entrada crecientes sobre el conjunto de datos manga109-segmentation v3.0.0. Con 46,6 millones de parámetros y un tamaño de repositorio de 0,2 GB, está pensado para integrarse en pipelines de procesamiento de manga en japonés.

Su relevancia radica en la mejora sustancial frente al modelo anterior en las clases más difíciles (texto y efectos de sonido), manteniendo un rendimiento casi idéntico en bocadillos y viñetas, lo que lo convierte en una pieza útil para herramientas de traducción, digitalización y análisis de cómics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg 2XL (transformer de detección y segmentación) |
| Parametros totales | 46.596.271 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ja (japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RF-DETR Seg 2XL, un transformer de detección de objetos y segmentación de instancias de la familia RF-DETR (basada en DETR con mejoras de entrenamiento). Predice simultáneamente cajas delimitadoras y máscaras de instancia para cuatro clases: `text` (diálogo, rótulos, títulos y texto que no sea efecto de sonido), `onomatopoeia` (efectos de sonido), `bubble` (bocadillos de diálogo y texto) y `panel` (viñetas).

El entrenamiento parte del modelo `koharu-layout-rfdetr-seg-2xl-1152` y se realiza en dos etapas con resoluciones de entrada crecientes, utilizando el conjunto de datos manga109-segmentation v3.0.0. Las imágenes de entrenamiento provienen de la publicación Manga109 y no se distribuyen con el modelo. El entrenamiento se llevó a cabo en 4 GPU NVIDIA H200. No se detalla el número de tokens ni la composición exacta del dataset más allá de la fuente indicada.

## Capacidades

- Detección de objetos y segmentación de instancias en páginas de manga.
- Clasificación en cuatro clases: texto, onomatopeyas, bocadillos y viñetas.
- Predicción simultánea de cajas delimitadoras y máscaras de instancia.
- Procesamiento de páginas individuales y de dobles páginas (spreads).
- Funciona a resolución de página completa (high-res).
- No realiza OCR ni orden de lectura.
- Específico para manga en japonés.

## Casos de uso

- Digitalización y estructuración de manga: el modelo segmenta cada página en viñetas, bocadillos, texto y onomatopeyas, lo que permite construir una representación estructurada del cómic para su posterior procesamiento o archivado.
- Pipelines de traducción automática de manga: al separar texto y onomatopeyas del resto de la página, se pueden aislar las regiones de texto para enviarlas a un motor de OCR y traducción, y después recomponer la página.
- Herramientas de edición y retoque: la máscara de instancia de bocadillos y viñetas facilita tareas como limpieza de texto, relleno de fondos o sustitución de diálogos en flujos de trabajo de scanlation.
- Análisis de maquetación para investigación: permite estudiar la distribución de viñetas y texto en corpus de manga, por ejemplo para análisis de estilo o estudios de estructura narrativa.
- Indexación y búsqueda de contenido: al detectar onomatopeyas y texto por separado, se pueden generar metadatos que faciliten la búsqueda dentro de colecciones de manga.
- Integración en la aplicación Koharu: el modelo está diseñado específicamente para el proyecto Koharu, de modo que puede usarse como componente de análisis de maquetación dentro de esa herramienta.
- Procesamiento de dobles páginas: el modelo ha sido evaluado tanto en páginas individuales como en spreads, lo que lo hace adecuado para escaneos de doble página sin necesidad de recortar previamente.

## Benchmarks y rendimiento

Los resultados se miden con COCO AP 50:95 frente a manga109-segmentation v3.0.0 a resolución de página, con hasta 160 detecciones por imagen. Cada modelo se ejecutó a su propia resolución de entrada.

**Test split** (1.908 páginas individuales y 969 spreads):

| Vista | Modelo | Box AP | Mask AP | Text box | SFX box | Text mask | SFX mask |
|---|---|---:|---:|---:|---:|---:|---:|
| Páginas | 1152 model | 0.653 | 0.631 | 0.502 | 0.226 | 0.348 | 0.277 |
| Páginas | este modelo | 0.824 | 0.701 | 0.852 | 0.556 | 0.536 | 0.365 |
| Spreads | 1152 model | 0.649 | 0.590 | 0.509 | 0.236 | 0.265 | 0.219 |
| Spreads | este modelo | 0.803 | 0.660 | 0.840 | 0.511 | 0.443 | 0.313 |

**Validation split** (1.964 páginas y 1.001 spreads):

| Vista | Modelo | Box AP | Mask AP | SFX box | Text mask | SFX mask |
|---|---|---:|---:|---:|---:|---:|
| Páginas | 1152 model | 0.669 | 0.626 | 0.220 | 0.354 | 0.227 |
| Páginas | este modelo | 0.814 | 0.691 | 0.496 | 0.542 | 0.294 |
| Spreads | 1152 model | 0.659 | 0.584 | 0.206 | 0.267 | 0.174 |
| Spreads | este modelo | 0.790 | 0.651 | 0.437 | 0.447 | 0.250 |

Los AP de bocadillos y viñetas son prácticamente iguales en ambos modelos: box 0.92–0.95, mask 0.92–0.97.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 46,6 millones de parámetros y pesos en safetensors (repositorio de 0,2 GB), la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: el entrenamiento se realizó en 4 × NVIDIA H200, pero la inferencia no requiere hardware de ese nivel.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (0,2 GB de pesos).
- Opciones de despliegue: la librería indicada es `rfdetr`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Box AP test, páginas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koharu Layout HighRes (este modelo) | 46,6 M | no aplica | 0.824 | Apache 2.0 | Hugging Face |
| koharu-layout-rfdetr-seg-2xl-1152 | no disponible | no aplica | 0.653 | no disponible en la información | Hugging Face |

No se dispone de información sobre otros modelos comparables de segmentación de maquetación de manga en la documentación proporcionada.

## Limitaciones y advertencias

- Las líneas cortas dentro de bocadillos (como «!», «で?» o una sola palabra) a veces se clasifican como onomatopeya en lugar de texto; las etiquetas de entrenamiento incluyen algunos efectos de sonido dentro de bocadillos, por lo que la frontera es difusa.
- El mismo texto puede detectarse dos veces: como texto y como onomatopeya, o como fragmentos anidados dentro de un efecto de sonido completo.
- Las etiquetas de nombre de personaje y rótulos similares en cómics web a color se pierden en su mayoría, ya que Manga109 no contiene ese tipo de elementos.
- Los números de página, encabezados y líneas de copyright pueden detectarse como texto.
- En cómics a color, elementos decorativos (destellos, gotas de sudor, corazones) pueden detectarse como onomatopeyas.
- Solo manga japonés: los datos de entrenamiento son manga en japonés, por lo que otros estilos de cómic y otros sistemas de escritura pueden comportarse de forma diferente.
- No realiza OCR ni determina el orden de lectura.
- Las imágenes de Manga109 no se distribuyen con el modelo y siguen sujetas a los términos de Manga109.
- Licencia Apache 2.0: permite uso comercial, pero el archivo NOTICE incluye el aviso de RF-DETR (Apache 2.0), del que se afina el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anrihaglund/koharu-layout-highres
- Modelo anterior: https://huggingface.co/mayocream/koharu-layout-rfdetr-seg-2xl-1152
- Dataset manga109-segmentation: https://huggingface.co/datasets/mayocream/manga109-segmentation
- Proyecto Koharu: https://github.com/koharu-rs/koharu
