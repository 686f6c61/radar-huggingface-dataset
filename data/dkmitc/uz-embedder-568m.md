# Dkmitc/uz-embedder-568m

## Resumen

uz-embedder-568m es un modelo de embeddings densos de texto multilingüe desarrollado por Dkmitc, especializado en recuperación de información y RAG para uzbeko (alfabeto latino y cirílico), karakalpak (latino y cirílico), ruso e inglés. Se construye como un ajuste fino de BAAI/bge-m3, un XLM-RoBERTa Large de 24 capas y 567,8 millones de parámetros, y genera vectores de 1.024 dimensiones con truncamiento Matryoshka a 512 y 256 dimensiones.

El modelo resuelve un problema concreto: la baja calidad de recuperación semántica en lenguas túrquicas de Asia Central, especialmente el uzbeko, en escenarios de búsqueda y RAG. Frente a su modelo base, mejora en 18 de 19 benchmarks públicos de recuperación evaluados, con un promedio de nDCG@10 del 76,9 % frente al 74,8 % de bge-m3. No requiere prefijos de consulta ni de documento, lo que simplifica su integración en pipelines existentes, y se distribuye bajo licencia MIT con pesos en safetensors en bfloat16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Large (XLMRobertaModel), 24 capas, hidden size 1.024 |
| Parámetros totales | 567,8 M (567.754.752) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; compatible con cuantización estándar de sentence-transformers y TEI) |
| Idiomas soportados | Uzbeko (latino y cirílico), karakalpak (latino y cirílico), ruso, inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (1,14 GB en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa Large con 24 capas y dimensión oculta de 1.024, derivado de BAAI/bge-m3 mediante ajuste fino. La salida es un embedding de 1.024 dimensiones obtenido mediante pooling CLS seguido de normalización L2. Incorpora truncamiento Matryoshka, lo que permite reducir la dimensión del vector a 512 o 256 sin reentrenar, siempre que se aplique normalización L2 tras el truncamiento.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí especifica que el modelo funciona sin prefijos de consulta o pasaje, una simplificación operativa respecto a otros modelos de la familia bge. Se acompaña de un reranker complementario, Dkmitc/uz-reranker-584m, pensado para pipelines de recuperación en dos fases.

## Capacidades

- Generación de embeddings densos de texto para similitud semántica y recuperación.
- Recuperación multilingüe y cross-lingual entre uzbeko, karakalpak, ruso e inglés.
- Soporte de contexto largo de hasta 8.192 tokens, adecuado para pasajes extensos y documentos completos.
- Embeddings Matryoshka truncables a 512 y 256 dimensiones para reducir coste de almacenamiento y latencia de búsqueda.
- Funcionamiento sin prefijos de consulta ni de documento.
- Compatibilidad con sentence-transformers, Transformers, vLLM (runner pooling) y Text Embeddings Inference (TEI).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en uzbeko y karakalpak: indexación de corpus en alfabeto latino y cirílico con vectores de 1.024 dimensiones y recuperación por similitud coseno, aprovechando el contexto de 8.192 tokens para pasajes largos.
- RAG sobre documentación en ruso y uzbeko: el modelo actúa como recuperador en pipelines de generación aumentada, emparejado con el reranker uz-reranker-584m para una segunda fase de reordenación.
- Búsqueda cross-lingual ruso-uzbeko: consultas en cirílico ruso recuperan pasajes en uzbeko latino, con un promedio de nDCG@10 del 92,7 % en los ocho conjuntos cross-lingual evaluados.
- Atención al cliente multilingüe: recuperación de respuestas de una base de conocimiento en uzbeko, ruso e inglés sin necesidad de prefijos ni configuración por idioma.
- Deduplicación y clustering de noticias en uzbeko: el modelo obtiene un 80,0 % de Accuracy@1 en el conjunto de noticias uzbekas Dovud-Asadov/uzbek-embedding-dataset, útil para agrupar artículos similares.
- Sistemas de recomendación de contenido: embeddings de 256 o 512 dimensiones para almacenar y comparar ítems con menor huella de memoria en bases vectoriales.
- Normalización de alfabetos en búsqueda: recuperación entre uzbeko cirílico y latino con un 81,3 % de Accuracy@1 en el benchmark correspondiente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en nDCG@10 (%), sin prefijos, sobre 19 benchmarks públicos de recuperación:

| Modelo | Inglés BEIR (5) | Ruso (4) | Uzbeko (Belebele) | Cross-lingual (8) | Promedio (19) |
|---|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | 41,6 | 77,6 | 90,8 | 89,4 | 74,8 |
| Qwen/Qwen3-Embedding-8B | 52,9 | 76,9 | 93,4 | 91,8 | 78,9 |
| uz-embedder-568m | 43,7 | 78,1 | 92,5 | 92,7 | 76,9 |

Resultados por conjunto en el model-index:

| Conjunto | Métrica | Valor |
|---|---|---:|
| Belebele uzbeko (uzn_Latn) | nDCG@10 | 92,5 |
| Belebele uzbeko (uzn_Latn) | Accuracy@1 | 87,8 |
| Belebele ruso (rus_Cyrl) | nDCG@10 | 94,7 |
| Belebele ruso (rus_Cyrl) | Accuracy@1 | 90,7 |
| Belebele inglés (eng_Latn) | nDCG@10 | 96,1 |
| Belebele inglés (eng_Latn) | Accuracy@1 | 92,3 |
| Noticias uzbekas (Dovud-Asadov/uzbek-embedding-dataset) | Accuracy@1 | 80,0 |

El autor reporta mejoras adicionales en Accuracy@1 frente a bge-m3: 87,8 % frente a 84,7 % en Belebele uzbeko, 80,0 % frente a 75,9 % en noticias uzbekas y 81,3 % en uzbeko cirílico a latino.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,2 GB para los pesos, más memoria para activaciones y batch; en la práctica, entre 2 y 4 GB según longitud de secuencia y tamaño de batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 y B200 para cargas de indexación masiva (el autor evaluó sobre una NVIDIA B200).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: sentence-transformers, Transformers, vLLM con `--runner pooling`, Text Embeddings Inference (TEI) con `--pooling cls`, y exportación a GGUF para llama.cpp si se requiere CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Promedio nDCG@10 (19 benchmarks) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| uz-embedder-568m | 567,8 M | 8.192 | 76,9 | MIT | Hugging Face |
| BAAI/bge-m3 | No disponible en la ficha (modelo base) | 8.192 | 74,8 | MIT | Hugging Face |
| Qwen/Qwen3-Embedding-8B | 8 B | No disponible en la ficha | 78,9 | No disponible en la ficha | Hugging Face |

uz-embedder-568m supera a su modelo base en 18 de 19 conjuntos con un tamaño 14 veces menor que Qwen3-Embedding-8B, aunque este último obtiene un promedio global superior (78,9 frente a 76,9) gracias a su rendimiento en inglés BEIR.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no han sido reproducidos de forma independiente.
- El modelo está optimizado para uzbeko, karakalpak, ruso e inglés; su rendimiento en otras lenguas no está evaluado.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento.
- El rendimiento en inglés BEIR (43,7) es inferior al de Qwen3-Embedding-8B (52,9), por lo que no es la mejor opción para recuperación exclusivamente en inglés.
- Al derivar de XLM-RoBERTa, hereda los sesgos de los datos de preentrenamiento multilingües del modelo base.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base bge-m3 también es MIT; conviene conservar la atribución.
- El repositorio tiene muy pocas descargas (2) y ningún like en el momento de la consulta, lo que indica un modelo reciente y con escasa validación comunitaria.
- No se documenta el proceso de entrenamiento ni la composición del dataset, lo que dificulta evaluar riesgos de contaminación en benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dkmitc/uz-embedder-568m
- Reranker complementario: https://huggingface.co/Dkmitc/uz-reranker-584m
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Dataset de noticias uzbekas: https://huggingface.co/datasets/Dovud-Asadov/uzbek-embedding-dataset
- Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Belebele: https://huggingface.co/datasets/facebook/belebele
