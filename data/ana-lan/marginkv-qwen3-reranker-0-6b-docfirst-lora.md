# ana-lan/marginkv-qwen3-reranker-0.6b-docfirst-lora

## Resumen

MarginKV es un adaptador LoRA sobre Qwen3-Reranker-0.6B que reorganiza el orden de lectura del prompt para que el documento se procese antes que la consulta. Qwen3-Reranker original lee primero la query y luego el documento, lo que impide reutilizar la caché KV del documento entre consultas distintas. Al invertir el orden, todo el prefijo anterior a la query pasa a ser independiente de esta, de modo que su caché KV puede calcularse una sola vez por documento, comprimirse y reutilizarse para cada consulta que llegue. El adaptador lo desarrolla ana-lan y forma parte del proyecto MarginKV.

El modelo base es Qwen3-Reranker-0.6B, un reranker de 0.6 mil millones de parámetros con licencia Apache 2.0. El adaptador se entrena con LoRA (r 16, alpha 32) sobre grupos listwise de 8 ejemplos (1 positivo y 7 negativos duros) extraídos de Tevatron/msmarco-passage, 12.000 consultas de entrenamiento y una época, en una única RTX 4090.

La relevancia práctica está en el coste de servir un reranker en producción: si la caché KV del documento se reutiliza, el coste por consulta baja y el almacenamiento se reduce. Con este adaptador, la caché del documento se comprime a INT4 estilo KIVI hasta 8,33 MiB por documento frente a 26,40 MiB en BF16 (3,17x), con una variación de nDCG@10 de +0,0010 / −0,0009 en SciFact / NFCorpus. El adaptador se publica junto a los pesos fusionados listos para servir con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-Reranker-0.6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; en evaluación los documentos se truncan a 256 tokens |
| Tipos de cuantización | BF16 (referencia) e INT4 estilo KIVI para la caché KV del documento; cuantización de pesos no especificada |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos fusionados en el repo ana-lan/marginkv-qwen3-reranker-0.6b-docfirst |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-Reranker-0.6B, un modelo de ranking basado en un transformer decoder-only que puntúa la relevancia calculando la diferencia entre el logit de "yes" y el de "no" en la última posición. El cambio clave no es arquitectónico sino de disposición del prompt: el prefijo del sistema, la instrucción y el documento se tokenizan por separado y se concatenan antes de la consulta, de forma que todo lo anterior a la query es independiente de esta. Cada pieza se tokeniza de forma aislada, y el salto de línea posterior al documento pertenece a la pieza del documento. Cualquier otra disposición degrada severamente el ranking: el modelo base leído en orden documento-primero obtiene 0,2855 de nDCG@10 en SciFact.

El entrenamiento usa entropía cruzada softmax listwise sobre grupos de 8 (1 positivo y 7 negativos duros) de Tevatron/msmarco-passage, con 12.000 consultas, LoRA r 16, alpha 32, dropout 0,05, learning rate 0,0001, una época y 8 grupos por paso. El checkpoint se selecciona por MRR sobre 1.000 consultas reservadas de entrenamiento de MS MARCO, nunca sobre BEIR. Se incluye un control query-first entrenado con la misma receta y datos para aislar el efecto del orden. La innovación destacable es la reutilización de la caché KV: se ejecuta `doc_ids(doc)` una vez con `use_cache=True`, se conserva `past_key_values` y se alimenta `query_ids(query)` con position ids que continúan desde `len(doc_ids(doc))`; el código de `marginkv/kv/cache_ops.py` lo hace por lotes y se verifica contra prompts completos con un error máximo de 3e-5 en log-odds en fp32.

## Capacidades

- Ranking de pasajes y documentos: puntuación de relevancia consulta-documento mediante log-odds de "yes" frente a "no".
- Reutilización de caché KV por documento: el prefijo independiente de la consulta se calcula una vez y se reutiliza entre consultas.
- Compresión de caché KV: compatible con INT4 estilo KIVI (3,17x de reducción) y con poda de tokens del 75% (4,21x).
- Instrucción configurable en el prompt, aunque solo se ha probado la instrucción por defecto.
- Integración con PEFT y transformers: carga del adaptador y fusión con `merge_and_unload()`.
- Servicio con vLLM mediante los pesos fusionados publicados.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un modelo especializado en ranking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Reranking en pipelines de búsqueda web: tras una recuperación inicial con BM25 (top 100), el modelo reordena el top 20 con nDCG@10 de 0,7504 en SciFact y 0,3543 en NFCorpus, mejorando la línea base léxica.
- Servicio de reranking a gran escala con caché compartida: al ser el documento la parte cacheable, un mismo documento consultado por muchas queries distintas amortiza el coste de codificación y reduce la latencia por consulta.
- Despliegue con memoria limitada: la compresión INT4 de la caché KV a 8,33 MiB por documento permite almacenar muchos más documentos en el mismo presupuesto de VRAM o disco que los 26,40 MiB en BF16.
- Búsqueda documental con poda de tokens: con un 75% de poda de tokens la caché baja a 6,27 MiB por documento con una pérdida de nDCG@10 de solo −0,0028 / −0,0001, adecuado para índices de gran volumen.
- Reranking en producción con vLLM: los pesos fusionados permiten servir el modelo sin cargar PEFT por separado, integrándolo en una API de ranking.
- Evaluación e investigación en recuperación de información: el adaptador y su control query-first permiten reproducir experimentos sobre el efecto del orden del prompt y la reutilización de caché en BEIR.
- Sistemas de preguntas y respuestas sobre corpus: el ejemplo de la model card (consulta "What causes scurvy?" frente al documento sobre escorbuto) ilustra el uso como filtro de relevancia antes de la generación.

## Benchmarks y rendimiento

BEIR, conjuntos de test, top 100 de BM25, top 20 rerankeados, documentos truncados a 256 tokens. nDCG@10 / MRR@10:

| Sistema | SciFact | NFCorpus |
|---|---|---|
| BM25 | 0,6791 / 0,6431 | 0,3187 / 0,5245 |
| Qwen3-Reranker-0.6B original (query first) | 0,7555 / 0,7345 | 0,3485 / 0,5662 |
| LoRA query-first (control, misma receta) | 0,7617 / 0,7396 | 0,3504 / 0,5721 |
| Document first, zero-shot | 0,2855 / 0,2219 | 0,2350 / 0,3705 |
| Document first, este adaptador | 0,7504 / 0,7239 | 0,3543 / 0,5879 |

Puerta de orden (document first menos el control query-first, requiere > −0,01; IC bootstrap pareado al 95%): SciFact −0,0113 [−0,0240, +0,0011], falla; NFCorpus +0,0039 [−0,0016, +0,0096], pasa. SciFact falla por 0,0013 con un intervalo que incluye el cero, y se reporta como fallo.

Compresión de la caché KV del documento: INT4 estilo KIVI 8,33 MiB por documento frente a 26,40 MiB en BF16 (3,17x) con +0,0010 / −0,0009 de nDCG@10 (SciFact / NFCorpus) frente a la caché BF16; con poda del 75% de tokens, 6,27 MiB (4,21x) con −0,0028 / −0,0001.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,6 mil millones de parámetros, por lo que en BF16 ocupa aproximadamente 1,2 GB de pesos; el adaptador LoRA añade una fracción pequeña que se fusiona antes de servir.
- GPU recomendadas: el adaptador se entrenó en una única RTX 4090; para servir, cualquier GPU con al menos unos pocos GB de VRAM libre es suficiente, incluidas RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo base.
- Opciones de despliegue: transformers con PEFT (carga del adaptador y fusión), vLLM con los pesos fusionados de ana-lan/marginkv-qwen3-reranker-0.6b-docfirst, y el código de gestión de caché del repositorio MarginKV.
- Latencia y throughput: no disponibles en la información proporcionada; el ahorro principal proviene de reutilizar la caché KV del documento entre consultas y de su compresión, no de cifras de latencia publicadas.
- Almacenamiento de caché: 26,40 MiB por documento en BF16, 8,33 MiB en INT4 y 6,27 MiB con poda del 75%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (SciFact / NFCorpus, nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarginKV docfirst LoRA (este) | 0,6 B | no disponible | 0,7504 / 0,3543 | apache-2.0 | Hugging Face |
| Qwen3-Reranker-0.6B original | 0,6 B | no disponible | 0,7555 / 0,3485 | apache-2.0 | Hugging Face |
| LoRA query-first (control) | 0,6 B | no disponible | 0,7617 / 0,3504 | no disponible | no disponible |
| BM25 (línea base léxica) | no aplica | no aplica | 0,6791 / 0,3187 | no aplica | ampliamente disponible |

## Limitaciones y advertencias

- Entrenado sobre pasajes de MS MARCO (mediana de 77 tokens) y evaluado sobre documentos de BEIR truncados a 256 tokens; un solo tamaño de modelo, dos conjuntos de datos y una sola semilla.
- Un reentrenamiento con longitudes emparejadas no explicó la brecha de SciFact, según el repositorio.
- Solo se ha probado la instrucción por defecto del prompt.
- La puerta de orden falla en SciFact (−0,0113, IC que incluye el cero), por lo que la mejora frente al control query-first no está garantizada en todos los conjuntos.
- Cualquier disposición del prompt distinta de la entrenada produce rankings pobres; el modelo base en orden documento-primero cae a 0,2855 de nDCG@10 en SciFact.
- Los documentos más largos de 256 tokens no se probaron en la evaluación.
- Solo soporta inglés.
- MS MARCO se distribuye para uso no comercial, lo que condiciona el uso del modelo entrenado con esos datos pese a la licencia Apache 2.0 del adaptador.
- Riesgo de alucinación no aplicable en sentido generativo, pero la puntuación de relevancia puede ser poco fiable fuera del dominio de pasajes web y con instrucciones no vistas.
- Sesgos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ana-lan/marginkv-qwen3-reranker-0.6b-docfirst-lora
- Pesos fusionados: https://huggingface.co/ana-lan/marginkv-qwen3-reranker-0.6b-docfirst
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio del proyecto: https://github.com/ana-lan/marginkv
- Explorador de resultados: https://marginkv.vercel.app
- Dataset de entrenamiento: https://huggingface.co/datasets/Tevatron/msmarco-passage
