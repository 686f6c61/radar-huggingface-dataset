# argot-labs/artha-embed-indianfs-v1

## Resumen

Artha Embed IndianFS v1 es un modelo de embeddings de texto desarrollado por Argot Labs, especializado en la indexación y recuperación de contenido del sector financiero indio. Se trata de un fine-tune de parámetros completos de la torre de texto de EmbeddingGemma-2, recortado a modalidad exclusivamente textual, con 271 millones de parámetros y una ventana máxima de entrada de 256 tokens. Su propósito es actuar como la mitad de recuperación de un sistema RAG orientado a servicios financieros minoristas en India, donde los modelos de embeddings genéricos fallan al confundir nombres de productos con conceptos genéricos.

El modelo aborda un problema concreto: en la documentación bancaria india, los nombres de producto ("premium travel card", "sweep-in fixed deposit", "FASTag", "NRE vs NRO") funcionan como consultas reales de los usuarios, pero los embeddings de propósito general los aproximan al término genérico "product" en lugar de a las tablas de comisiones, criterios de elegibilidad o páginas de documentación correspondientes. Además, el vocabulario financiero indio (₹1 lakh, EMI, TDS, KYC, CKYC, NACH, UPI, IMPS, NEFT, RTGS, PAN, Aadhaar, Form 15G/15H, sección 80C) presenta formas superficiales muy variadas para un mismo concepto que los modelos generales tienden a suavizar.

La relevancia actual del modelo radica en su eficiencia: alcanza un recall@10 de .698 en el conjunto de validación cerrado, comparable al .695 de la API alojada gemini-embedding-2, pero con 768 dimensiones en lugar de 3072 (108 MB de índice frente a 431 MB por cada 35.110 fragmentos), sin coste por token y sin que los documentos abandonen la máquina del usuario. Está publicado bajo licencia Apache 2.0 y se distribuye en el formato estándar de sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto de EmbeddingGemma-2, fine-tune de parámetros completos) |
| Parametros totales | 271.002.648 (271,0 M, solo torre de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada máxima |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en safetensors; los resultados de la model card se reportan en fp32) |
| Idiomas soportados | en (inglés), hi (hindi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout sentence-transformers con config.json, tokenizer.json, 1_Pooling/ y 2_Normalize/) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de parámetros completos de la torre de texto de google/embeddinggemma-2, con las torres de imagen y audio eliminadas, resultando en un repositorio exclusivamente textual de extremo a extremo (sin procesadores de imagen ni audio, por lo que no requiere torchvision, Pillow ni ffmpeg). No introduce arquitectura personalizada, pooling personalizado ni preprocesamiento personalizado: AutoModel, AutoTokenizer y SentenceTransformer funcionan tal cual. El repositorio incluye 1_Pooling/ y 2_Normalize/, de modo que encode() devuelve vectores normalizados L2 listos para un índice vectorial. La salida es un único vector L2-normalizado, truncable mediante Matryoshka, con similitud coseno (producto escalar sobre vectores normalizados).

El entrenamiento se realizó sobre 8.471 pares sintéticos consulta-pasaje, durante 1 época, en aproximadamente 50 minutos sobre un único M1 Pro con MPS. El objetivo es de recuperación (retrieval), no de similitud: se entrenó con pares pregunta-pasaje, usando los demás pasajes de cada lote como negativos, sin minería de negativos duros. Los pares se generaron para parecerse a consultas reales: variantes parafraseadas, abreviaturas, erratas, preguntas naturales largas y preguntas de dos pasajes, emparejadas con un pasaje que las responde. El corpus está dominado por páginas de producto, comisiones y procesos de banca minorista india. Los documentos se entrenaron y puntuaron con el formato "Page title — Section | text".

Un detalle operativo crítico: la consulta debe llevar el prompt `task: search result | query: ` en cada consulta. Sin él, recall@10 cae de .698 a .630 (fp32, 1.490 preguntas). No debe añadirse prompt a los documentos: `title: none | text: ` lo reduce a .679. La configuración del modelo aplicaba ese prompt de documento hasta el 2026-12-04, por lo que encode_document() lo aplicaba; ahora está vacío, y cualquier índice construido con encode_document() antes de esa fecha debe reindexarse.

## Capacidades

- Generación de embeddings de texto densos para recuperación (retrieval) e indexación vectorial, no para generación de texto.
- Búsqueda semántica y similitud de frases (sentence-similarity) orientada a recuperación de documentación financiera.
- Soporte de RAG (retrieval-augmented generation) como componente de recuperación.
- Embeddings truncables mediante Matryoshka, lo que permite reducir la dimensionalidad del vector a costa de cierto rendimiento.
- Salida normalizada L2 lista para índice vectorial, con similitud coseno.
- Soporte bilingüe inglés-hindi.
- Especialización en vocabulario y unidades del sector financiero indio (EMI, TDS, KYC, CKYC, NACH, UPI, IMPS, NEFT, RTGS, PAN, Aadhaar, Form 15G/15H, sección 80C, ₹1 lakh, etc.).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Motor de recuperación en un sistema RAG de atención al cliente bancaria: el modelo indexa las páginas de producto, comisiones y procesos de una entidad financiera india y devuelve los pasajes relevantes para cada consulta del usuario, de modo que el generador downstream tenga material citable en lugar de una página de marketing o un producto hermano.
- Resolución de consultas por nombre de producto: ante entradas como "premium travel card", "co-branded card", "sweep-in fixed deposit" o "insta loan against card", el modelo aproxima la consulta a la tabla de comisiones, criterios de elegibilidad y documentación de ese producto concreto, en lugar de al término genérico "product".
- Búsqueda híbrida sobre documentación regulatoria y de proceso: combinado con búsqueda léxica (el autor publica una entrada de blog sobre hybrid search), permite recuperar cláusulas largas con cifras relevantes como "account closure charges", "premature withdrawal penalty" o "renewal fee waiver on ₹1 lakh spend", donde los modelos entrenados en similitud ordenan bien las paráfrasis pero mal el detalle a nivel de cláusula.
- Asistente interno para empleados bancarios: indexación de manuales de producto y procedimientos para que el personal consulte rápidamente condiciones, comisiones y requisitos de cada producto sin salir de la intranet, con la ventaja de que ningún documento abandona la máquina.
- Normalización de vocabulario financiero indio: el modelo agrupa formas superficiales distintas del mismo concepto (₹1 lakh frente a ₹1,00,000, per-annum frente a per-quarter, KYC frente a CKYC) gracias al entrenamiento específico sobre ese vocabulario.
- Despliegue en infraestructura modesta: con 271 M de parámetros y 108 MB de índice por cada 35.110 fragmentos a 768 dimensiones, el modelo puede ejecutarse en 2 CPUs y 4 GB de RAM (el autor publica una entrada de blog al respecto), lo que lo hace viable para equipos sin GPU o con presupuesto de infraestructura limitado.
- Soporte bilingüe para clientes hindi: el modelo lidera en preguntas en hindi (.858 frente a .790 del modelo alojado), útil para entidades que atienden a usuarios que consultan en hindi.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al conjunto de validación cerrado, en fp32, sobre 1.490 preguntas y 35.110 fragmentos. La comparación es con la API alojada gemini-embedding-2.

| Metrica | Artha Embed IndianFS v1 | gemini-embedding-2 |
|---|---|---|
| recall@10 global | .698 | .695 |
| recall@10 en inglés | .663 | .674 |
| recall@10 en hindi | .858 | .790 |
| recall@30 | inferior en 0,81 puntos | superior |
| Dimensiones del vector | 768 | 3072 |
| Tamano de índice (35.110 fragmentos) | 108 MB | 431 MB |
| Contexto máximo | 256 tokens | 8.192 tokens |

Ablaciones reportadas en la model card (fp32, 1.490 preguntas):

| Configuracion | recall@10 |
|---|---|
| Con prompt de consulta (`task: search result \| query: `) | .698 |
| Sin prompt de consulta | .630 |
| Con prompt de documento (`title: none \| text: `) | .679 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 271 M de parámetros, en fp32 el modelo ocupa aproximadamente 1,1 GB (tamaño del repo), y en cuantizaciones de 8 o 4 bits sería sustancialmente menor, aunque el autor no publica cifras de cuantización.
- GPU recomendadas: no disponible; el autor reporta entrenamiento en un M1 Pro (MPS) y publica una entrada de blog sobre inferencia en 2 CPUs y 4 GB de memoria, lo que sugiere que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos unos pocos GB de memoria, dado el tamaño del modelo; no se publican cifras concretas por modelo de GPU.
- Opciones de despliegue: sentence-transformers (probado con la versión 6.3.0 y transformers 5.26.0; transformers 4.x no reconoce esta arquitectura). El autor publica argot-inference en GitHub como opción de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible; solo se reporta el tiempo de entrenamiento (~50 minutos en un M1 Pro con MPS), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | recall@10 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Artha Embed IndianFS v1 | 271 M | 256 tokens | 768 (Matryoshka) | .698 | Apache 2.0 | Hugging Face, local |
| gemini-embedding-2 (Google) | no disponible | 8.192 tokens | 3072 | .695 | propietaria (API) | API alojada, coste por token |
| EmbeddingGemma-2 (Google, base) | no disponible (torre de texto base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación principal disponible es con gemini-embedding-2: Artha Embed iguala el recall@10 global (.698 frente a .695) con un vector cuatro veces menor y sin coste por token, pero pierde en recall a profundidad (r@30, +0,81 puntos para el modelo alojado), rinde peor en inglés (.663 frente a .674), maneja peor las erratas en inglés y acepta 256 tokens de contexto frente a 8.192. El empate global promedia un empate en inglés y una ventaja en hindi (.858 frente a .790, aunque a partir de solo 39 pasajes). No se dispone de datos de benchmarks frente a otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 256 tokens de entrada máxima, frente a los 8.192 de gemini-embedding-2, lo que limita la indexación de pasajes largos o documentos completos.
- El modelo alojado de Google maneja mejor las erratas en inglés y tiene mayor recall a profundidad (r@30).
- La ventaja en hindi se basa en solo 39 pasajes, por lo que la cifra de .858 debe interpretarse con cautela.
- El prompt de consulta es obligatorio: sin `task: search result | query: `, recall@10 cae de .698 a .630. No debe añadirse prompt de documento.
- Cambio de configuración el 2026-12-04: hasta esa fecha encode_document() aplicaba el prompt `title: none | text: `; ahora está vacío. Cualquier índice construido antes de esa fecha debe reindexarse.
- Entrenado sobre solo 8.471 pares sintéticos durante 1 época y sin minería de negativos duros, lo que puede limitar la robustez fuera del dominio financiero indio.
- Especialización estrecha: el rendimiento fuera del dominio financiero indio (y fuera de inglés e hindi) no está documentado y probablemente sea inferior al de modelos de propósito general.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los errores de recuperación (devolver un producto hermano o una página de marketing en lugar del pasaje correcto) pueden propagarse al generador downstream y producir respuestas incorrectas sin cita válida.
- Compatibilidad: requiere transformers 5.26.0 o superior; transformers 4.x no reconoce esta arquitectura.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base google/embeddinggemma-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Argot Labs: https://argot-labs.github.io/
- Cómo se construyó el modelo: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Inferencia en 2 CPUs y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- Búsqueda híbrida: https://argot-labs.github.io/blog/hybrid-search/
- argot-inference en GitHub: https://github.com/argot-labs/argot-inference
- Modelo base EmbeddingGemma-2: https://huggingface.co/google/embeddinggemma-2
