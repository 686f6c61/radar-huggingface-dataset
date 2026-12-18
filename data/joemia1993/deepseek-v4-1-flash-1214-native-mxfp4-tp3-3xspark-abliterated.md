# joemia1993/DeepSeek-V4.1-Flash-1214-Native-MXFP4-TP3-3xSpark-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Native-MXFP4-TP3-3xSpark-Abliterated es una distribucion cuantizada y modificada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario joemia1993. No es un modelo entrenado desde cero, sino un empaquetado especifico para un cluster de tres nodos NVIDIA DGX Spark (SoC GB10, arquitectura sm_121a, 128 GB de memoria unificada LPDDR5X por nodo) con paralelismo tensorial TP=3 y cuantizacion nativa MXFP4/MXFP8 sin perdida adicional. El autor lo describe como una distribucion "lossless" que reparte los pesos oficiales entre tres rangos sin recuantizar.

La relevancia de esta ficha es acotada: se trata de un artefacto muy especializado, con 0 descargas y 0 likes en el momento de la consulta, orientado a un runtime propietario de terceros (spark-lang) y a un hardware concreto. Incluye ademas una capa de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) que modifica 58 tensores densos, y un codificador de vision independiente de 32 capas. El modelo base se presenta como un MoE de aproximadamente 560B parametros segun el texto de la model card, con vision y tablas Engram almacenadas en NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (DSpark) y tablas Engram; codificador de vision independiente de 32 capas |
| Parametros totales | No disponible de forma explicita; la model card menciona "checkpoint de 560B" |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 y MXFP8 nativos (sin recuantizacion adicional); BF16 en el codificador de vision |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base segun la model card) |
| Formato de pesos | `.spkw` (pesos por rango), `.spke` (tablas Engram), `.spko` (overlay de abliteration), `.npz` y `.json` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 384 expertos enrutados (dimensión intermedia I=2304, repartida como 768 por rango), expertos compartidos y una cabeza MTP de 3 capas denominada DSpark con 128 expertos (I=768 por rango). El empaquetado TP=3 reparte atencion, embeddings y LM-head entre tres rangos con un sharding desigual 3/3/2 (24/24/16 cabezas) o 3/2/3 mediante la variable de entorno SPARK_ATTN_SMALL_RANK=1, y aplica un sharding triple de las matrices wkv de Engram. Segun el autor, esto reduce las lecturas de DRAM de atencion un 62,5 % y deja los pesos residentes en aproximadamente 96,2-97,1 GiB por nodo, con unos 16 GiB libres por DGX Spark con vision activada.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base empleo RLHF o DPO. La innovacion tecnica destacada de este empaquetado es la capa de abliteration "Norm-Preserving Concept-Cone" (rank=3, alpha=1.0), que extrae un cono de direcciones de rechazo y modifica solo 58 tensores residuales densos (layers.{10..38}.attn.wo_b.weight y layers.{10..38}.ffn.shared_experts.w2.weight) manteniendo invariancia de norma L2 por columna, con un guard de inteligencia KL=0.01246 (umbral 0.02). El overlay se puede omitir en el arranque para ejecutar el modelo base sin modificar.

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida (chat_template.jinja).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision de 32 capas y 266 tensores en BF16.
- Razonamiento multi-paso y decodificacion especulativa mediante la cabeza MTP DSpark (3 capas).
- Memoria externa tipo Engram con tablas de lookup en NVMe via O_DIRECT (capas 1 y 14).
- Servidor compatible con la API de OpenAI (HTTP/SSE) con cache radix y cache Engram configurables.
- Ejecucion distribuida TP=3 sobre transporte RDMA/RoCE v2.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en un cluster de tres DGX Spark: el empaquetado TP=3 permite servir un modelo de gran tamano repartido entre tres nodos con ~96-97 GiB residentes por nodo, aprovechando la memoria unificada de 128 GB del GB10.
- Generacion de codigo en produccion con decodificacion especulativa: la cabeza DSpark ofrece 77,5 tok/s en modo dspark-code y 90,7 tok/s en dspark-structured (pico de 122 tok/s), adecuado para asistentes de codigo de baja latencia en un entorno on-premise.
- Servicio conversacional multiusuario: con batching concurrente alcanza 96,4 tok/s (C=4), 104,6 tok/s (C=8) y 131,1 tok/s (C=16 en modo plain), lo que permite atender varias sesiones simultaneas en un unico cluster.
- Analisis de documentos con imagen: el codificador de vision de 32 capas y 925,93 MiB permite tareas image-text-to-text como extraccion de informacion de capturas o documentos escaneados.
- Investigacion sobre alineacion y rechazo: el overlay de abliteration con informe KL y diagnostico por capa (ablit_1214.report.json) sirve para estudiar el efecto de eliminar direcciones de rechazo en modelos MoE grandes.
- Recuperacion de conocimiento mediante tablas Engram: las tablas de 94,42 GiB por capa en NVMe permiten consultas de n-gramas con hash precomputado (engram_meta.bin) sin cargar todo en memoria.
- Evaluacion de cuantizacion MXFP4/MXFP8: el quant_report.json y los pesos por rango permiten auditar la perdida de cuantizacion en un esquema TP=3 sin recuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rendimiento del runtime spark-lang sobre 3x DGX Spark:

| Escenario | Throughput | Latencia |
|---|---|---|
| plain-M1 (sin especulacion) | 41,8 tok/s | 24,9 ms/step |
| dspark-code (single-stream) | 77,5 tok/s | 49,2 ms/call |
| dspark-structured (single-stream) | 90,7 tok/s (pico 122,0) | no disponible |
| C=4 dspark | 96,4 tok/s | no disponible |
| C=8 dspark | 104,6 tok/s | no disponible |
| C=8 plain | 112,9 tok/s | no disponible |
| C=16 plain | 131,1 tok/s | no disponible |

## Requisitos de hardware

- VRAM/memoria: aproximadamente 96,2-97,1 GiB residentes por nodo DGX Spark con vision activada, dejando ~16 GiB libres por nodo. El repositorio ocupa 2,5 GB en Hugging Face, pero los ficheros de pesos suman 3 x 99,06 GiB mas 2 x 94,42 GiB de tablas Engram.
- GPU recomendadas: exclusivamente 3x NVIDIA DGX Spark (GB10, sm_121a, 128 GB LPDDR5X unificada por nodo) con ConnectX-7 en topologia de triangulo sin switch, 4 railes RoCE v2.
- No cabe en GPU de consumo: el modelo requiere tres nodos DGX Spark y no es ejecutable en RTX 4090 ni similares.
- Opciones de despliegue: runtime spark-lang (compilacion con CMake y CUDA_ARCHITECTURES=121a-real), servidor OpenAI-compatible con transporte RDMA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~560B (segun model card) | no disponible | no disponible | MIT (segun este repo) | Hugging Face |
| Este empaquetado TP=3 abliterated | ~560B (heredados) | no disponible | 41,8-131,1 tok/s en 3x DGX Spark | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (MoE de gran tamano con vision) sin inventar cifras.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo y reduce los filtros de alineacion: el propio autor advierte de que debe desplegarse con salvaguardas a nivel de aplicacion.
- El guard KL=0.01246 (umbral 0.02) sugiere una deriva no nula respecto al modelo base; no hay evaluaciones independientes de calidad tras la modificacion.
- Dependencia total de un runtime de terceros (spark-lang) y de un hardware muy especifico (3x DGX Spark con sm_121a); no hay portabilidad documentada a otros backends.
- El modelo base tiene licencia MIT segun este repo, pero no se ha verificado de forma independiente que el modelo original deepseek-ai/DeepSeek-V4.1-Flash-1214 comparta esa licencia.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni evidencia de reproducibilidad externa.
- Las tablas Engram requieren 94,42 GiB por capa en NVMe con O_DIRECT, lo que impone requisitos de almacenamiento y latencia de disco.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de fidelidad publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/joemia1993/DeepSeek-V4.1-Flash-1214-Native-MXFP4-TP3-3xSpark-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime spark-lang: https://github.com/lifecoder1988/spark-lang
