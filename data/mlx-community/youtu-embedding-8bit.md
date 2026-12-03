# mlx-community/Youtu-Embedding-8bit

## Resumen

Youtu-Embedding-8bit es la conversión al formato MLX del modelo de embeddings Youtu-Embedding desarrollado por Tencent. Se trata de un modelo de representación densa (embedding) orientado a similitud semántica y recuperación de información, con 2.410 millones de parámetros en formato safetensors y una ventana de contexto que la model card ejemplifica con `max_length=1024`. La versión aquí descrita no es el modelo original, sino una cuantización a 8 bits realizada por la comunidad mlx-community mediante `mlx-embeddings`, pensada para ejecutarse en hardware Apple Silicon con el framework MLX.

El modelo resuelve el problema de generar vectores densos para búsqueda semántica y recuperación aumentada (RAG), con soporte nativo de prefijos de instrucción para consultas: las queries llevan un prefijo de instrucción que se excluye del pooling mediante el parámetro `prompt_length`, mientras que los documentos se codifican sin prefijo. Esta asimetría es la convención habitual en modelos de retrieval entrenados con instrucciones.

Su relevancia actual es doble: por un lado, ofrece una alternativa de embeddings bilingüe chino-inglés con un tamaño considerable (2.4B parámetros), superior al de la mayoría de embeddings ligeros tipo BGE o E5; por otro, la conversión a MLX permite ejecutarlo en Macs sin GPU dedicada, algo poco habitual en modelos de este tamaño. La model card reporta una paridad muy alta con el original en fp16 sobre un conjunto de 840 documentos y 14 consultas, con una coincidencia top-1 del 93 % en la versión de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings; la model card no detalla la arquitectura interna) |
| Parametros totales | 2.410.289.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor oficial; los ejemplos usan `max_length=1024` |
| Tipos de cuantizacion | 8 bits (esta version); el modelo base admite fp16 segun la comparativa de paridad |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | youtu-embedding (licencia propia, enlazada en el repo de Tencent) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base; se limita a indicar que se trata de un modelo de sentence-similarity y feature-extraction convertido desde `tencent/Youtu-Embedding`. El dato objetivo disponible es el recuento de parámetros en safetensors: 2.410.289.152, lo que sitúa al modelo en el rango de 2.4B, un tamaño muy por encima de los embeddings habituales de 100M-600M.

El proceso de conversión se realizó con `mlx_embeddings.convert` usando `-q --q-bits 8`, es decir, cuantización de pesos a 8 bits. Durante la conversión se eliminaron `auto_map` de `config.json` y los ficheros `configuration_youtu.py` / `modeling_youtu.py`, porque MLX no los ejecuta y su presencia forzaba a `transformers` a solicitar `trust_remote_code` al cargar el tokenizador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica destacable de esta ficha es el mecanismo de prefijo de instrucción con exclusión del pooling: la query se construye como una instrucción seguida de `Query:`, y el parámetro `prompt_length` indica al modelo cuántos tokens iniciales deben ignorarse al agregar la representación. Esto permite usar el mismo encoder para consultas y documentos manteniendo la asimetría del entrenamiento de retrieval.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Extracción de características (feature-extraction) a nivel de secuencia.
- Codificación asimétrica query/documento mediante prefijos de instrucción y `prompt_length`.
- Recuperación bilingüe chino-inglés, según los idiomas declarados en la model card.
- Cálculo de similitud mediante producto escalar de embeddings normalizados (el ejemplo usa `query_embeds @ doc_embeds.T`).
- Soporte de lotes con padding (`padding=True` en el tokenizador).
- No se documenta soporte de tool calling, agentes, visión ni audio: es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica en corpus bilingües chino-inglés: indexar documentos con `generate(..., max_length=1024)` y codificar consultas con el prefijo de instrucción, comparando por producto escalar. El soporte de ambos idiomas permite un único índice para contenido mixto.
- RAG sobre documentación técnica: generar embeddings de fragmentos de documentación y recuperar los pasajes más relevantes para una pregunta, aprovechando la ventana de hasta 1024 tokens por fragmento que muestran los ejemplos.
- Deduplicación y clustering de noticias: la model card valida la paridad sobre 840 documentos de noticias, un escenario directamente alineado con agrupar artículos por similitud de coseno.
- Motor de recomendación de contenido: representar artículos o entradas de blog y calcular similitud contra el historial del usuario para sugerir lecturas relacionadas.
- Búsqueda interna en aplicaciones macOS: al estar en formato MLX, puede integrarse en apps nativas de Apple Silicon para búsqueda semántica local sin enviar datos a la nube.
- Filtrado previo en pipelines de moderación o clasificación: usar los embeddings como características de entrada para un clasificador ligero aguas abajo, en lugar de un modelo generativo.
- Evaluación de calidad de traducción o paráfrasis: medir similitud semántica entre original y traducción con un modelo bilingüe zh-en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. La model card sí incluye una comparativa de paridad entre la versión MLX de 8 bits y el modelo oficial en PyTorch fp16, sobre 840 documentos de noticias (chino e inglés, hasta 1000 caracteres) y 14 consultas de retrieval:

| Metrica | fp16 | 8 bits |
|---|---|---|
| Coseno de documentos (min / media) | 0,99954 / 1,00009 | 0,99900 / 0,99967 |
| Coseno de consultas (min) | 0,99977 | 0,99898 |
| Solapamiento top-10 | 1,00 | 0,98 |
| Coincidencia top-1 | 1,00 | 0,93 |

La cuantización a 8 bits introduce una degradación medible pero pequeña: la coincidencia top-1 baja del 100 % al 93 % y el solapamiento top-10 del 100 % al 98 % en ese conjunto concreto.

## Requisitos de hardware

- El repo ocupa 2,6 GB, coherente con 2.410 millones de parámetros a 8 bits más tokenizador y metadatos.
- VRAM/unified memory estimada: en torno a 2,5-3 GB para los pesos; el pico real depende de la longitud de secuencia y del tamaño de lote, no disponible en la información proporcionada.
- Diseñado para Apple Silicon mediante MLX; cabe en Macs con 8 GB de memoria unificada o más, aunque no se especifica un mínimo oficial.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para esta conversión, que es específica de MLX. Para CUDA habría que usar el modelo original `tencent/Youtu-Embedding` en PyTorch.
- Despliegue: `mlx-embeddings`. La model card advierte de que se requiere soporte de Youtu-Embedding en mlx-embeddings (PR #90) y que, hasta su publicación, hay que instalar desde la rama `add-youtu-embedding` del fork de Hu-Wentao.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a características objetivas.

| Modelo | Parametros | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| mlx-community/Youtu-Embedding-8bit | 2,41B | zh, en | safetensors (MLX, 8 bits) | youtu-embedding |
| tencent/Youtu-Embedding (original) | 2,41B | zh, en | PyTorch (fp16 en la comparativa) | youtu-embedding |
| Alternativas de embeddings ligeros (BGE, E5) | no disponible en esta busqueda | no disponible | no disponible | no disponible |

La única comparación con datos es la ya mostrada entre la versión MLX de 8 bits y el original en fp16, con coincidencia top-1 del 93 % y solapamiento top-10 del 98 % en el conjunto de validación de la model card.

## Limitaciones y advertencias

- Es una conversión comunitaria, no un modelo oficial de Tencent; los resultados y el soporte dependen de mlx-community y de mlx-embeddings.
- Requiere una versión de mlx-embeddings con soporte para Youtu-Embedding (PR #90); hasta su publicación hay que instalar desde una rama concreta de un fork, lo que añade riesgo de mantenimiento.
- Solo cubre chino e inglés; no se declara soporte de otros idiomas, incluido el castellano.
- La cuantización a 8 bits degrada la coincidencia top-1 al 93 % en la validación reportada; para recuperación de alta precisión puede ser preferible el modelo original en fp16.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de embeddings, el riesgo de alucinación no aplica de la misma forma que en modelos generativos, pero sí el de recuperaciones semánticamente plausibles pero incorrectas.
- La licencia es propia (`youtu-embedding`) y las condiciones de uso comercial deben consultarse en el enlace a la licencia del repo de Tencent; la model card remite expresamente a los términos del modelo original.
- El límite de contexto no está declarado oficialmente; los ejemplos usan 1024 tokens, y superar ese valor puede degradar la calidad de los embeddings.
- El uso en producción sobre CUDA no está cubierto por esta conversión; habría que recurrir al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Youtu-Embedding-8bit
- Modelo base: https://huggingface.co/tencent/Youtu-Embedding
- Licencia del modelo base: https://huggingface.co/tencent/Youtu-Embedding/blob/main/LICENSE
- Repositorio mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- PR de soporte de Youtu-Embedding: https://github.com/Blaizzy/mlx-embeddings/pull/90
- Fork con la rama de soporte: https://github.com/Hu-Wentao/mlx-embeddings/tree/add-youtu-embedding
