# arthurhdr/lite-embed-edge-v2

## Resumen

lite-embed-edge-v2 es un modelo de embeddings de frases (sentence-similarity) desarrollado por el usuario arthurhdr, diseñado para ejecutarse en dispositivos de borde (edge) con recursos muy limitados. Se trata de un XLMRobertaModel de 12 capas y aproximadamente 27,9 millones de parámetros, inicializado desde intfloat/multilingual-e5-small y destilado mediante un ensamblado multi-teacher (BAAI/bge-m3 y Qwen/Qwen3-Embedding-0.6B) con minería de negativos duros mediante cross-encoder. Su relevancia radica en que ofrece una calidad de recuperación semántica bilingüe (portugués e inglés) comparable a modelos cientos de veces más grandes, en un paquete de 18,6 MiB en ONNX INT4 o 22,2 MiB en GGUF Q4_K_M, ejecutable en contenedores de 64 MB sin swap.

La versión v2 puntúa 68,97 en MTEB v2 (GGUF Q4_K_M) y 68,69 en ONNX INT4, superando ligeramente a intfloat/multilingual-e5-small (68,78) con un tamaño en disco 21 a 25 veces menor. Incluye Matryoshka Representation Learning nativo de cuatro niveles (384d, 256d, 128d y 64d) y un tokenizador podado de 16.384 tokens Unigram con paridad bit-exacta entre Python, Rust y llama.cpp. Se distribuye bajo licencia Apache-2.0, sin términos Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaModel (transformer de 12 capas) |
| Parametros totales | 27.931.008 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (QAT), INT8, GGUF Q4_K_M, GGUF Q8_0, GGUF Q4_0, GGUF F16 |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |
| Dimension de embedding | 384d nativo, con MRL a 256d, 128d y 64d |
| Tokenizador | Unigram podado de 16.384 tokens (tokenizer.json y sentencepiece.bpe.model sincronizados) |
| Tamano en disco | 18,6 MiB (ONNX INT4), 22,2 MiB (GGUF Q4_K_M), 28,6 MiB (ONNX INT8) |

## Arquitectura y entrenamiento

El modelo es un XLMRobertaModel de 12 capas puro, sin capas de proyección personalizadas (`2_Dense`), lo que permite que funcione de forma nativa en SentenceTransformers, ONNX Runtime, llama.cpp, Ollama y el componente `core-rs` en Rust. Se inicializó a partir de intfloat/multilingual-e5-small (MIT) y se destiló con un ensamblado adaptativo multi-teacher que combina BAAI/bge-m3 (MIT) y Qwen/Qwen3-Embedding-0.6B (Apache-2.0). Además, se empleó minería de negativos duros con el cross-encoder BAAI/bge-reranker-v2-m3 (Apache-2.0).

El proceso de entrenamiento combinó dos etapas fusionadas mediante WiSE-FT con una ponderación de 0,80 para la etapa 1 y 0,20 para la etapa 2, seguido de cuantización consciente del entrenamiento (QAT) de tipo Multi-Scale Block-32 INT4. El tokenizador fue podado a 16.384 tokens Unigram con desfase Fairseq sincronizado, logrando paridad bit-exacta entre implementaciones. La evaluación verificó paridad numérica entre Python ORT y Rust `core-rs`: `mean_cos = 1.00000000`, `min_cos = 0.99999995`, `i8_max_abs_diff = 0` y 0 diferencias de bit en 38.400 bits en 100 sondas adversariales.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (sentence-similarity).
- Soporte bilingue portugues (PT-BR) e ingles (EN), con evaluacion cruzada PT↔EN (XL Belebele PT↔EN = 86,70).
- Four-level Matryoshka Representation Learning (MRL) nativo a 384d, 256d, 128d y 64d sin capa de proyeccion adicional.
- Ejecucion offline sin PyTorch, a traves de ONNX Runtime, llama.cpp, Ollama y Rust core-rs.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints OpenAI-compatible.
- Cuantizacion INT4/INT8 con QAT y formatos GGUF para despliegue en contenedores de bajo consumo.
- No se han documentado capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica embebida en dispositivos: para indexar y consultar documentos en aplicaciones offline de escritorio o moviles, aprovechando el tamano de 18,6 MiB en ONNX INT4 y el pico de 40 MiB de RAM, compatible con contenedores sin swap de 64 MB.
- Atencion al cliente multilingue PT/EN en entornos con hardware minimo: con 15,5 ms de p50 en caliente (INT4) o 8,1 ms (INT8) en un solo nucleo de CPU, permite desplegar busqueda de respuestas o clasificacion de intenciones sin GPU.
- Deduplicacion y clustering de documentos en pipelines offline: la similitud coseno sobre embeddings de 384d o 128d MRL es suficiente para agrupar noticias o tickets sin acceso a red ni a servicios en la nube.
- Recuperacion aumentada (RAG) en entornos de borde: el modelo cabe en el presupuesto de memoria de gateways, routers o Raspberry Pi, permitiendo generacion aumentada por recuperacion en infraestructura sin conexion.
- Filtrado previo de candidatos para reranking en produccion: los negativos duros minados con bge-reranker-v2-m3 hacen que el modelo sirva como primera etapa barata antes de un cross-encoder costoso.
- Sistemas de recomendacion basados en contenido: embeddings de descripciones o catalogos bilingues para similitud de items, con opcion de reducir la dimension a 64d para almacenar menos indices vectoriales.
- Clasificacion zero-shot mediante similitud de prototipos: usado en moderacion de contenido o etiquetado rapido en aplicaciones de borde.
- Busqueda en aplicaciones de escritorio o moviles sin conexion: integrable via llama.cpp/Ollama (`ollama run hf.co/arthurhdr/lite-embed-edge-v2-GGUF:Q4_K_M`) o la CLI en Rust `lite-embed`.

## Benchmarks y rendimiento

Evaluacion publica MTEB v2 / BEIR / MASSIVE (12 tareas oficiales, 14 subconjuntos; Tatoeba excluida por contaminacion; `mteb==2.28.16`, 1 hilo de CPU):

| Modelo | Licencia | Dim | Disco | RAM pico (1T) | Arranque en frio (1T) | p50 en caliente | PT Avg (6) | XL PT↔EN (2) | EN BEIR (3) | Short-7 Avg | Overall (14) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| google/embeddinggemma-300m | Gemma | 768 | 1.210,8 MiB | 1.226,6 MiB | 8.095 ms | 156,0 ms | 78,65 | 95,58 | 60,67 | 82,72 | 78,86 |
| arthurhdr/lite-embed-core-v1 (INT4) | Gemma | 256 | 240,4 MiB | 356,3 MiB (Rust) | 1.665 ms | 63,3 ms | 77,25 | 92,97 | 58,29 | 82,01 | 77,27 |
| Qwen/Qwen3-Embedding-0.6B (teacher) | Apache-2.0 | 1024 | ~1.200 MiB | no disponible | no disponible | no disponible | 74,76 | 93,74 | 57,15 | 75,94 | 74,62 |
| BAAI/bge-m3 (teacher) | MIT | 1024 | ~2.270 MiB | no disponible | no disponible | no disponible | 76,43 | 92,41 | 49,50 | 77,93 | 73,56 |
| lite-embed-edge-v2 GGUF Q4_K_M 384d | Apache-2.0 | 384 | 22,2 MiB | 64,9 MiB (llama) | 146,5 ms | 16,7 ms | 71,70 | 87,27 | 46,09 | 72,80 | 68,97 |
| intfloat/multilingual-e5-small | MIT | 384 | 470,0 MiB | 981,4 MiB | 8.260 ms | 33,7 ms | 72,06 | 87,17 | 45,96 | 72,31 | 68,78 |
| lite-embed-edge-v2 ONNX INT4 384d | Apache-2.0 | 384 | 18,6 MiB | 40,0 MiB (Rust) | 94,1 ms | 15,5 ms | 71,54 | 86,70 | 45,79 | 72,41 | 68,69 |
| lite-embed-edge-v2 ONNX INT4 256d MRL | Apache-2.0 | 256 | 18,6 MiB | 40,0 MiB (Rust) | 94,1 ms | 15,5 ms | 71,55 | 86,55 | 45,79 | 72,39 | 68,65 |
| lite-embed-edge-v2 ONNX INT8 384d | Apache-2.0 | 384 | 28,6 MiB | 49,3 MiB (Rust) | 93,6 ms | 8,1 ms | 71,44 | 86,53 | 45,42 | 72,62 | 68,49 |
| lite-embed-edge-v2 ONNX INT4 128d MRL | Apache-2.0 | 128 | 18,6 MiB | 40,0 MiB (Rust) | 94,1 ms | 15,5 ms | no disponible | no disponible | no disponible | no disponible | 67,67 |
| lite-embed-edge-v2 ONNX INT4 64d MRL | Apache-2.0 | 64 | 18,6 MiB | 40,0 MiB (Rust) | 94,1 ms | 15,5 ms | no disponible | no disponible | no disponible | no disponible | 63,91 |

Subconjuntos especificos reportados: NanoMSMARCO_pt = 54,88 (+13,38 frente a edge-v1), SciFact = 61,33, ArguAna = 50,01, XL Belebele PT↔EN = 86,70. El modelo a 128d MRL (67,67) supera a ibm-granite/granite-embedding-107m-multilingual (67,26, 217,6 MiB), y a 64d (63,91) supera a paraphrase-multilingual-MiniLM-L12-v2 (62,27, 476,4 MiB).

## Requisitos de hardware

- VRAM: no requiere GPU; es un modelo disenado para CPU. El pico de RAM medido es de 40,02 MiB (ONNX INT4 en Rust, contenedor cgroup sin swap de 64 MB), 49,33 MiB (ONNX INT8) y 64,9 MiB (GGUF Q4_K_M con llama.cpp).
- GPU recomendadas: no aplica como requisito; puede ejecutarse en CPUs de un solo nucleo. No se proporcionan datos de rendimiento en GPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en dispositivos sin GPU (Raspberry Pi, moviles, routers), dada su huella inferior a 65 MiB.
- Opciones de despliegue: ONNX Runtime (Python), Rust core-rs, llama.cpp, Ollama (`ollama run hf.co/arthurhdr/lite-embed-edge-v2-GGUF:Q4_K_M`), Text Embeddings Inference (TEI), endpoints OpenAI-compatible, y la CLI lite-embed.
- Latencia y throughput: 94,1 ms de arranque en frio y 15,5 ms p50 en caliente (INT4, 1 hilo); 93,6 ms y 8,1 ms p50 (INT8, con 123 qps en un nucleo de CPU); 146,5 ms y 16,7 ms p50 (GGUF Q4_K_M en llama.cpp).

## Comparativa con modelos similares

| Modelo | Licencia | Parametros | Contexto | Dimension | Disco | Overall MTEB v2 (14) | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| lite-embed-edge-v2 (ONNX INT4) | Apache-2.0 | 27,9 M | no disponible | 384d (MRL 256/128/64) | 18,6 MiB | 68,69 | HF, GGUF repo, Rust, Ollama |
| intfloat/multilingual-e5-small | MIT | ~118 M | no disponible | 384d | 470,0 MiB | 68,78 | HF |
| ibm-granite/granite-embedding-107m-multilingual | Apache-2.0 (segun model card citada, no verificado) | 107 M (segun nombre) | no disponible | no disponible | 217,6 MiB | 67,26 | HF |
| paraphrase-multilingual-MiniLM-L12-v2 | Apache-2.0 (no verificado en esta ficha) | no disponible | no disponible | 384d | 476,4 MiB | 62,27 | HF |
| google/embeddinggemma-300m | Gemma | ~300 M (segun nombre) | no disponible | 768d | 1.210,8 MiB | 78,86 | HF |

El modelo se posiciona en la frontera de Pareto publica MTEB v2: iguala o supera a multilingual-e5-small con 21-25 veces menos disco, y a 128d MRL supera a granite-embedding-107m, todo con licencia Apache-2.0 sin obligaciones de terminos Gemma.

## Limitaciones y advertencias

- Solo soporta portugues (PT-BR) e ingles; no hay evidencia de rendimiento en otros idiomas.
- La evaluacion MTEB es la reportada por el autor en la model card; no se dispone de validacion independiente en esta ficha.
- Aunque la licencia es Apache-2.0, los datos de evaluacion excluyen Tatoeba por contaminacion; en otros conjuntos podria haber contaminacion no documentada.
- El modelo es exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento de multiples pasos.
- Los valores de overall MTEB v2 para 128d/64d (67,67 y 63,91) se reportan en la model card sin desglose por subconjuntos.
- La dimension de contexto no esta documentada en los metadatos disponibles; conviene verificar el limite de tokens de entrada del XLMRobertaModel antes de usarlo en documentos largos.
- Aunque se publicitan cifras de paridad numerica entre implementaciones, estas proceden de pruebas del autor; en produccion conviene validar con los datos propios.
- Los modelos base (bge-m3, Qwen3-Embedding-0.6B, multilingual-e5-small) tienen licencias MIT/Apache-2.0; la destilacion sobre ellos no introduce terminos Gemma, pero conviene revisar el cumplimiento de las licencias de cada teacher en despliegues comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/arthurhdr/lite-embed-edge-v2
- Repositorio GGUF: https://huggingface.co/arthurhdr/lite-embed-edge-v2-GGUF
- Repositorio GitHub del ecosistema: https://github.com/arthurhdr/lite-embedding-agent
- Modelo base e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Teacher bge-m3: https://huggingface.co/BAAI/bge-m3
- Teacher Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Cross-encoder de negativos duros: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Modelo relacionado lite-embed-core-v1: https://huggingface.co/arthurhdr/lite-embed-core-v1
