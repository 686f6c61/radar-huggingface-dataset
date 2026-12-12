# ekremcet/tiny-embed-tr

## Resumen

Tiny Embed TR es un modelo de embeddings semánticos para turco desarrollado por el usuario ekremcet (Hugging Face). Se trata de un encoder BERT compacto de 27,9 millones de parámetros y 12 capas completas con dimensión oculta de 384, diseñado específicamente para búsqueda semántica de baja latencia en navegador y dispositivos edge. Su principal innovación es la compresión quirúrgica del vocabulario: reduce de 250.037 a 16.384 piezas Unigram (turco e inglés) manteniendo el 0 % de tokens desconocidos en texto turco, lo que recorta el modelo de 118 M a 27,9 M de parámetros.

El modelo se entrena mediante destilación de conocimiento con negativos duros desde BILGEM-AI/Bilge-embedding-1B (1.270 M de parámetros, 2.048 dimensiones), usando 240.000 pares de recuperación, QA y STS en turco del conjunto trmteb. Emplea Margin-MSE invariante a la anisotropía, InfoNCE con negativos duros, supervisión coseno graduada sobre STSb-TR y Matryoshka Representation Learning, que permite truncar los embeddings de 384 a 256 o 128 dimensiones con pérdida mínima.

Su relevancia actual radica en que ofrece, sin prefijos de prompt, un rendimiento cercano al 99,3 % de un modelo 4,2 veces mayor (intfloat/multilingual-e5-small) en la media de cuatro suites trmteb, y en formato QInt8 ONNX ocupa solo 27,23 MB con 9,45 ms por texto en CPU. Esto lo hace apto para despliegue en Transformers.js v3, ONNX Runtime y Sentence Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), 12 capas, 384 dimensiones ocultas, 12 cabezas de atencion |
| Parametros totales | 27.931.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos usan max_length=256) |
| Tipos de cuantizacion | FP32 ONNX (106,18 MB) y QInt8 per-channel ONNX (27,23 MB) |
| Idiomas soportados | Turco (tr); vocabulario mixto turco-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y QInt8) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT con 12 capas completas, dimensión oculta de 384 y 12 cabezas de atención. La innovación estructural principal es la compresión del vocabulario: se poda el vocabulario Unigram original de 250.037 piezas a 16.384 piezas turcas e inglesas, logrando una reducción de 4,2 veces en parámetros (de 118 M a 27,9 M) sin perder ninguna capa del transformer y manteniendo un 0 % de tokens desconocidos sobre texto turco.

El entrenamiento combina destilación de conocimiento desde el modelo profesor BILGEM-AI/Bilge-embedding-1B (1.270 M de parámetros, 2.048 dimensiones) sobre 240.000 pares de recuperación, QA y STS en turco del conjunto trmteb, con negativos duros minados en GPU por el propio Bilge-1B. La función de pérdida integra Margin-MSE invariante a la anisotropía, InfoNCE con negativos duros, supervisión coseno graduada sobre STSb-TR y Matryoshka Representation Learning para las dimensiones 384, 256 y 128. El modelo es prefix-free: no requiere prefijos de prompt como "query:" o "passage:" en la inferencia.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación de información.
- Búsqueda semántica y recuperación densa (retrieval) en turco.
- Matryoshka Representation Learning: permite truncar los embeddings a 256 o 128 dimensiones y renormalizar, con degradación mínima.
- Inferencia en navegador y Node.js mediante Transformers.js v3 y ONNX Runtime.
- Inferencia en CPU con latencia de 9,45 ms por texto en cuantización QInt8.
- Compatibilidad con Sentence Transformers y con text-embeddings-inference (endpoints compatibles).
- Soporte de similitud de frases (sentence-similarity) y extracción de características (feature-extraction).
- No soporta tool calling, agentes, visión ni audio: es un modelo puramente de embeddings.

## Casos de uso

- Búsqueda semántica en navegador: con 27,23 MB en QInt8 y Transformers.js v3, el modelo puede ejecutarse íntegramente en el cliente para buscar en documentación o catálogos turcos sin enviar datos al servidor, con 9,45 ms por texto en CPU.
- Recuperación aumentada (RAG) en turco: genera embeddings de pasajes y consultas para indexar corpus turcos en bases vectoriales; su ventana de contexto y su entrenamiento sobre trmteb lo hacen adecuado para pipelines de recuperación densa.
- Motor de búsqueda interna para empresas turcas: indexación de artículos, FAQs y documentos internos con embeddings de 384 dimensiones, desplegable con text-embeddings-inference en servidores modestos.
- Deduplicación y agrupación de textos: similitud coseno sobre embeddings normalizados para detectar duplicados o agrupar noticias y tickets de soporte en turco.
- Clasificación y enrutamiento de tickets: usar los embeddings como características de entrada para clasificadores ligeros que enruten consultas de atención al cliente por temática.
- Sistemas de recomendación de contenido: comparar embeddings de artículos o productos para recomendar ítems similares en aplicaciones turcas con presupuesto de latencia bajo.
- Búsqueda en dispositivos edge o móviles: el tamaño reducido del ONNX QInt8 permite empaquetar el modelo en aplicaciones móviles o embebidas para búsqueda offline en turco.

## Benchmarks y rendimiento

| Modelo | Parametros | Tamano | STSb-TR (Spearman) | SciFact-TR (NDCG@10) | NFCorpus-TR (NDCG@10) | FiQA-TR (NDCG@10) | Media 4 suites |
|---|---:|---:|---:|---:|---:|---:|---:|
| BILGEM-AI/Bilge-embedding-1B (profesor) | 1.270 M | 2.536 MB | 79,89 | 62,94 | 20,12 | 45,71 | 52,16 |
| intfloat/multilingual-e5-small (requiere prefijo) | 118 M | ~118 MB INT8 | 77,26 | 60,86 | 25,86 | 29,65 | 48,41 |
| tiny-embed-tr v3 (FP32 ONNX, 11,8 ms/txt) | 27,9 M | 106,18 MB | 79,84 | 57,28 | 25,36 | 29,77 | 48,06 |
| tiny-embed-tr v3 (QInt8 ONNX, 9,45 ms/txt) | 27,9 M | 27,23 MB | 78,86 | 56,03 | 25,22 | 28,45 | 47,14 |
| tiny-embed-tr v2 (QInt8 ONNX, 7,3 ms/txt) | 24,2 M | 23,72 MB | 70,41 | 54,53 | 24,36 | 26,08 | 43,84 |

Resultados de truncamiento Matryoshka con QInt8 ONNX:

| Dimension | STSb-TR | SciFact-TR | NFCorpus-TR | FiQA-TR |
|---|---:|---:|---:|---:|
| 384d | 78,86 | 56,03 | 25,22 | 28,45 |
| 256d | 78,46 | 53,52 | 23,82 | 27,70 |
| 128d | 77,66 | 44,83 | 20,43 | 23,67 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización; el ONNX QInt8 ocupa 27,23 MB y el FP32 106,18 MB, por lo que la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con 9,45 ms por texto (QInt8) y 11,8 ms por texto (FP32). Cualquier GPU consumer (RTX 3060, RTX 4090) acelera el throughput, pero no es necesaria.
- Cabe en cualquier GPU consumer y en dispositivos edge; también en navegador mediante WebGPU o WASM con Transformers.js v3.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), Transformers.js v3, Sentence Transformers, text-embeddings-inference (endpoints compatibles), llama.cpp y vLLM no están indicados en la información disponible.
- Latencia: 9,45 ms por texto en CPU con QInt8 y 11,8 ms con FP32 según la model card. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 4 suites trmteb | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| tiny-embed-tr v3 | 27,9 M | no disponible | 48,06 (FP32) / 47,14 (QInt8) | Apache 2.0 | Hugging Face, ONNX, Transformers.js |
| intfloat/multilingual-e5-small | 118 M | no disponible | 48,41 | MIT (no confirmado en la informacion) | Hugging Face, requiere prefijos de prompt |
| BILGEM-AI/Bilge-embedding-1B | 1.270 M | no disponible | 52,16 | no disponible | Hugging Face |

Tiny-embed-tr v3 en FP32 alcanza el 99,3 % de la media de e5-small siendo 4,2 veces menor, supera a e5-small en STSb-TR (79,84 frente a 77,26) y FiQA-TR (29,77 frente a 29,65), y empata con Bilge-embedding-1B en STSb-TR (79,84 frente a 79,89). En QInt8 supera a Bilge-1B en NFCorpus-TR (25,22 frente a 20,12). La ventaja diferencial es el despliegue sin prefijos y el tamano de 27,23 MB.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; su rendimiento en otros idiomas no está documentado y el vocabulario, aunque incluye piezas inglesas, no garantiza calidad multilingüe.
- No se han publicado análisis de sesgos; al entrenarse sobre corpus turcos de trmteb, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la similitud coseno puede producir falsos positivos en recuperación con textos ambiguos.
- La longitud máxima de contexto no está especificada en la model card; los ejemplos usan max_length=256, por lo que textos más largos podrían truncarse.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los datos de entrenamiento (trmteb) para producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su validación comunitaria es inexistente.
- El truncamiento Matryoshka a 128 dimensiones degrada notablemente SciFact-TR (de 56,03 a 44,83) y FiQA-TR (de 28,45 a 23,67); usar 128d solo si la latencia o el almacenamiento son críticos.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/tiny-embed-tr
- Modelo profesor: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo comparado: https://huggingface.co/intfloat/multilingual-e5-small
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
- Sentence Transformers: https://www.sbert.net/
- Conjunto trmteb: no disponible como enlace directo en la informacion proporcionada
