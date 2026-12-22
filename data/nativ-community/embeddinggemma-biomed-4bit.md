# nativ-community/embeddinggemma-biomed-4bit

## Resumen

`nativ-community/embeddinggemma-biomed-4bit` es una conversion cuantizada a 4 bits en formato MLX del modelo `google/embeddinggemma-biomed` de Google DeepMind, un encoder de embeddings orientado al dominio biomedico y con capacidad multimodal (texto, imagen, audio y video). El modelo original se distribuye bajo la licencia Health AI Developer Foundations y esta disenado para tareas de recuperacion de informacion, similitud semantica y extraccion de caracteristicas en contextos de investigacion biomedica.

La conversion, realizada por la comunidad Nativ, aplica cuantizacion afin de 4 bits con tamano de grupo 64 a las 219 matrices de peso del encoder de texto (unos 740M de parametros totales, con 440M activos en entradas texto+imagen y 270M en texto solo), mientras que el resto de tensores (1.157, incluyendo encoders de vision y audio) permanecen en BF16. El resultado ocupa 1,100 GB en disco y produce un vector normalizado de 768 dimensiones por entrada, con un presupuesto de contexto de 8.192 tokens.

Su relevancia radica en que permite ejecutar localmente en Apple Silicon (via MLX-VLM) un modelo de embeddings biomedicos multimodal sin depender de infraestructura en la nube, aunque el propio autor advierte de una mayor deriva en los embeddings respecto a la version BF16 y recomienda validar en datos propios de recuperacion antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma (encoder transformer multimodal, base de `google/embeddinggemma-biomed`) |
| Parametros totales | ~740M (aproximado, segun model card) |
| Parametros activos | 440M con imagenes, 270M solo texto (segun model card) |
| Longitud de contexto | 8.192 tokens (presupuesto de entrada, segun Google) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (solo encoder de texto; vision y audio en BF16) |
| Idiomas soportados | Multilingue |
| Licencia | Health AI Developer Foundations (other) |
| Formato de pesos | MLX / safetensors (repo de 1,1 GB) |
| Dimension de salida | Vector normalizado de 768 dimensiones |
| Libreria | mlx (runtime MLX-VLM 0.8.6, MLX 0.33.0, transformers 5.22.1) |

## Arquitectura y entrenamiento

El modelo base es `google/embeddinggemma-biomed`, un encoder multimodal de la familia EmbeddingGemma de Google DeepMind adaptado al dominio biomedico. La arquitectura combina un encoder de texto con encoders de vision y audio y proyecciones de entrada, de modo que puede generar un unico vector de 768 dimensiones a partir de texto, imagenes, audio, video o combinaciones de ellos (por ejemplo, una figura con su pie de foto). El modelo original cuenta con unos 740M de parametros totales; en esta conversion el encoder de texto se cuantiza a 4 bits afin (219 matrices, grupo 64) y el resto de tensores (1.157, incluyendo vision y audio) se mantienen en BF16.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card indica que el encoder de audio heredado no tiene adaptacion biomedica, y que la conversion se realizo directamente desde los pesos originales con MLX-VLM y MLX 0.33.0. La validacion numerica realizada por el autor compara 13 vectores normalizados frente al checkpoint original en Transformers 5.22.1 en CPU con float32, obteniendo cosenos minimos de 0,972301 (texto), 0,988989 (imagen), 0,982969 (imagen+texto), 0,985198 (dos imagenes), 0,978066 (audio) y 0,988295 (video).

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y similitud de frases (pipeline `feature-extraction` / `sentence-similarity`).
- Extraccion de caracteristicas de imagen (`image-feature-extraction`), incluyendo figuras cientificas sin prefijo de texto.
- Representacion multimodal conjunta: texto, imagen, imagen+texto, dos imagenes, audio y video en un mismo espacio de 768 dimensiones.
- Soporte de prompts de tarea (por ejemplo, `task: search result | query: ...`) y convenciones de entrada de Google para recuperacion.
- Capacidad multilingue.
- Reduccion de dimensionalidad: el autor indica que se pueden conservar los primeros 512 o 256 componentes y renormalizar en float32 para indices mas pequenos.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Busqueda de pasajes de investigacion biomedica: el modelo genera vectores normalizados de 768 dimensiones que permiten indexar articulos y recuperar los fragmentos mas relevantes para una consulta, como demuestra el ejemplo de la model card con estudios de sueno.
- Emparejamiento de figuras con pies de foto: al aceptar imagenes directamente (sin prefijo de texto) y texto por separado, permite construir indices que relacionan figuras cientificas con sus descripciones.
- Representacion de vistas multiples como un unico vector: la capacidad de procesar dos imagenes junto con texto facilita tareas de recuperacion multimodal donde una entrada combina varias modalidades.
- Clasificacion y agrupacion de documentos clinicos o cientificos: los embeddings permiten clustering y deduplicacion de corpus biomedicos sin necesidad de un modelo generativo.
- Prototipado local en Apple Silicon: al ejecutarse con MLX-VLM en un Mac (validado en un M5 Max), es adecuado para experimentacion y desarrollo de pipelines de recuperacion sin infraestructura en la nube.
- Filtrado y enrutamiento de contenido multimodal: los vectores de audio, video e imagen permiten construir sistemas de similitud para organizar material audiovisual de investigacion, con la advertencia de que el encoder de audio no tiene adaptacion biomedica.
- Indices de baja dimensionalidad: la posibilidad de truncar a 512 o 256 componentes y renormalizar permite reducir el coste de almacenamiento en busquedas vectoriales a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la comparacion numerica de coseno entre esta conversion 4-bit y el checkpoint original en FP32 (coseno minimo de 0,972301 en texto y 0,988989 en imagen), que mide acuerdo numerico y no calidad de recuperacion. El autor indica explicitamente que la calidad de recuperacion, el rendimiento clinico y el comportamiento con contexto completo requieren evaluacion separada.

## Requisitos de hardware

- El repositorio ocupa 1,1 GB en disco con pesos 4-bit affine (encoder de texto) y BF16 (vision y audio).
- Ejecucion validada en Apple Silicon (Apple M5 Max) con MLX-VLM 0.8.6, MLX 0.33.0 y transformers 5.22.1; no se proporcionan requisitos de VRAM para GPU NVIDIA.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.) ni se ofrecen opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; la libreria declarada es exclusivamente `mlx`.
- Se recomienda mantener la computacion en punto flotante en BF16 o float32, ya que float16 puede desbordar.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nativ-community/embeddinggemma-biomed-4bit` | ~740M totales (440M/270M activos) | 8.192 tokens | MLX 4-bit affine | Health AI Developer Foundations | Hugging Face (29 descargas, 0 likes) |
| `nativ-community/embeddinggemma-biomed-bf16` | ~740M totales | 8.192 tokens | MLX BF16 | Health AI Developer Foundations | Hugging Face |
| `google/embeddinggemma-biomed` | ~740M totales | 8.192 tokens | Transformers (safetensors) | Health AI Developer Foundations | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de rendimiento de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit affine introduce mayor deriva en los embeddings que la version BF16; el autor recomienda comparar contra `embeddinggemma-biomed-bf16` en datos propios de recuperacion antes de seleccionar esta variante.
- Es una herramienta de investigacion y desarrollo: no debe usarse directamente para diagnostico, tratamiento ni gestion de pacientes.
- El encoder de audio heredado no tiene adaptacion biomedica.
- La licencia Health AI Developer Foundations incluye restricciones vinculantes en la seccion 3.2 y una politica de usos prohibidos; el uso y la redistribucion estan sujetos a esos terminos y a un aviso obligatorio.
- Float16 puede desbordar en la computacion en punto flotante; se recomienda BF16 o float32.
- La validacion reportada mide solo acuerdo numerico en ejemplos pequenos; no cubre calidad de recuperacion, rendimiento clinico ni comportamiento con contexto completo.
- No se dispone de informacion sobre sesgos conocidos ni sobre riesgo de alucinacion (el modelo es un encoder de embeddings, no un generador de texto).
- La disponibilidad es reducida (29 descargas, 0 likes) y el modelo se creo en diciembre de 2026, por lo que la madurez del ecosistema MLX-VLM asociado puede ser limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-4bit
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Pesos originales (commit): https://huggingface.co/google/embeddinggemma-biomed/tree/a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56
- Convenciones de entrada de Google: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Uso y limitaciones de Google: https://huggingface.co/google/embeddinggemma-biomed#usage-and-limitations
- Variante BF16: https://huggingface.co/nativ-community/embeddinggemma-biomed-bf16
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- MLX-VLM (commit usado en la conversion): https://github.com/Neywa-Labs/mlx-vlm/tree/3786ac2fe3112c4e424bcfde8126ab1b061a898f
- Terminos de la licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Nativ: https://runnativ.ai/
