# data-archetype/tinylatcap

## Resumen

TinyLatCap es un modelo pequeño de generación de descripciones de imágenes (image captioning) desarrollado por data-archetype, un proyecto independiente. Convierte una imagen en una descripción en lenguaje natural o en un layout JSON con regiones delimitadas por cajas y el texto leído dentro de la imagen. Su relevancia radica en que ofrece estas capacidades con un coste de hardware muy bajo: los pesos ocupan 1,5 GiB de VRAM y una caption individual pico alcanza unos 2,9 GiB, lo que permite ejecutarlo en GPUs de gama media.

El modelo no entrena un transformer de visión-lenguaje desde cero. Se construye sobre Qwen3-0.6B-Base, que permanece congelado, y añade una torre de visión, bloques de atención cruzada con compuertas y adaptadores de bajo rango, sumando 174 millones de parámetros entrenables. La imagen se procesa mediante el encoder del autoencoder semántico dinac3_96 (parches de 16x16, canales alineados con DINOv3), de modo que la imagen se lee por atención cruzada y no consume contexto adicional del modelo de lenguaje.

La versión actual es la 0.4, un preview temprano que representa aproximadamente el 55 % del entrenamiento planificado (paso 112.000, 28,7 millones de imágenes vistas). El autor advierte de que las captions son fluidas pero el modelo todavía lee mal el texto de las imágenes, confunde nombres de obras, modelos de coche y personas, e inventa detalles. Está pensado para trabajo local que tolere cierta imprecisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: Qwen3-0.6B-Base congelado + torre de visión + atención cruzada con compuertas + adaptadores LoRA |
| Parametros totales | 174.058.880 (parámetros entrenables del adaptador; el LM base Qwen3-0.6B se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la imagen no consume contexto: se lee por atención cruzada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, bf16 en inferencia) |
| Idiomas soportados | Inglés únicamente (captions en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `release.json`) |

## Arquitectura y entrenamiento

TinyLatCap combina tres piezas: el encoder del autoencoder semántico dinac3_96, que convierte la imagen en latentes con parches de 16x16 y canales alineados con DINOv3; una torre de visión que procesa esos latentes; y Qwen3-0.6B-Base congelado como decodificador de lenguaje. Sobre el LM se insertan bloques de atención cruzada con compuertas y adaptadores de bajo rango, que son los 174 millones de parámetros entrenados. Al leer la imagen por atención cruzada, una imagen de 1024 píxeles no consume contexto adicional y las imágenes de distintos tamaños pueden decodificarse en paralelo, reutilizando la fila de una caption terminada para la siguiente imagen.

El entrenamiento se realizó en una sola GPU sobre un dataset de aproximadamente 25 millones de pares imagen-caption, con captions y layouts generados por modelos de visión grandes de alta valoración. Los pesos publicados son la media móvil exponencial (EMA) del paso 112.000. El repositorio incluye además `tinylatcap.training`, el núcleo del paso de entrenamiento (empaquetado, pérdida Triton fusionada y configuración del optimizador Dion) para afinar el modelo en un entrenador propio. No se especifican en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de captions en lenguaje natural para imágenes, con longitudes variables.
- Generación de layouts JSON: resumen, regiones con cajas delimitadoras y texto leído en la imagen.
- Lectura de texto en imágenes (OCR), aunque con errores frecuentes en esta versión.
- Procesamiento por lotes con decodificación paralela de imágenes de distintos tamaños.
- Captioning rápido: unas 30 imágenes por segundo en una RTX 4090 con lotes grandes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Etiquetado y captioning de grandes colecciones de imágenes y datasets de entrenamiento: el modelo procesa lotes de 128 imágenes a 30 imágenes/s en una RTX 4090, lo que permite anotar corpus extensos con coste de hardware mínimo.
- Indexación y búsqueda en fototecas locales: las captions y los layouts JSON permiten construir índices de texto sobre imágenes almacenadas en un equipo personal sin depender de servicios en la nube.
- Borradores rápidos sujetos a revisión humana o a un modelo mayor: la velocidad del modelo lo hace adecuado como primera pasada que después se valida.
- Comprensión de imágenes para agentes locales pequeños: el layout JSON con regiones y texto sirve como entrada estructurada a pipelines que necesitan localizar objetos o leer rótulos.
- Extracción de texto de imágenes en flujos de digitalización: pese a los errores de lectura, puede usarse como OCR aproximado en documentos donde se tolere revisión posterior.
- Prototipado e investigación en visión-lenguaje con hardware limitado: al caber en 2,9 GiB de pico para una caption, permite experimentar en GPUs modestas y reutilizar el núcleo de entrenamiento incluido para afinar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica mediciones de velocidad y memoria en una RTX 4090 (release 0.2, compilado; captions planas de unas 100 tokens, layouts de unas 790):

| Escenario | Caption plana | Layout JSON |
|---|---|---|
| Una imagen (`caption`) | 0,49 s | 3,9 s |
| Una imagen, eager (`compile=False`) | 1,6 s | 12,9 s |
| Lote de 32 | 22,5 imágenes/s, 3,6 GiB | 4,1 imágenes/s, 7,1 GiB |
| Lote de 64 | 27,5 imágenes/s, 5,7 GiB | 5,9 imágenes/s, 10,7 GiB |
| Lote de 128 | 30,2 imágenes/s, 9,9 GiB | No disponible |

## Requisitos de hardware

- VRAM: los pesos ocupan 1,5 GiB (incluye Qwen3-0.6B, 1,1 GiB, y el encoder de latentes); una caption individual pico alcanza unos 2,9 GiB. Los lotes grandes suben a 5,7 GiB (lote de 64) o 9,9 GiB (lote de 128) para captions planas, y hasta 10,7 GiB para layouts en lote de 64.
- GPU: mediciones oficiales en RTX 4090; cabe en GPUs consumer con al menos unos 3 GiB libres para inferencia individual.
- Solo CUDA: requiere Linux, GPU NVIDIA, Python 3.12 y PyTorch 2.13 o superior.
- Despliegue: paquete Python propio `tinylatcap` (no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI).
- Latencia: la primera llamada compila en unos 65 s; con la caché de compilación caliente, unos 22 s. `compile=False` es unas tres veces más lento.
- Para trabajos por lotes largos conviene fijar `max_new_tokens`, ya que la caché de cada fila crece hasta la caption más larga en vuelo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de captioning.

## Limitaciones y advertencias

- Preview temprano (versión 0.4, ~55 % del entrenamiento planificado): se esperan textos mal leídos, nombres incorrectos de obras, modelos de coche y personas, y detalles inventados.
- Solo genera captions en inglés.
- Solo funciona en GPUs CUDA; no hay soporte de CPU ni de otras plataformas.
- Rechaza imágenes menores de los buckets de 256 píxeles (unos 256 píxeles en el lado corto); nunca reescala hacia arriba.
- Las captions pueden variar ligeramente según el tamaño de lote y el uso de `compile`, por aritmética en bf16.
- Riesgo de alucinación documentado por el propio autor; no apta para tareas que exijan exactitud en nombres o texto.
- Licencia Apache 2.0, que permite uso comercial, pero el estado de preview desaconseja su uso en producción sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/tinylatcap
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Space de demostración: https://huggingface.co/spaces/data-archetype/TinyLatCap
- Etiqueta de la versión actual: https://huggingface.co/data-archetype/tinylatcap/tree/v0.4
