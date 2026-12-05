# kyr0/Winzling-Embed-a8m-64k

## Resumen

Winzling-Embed-a8m-64k es un modelo de embeddings de frases (sentence-similarity) desarrollado por kyr0, pensado para despliegue en el borde (edge) y en entornos sin GPU. Se deriva del modelo base `hotchpotch/bekko-embedding-v1-a8m` mediante una reduccion agresiva del vocabulario (de 256.000 a 65.536 tokens) especializada en aleman, ingles y ruso, manteniendo intacto el codificador transformer de 4 capas y 384 dimensiones.

El resultado es un grafo ONNX de 30,46 MB (27,94 MB con Brotli nivel 11) que conserva 7.671.168 parametros activos del transformer original, con pesos cuantizados a UINT4 asimetrico por bloques y tabla de embeddings de tokens en INT8. El modelo total declarado en safetensors es de 32.836.992 parametros, frente a los 105.975.168 del modelo original, gracias a la poda del vocabulario.

Su relevancia actual reside en la combinacion de tamano minimo (menos de 30 MB transferidos al cliente), soporte multilingue para tres idiomas de alto uso, contexto de hasta 8.192 tokens y ejecucion en CPU o WebAssembly sin acelerador. Esta orientado a recuperacion de informacion (retrieval), busqueda semantica y similitud de frases en aplicaciones cliente, navegador o dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo mmBERT / ModernBERT (4 capas, 384 dimensiones) |
| Parametros totales | 32.836.992 |
| Parametros activos | 7.671.168 (transformer, sin contar embeddings) |
| Longitud de contexto | Hasta 8.192 tokens (heredado de Bekko) |
| Tipos de cuantizacion | UINT4 asimetrico por bloques (tamano de bloque 32) en pesos MatMul; INT8 por filas en tabla de embeddings de tokens; exportacion ONNX |
| Idiomas soportados | Aleman (de), ingles (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_uint4.onnx`), safetensors, artefactos Brotli (`.br`) y Zstandard (`.zst`) |
| Pooling | Mean pooling |
| Similitud | Coseno |
| Prefijos de consulta/documento | No requiere |
| Dimension del embedding | 384 |
| Vocabulario | 65.536 tokens (reducido desde 256.000) |

## Arquitectura y entrenamiento

El modelo emplea un encoder transformer de 4 capas y 384 dimensiones de tipo mmBERT / ModernBERT, heredado de `hotchpotch/bekko-embedding-v1-a8m`. La innovacion principal es la reduccion del vocabulario multilingue de 256.000 a 65.536 tokens, seleccionados especificamente para aleman, ingles y ruso, lo que reduce el tamano del modelo de 105,9 millones a 32,8 millones de parametros totales sin tocar los 7,67 millones de parametros activos del transformer.

La exportacion se realiza a ONNX con pesos UINT4 asimetricos por bloques (tamano 32) y tabla de embeddings en INT8 por filas. El fichero UINT4 por defecto no es una simple cuantizacion post-entrenamiento: sus codigos de 4 bits fueron recuantizados con GPTQ y sus escalas de bloque en float32 se entrenaron para imitar a un modelo profesor mas potente, en un proceso de destilacion de conocimiento. Los datos de entrenamiento y evaluacion citados incluyen `deepset/germandpr`, `deepset/germanquad`, `sentence-transformers/natural-questions`, `miracl/miracl`, `miracl/miracl-corpus`, `HuggingFaceFW/fineweb` y `HuggingFaceFW/fineweb-2`. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de embeddings de frases y documentos de 384 dimensiones con mean pooling y similitud coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica en aleman, ingles y ruso.
- Similitud de frases y deteccion de duplicados o parafrasis.
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de NLP.
- Soporte multilingue limitado a los tres idiomas del vocabulario especializado.
- Contexto de hasta 8.192 tokens, adecuado para pasajes largos y documentos extensos.
- Despliegue en CPU y en navegador mediante ONNX Runtime y WebAssembly, sin GPU.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No se documenta soporte de tool calling, razonamiento multi-paso ni capacidades de vision o audio, al tratarse de un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en navegador: el grafo ONNX de 30,46 MB puede descargarse al cliente y ejecutarse con WebAssembly, permitiendo busquedas locales sobre indices de documentos sin enviar consultas al servidor.
- Recuperacion aumentada (RAG) en dispositivos con recursos limitados: con 7,67 millones de parametros activos y cuantizacion UINT4, el modelo cabe en entornos edge y puede indexar y consultar corpus de aleman, ingles o ruso en CPU.
- Atencion al cliente multilingue: el modelo puede alimentar la capa de recuperacion de una base de conocimiento en los tres idiomas soportados, con embeddings de 384 dimensiones y similitud coseno para seleccionar respuestas relevantes.
- Deduplicacion y agrupacion de documentos: la similitud coseno sobre embeddings permite detectar contenido duplicado o casi duplicado en corpus multilingues de aleman, ingles y ruso.
- Clasificacion y enrutado de tickets: los embeddings sirven como entrada a clasificadores ligeros para dirigir consultas al equipo adecuado segun su contenido semantico.
- Busqueda en aplicaciones de escritorio o moviles: la inferencia en CPU (6,6 ms por consulta en Node.js nativo y 21 ms en Chromium con WebAssembly, segun el benchmark del autor) hace viable la busqueda semantica en tiempo real sin backend dedicado.
- Filtrado previo en pipelines de recuperacion: al ser un modelo pequeno, puede actuar como primera etapa de recuperacion antes de un reranker mas costoso, reduciendo el numero de candidatos.

## Benchmarks y rendimiento

Resultados publicados en la model card (nDCG@10 salvo indicacion). La columna "Original UINT4" corresponde al fichero UINT4 original y "Default UINT4" al fichero por defecto del repositorio.

| Benchmark | Original UINT4 | Default UINT4 | FP32 |
|---|---:|---:|---:|
| 23 tareas Nano retrieval, macro | 0,6172 | 0,6260 | 0,6233 |
| Nano, aleman (15 tareas) | 0,5662 | 0,5767 | 0,5718 |
| Nano, ingles (6 tareas) | 0,6619 | 0,6681 | 0,6700 |
| Nano, ruso (2 tareas) | 0,8649 | 0,8699 | 0,8694 |
| Subconjunto MTEB de 10 tareas (de, en, ru), media | 71,478 | 72,006 | no medido |
| belebele-tiny-20, de/en/ru (150 preguntas) | 0,8764 | 0,8802 | no medido |
| belebele-tiny-20, fr/id/nl/it/pt/es (300) | 0,7829 | 0,7791 | no medido |
| belebele-tiny-20, otros 11 idiomas (550) | 0,3061 | 0,3140 | no medido |
| belebele-tiny-20, 20 idiomas (1.000) | 0,5347 | 0,5385 | no medido |

Advertencias del autor: ninguna de estas cifras es una puntuacion oficial completa de MMTEB Multilingual v2. La cifra MTEB es la media de un subconjunto limitado de 10 tareas evaluado solo en subconjuntos de idioma aleman, ingles o ruso. El modelo upstream Bekko reporta 56,7 Mean(Task) en el benchmark oficial de 131 tareas, no directamente comparable. En el total Nano, el fichero por defecto gana 0,0075 nDCG@10 (IC 95% +0,0003 a +0,0148) y en MTEB esta por delante en 7 de 10 tareas (p = 0,036). En belebele-tiny-20 ninguna diferencia por grupo es significativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el grafo ONNX UINT4 ocupa 30,46 MB en disco y puede ejecutarse en CPU o WebAssembly.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU moderna (A100, H100, RTX 4090) puede ejecutarlo sobradamente, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (nativo y WebAssembly), `text-embeddings-inference`, endpoints compatibles, `sentence-transformers` para los pesos safetensors.
- Latencia y throughput: 6,6 ms por consulta en Node.js con ONNX Runtime nativo y 21 ms en Chromium con WebAssembly, en un solo hilo (medianas medidas en un Apple M5 Max, 2026-11-08).
- Transferencia al cliente: 39,76 MB para el grafo y ambos ficheros de tokenizer, o 28,81 MB con Brotli nivel 11.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Formato |
|---|---|---:|---|---|---|
| Winzling-Embed-a8m-64k | 32.836.992 | 8.192 | de, en, ru | MIT | ONNX UINT4, safetensors |
| hotchpotch/bekko-embedding-v1-a8m (base) | 105.975.168 | 8.192 | multilingue (vocabulario 256.000) | no disponible en la informacion proporcionada | safetensors |
| Modelos de embeddings multilingues de gran tamano (p. ej. familia MMTEB) | no disponible | no disponible | multilingue | no disponible | no disponible |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El modelo base Bekko es el referente inmediato: Winzling reduce parametros totales en un 69% y el tamano del grafo a 30,46 MB, a costa de limitar el vocabulario a tres idiomas y de una evaluacion parcial.

## Limitaciones y advertencias

- El vocabulario esta especializado en aleman, ingles y ruso; el rendimiento en otros idiomas cae drasticamente (0,3140 nDCG@10 en los otros 11 idiomas de belebele-tiny-20 frente a 0,8802 en de/en/ru).
- Las cifras MTEB publicadas corresponden a un subconjunto limitado de 10 tareas y no son comparables con puntuaciones oficiales completas de MMTEB Multilingual v2.
- La cuantizacion UINT4 y la recuantizacion con GPTQ introducen perdidas respecto a FP32, aunque en las tareas medidas el fichero por defecto supera al original UINT4 y se acerca al FP32.
- No se documentan sesgos especificos del modelo en la informacion disponible; al derivar de un modelo multilingue entrenado con datos web, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion no aplica en sentido generativo, pero los embeddings pueden producir similitudes erroneas en dominios muy especializados o en textos fuera de los tres idiomas soportados.
- La licencia MIT permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones propias que conviene revisar.
- El modelo no genera texto ni soporta tool calling; su uso esta limitado a representaciones vectoriales.
- El contexto maximo de 8.192 tokens implica truncamiento en documentos mas largos, lo que puede degradar la recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kyr0/Winzling-Embed-a8m-64k
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a8m
- Repositorio defuss-vectorsearch y benchmark: https://github.com/kyr0/defuss-vectorsearch#benchmark
- Paper de referencia (arxiv:2604.01694): https://arxiv.org/abs/2604.01694
- Paper de referencia (arxiv:2607.25180): https://arxiv.org/abs/2607.25180
- Dataset deepset/germandpr: https://huggingface.co/datasets/deepset/germandpr
- Dataset deepset/germanquad: https://huggingface.co/datasets/deepset/germanquad
- Dataset sentence-transformers/natural-questions: https://huggingface.co/datasets/sentence-transformers/natural-questions
- Dataset miracl/miracl: https://huggingface.co/datasets/miracl/miracl
- Dataset miracl/miracl-corpus: https://huggingface.co/datasets/miracl/miracl-corpus
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
