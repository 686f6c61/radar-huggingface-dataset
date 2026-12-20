# mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM

## Resumen

WeMM-Embedding-Omni-9B-LiteRT-LM es una conversión a formato LiteRT-LM del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, publicada por el usuario mlboydaisuke. Su propósito es convertir textos e imágenes fijas en vectores de 4.096 dimensiones ejecutables en la CPU de un ordenador, lo que habilita búsqueda cruzada texto-imagen e imagen-texto sin GPU dedicada. La conversión emplea cuantización int8 sobre el tokenizador y la mayoría de capas lineales del modelo original.

El modelo base es un embedder multimodal de 9.000 millones de parámetros, pero esta versión recorta capacidades: no procesa audio ni vídeo (que el original sí admite), limita el contexto a 2.048 tokens (frente a 32.768 del original) y devuelve siempre vectores de 4.096 dimensiones (el original ofrece también 64 a 2.048). El repositorio pesa 8,6 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque demuestra que un embedder multimodal de 9B puede ejecutarse en CPU con el runtime LiteRT-LM de Google, con una similitud coseno media de 0,992 frente al modelo original en textos y 0,985 en imágenes, aunque con requisitos de memoria notables (hasta 9,6 GB de RSS y cachés de hasta 15 GB en disco).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base multimodal con capas recurrentes y proyección de parches de imagen (según la model card) |
| Parámetros totales | 9B (según el nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | 2.048 tokens (2.041 tokens de texto más 7 tokens especiales); el original admite 32.768 |
| Tipos de cuantización | int8 (tokenizador y la mayoría de capas lineales; cuantización de activaciones en tiempo de ejecución en las capas lineales del modelo de texto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) y TFLite (.tflite) para la visión |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de mencionar que el modelo base procede de tencent/WeMM-Embedding-Omni-9B y que la conversión se realizó con la ruta de embeddings de hf-to-litertlm, extendida al modelo de 9B. Se mencionan capas recurrentes con proyecciones de puerta y decaimiento, así como una proyección de parches de imagen, lo que sugiere un componente visual con parches de 32 × 32 píxeles. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es la propia conversión: el tokenizador y la mayoría de las capas lineales están en int8, con cuantización de activaciones en tiempo de ejecución en las capas lineales del modelo de texto, mientras que las proyecciones pequeñas de puerta y decaimiento de las capas recurrentes y la proyección de parches de imagen quedan fuera de esa cuantización. El resultado es un paquete ejecutable con LiteRT-LM 0.20.1 y ai-edge-litert 2.4.1 que genera embeddings en CPU.

## Capacidades

- Generación de embeddings de texto e imagen en un espacio vectorial común de 4.096 dimensiones.
- Búsqueda cruzada texto-imagen e imagen-texto mediante similitud coseno.
- Procesamiento de una imagen fija por embedding, sin texto acompañante.
- Normalización de los vectores a norma L2 cercana a 1 (0,997 a 1,004 en las comprobaciones del autor).
- Ejecución en CPU (comprobada en Linux x86-64 y Apple M4 Max con macOS 27.0).
- No soporta audio ni vídeo (capacidades presentes en el modelo original).
- No soporta longitudes de embedding reducidas (64 a 2.048 en el original).
- No soporta tool calling, agentes ni generación de texto: es un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica de imágenes por texto: el modelo convierte consultas textuales y fotos en vectores de 4.096 dimensiones comparables por similitud coseno, útil para catálogos de producto o archivos fotográficos sin GPU.
- Indexación de documentación con capturas de pantalla: en la prueba del autor, la pregunta "Which graphic shows the Llama 4 models?" obtuvo una similitud coseno de 0,562 con la captura correcta frente a menos de 0,34 con tres textos no relacionados, lo que permite recuperar figuras relevantes en bases de conocimiento técnico.
- Sistemas de recomendación visual en CPU: al ejecutarse en CPU con LiteRT-LM, puede integrarse en servidores sin acelerador para calcular embeddings de catálogo y usuario en lotes.
- Detección de duplicados y agrupación de imágenes: la comparación por similitud coseno permite deduplicar fotos o agrupar contenidos visuales similares en pipelines de datos.
- Búsqueda multimodal en aplicaciones de escritorio: el script wemm_embed.py genera archivos .npy de una fila por entrada, lo que facilita la integración en herramientas locales de búsqueda sin infraestructura cloud.
- Filtrado de contenido en pipelines de moderación: el embedding conjunto texto-imagen permite puntuar la coherencia entre un pie de foto y su imagen para detectar desajustes.
- Prototipado de recuperación aumentada (RAG) multimodal: al compartir espacio vectorial entre textos e imágenes, puede alimentar índices vectoriales que recuperen tanto pasajes como figuras.

## Benchmarks y rendimiento

| Prueba | Similitud coseno media | Mínima |
|---|---:|---:|
| 49 textos (frente al original en PyTorch bf16) | 0,992 | 0,986 |
| 6 imágenes (frente al original en PyTorch bf16) | 0,985 | 0,979 |

En una prueba de búsqueda sobre Flickr8k (20 leyendas contra 20 leyendas, 5 leyendas contra 5 fotos y 5 fotos contra 5 leyendas), tanto el original como estos archivos colocaron en primer lugar el elemento correspondiente a la misma foto en todas las consultas. Los rangos inferiores cambiaron en 18 de las 20 búsquedas leyenda-leyenda y en 4 de las 5 búsquedas leyenda-foto. En un Apple M4 Max (macOS 27.0), con una versión anterior del script, cuatro textos y una imagen dieron similitudes coseno de 0,985 a 0,993 frente al original.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo es un embedder y no un generador de texto.

## Requisitos de hardware

- Memoria pico del proceso (RSS) en Linux: 8,0 GB con cuatro textos cortos y 9,6 GB con una o dos imágenes.
- Disco: el repositorio ocupa 8,6 GB; el archivo principal WeMM-Embedding-Omni-9B_int8.litertlm pesa 8,10 GB y el de visión WeMM-Embedding-Omni-9B_vision_int8.tflite 0,48 GB.
- Cachés en disco: en la primera ejecución se escriben cachés de 6,95 GB junto al modelo; la primera ejecución con imagen escribe 15,05 GB en cache/image.
- GPU: no requerida; el modelo está diseñado para CPU. No se especifican GPU recomendadas.
- Cabe en equipos de escritorio con al menos 10 GB de RAM libre y 25 GB de disco libre, pero no en GPUs de consumo por el formato LiteRT-LM orientado a CPU.
- Despliegue: LiteRT-LM 0.20.1 con ai-edge-litert 2.4.1, Python 3.12 o superior, numpy 2.5.5, pillow 13.0.0 y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la velocidad "se sigue ajustando".
- No se ha probado en teléfonos móviles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-LiteRT-LM | 9B | 2.048 tokens | Texto e imagen (sin audio ni vídeo) | Apache 2.0 | LiteRT-LM / TFLite |
| tencent/WeMM-Embedding-Omni-9B (original) | 9B | 32.768 tokens | Texto, imagen, audio y vídeo | Apache 2.0 | PyTorch |
| Otros embedders multimodales de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el modelo original de Tencent: este mantiene las modalidades de audio y vídeo, el contexto de 32.768 tokens y la opción de embeddings de 64 a 2.048 dimensiones, mientras que la versión LiteRT-LM sacrifica esas capacidades a cambio de ejecución en CPU con cuantización int8. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Textos largos: se rechaza cualquier texto de más de 2.041 tokens (límite de 2.048 con los 7 tokens especiales), frente a 32.768 del original.
- Imágenes grandes: el script redondea a una rejilla de celdas de 32 × 32 píxeles y rechaza la imagen si necesita más de 1.015 celdas (aproximadamente 1 millón de píxeles); también rechaza imágenes con un lado más de 200 veces mayor que el otro.
- Una sola imagen por embedding, sin texto acompañante.
- Tokens de control: el script rechaza texto vacío y texto que contenga `<|` o ``.
- Embeddings fijos de 4.096 dimensiones; no se pueden reducir a 64-2.048 como en el original.
- No procesa audio ni vídeo, pese a que el modelo base sí lo hace.
- Uso de memoria elevado para un modelo de embeddings: hasta 9,6 GB de RSS y cachés de hasta 15 GB en disco.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de recuperación depende de la similitud coseno y de la cuantización int8, con ligeras diferencias de ranking frente al original.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Advertencia de producción: la velocidad de inferencia está en ajuste y el modelo no se ha probado en dispositivos móviles; conviene validar el rendimiento en el hardware objetivo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- hf-to-litertlm (GitHub): https://github.com/john-rocky/hf-to-litertlm
- Archivo principal: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM/blob/main/WeMM-Embedding-Omni-9B_int8.litertlm
- Archivo de visión: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM/blob/main/WeMM-Embedding-Omni-9B_vision_int8.tflite
- Script de ejemplo: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM/blob/main/wemm_embed.py
- Imagen de ejemplo de la model card: https://huggingface.co/datasets/sentence-transformers/example-documents/blob/main/llama4_hgf.png
- Referencia de Flickr8k: https://doi.org/10.1613/jair.3994
