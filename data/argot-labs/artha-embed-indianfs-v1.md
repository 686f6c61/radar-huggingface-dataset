# argot-labs/artha-embed-indianfs-v1

## Resumen

Artha Embed — IndianFS v1 es un modelo de embeddings de texto especializado en recuperación de información (retrieval) para el dominio de los servicios financieros indios. Lo desarrolla argot-labs como un fine-tune de parámetros completos de la torre de texto de google/embeddinggemma-2, recortada para eliminar las torres de imagen y audio. El resultado es un modelo de 271 millones de parámetros que mapea preguntas y pasajes a vectores densos L2-normalizados, pensado para ser la mitad de recuperación de un sistema RAG orientado a banca minorista, tarjetas, depósitos e instrumentos de pago indios.

El problema que aborda es concreto: los embeddings de propósito general tratan un banco como una empresa y una tarjeta como un instrumento de pago, pero no distinguen entre "tarjeta de viaje premium", "tarjeta co-branded" o "depósito fijo sweep-in", ni resuelven vocabulario y unidades propios del mercado indio (₹1 lakh, EMI, TDS, KYC, NACH, UPI, NRE vs NRO, Form 15G/15H, sección 80C). El modelo se entrena con pares consulta-pasaje y negativos duros extraídos del mismo catálogo, de modo que productos hermanos se separan en el espacio vectorial en lugar de compartir vecindario.

Es relevante porque, según la model card, iguala en recall@10 al mejor API de embeddings alojado actual (0,699 frente a 0,695 de gemini-embedding-2) usando 768 dimensiones en lugar de 3.072, lo que reduce el índice de 431 MB a 108 MB por cada 35.110 fragmentos, sin coste por token y sin que los documentos salgan de la máquina. La contrapartida es una ventana de contexto de solo 256 tokens y un rendimiento inferior en recall a profundidad (r@30).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (torre de texto de EmbeddingGemma-2, fine-tune completo) |
| Parámetros totales | 271.002.648 (271 M, solo torre de texto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada máxima |
| Tipos de cuantización | No disponible (el repo publica safetensors en precisión original) |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout sentence-transformers con `1_Pooling/` y `2_Normalize/`) |
| Dimensión de salida | 768 (truncable vía Matryoshka) |
| Similitud | Coseno (producto escalar sobre vectores normalizados) |
| Modelo base | google/embeddinggemma-2 (relación: finetune) |
| Tamaño del repo | 1,1 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de EmbeddingGemma-2. La modificación estructural principal es el recorte de las torres de imagen y audio, que reduce el modelo de 744 M a 271 M parámetros sin cambio medible en comportamiento de texto: la model card reporta una similitud coseno de 0,99999987 frente al modelo sin recortar y conjuntos idénticos de 10 vecinos más cercanos. No hay arquitectura personalizada, pooling personalizado ni preprocesado personalizado: `AutoModel`, `AutoTokenizer` y `SentenceTransformer` funcionan tal cual, y el repo incluye `config.json`, `tokenizer.json`, `1_Pooling/` y `2_Normalize/`, de modo que `encode()` devuelve vectores L2-normalizados listos para un índice vectorial.

El entrenamiento se orientó a retrieval, no a similitud genérica. Se usaron 8.471 pares sintéticos consulta-pasaje, una época, aproximadamente 50 minutos en un M1 Pro con MPS. Los negativos duros se minaron del mismo catálogo para empujar aparte productos hermanos (prepago vs crédito, variante base vs premium de la misma tarjeta, NRE vs NRO). Los pares incluyen variantes de paráfrasis, abreviaturas, erratas, preguntas naturales largas y preguntas multi-documento emparejadas con el pasaje exacto que las responde. No se usa prefijo de instrucción, expansión de consulta ni diccionario de sinónimos en inferencia. La salida es Matryoshka-truncable, lo que permite reducir la dimensión del vector a costa de precisión.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes.
- Recuperación orientada a dominio financiero indio: productos de banca minorista, tablas de comisiones, criterios de elegibilidad y páginas de proceso.
- Distinción fina entre productos hermanos (prepago vs crédito, base vs premium, NRE vs NRO) gracias al minado de negativos duros.
- Manejo de vocabulario y unidades del mercado indio: ₹1 lakh, ₹1,00,000, per-annum vs per-quarter, EMI, TDS, KYC, CKYC, NACH, UPI, IMPS, NEFT, RTGS, PAN, Aadhaar, Form 15G/15H, sección 80C.
- Robustez ante paráfrasis, abreviaturas y erratas en las consultas.
- Vectores de salida L2-normalizados, compatibles con índices vectoriales estándar y con similitud coseno.
- Truncado Matryoshka de la dimensión de salida (768 nativa).
- Soporte multilingüe limitado a inglés e hindi.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de embeddings de texto.

## Casos de uso

- RAG sobre documentación bancaria india: indexar páginas de productos, comisiones y procesos y recuperar el pasaje exacto que responde a la consulta del cliente, con 768 dimensiones y 108 MB de índice por cada 35.110 fragmentos.
- Atención al cliente automatizada: resolver preguntas como "¿cuál es la comisión anual de la tarjeta premium?" hacia la tabla de comisiones del producto correcto en lugar de la landing de marketing, gracias al entrenamiento con pares consulta-pasaje del mismo catálogo.
- Búsqueda en catálogos de tarjetas y cuentas: separar variantes base y premium de un mismo producto y evitar que el retriever devuelva un producto hermano, mediante los negativos duros minados durante el entrenamiento.
- Asistentes de cumplimiento y procesos: recuperar cláusulas sobre "cargos por cierre de cuenta", "penalización por retirada anticipada" o "exención de comisión de renovación con gasto de ₹1 lakh", donde el detalle a nivel de cláusula y las cifras importan.
- Soporte bilingüe inglés-hindi: atender consultas en hindi e inglés sobre servicios financieros con un único índice, dado el soporte declarado de ambos idiomas.
- Despliegue on-premise con requisitos de privacidad: al no haber coste por token ni salida de documentos de la máquina, encaja en entornos donde la documentación financiera no puede enviarse a una API alojada.
- Deduplicación y agrupación de fragmentos normativos: usar los embeddings normalizados para agrupar pasajes equivalentes entre distintos productos o versiones de documentos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un conjunto de validación cerrado de 1.490 preguntas y 35.110 fragmentos de contenido financiero indio:

| Modelo | Dimensiones | Recall@10 | Índice por 35.110 fragmentos | Coste |
|---|---|---|---|---|
| artha-embed-indianfs-v1 | 768 | 0,699 | 108 MB | Sin coste por token |
| gemini-embedding-2 (Google) | 3.072 | 0,695 | 431 MB | Facturación por token |
| OpenAI text-embedding-3-small | No disponible | −13,3 puntos vs artha | No disponible | Facturación por token |
| embeddinggemma-2 (base) | No disponible | −11,6 puntos vs artha | No disponible | No disponible |

En recall a profundidad (r@30) el modelo alojado de Google supera a este en +0,81 puntos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,1 GB en fp32 para los 271 M parámetros; aproximadamente 0,6 GB en fp16 y menos de 0,4 GB en cuantización de 8 bits (estimación a partir del recuento de parámetros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090 y RTX 3090 son sobredimensionadas para este modelo y útiles solo para alto throughput por lotes.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 y similares; también funciona en CPU y en Apple Silicon (el entrenamiento se hizo en un M1 Pro con MPS).
- Opciones de despliegue: sentence-transformers (nativo), integración en vLLM o TGI mediante endpoints de embeddings, y exportación a ONNX u otros runtimes para servir en CPU.
- Latencia y throughput: no disponibles en la información proporcionada. El tiempo de entrenamiento reportado (unos 50 minutos para una época en M1 Pro) da una idea del orden de magnitud del coste de cómputo, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión de salida | Recall@10 (val. cerrada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| artha-embed-indianfs-v1 | 271 M | 256 tokens | 768 (Matryoshka) | 0,699 | Apache 2.0 | Hugging Face, pesos abiertos |
| google/embeddinggemma-2 (base) | 744 M (con torres imagen/audio) | No disponible | No disponible | 11,6 puntos menos | No disponible en la información | Hugging Face |
| gemini-embedding-2 | No disponible | 8.192 tokens | 3.072 | 0,695 (r@30 +0,81) | Propietaria | API alojada |
| OpenAI text-embedding-3-small | No disponible | No disponible | No disponible | 13,3 puntos menos | Propietaria | API alojada |

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: los pasajes largos deben fragmentarse, y el modelo alojado de Google acepta 8.192 tokens.
- Recall a profundidad inferior: gemini-embedding-2 supera a este modelo en r@30 en +0,81 puntos, relevante si el sistema depende de reranking sobre muchos candidatos.
- Menor robustez ante erratas que el modelo alojado, según reconoce la propia model card.
- Entrenamiento con solo 8.471 pares sintéticos y una época: el dominio cubierto es el catálogo financiero indio usado, y el rendimiento fuera de él no está caracterizado.
- Idiomas limitados a inglés e hindi; no hay soporte declarado para otras lenguas indias ni para castellano.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero un retriever que devuelva el pasaje equivocado propaga errores al generador del RAG.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el corpus sintético puede heredar sesgos del catálogo de origen.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2, cuya licencia no se detalla en la información proporcionada.
- El recorte de torres elimina cualquier capacidad multimodal; no debe esperarse entrada de imagen o audio.
- Advertencia de producción: la evaluación se hizo sobre un conjunto de validación cerrado y no sobre MTEB ni benchmarks públicos, por lo que la comparación con otros modelos fuera de ese conjunto no está validada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argot-labs/artha-embed-indianfs-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
