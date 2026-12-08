# aswath86/neural-sparse-encoding-splare-multilingual-v1

## Resumen

neural-sparse-encoding-splare-multilingual-v1 es un modelo de recuperación dispersa aprendida (learned sparse retrieval) multilingüe, diseñado para su uso en OpenSearch. Lo desarrolla el usuario aswath86 y se entrena con la técnica SPLARE (descrita en el paper arXiv 2603.13277). Se construye como un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B-Base: la corriente residual de la capa 10 se introduce en el autoencoder disperso congelado Qwen-Scope (Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_100) y las 32.768 características del SAE se agrupan en un único vector disperso por texto.

El problema que resuelve es la recuperación léxica multilingüe: las características del SAE son compartidas entre idiomas, de modo que una consulta en un idioma puede encontrar documentos en otro sin necesidad de traducción ni de un analizador lingüístico en tiempo de consulta. Frente al modelo de referencia opensearch-neural-sparse-encoding-multilingual-v1, mejora de forma notable la recuperación entre idiomas (cross-lingual) manteniendo una calidad comparable en el mismo idioma.

Es relevante porque ofrece una alternativa de recuperación dispersa que funciona tanto en GPU como en CPU (con un ONNX int8 de 935 MB) y que integra el modelo en tiempo de consulta, a diferencia del modelo de referencia, que depende de un analizador mBERT externo. La licencia es Apache 2.0 y soporta 18 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B-Base) con adaptador LoRA + autoencoder disperso (SAE) congelado Qwen-Scope; extracción de la corriente residual de la capa 10 |
| Parámetros totales | no disponible (se usan 0,98B parámetros en GPU bf16 y 0,93B en CPU int8 ONNX) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo ONNX trunca a 512 tokens; límite de la CPU) |
| Tipos de cuantización | bf16 (GPU), int8 (ONNX para CPU) |
| Idiomas soportados | ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), ONNX (model.int8.onnx), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3-1.7B-Base. En la inferencia, la activación de la capa 10 del backbone se pasa por el autoencoder disperso congelado Qwen-Scope (32.768 características, L0 de 100), y las características resultantes se agrupan en un vector disperso por texto. Solo se utilizan 12 de las 28 capas del backbone y la mitad codificadora del SAE, lo que reduce el coste computacional. Los identificadores de característica son compartidos entre idiomas, lo que habilita la recuperación cross-lingual sin traducción.

El entrenamiento sigue la metodología SPLARE (arXiv 2603.13277) y emplea el dataset aswath86/neural-sparse-encoding-splare-multilingual-v1-training-data. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible. Los documentos se codifican tomando las 400 características principales, mientras que las consultas usan el vector completo.

## Capacidades

- Recuperación dispersa aprendida (sparse retrieval) multilingüe para motores de búsqueda como OpenSearch.
- Generación de vectores dispersos por texto con pesos por característica, aptos para un campo `rank_features`.
- Recuperación cross-lingual: una consulta en un idioma recupera pasajes en otro idioma distinto.
- Extracción de características (pipeline feature-extraction) mediante PyTorch (adaptador LoRA) o ONNX int8.
- Ejecución en tiempo de consulta tanto en GPU como en CPU, sin analizador lingüístico externo.
- Integración con ml-commons de OpenSearch para ingest pipelines y consultas `neural_sparse`.
- Soporte de 18 idiomas (árabe, bengalí, alemán, inglés, español, persa, finés, francés, hindi, indonesio, japonés, coreano, ruso, suajili, telugu, tailandés, vietnamita y chino).
- Manejo de entradas cortas mediante el relleno con punto final (`pad_short`) para evitar vectores degenerados.

## Casos de uso

- Búsqueda empresarial multilingüe: indexar documentos en varios idiomas en un campo `rank_features` de OpenSearch y permitir que una consulta en español recupere pasajes en inglés o alemán gracias a las características compartidas entre idiomas.
- Atención al cliente automatizada: usar el modelo como recuperador de base de conocimiento para que un sistema RAG encuentre respuestas en el idioma del cliente aunque la documentación esté en otro idioma.
- Búsqueda en catálogos de comercio electrónico: codificar descripciones de producto en varios idiomas y recuperarlas con consultas en el idioma del usuario, con inferencia en CPU int8 sobre infraestructura sin GPU.
- Búsqueda documental en entornos con restricciones de hardware: desplegar el ONNX int8 de 935 MB en un contenedor Docker con 8 núcleos y obtener unos 19 ms de latencia mediana por consulta.
- Recuperación en pipelines RAG de producción: sustituir un recuperador léxico (BM25) por un recuperador disperso aprendido que capture sinónimos y relaciones semánticas entre idiomas.
- Indexación de grandes volúmenes de pasajes: procesar lotes de 32 pasajes a 246 respuestas por segundo en GPU (SageMaker ml.g5.xlarge) para construir el índice de forma eficiente.
- Búsqueda en corpus científicos o legales multilingües: recuperar fragmentos relevantes entre idiomas sin mantener traducciones ni analizadores específicos por lengua.

## Benchmarks y rendimiento

Resultados de nDCG@10 medidos a través de OpenSearch. XPQA y MLQA son fuera de dominio; MIRACL está en dominio. Los pares del mismo idioma tienen consulta y pasajes en un idioma; los cross-lingual, en dos.

| Modelo | XPQA mismo idioma | XPQA cross-lingual | MIRACL | MLQA mismo idioma | MLQA cross-lingual |
|---|---:|---:|---:|---:|---:|
| Este modelo, GPU (bf16) | 0,648 | 0,639 | 0,724 | 0,590 | 0,561 |
| Este modelo, CPU (int8 ONNX) | 0,643 | 0,635 | 0,723 | 0,574 | 0,543 |
| opensearch-neural-sparse-encoding-multilingual-v1 | 0,614 | 0,300 | 0,734 | 0,528 | 0,188 |

Velocidad, solo codificación, una instancia:

| Métrica | GPU bf16 (ml.g5.xlarge) | CPU int8 ONNX (8 núcleos m7i.4xlarge) |
|---|---:|---:|
| Consulta, mediana | 32 ms | 19 ms |
| Consultas por segundo | 36 | 54 |
| Pasajes MLQA por segundo (uno por petición) | 32 | 12 |
| Pasajes MLQA por segundo (lotes de 32) | 21 | 12 |
| Respuestas XPQA por segundo (lotes de 32) | 246 | 45 |

Tamaño comparado con opensearch-neural-sparse-encoding-multilingual-v1 (mlv1) en su modo solo documentos:

| | Este modelo, GPU bf16 | Este modelo, CPU int8 ONNX | mlv1 |
|---|---:|---:|---:|
| Parámetros usados | 0,98B | 0,93B | 168M |
| Descarga | 4,0 GB (backbone 3,4 GB, SAE 537 MB, adaptador 51 MB) | 935 MB | 670 MB |
| Pesos en memoria | unos 2,0 GB | unos 0,9 GB | unos 0,7 GB |
| Modelo en tiempo de consulta | sí | sí | no (analizador mbert-uncased) |

## Requisitos de hardware

- VRAM estimada en GPU: unos 2,0 GB de pesos en bf16; con overhead de activaciones y contexto, se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte bf16 y suficiente memoria, como A100, H100, L4, A10G o RTX 4090; los resultados de velocidad se midieron en SageMaker ml.g5.xlarge (A10G).
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090).
- Despliegue en CPU: ONNX int8 de 935 MB, unos 0,9 GB de pesos en memoria; medido con 8 núcleos de un EC2 m7i.4xlarge.
- Opciones de despliegue: PyTorch + transformers + peft (adaptador), ONNX Runtime (int8), e integración con ml-commons de OpenSearch mediante conector.
- Latencia y throughput: 32 ms de mediana por consulta en GPU y 19 ms en CPU; 36 consultas/s en GPU y 54 en CPU; 246 respuestas XPQA/s en GPU con lotes de 32 frente a 45 en CPU.
- Nota: en CPU int8 se debe codificar un texto por llamada, ya que la cuantización de activaciones es por llamada y el batching altera los vectores.

## Comparativa con modelos similares

| Modelo | Parámetros usados | Contexto | nDCG@10 cross-lingual (XPQA) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Este modelo | 0,98B (GPU) / 0,93B (CPU) | no disponible (truncado a 512 en ONNX) | 0,639 | apache-2.0 | Hugging Face (safetensors + ONNX) |
| opensearch-neural-sparse-encoding-multilingual-v1 | 168M | no disponible | 0,300 | no disponible en la información | Hugging Face / OpenSearch |
| Recuperadores léxicos tipo BM25 | no aplica | no aplica | no disponible | según implementación | amplia |

El modelo de referencia opensearch-neural-sparse-encoding-multilingual-v1 es la alternativa más directa: es más pequeño (168M parámetros, 670 MB) pero mucho peor en recuperación cross-lingual (0,300 frente a 0,639 en XPQA) y depende de un analizador mBERT externo en tiempo de consulta. En MIRACL, el modelo de referencia obtiene una puntuación ligeramente superior (0,734 frente a 0,724).

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica de forma directa, ya que el modelo no genera texto, pero los vectores dispersos pueden recuperar pasajes poco relevantes si el dominio difiere del de entrenamiento.
- Entradas muy cortas: un texto de un solo token (por ejemplo, "coffee") produce un vector degenerado de unas 21.000 características; se recomienda el relleno con punto final (`pad_short`) para entradas de tres tokens o menos.
- Límite de CPU: el ejemplo ONNX trunca a 512 tokens, lo que restringe la longitud de los textos procesables en ese modo.
- Batching en CPU int8: la cuantización de activaciones por llamada hace que el batching altere los vectores; hay que codificar un texto por llamada.
- Límite de cláusulas en OpenSearch: un vector de consulta puede superar el límite por defecto de 1.024 cláusulas, por lo que hay que elevar `indices.query.bool.max_clause_count` (el ejemplo usa 4096).
- Cobertura idiomática limitada a los 18 idiomas listados; el rendimiento en otros idiomas no está documentado.
- Sesgos: la model card no documenta sesgos conocidos; al derivar de Qwen3-1.7B-Base, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B-Base y del SAE Qwen-Scope.
- Madurez: el modelo tiene 88 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aswath86/neural-sparse-encoding-splare-multilingual-v1
- Resultados detallados (RESULTS.md): https://huggingface.co/aswath86/neural-sparse-encoding-splare-multilingual-v1/blob/main/RESULTS.md
- Dataset de entrenamiento: https://huggingface.co/datasets/aswath86/neural-sparse-encoding-splare-multilingual-v1-training-data
- Paper SPLARE: https://arxiv.org/abs/2603.13277
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Autoencoder disperso Qwen-Scope: https://huggingface.co/Qwen/SAE-Res-Qwen3-1.7B-Base-W32K-L0_100
- Modelo de referencia: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-multilingual-v1
