# nativ-community/embeddinggemma-biomed-mxfp4

## Resumen

`nativ-community/embeddinggemma-biomed-mxfp4` es una conversion cuantizada en formato MXFP4 del modelo multimodal de embeddings biomedicos `google/embeddinggemma-biomed`, desarrollado originalmente por Google DeepMind. La version de Nativ Community esta pensada para ejecutarse localmente en Apple Silicon usando MLX-VLM, e incluye codificadores de texto, imagen y audio que generan un unico vector normalizado de 768 dimensiones por entrada.

El modelo resuelve tareas de recuperacion y similitud semantica en el dominio biomedico: busqueda de pasajes de investigacion, emparejamiento de figuras con pies de foto y representacion conjunta de multiples vistas (imagen, texto, audio, video) como un solo embedding. Su relevancia actual radica en que permite desplegar un encoder multimodal biomedico de ~740M de parametros en un portatil con chip Apple, con un peso en disco de 1,091 GB gracias a la cuantizacion de 4 bits aplicada solo al codificador de texto.

La cuantizacion MXFP4 afecta a las 219 matrices de pesos del codificador de texto, mientras que los 1.157 tensores restantes (codificadores de vision, audio y sus proyecciones) se mantienen en BF16. El autor advierte explicitamente de una mayor deriva de embeddings respecto a la version BF16, por lo que recomienda validar contra datos propios de recuperacion antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | embedding_gemma2 (encoder multimodal con codificadores de texto, vision y audio) |
| Parametros totales | ~740M |
| Parametros activos | no disponible (no es MoE; el autor indica 440M activos con imagenes y 270M solo texto) |
| Longitud de contexto | 8.192 tokens de presupuesto de entrada |
| Tipos de cuantizacion | MXFP4 (4 bits, tamano de grupo 32) en codificador de texto; BF16 en vision, audio y proyecciones |
| Idiomas soportados | multilingue |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors (MXFP4), libreria MLX / MLX-VLM |
| Dimension de salida | vector normalizado de 768 dimensiones |
| Tamano en disco | 1,091 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base `google/embeddinggemma-biomed` emplea la arquitectura EmbeddingGemma2, un encoder multimodal disenado para producir embeddings de oraciones y documentos. Incluye un codificador de texto y codificadores adicionales de vision y audio con sus proyecciones de entrada, de modo que puede generar un unico vector a partir de texto, imagenes, audio, video o combinaciones de ellos. La salida es siempre un vector normalizado de 768 dimensiones, lo que permite indexar documentos una sola vez y consultar con cualquier modalidad usando el mismo espacio vectorial.

La conversion de Nativ Community aplica cuantizacion MXFP4 (4 bits con tamano de grupo 32) exclusivamente al codificador de texto, afectando a 219 matrices de pesos. El resto de tensores del modelo, incluidos los codificadores de vision y audio, permanecen en BF16. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo original en la informacion proporcionada. El autor indica que el codificador de audio heredado no tiene adaptacion biomedica especifica.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas de imagen (image-feature-extraction) para busqueda visual y emparejamiento figura-texto.
- Extraccion de caracteristicas de audio y video (multimodal), aunque el audio no esta adaptado al dominio biomedico.
- Representacion conjunta de multiples vistas y texto acompanante en un solo vector de 768 dimensiones.
- Soporte multilingue.
- Prompting por tareas mediante prefijos (`task: search result | query: ...`, `title: ... | text: ...`) segun las convenciones de Google.
- Reduccion de dimensionalidad: el autor sugiere conservar los primeros 512 o 256 componentes y renormalizar en float32 para indices mas pequenos.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso (el modelo es un encoder, no un generador de texto).

## Casos de uso

- Busqueda de literatura biomedica: indexar pasajes de articulos y recuperar los mas relevantes para una consulta en lenguaje natural, usando prefijos de tarea (`query:` / `text:`) y similitud coseno sobre vectores de 768 dimensiones.
- Emparejamiento de figuras con pies de foto: generar embeddings de imagenes y de sus leyendas para alinear figuras con el texto correspondiente en articulos cientificos.
- Recuperacion multimodal en historiales: representar varias imagenes y texto clinico asociado como un unico vector para busqueda de casos similares (uso de investigacion y desarrollo, no diagnostico).
- Indexacion y busqueda en portatil Apple Silicon: desplegar el modelo localmente con MLX-VLM en un Mac para prototipar sistemas de recuperacion sin GPU dedicada, dado su peso de 1,091 GB.
- Deduplicacion y agrupamiento de documentos biomedicos: calcular embeddings de un corpus y agrupar por similitud para detectar duplicados o construir clusters tematicos.
- Sistemas RAG de dominio sanitario: usar el modelo como encoder de recuperacion en pipelines de generacion aumentada, almacenando los vectores de documento una vez y codificando cada consulta nueva con el mismo modelo.
- Clasificacion zero-shot por similitud: comparar el embedding de una entrada con embeddings de etiquetas o prototipos para tareas de categorizacion sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si publica una validacion numerica de fidelidad de la conversion frente al checkpoint original en Transformers 5.22.1 (CPU, float32), medida como similitud coseno minima sobre 13 vectores normalizados:

| Entrada | Coseno minimo vs. FP32 |
|---|---|
| Texto (incluido el ejemplo de recuperacion) | 0,965189 |
| Imagen | 0,985891 |
| Imagen con texto | 0,979088 |
| Dos imagenes juntas | 0,984198 |
| Audio | 0,970241 |
| Video | 0,987186 |

Estas cifras miden acuerdo numerico en ejemplos pequenos; el autor aclara que la calidad de recuperacion, el rendimiento clinico y el comportamiento con contexto completo requieren evaluacion separada.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 1,091 GB en disco; en inferencia se necesita espacio adicional para activaciones y el procesador, por lo que se recomienda al menos 4-8 GB de memoria unificada en Apple Silicon (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: Apple Silicon (el autor valido en un Apple M5 Max); no se documenta soporte para GPU NVIDIA/AMD en esta conversion, que depende de MLX.
- Cabe en GPU consumer: si, en chips Apple Silicon con memoria unificada suficiente; no se indica compatibilidad con RTX 4090 u otras GPU consumer x86.
- Opciones de despliegue: MLX-VLM (runtime probado, version 0.8.6) con MLX 0.33.0 y Transformers 5.22.1; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Precision de computo: mantener en BF16 o float32; float16 puede desbordar segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/embeddinggemma-biomed-mxfp4 | ~740M (MXFP4 en texto) | 8.192 tokens | texto, imagen, audio, video | Health AI Developer Foundations | Hugging Face (MLX) |
| nativ-community/embeddinggemma-biomed-bf16 | ~740M (BF16) | 8.192 tokens | texto, imagen, audio, video | Health AI Developer Foundations | Hugging Face (referencia del autor) |
| google/embeddinggemma-biomed | no disponible | 8.192 tokens | texto, imagen, audio, video | Health AI Developer Foundations | Hugging Face (modelo base) |

La diferencia principal entre las tres variantes es el formato de pesos: MXFP4 reduce el peso en disco a 1,091 GB pero introduce mayor deriva de embeddings, mientras que la version BF16 conserva mayor fidelidad numerica a costa de mayor tamano. El modelo base de Google es la referencia en Transformers.

## Limitaciones y advertencias

- La cuantizacion MXFP4 provoca mayor deriva de embeddings que la version BF16; el autor recomienda comparar ambas sobre datos propios de recuperacion antes de elegir.
- Es una herramienta de investigacion y desarrollo: no debe usarse directamente para diagnostico, tratamiento ni gestion de pacientes.
- El codificador de audio heredado no tiene adaptacion biomedica.
- Float16 puede desbordar en computo; usar BF16 o float32.
- La licencia Health AI Developer Foundations incluye restricciones vinculantes (seccion 3.2) y una politica de usos prohibidos; es necesario revisar los terminos antes de uso comercial o redistribucion.
- El modelo es un encoder de embeddings, no un generador: no soporta tool calling, agentes ni generacion de texto.
- La validacion publicada mide solo acuerdo numerico en ejemplos pequenos, no calidad de recuperacion ni comportamiento con contexto completo.
- No se dispone de datos sobre sesgos, tasa de alucinacion (no aplica a un encoder) ni evaluacion multilingue detallada en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-mxfp4
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Version BF16 de Nativ Community: https://huggingface.co/nativ-community/embeddinggemma-biomed-bf16
- Organizacion Nativ Community: https://huggingface.co/nativ-community
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- MLX-VLM (commit usado en la conversion): https://github.com/Neywa-Labs/mlx-vlm/tree/3786ac2fe3112c4e424bcfde8126ab1b061a898f
- Pesos originales (commit): https://huggingface.co/google/embeddinggemma-biomed/tree/a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56
- Mejores practicas e intencion de uso del modelo base: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Terminos de la licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Nativ (plataforma): https://runnativ.ai/
