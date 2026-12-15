# alphaedge-ai/siglip2-giant-opt-patch16-384-pan-16384

## Resumen

`siglip2-giant-opt-patch16-384-pan-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai`. El recorte se ha realizado mediante reducción del vocabulario del tokenizador de texto, pasando de 256.000 a 16.384 tokens (un 93,60 % menos), lo que reduce el total de parámetros del modelo en un 14,75 % (de 1.871.885.426 a 1.595.847.794) y disminuye la huella de memoria del repositorio hasta 6,4 GB.

El modelo está especializado para el idioma punyabí (`pa`) y se distribuye con la librería `sentence-transformers`, orientado a tareas de clasificación de imágenes zero-shot y similitud texto-imagen. La motivación es práctica: mantener el comportamiento del SigLIP 2 original en punyabí con un modelo más ligero, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

Es relevante ahora porque el método de trimming permite adaptar codificadores multimodales grandes a idiomas concretos sin reentrenar desde cero, reduciendo costes de almacenamiento y despliegue. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de parches con patch size 16 y resolución 384) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings imagen-texto; no se especifica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Punyabí (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6,4 GB |
| Tamaño de vocabulario | 16.384 tokens (original: 256.000) |
| Pipeline | zero-shot-image-classification |
| Librería | sentence-transformers |
| Modelo base | google/siglip2-giant-opt-patch16-384 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de visión que divide la imagen en parches de 16x16 a resolución 384 y un codificador de texto, ambos transformadores entrenados con una función de pérdida sigmoidea sobre pares imagen-texto. SigLIP 2 introduce mejoras sobre SigLIP en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

El proceso de trimming aplicado por `alphaedge-ai` no reentrena el modelo desde cero: reduce el vocabulario del tokenizador a 16.384 tokens seleccionados para punyabí y recorta las filas correspondientes de la matriz de embeddings del codificador de texto. El conjunto de minería usado para seleccionar los tokens contiene 26.653 textos del dataset `lbourdois/fineweb-2-trimming`. No se documentan detalles sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones como decodificación especulativa; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de imágenes zero-shot: asignar etiquetas candidatas en punyabí a una imagen y obtener puntuaciones de probabilidad.
- Similitud texto-imagen: generar embeddings de imágenes y de textos en el mismo espacio vectorial para búsqueda o recuperación.
- Codificación de imágenes: extracción de representaciones visuales mediante `SentenceTransformer.encode`.
- Codificación de texto en punyabí: representaciones textuales alineadas con las visuales.
- Soporte multilingüe limitado: solo punyabí; el resto de idiomas puede degradarse por la reducción de vocabulario.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Moderación de contenido visual en punyabí: clasificar imágenes en categorías predefinidas (por ejemplo, contenido sensible) usando etiquetas candidatas en punyabí, aprovechando la reducción de memoria para desplegar en infraestructura modesta.
- Búsqueda multimodal en catálogos: indexar imágenes y consultas textuales en punyabí con embeddings compartidos para recuperación semántica en comercio electrónico regional.
- Etiquetado automático de datasets: preanotar imágenes con etiquetas zero-shot en punyabí para acelerar la curación de datos de entrenamiento.
- Organización de archivos fotográficos: clasificar imágenes por temática usando etiquetas en punyabí sin necesidad de entrenamiento específico.
- Filtrado de imágenes en plataformas de noticias: asignar categorías temáticas a imágenes acompañantes de artículos en punyabí.
- Sistemas de accesibilidad: describir o clasificar imágenes para usuarios punyabí-parlantes mediante similitud con un conjunto cerrado de etiquetas.
- Detección de duplicados visuales: comparar embeddings de imágenes para agrupar contenido similar en repositorios multimedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" en punyabí, sin cifras concretas de MMLU, ImageNet, COCO u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.595.847.794 parámetros en fp32 se requieren aproximadamente 6,4 GB solo para pesos; en fp16/bf16 alrededor de 3,2 GB; en cuantización de 8 bits aproximadamente 1,6 GB (los pesos se distribuyen en safetensors, sin variantes cuantizadas publicadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en fp16 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16; en GPUs de 8-12 GB sería necesario cuantizar a 8 bits o usar offload a CPU.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de embeddings compatibles con sentence-transformers (por ejemplo, Text Embeddings Inference). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-pan-16384 | 1.595.847.794 | 16.384 | Punyabí | Apache 2.0 | Versión recortada, 14,75 % menos de parámetros |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | Multilingüe | Apache 2.0 | Modelo base original, mayor huella de memoria |
| google/siglip2-base-patch16-384 | No disponible en la información | No disponible | Multilingüe | Apache 2.0 | Alternativa de menor tamaño de la familia SigLIP 2 |
| google/siglip2-so400m-patch14-384 | No disponible en la información | No disponible | Multilingüe | Apache 2.0 | Variante intermedia de la familia SigLIP 2 |

La comparativa se limita a la familia SigLIP 2 porque la información proporcionada no incluye datos de otros codificadores visión-lenguaje comparables (como CLIP o EVA-CLIP). Los parámetros de las variantes base y so400m no están disponibles en la información.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del punyabí: los tokens eliminados del vocabulario afectan a la codificación de textos en otras lenguas.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto real del recorte frente al modelo original.
- Riesgo de alucinación en clasificación: al ser un modelo de similitud, puede asignar etiquetas con confianza alta a imágenes ambiguas; conviene calibrar umbrales.
- Sesgos heredados del modelo base y de los datos de minería (`lbourdois/fineweb-2-trimming`, 26.653 textos), no documentados en detalle.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías del autor; revisar atribuciones requeridas.
- No es un modelo generativo: no produce texto libre ni responde preguntas; solo embeddings y puntuaciones de similitud.
- El repositorio tiene pocas descargas (31) y ningún "like", lo que indica escasa validación comunitaria.
- No se documentan versiones cuantizadas oficiales; la cuantización manual puede afectar al rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-pan-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
