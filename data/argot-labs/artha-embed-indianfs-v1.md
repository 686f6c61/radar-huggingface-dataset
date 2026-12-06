# argot-labs/artha-embed-indianfs-v1

## Resumen

Artha Embed — IndianFS v1 es un modelo de embeddings de texto desarrollado por Argot Labs, especializado en recuperación de información (retrieval) para el dominio de servicios financieros indios. Se trata de un ajuste fino de parámetros completos de la torre de texto de google/embeddinggemma-2, recortada para operar únicamente con texto, que transforma pasajes y preguntas en vectores densos L2-normalizados listos para un índice vectorial. Con 271 millones de parámetros y una ventana de entrada máxima de 256 tokens, está pensado como la mitad de recuperación de un sistema RAG (Retrieval-Augmented Generation) para banca minorista, tarjetas, depósitos y procesos regulatorios en India.

El problema que aborda es concreto: los modelos de embeddings de propósito general tratan un banco como una empresa y una tarjeta como un instrumento de pago, pero no capturan que en la banca minorista india el nombre del producto es la consulta ("premium travel card", "sweep-in fixed deposit", "FASTag", "NRE vs NRO") y que la misma pregunta de tarifas tiene una respuesta distinta por producto. El modelo aprende vocabulario y unidades del dominio financiero indio (₹1 lakh, EMI, TDS, KYC, CKYC, NACH, UPI, IMPS, NEFT, RTGS, PAN, Aadhaar, Form 15G/15H, sección 80C) en lugar de aproximarlo con texto genérico.

Es relevante ahora porque ofrece, según el autor, un rendimiento en recall@10 comparable a una API de embeddings alojada de primer nivel (Google gemini-embedding-2) con 768 dimensiones en lugar de 3072, lo que reduce el tamaño del índice a 108 MB frente a 431 MB por 35.110 fragmentos, sin coste por token y sin que los documentos abandonen la máquina del usuario. La licencia es Apache 2.0 y el modelo se publica en el formato estándar de sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto de EmbeddingGemma-2, ajuste fino de parámetros completos) |
| Parametros totales | 271.002.648 (271,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada máxima |
| Tipos de cuantizacion | no disponible (el autor reporta evaluaciones en fp32; no se enumeran cuantizaciones publicadas) |
| Idiomas soportados | en (inglés), hi (hindi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,1 GB, layout sentence-transformers con config.json, tokenizer.json, 1_Pooling/ y 2_Normalize/) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos de la torre de texto de google/embeddinggemma-2, recortada para eliminar las torres de imagen y audio, de modo que el repositorio es solo texto de principio a fin y no requiere torchvision, Pillow ni ffmpeg. No introduce arquitectura, pooling ni preprocesado personalizados: AutoModel, AutoTokenizer y SentenceTransformer funcionan tal cual (probado con sentence-transformers 6.3.0 y transformers 5.26.0; transformers 4.x no reconoce esta arquitectura). La salida es un único vector L2-normalizado, truncable mediante Matryoshka, y la similitud es coseno (producto escalar sobre vectores normalizados).

El entrenamiento se realizó sobre 8.471 pares sintéticos pregunta–pasaje, con una época y aproximadamente 50 minutos en un único M1 Pro (MPS). El objetivo es de retrieval, no de similitud: se entrenó con pares pregunta–pasaje donde los demás pasajes del lote actúan como negativos, sin minería de negativos duros. Los pares se generaron para parecerse a consultas reales (variantes parafraseadas, abreviaturas, erratas, preguntas naturales largas y preguntas de dos pasajes) y se emparejaron con el pasaje que las responde. El vocabulario del dominio se aprende, no se consulta en un diccionario. La convención de prompts es estricta: cada consulta debe llevar el prompt `task: search result | query: `; los documentos no llevan prompt y se entrenaron y puntuaron como `Page title — Section | text`. Sin el prompt de consulta, recall@10 cae de .698 a .630 (fp32, 1.490 preguntas), y añadir un prompt de documento (`title: none | text: `) lo baja a .679.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes (feature-extraction).
- Codificación de consultas y documentos con prompts diferenciados (prompt de consulta obligatorio, sin prompt de documento).
- Vectores de salida L2-normalizados listos para índice vectorial, con truncamiento Matryoshka para reducir dimensionalidad.
- Recuperación bilingüe inglés–hindi sobre contenido financiero indio.
- Especialización en vocabulario de banca minorista india: productos, tarifas, elegibilidad, procesos y texto regulatorio.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema sentence-transformers.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es exclusivamente un modelo de embeddings de texto.

## Casos de uso

- RAG sobre documentación bancaria de productos: el modelo indexa páginas de tarifas, elegibilidad y documentos de cada producto y recupera el pasaje correcto cuando el cliente escribe el nombre del producto, evitando que el recuperador devuelva un producto hermano o la landing de marketing.
- Atención al cliente automatizada en banca minorista: dada una pregunta como "¿cuál es la cuota anual de la tarjeta premium?", el prompt de consulta y la ventana de 256 tokens permiten recuperar la cláusula de tarifas concreta para que el generador cite la fuente.
- Búsqueda interna para agentes y empleados bancarios: recuperación de cláusulas regulatorias y de proceso ("cargos por cierre de cuenta", "penalización por retirada anticipada") sobre corpus largos, donde los modelos entrenados en similitud rankean mal el detalle a nivel de cláusula.
- Sistemas de preguntas frecuentes bilingües inglés–hindi: el modelo lidera en preguntas en hindi (.858 frente a .790 del modelo alojado de referencia) sobre un conjunto pequeño de 39 pasajes, adecuado para portales de atención en ambos idiomas.
- Indexación de bajo coste en infraestructura propia: con 768 dimensiones y 108 MB de índice por 35.110 fragmentos, encaja en despliegues sin factura por token y sin enviar documentos confidenciales a terceros.
- Procesamiento en hardware modesto: el autor documenta inferencia en 2 CPU y 4 GB de RAM mediante su runtime argot-inference, útil para prototipos o despliegues en el borde sin GPU.
- Filtrado y deduplicación semántica de catálogos de productos financieros: los embeddings normalizados permiten agrupar variantes de un mismo producto (por ejemplo, distintas formas de escribir "NRE" y "NRO") antes de construir el índice.

## Benchmarks y rendimiento

Los datos disponibles provienen de la validación cerrada del autor y comparan con Google gemini-embedding-2. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

| Metrica | Artha Embed IndianFS v1 | gemini-embedding-2 |
|---|---|---|
| recall@10 global | .698 | .695 |
| recall@30 global | no disponible | +0,81 puntos sobre Artha |
| recall@10 preguntas en inglés | .663 | .674 |
| recall@10 preguntas en hindi | .858 (39 pasajes) | .790 |
| Dimensiones de salida | 768 | 3072 |
| Tamano de indice (35.110 fragmentos) | 108 MB | 431 MB |
| Contexto de entrada | 256 tokens | 8.192 tokens |

Nota: sin el prompt de consulta, recall@10 cae a .630; con prompt de documento añadido, a .679 (fp32, 1.490 preguntas).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 271 M parámetros; en fp32 ocupa aproximadamente 1,1 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente, y el autor reporta entrenamiento e inferencia en un M1 Pro con MPS.
- Cabe en GPU consumer: sí, con amplio margen; también se documenta inferencia en 2 CPU y 4 GB de RAM mediante argot-inference.
- Opciones de despliegue: sentence-transformers (probado con 6.3.0 y transformers 5.26.0), endpoints compatibles, y el runtime propio argot-inference en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento (~50 min en un M1 Pro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artha Embed IndianFS v1 | 271 M | 256 tokens | 768 (Matryoshka) | Apache 2.0 | Hugging Face, pesos abiertos |
| google/embeddinggemma-2 (base) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| gemini-embedding-2 | no disponible (API alojada) | 8.192 tokens | 3072 | propietaria (API) | API alojada de Google |

En recall@10 global el modelo iguala a gemini-embedding-2 (.698 frente a .695) con menos dimensiones y sin coste por token; el modelo alojado gana en recall a profundidad (r@30, +0,81 puntos), maneja mejor las erratas en inglés y acepta 8.192 tokens de contexto. La comparación con embeddinggemma-2 base no está detallada en la información disponible.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 256 tokens de entrada máxima, frente a 8.192 del modelo alojado de referencia; los pasajes largos deben fragmentarse.
- El prompt de consulta es obligatorio: sin `task: search result | query: ` el recall@10 cae de .698 a .630; añadir prompt de documento lo baja a .679.
- Cambio de configuración de prompt: el config del modelo aplicaba `title: none | text: ` hasta el 2026-12-04, de modo que encode_document() lo aplicaba; ahora está vacío y cualquier índice construido con encode_document() antes de esa fecha debe reindexarse.
- El conjunto de validación es cerrado y propiedad del autor; los resultados en hindi se basan en solo 39 pasajes, por lo que la ventaja reportada en hindi es estadísticamente frágil.
- El modelo alojado de referencia gestiona mejor las erratas en inglés y el recall a profundidad (r@30).
- Riesgo de alucinación: el modelo no genera texto, pero como componente de recuperación puede devolver pasajes irrelevantes si la consulta cae fuera del dominio financiero indio; el generador aguas abajo podría citar contenido incorrecto.
- Dominio estrecho: entrenado sobre documentación de servicios financieros indios; su comportamiento fuera de ese dominio no está evaluado.
- Idiomas limitados a inglés e hindi; no se reporta soporte de otras lenguas indias.
- Dependencia de versiones: requiere transformers 5.x (4.x no reconoce la arquitectura) y sentence-transformers 6.3.0 en las pruebas del autor.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan en la información disponible condiciones adicionales sobre los datos de entrenamiento sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Argot Labs: https://argot-labs.github.io/
- Blog sobre cómo se construyó: https://argot-labs.github.io/blog/artha-embed-indianfs-v1/
- Blog sobre inferencia en 2 CPU y 4 GB: https://argot-labs.github.io/blog/argot-inference/
- argot-inference en GitHub: https://github.com/argot-labs/argot-inference
- Modelo base: https://huggingface.co/google/embeddinggemma-2
