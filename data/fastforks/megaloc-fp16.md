# fastforks/megaloc-fp16

## Resumen

megaloc-fp16 es una conversión a float16 de los pesos del modelo MegaLoc, un extractor de descriptores visuales para recuperación de imágenes por similitud (image retrieval) orientado a reconocimiento de lugares (place recognition). El modelo original lo desarrollaron Gabriele Berton y Carlo Masone y se presentó en el taller de CVPR 2025 bajo el título "MegaLoc: One Retrieval to Place Them All". La conversión la realiza el proyecto fastforks, que no tiene relación con los autores, y no implica reentrenamiento: cada valor float16 es simplemente el redondeo del float32 original.

El interés de esta ficha es doble. Por un lado, documenta el modelo subyacente, un encoder basado en un backbone DINOv2 (licencia Apache-2.0) que produce embeddings globales de imagen para tareas de localización visual y recuperación. Por otro, ilustra el flujo de cuantización a precisión reducida que aplica fastforks, con verificación numérica explícita contra el fichero original y tolerancias publicadas.

El resultado es un fichero de 459,7 MB frente a los 914,6 MB del float32, es decir, aproximadamente la mitad de tamaño, manteniendo 56 de los 189 tensores en coma flotante a 16 bits y dejando en float32 los tensores de normalización, embeddings y cualquier matriz que float16 alteraría de forma apreciable. La verificación reportada indica salidas idénticas a las del original en los dos modos de ejecución probados (portable y kernels).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imágenes basado en backbone DINOv2 (transformer de visión), orientado a extracción de descriptores globales para retrieval |
| Parametros totales | no disponible (el repo ocupa 0,5 GB en float16; el original float32, 914,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto; no gestiona contexto token a token) |
| Tipos de cuantizacion | float16 (conversión desde float32 sin reentrenamiento); tensores sensibles conservados en float32 |
| Idiomas soportados | no disponible (modelo visual, no lingüístico) |
| Licencia | MIT (pesos y código originales); conversión realizada por fastforks |
| Formato de pesos | safetensors (`megaloc-fp16.safetensors`, 459.706.604 bytes, SHA-256 `15c762529bed56e3ff806514661ae3a7569d4b0610cb8e364eb789c5d1c43458`) |

## Arquitectura y entrenamiento

El modelo original MegaLoc emplea un backbone DINOv2 (transformer de visión, licencia Apache-2.0) para extraer descriptores globales de imagen destinados a recuperación visual y reconocimiento de lugares. Según la información disponible, el entrenamiento se realizó sobre conjuntos de reconocimiento de lugares como GSV-Cities, MSLS y SF-XL, entre otros. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables de forma típica a un modelo de retrieval).

La conversión a float16 llevada a cabo por fastforks no modifica la arquitectura: mantiene nombres de claves, formas e tensores enteros sin cambios. De los 189 tensores en coma flotante, 56 pasan a float16; permanecen en float32 dos tensores por nombre (estadísticas de normalización y embeddings de posición o token), 131 tensores de dimensión 0 o 1 (sesgos, afines de normalización, escalas) y cualquier matriz que float16 alteraría de forma notable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3), aunque en este fichero no hay ninguna de este último tipo. El script de conversión es determinista: la misma entrada produce los mismos bytes.

## Capacidades

- Extracción de descriptores globales de imagen para recuperación por similitud y reconocimiento de lugares.
- Generación de embeddings adecuados para búsqueda visual (image-to-image retrieval) y localización visual.
- No es un modelo generativo de texto: no produce lenguaje natural ni mantiene conversaciones.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de audio ni de vídeo.
- No se documenta un modo de razonamiento ni etiquetas think.
- La conversión a float16 conserva las salidas del original dentro de las tolerancias publicadas, lo que permite sustituir el fichero float32 en flujos ya existentes.

## Casos de uso

- Reconocimiento de lugares en robótica móvil: el modelo genera descriptores de las imágenes captadas por la cámara y permite compararlas contra una base de datos de lugares conocidos para estimar la posición, aprovechando su entrenamiento específico en conjuntos como MSLS y SF-XL.
- Recuperación visual en catálogos de producto: indexar embeddings de imágenes de inventario y responder consultas por imagen similar, con la ventaja de que el fichero float16 reduce a la mitad el espacio en disco y la memoria frente al original.
- Localización visual en vehículos y drones: comparar fotogramas contra un mapa visual previo para corregir la deriva de la odometría, un escenario para el que MegaLoc fue diseñado explícitamente.
- Moderación y deduplicación de imágenes: detectar imágenes duplicadas o casi idénticas en grandes repositorios calculando distancias entre descriptores, con menor coste de almacenamiento gracias a la conversión float16.
- Búsqueda inversa de imágenes en aplicaciones de archivo y patrimonio: indexar colecciones fotográficas y permitir consultas por similitud visual, con despliegue en una sola GPU de consumo dado el tamaño reducido del fichero.
- Verificación de integridad en pipelines de cuantización: usar este repositorio como referencia de conversión determinista y comprobar que las salidas coinciden con el float32 original mediante las tolerancias publicadas (0,021 / 0,066 en modo portable y en modo kernels).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye la verificación numérica de la conversión frente al fichero original, no métricas de retrieval (por ejemplo, recall en MSLS o SF-XL). Se reproduce a continuación la tabla de verificación publicada, que compara el error medio y máximo del descriptor contra la salida de referencia almacenada:

| Modo | Este fichero (media / máx.) | Original (media / máx.) | Cota | Este fichero vs original | Resultado |
|---|---|---|---|---|---|
| portable | 0,00509 / 0,0169 | 0,00509 / 0,0169 | 0,021 / 0,066 | idéntico | PASS |
| kernels | 0,0136 / 0,0438 | 0,0136 / 0,0438 | 0,021 / 0,066 | idéntico | PASS |

La verificación se ejecutó en una RTX 5060 Ti con torch 2.14.1+cu130 el 7 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 459,7 MB; con activaciones y buffers de inferencia, el consumo cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con soporte de float16; la verificación se realizó en una RTX 5060 Ti. Para cargas de indexación a gran escala son adecuadas A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: la vía documentada es la librería fastforks (`fastforks.retrieval.load("megaloc", weights=path)`). Sin fastforks, el fichero es un safetensors estándar con los nombres de claves de los autores y `load_state_dict` lo convierte al dtype del modelo original. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, MegaLoc se sitúa en la familia de extractores de descriptores globales basados en DINOv2 para reconocimiento de lugares (junto con enfoques como AnyLoc o CosPlace, no evaluados aquí), frente a los cuales la información disponible no permite establecer diferencias de rendimiento. La particularidad de este repositorio es la conversión float16 verificada, no una mejora del modelo base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| megaloc-fp16 | no disponible (459,7 MB en fp16) | no aplica | no disponible | MIT | Hugging Face (fastforks) |
| MegaLoc (original) | no disponible (914,6 MB en fp32) | no aplica | no disponible | MIT | Hugging Face (gberton) |
| Alternativas de retrieval visual | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un modelo de retrieval visual, no genera texto ni responde a instrucciones; no debe evaluarse como un LLM.
- La información disponible no documenta sesgos concretos del modelo original; al entrenarse con conjuntos de imágenes de lugares (GSV-Cities, MSLS, SF-XL), puede heredar sesgos geográficos y de representación de dichos datasets.
- Riesgo de falsos positivos en recuperación visual en entornos visualmente repetitivos o con cambios estacionales y de iluminación; no se aportan métricas que permitan cuantificarlo.
- La conversión float16 puede degradar ligeramente la precisión en casos límite no cubiertos por la verificación publicada; el autor conserva en float32 los tensores sensibles, pero la comprobación se limita a una entrada de test.
- fastforks no utiliza este repositorio por defecto: la model card de `megaloc` sigue apuntando al fichero float32 original, por lo que hay que indicar explícitamente la ruta de los pesos.
- Licencia MIT para pesos y código, con copyright de Gabriele Berton y Carlo Masone; la conversión es de los mantenedores de fastforks. El backbone DINOv2 es Apache-2.0. No se documentan restricciones adicionales para uso comercial, pero conviene revisar los términos de los datasets de entrenamiento si se redistribuyen derivados.
- El modelo se publicó en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/megaloc-fp16
- Modelo base (revisión fijada): https://huggingface.co/gberton/MegaLoc/tree/a0f34722c4297ff787e022433799250180860af7
- Modelo base (raíz): https://huggingface.co/gberton/MegaLoc
- Repositorio de código de MegaLoc: https://github.com/gmberton/MegaLoc
- Licencia del código original: https://github.com/gmberton/MegaLoc/blob/main/LICENSE
- Proyecto fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Paper: MegaLoc: One Retrieval to Place Them All (CVPR 2025 workshops); no se proporciona URL directa en la información disponible.
