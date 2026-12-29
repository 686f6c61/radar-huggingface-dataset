# dustyyak286/bge-m3-qatar-1908

## Resumen

bge-m3-qatar-1908 es un modelo de embeddings de frases (sentence-similarity) obtenido al afinar BAAI/bge-m3 sobre el Gazetteer of the Persian Gulf de J. G. Lorimer (1908) para la recuperación de pasajes en inglés y árabe, con especial énfasis en preguntas en árabe sobre topónimos transcritos en inglés de la época (*Dohah*, *Wakrah*, *Bida'*). El repositorio es un espejo atribuido del lanzamiento original de Yaser Aljamal, desarrollado con David Bratu y Polina Artemieva en el hackathon Qai × Hugging Face de Doha (noviembre de 2026); no es un entrenamiento independiente.

El modelo es la pieza de búsqueda de Qafal, una aplicación que permite preguntar en árabe o en inglés sobre el Catar de 1908 y el actual, devolviendo respuestas que citan la página del Gazetteer. La arquitectura es la del transformer XLM-RoBERTa de bge-m3, con 567.754.752 parámetros de pesos y salida de embeddings densos de la capa [CLS] normalizada. La relevancia actual radica en su mejora medible en Recall@1 para árabe (de 38,1% en la base a 78,6%) y en la disponibilidad de una cuantización int8 en ONNX de 571 MB para ejecución en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (modelo base BAAI/bge-m3) |
| Parámetros totales | 567.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (ONNX: `onnx/model_int8.onnx`, 571 MB); safetensors en el repo |
| Idiomas soportados | en, ar |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Modo de embedding | Denso únicamente (estado [CLS] normalizado) |
| Tamaño del repositorio | 2.9 GB |
| Pipeline | sentence-similarity |
| Librería | sentence-transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura XLM-RoBERTa de bge-m3 y se emplea únicamente en modo denso: el vector de cada texto es el estado [CLS] de `last_hidden_state` normalizado L2. No se usan los modos disperso ni multi-vector de bge-m3. Para CPU sin PyTorch se proporciona una exportación int8 en ONNX de 571 MB, de la que se toma igualmente la fila [CLS] y se normaliza.

El ajuste fino se realizó sobre el dataset `yaser-aj/qatar-1908-search-questions`, que contiene 4.529 pares pregunta-pasaje generados con Qwen3.6-35B-A3B en HF Inference Providers: 4 preguntas en inglés y 4 en árabe por cada uno de los 567 pasajes, recibiendo los nombres modernos y árabes de los lugares y personas del pasaje. La partición se hizo por entrada original del Gazetteer con semilla 1908 (15% test, 10% dev, 75% entrenamiento). Se minó un negativo duro por pregunta con el modelo base entre los 10 pasajes incorrectos de mayor puntuación, descartando partes de la misma entrada y cualquier pasaje a menos de 0,02 de la puntuación del pasaje correcto. Se entrenó con `CachedMultipleNegativesRankingLoss` (escala 50, temperatura 0,02, batch 64 sin pasajes duplicados), tasa de aprendizaje 1e-5 con decaimiento lineal y 10% de calentamiento, en bf16, durante 2,25 épocas (el nDCG@10 de dev alcanzó su máximo en la época 2,3: 0,772 en base y 0,907 en el mejor punto). El cómputo fue un Hugging Face Job en una Nvidia A10G (`a10g-large`): 19 minutos para los dos entrenamientos, las evaluaciones y la exportación int8, con coste aproximado de 0 dólares.

## Capacidades

- Recuperación de pasajes (retrieval) por similitud semántica entre preguntas y fragmentos de texto.
- Búsqueda bilingüe inglés-árabe, incluyendo consultas en árabe contra texto histórico en inglés con transcripciones de topónimos de 1908.
- Generación de embeddings densos compatibles con `sentence-transformers` y con el campo `similarity`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Ejecución en CPU mediante el archivo ONNX int8, sin dependencia de PyTorch.
- En la aplicación Qafal se combina con BM25 y reglas de topónimos, pero esas funciones pertenecen al sistema de búsqueda, no al modelo.

## Casos de uso

- Búsqueda histórica sobre el Gazetteer: indexar los 567 pasajes de Lorimer y recuperar por similitud semántica el fragmento pertinente a una pregunta en árabe o inglés. El Recall@10 del 98,8% sobre el conjunto de prueba lo hace adecuado para un archivo cerrado y acotado.
- Asistente con respuestas citadas (RAG): alimentar un modelo de chat con los 4 pasajes devueltos por el buscador para que cite la página; en la evaluación de Qafal, el 90% de las respuestas fueron correctas cuando el pasaje correcto estaba entre los 4.
- Recuperación de topónimos históricos: consultas con grafías como *Dohah*, *Wakrah* o *Bida'* que un buscador léxico no resuelve; el modelo sube el Recall@1 árabe del 38,1% de la base al 78,6%.
- Búsqueda general en corpus moderno: aunque no se entrenó para ello, mejoró el Recall@3 de 63,2% a 73,3% en 400 preguntas sobre 200 pasajes de Wikipedia, Wikidata y OpenStreetMap, por lo que sirve como recuperador multilingüe de propósito general en inglés y árabe.
- Despliegue en entornos sin GPU: el ONNX int8 de 571 MB permite servir la búsqueda en CPU con consumo de memoria contenido, suficiente para un servicio de consulta de baja concurrencia.
- Integración con text-embeddings-inference: el repositorio está marcado como `endpoints_compatible` y `text-embeddings-inference`, lo que facilita exponerlo como API de embeddings.
- Evaluación comparativa de recuperación bilingüe: puede usarse como referencia para medir cuánto gana un ajuste fino con negativos duros frente a bge-m3 sin ajustar en un dominio histórico.

## Benchmarks y rendimiento

Evaluación sobre 172 preguntas de prueba (88 en inglés, 84 en árabe) contra los 567 pasajes del Gazetteer:

| Modelo | Recall@1 | Recall@3 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|
| bge-m3 (base) | 59,9% | 78,5% | 94,2% | 0,713 |
| Ajustado sin ver los 83 pasajes de prueba (rama `heldout`) | 78,5% | 91,9% | 97,7% | 0,861 |
| Ajustado sobre todos los pasajes (este modelo) | 82,6% | 94,8% | 98,8% | 0,892 |

Recall@1 por idioma:

| Modelo | Inglés | Árabe |
|---|---:|---:|
| bge-m3 (base) | 80,7% | 38,1% |
| Ajustado, pasajes de prueba nunca vistos | 83,0% | 73,8% |
| Ajustado sobre todos los pasajes | 86,4% | 78,6% |

Búsqueda combinada dentro de la aplicación (int8, BM25 y reglas de topónimos), pasaje correcto entre los 4 entregados al modelo de chat:

| Búsqueda | Acierto entre los 4 | Inglés | Árabe |
|---|---:|---:|---:|
| bge-m3 base, int8 | 76,2% | 84,1% | 67,9% |
| Modelo ajustado, int8 | 80,8% | 86,4% | 75,0% |

En las 133 preguntas de prueba en que las dos búsquedas entregan pasajes distintos, las respuestas correctas generadas por Qwen3.6-35B-A3B pasaron de 91 a 98 (árabe de 37 a 44; inglés 54 en ambos casos) y las respuestas de "mis fuentes no lo dicen" bajaron de 27 a 20.

## Requisitos de hardware

- VRAM para pesos en precisión completa (fp32): aproximadamente 2,3 GB para 567,75 M de parámetros, más activaciones y memoria del tokenizador.
- VRAM en bf16/fp16: alrededor de 1,2 GB de pesos; cabe holgadamente en GPUs consumer como RTX 3060 12 GB, RTX 4070 y RTX 4090.
- Inferencia en CPU: la cuantización int8 ONNX ocupa 571 MB en disco y no requiere PyTorch, apta para servidores sin GPU.
- GPU recomendadas: A10G (empleada en el entrenamiento), A100, H100 para lotes grandes; RTX 4090 para despliegue de baja latencia en local.
- Despliegue: `sentence-transformers`, text-embeddings-inference (el repo está marcado como `endpoints_compatible`), ONNX Runtime para CPU. No se indica soporte de vLLM, llama.cpp ni Ollama, ya que es un modelo de embeddings y no un LLM generativo.
- Latencia y throughput: no disponibles. El único dato de cómputo es el entrenamiento en una A10G durante 19 minutos para ambos ajustes, las evaluaciones y la exportación int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Búsqueda bilingüe en | Notas |
|---|---|---|---|---|---|
| bge-m3-qatar-1908 | 567,75 M | no disponible | MIT | dominio Gazetteer 1908 | Recall@1 82,6% en el conjunto de prueba |
| BAAI/bge-m3 (base) | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | multilingüe general | Recall@1 59,9% (árabe 38,1%) en el mismo conjunto |
| Modelo `heldout` (rama del mismo repo) | 567,75 M | no disponible | MIT | dominio Gazetteer 1908 | Recall@1 78,5%, generalización sin ver los pasajes de prueba |

No se dispone de comparaciones con otros modelos de embeddings multilingües (por ejemplo, familia E5 o GTE) en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo atribuido del repositorio original `yaser-aj/bge-m3-qatar-1908` (revisión fuente `d4a872a41a0024ad53f38d66f66615960b77aa11`); no es un entrenamiento independiente y conviene consultar el repositorio original para actualizaciones.
- El modelo principal se entrenó sobre todos los pasajes del archivo, incluidos los 83 pasajes de prueba (con preguntas distintas); la cifra honesta de generalización es la fila `heldout` (78,5% Recall@1).
- La evaluación es de dominio muy concreto y de tamaño reducido (172 preguntas, 567 pasajes); el rendimiento fuera de ese corpus no está garantizado más allá de la prueba de 400 preguntas sobre Wikipedia, Wikidata y OpenStreetMap.
- El entrenamiento de las preguntas lo generó Qwen3.6-35B-A3B, lo que puede introducir sesgos de estilo y distribución de las consultas; las preguntas de prueba las escribió otro modelo (Claude), separadas de las de entrenamiento.
- Solo produce embeddings densos: no ofrece los modos disperso ni multi-vector de bge-m3, lo que limita la recuperación léxica si no se combina con BM25 externo.
- No es un modelo generativo: no responde preguntas por sí mismo; en Qafal el chat depende de los 4 pasajes recuperados y, cuando el pasaje correcto falta, la respuesta se degrada.
- Licencia MIT: uso comercial y derivados permitidos con atribución y conservación del aviso de licencia.
- No se dispone de información sobreLongitud de contexto, sesgos medidos ni cobertura de idiomas distinta de inglés y árabe.

## Enlaces

- Hugging Face (espejo Qafal): https://huggingface.co/dustyyak286/bge-m3-qatar-1908
- Repositorio original: https://huggingface.co/yaser-aj/bge-m3-qatar-1908
- Demo Qafal: https://huggingface.co/spaces/yaser-aj/qafal
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset de preguntas: https://huggingface.co/datasets/yaser-aj/qatar-1908-search-questions
- Dataset del Gazetteer: https://huggingface.co/datasets/yaser-aj/qatar-1908
