# CheezOne/reranker-chinese-japanese-korean-multilingual-small

## Resumen

El reranker CJK small de CheezOne es un cross-encoder de 141 millones de parámetros diseñado para la fase de reordenación (reranking) en sistemas de recuperación aumentada por generación (RAG) y motores de búsqueda. Deriva del modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT multilingüe, y está afinado específicamente para puntuar pares consulta-pasaje en chino, japonés y coreano, además de tailandés, indonesio e inglés. Lo desarrolla CheezOne, un autor independiente que publica modelos pequeños y eficientes orientados a despliegues en CPU y entornos con recursos limitados.

El modelo se obtiene por destilación del reranker BAAI/bge-reranker-v2-m3 (568 millones de parámetros), lo que le permite conservar buena parte de la calidad del profesor con un coste computacional muy inferior. Según la model card, la puntuación media cae 2,2 puntos nDCG respecto al profesor, pero la inferencia es 3,7 veces más rápida. Con licencia Apache-2.0 y pesos disponibles en safetensors y ONNX, está pensado para integrarse en pilas RAG de uso comercial sin fricción legal.

Su relevancia actual radica en la combinación de tres factores: cobertura real de idiomas asiáticos poco atendidos en el ecosistema de rerankers abiertos, tamaño contenido que permite ejecución en CPU y navegador mediante transformers.js, y una evaluación pública sobre MIRACL que lo sitúa a la par de alternativas small de la misma categoría. La ventana de contexto es de 8k tokens, aunque el entrenamiento se realizó con longitud máxima de 384 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (jhu-clsp/mmBERT-small) |
| Parámetros totales | 140.641.921 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k tokens (entrenado a 384) |
| Tipos de cuantización | fp32 (ONNX), int8 (ONNX cuantizado, 230 MB) |
| Idiomas soportados | zh, ja, ko, th, id, en, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre mmBERT-small, una variante multilingüe de ModernBERT con 141 millones de parámetros. A diferencia de los bi-encoders, procesa conjuntamente la consulta y el pasaje en una sola pasada y emite un logit de relevancia, lo que permite capturar interacciones token a token entre ambos textos. La salida son logits crudos; para obtener valores en el rango 0-1 debe aplicarse una sigmoid.

El entrenamiento se realizó por destilación del profesor BAAI/bge-reranker-v2-m3 sobre 551.000 pares consulta-pasaje generados a partir del dataset CheezOne/reranker-train-chinese-japanese-korean. Este dataset contiene 51.858 grupos de consultas provenientes de T2Ranking (chino) y Mr. TyDi (japonés, coreano, tailandés e inglés), con licencia Apache-2.0. La función de pérdida combina una KL listwise hacia las puntuaciones del profesor con un término MSE ponderado a 0,05. Se entrenaron 2 épocas con learning rate 5e-5, longitud máxima de 384 tokens y una única GPU L40. El 77% de los grupos de entrenamiento son en chino; el indonesio no formó parte del conjunto de entrenamiento y su evaluación es por tanto zero-shot. Los scripts de reproducción (rr_prep.py, rr_gpu.py, rr_export_onnx.py) están publicados en el repositorio.

## Capacidades

- Reordenación de pares consulta-pasaje: emite una puntuación de relevancia por par, adecuada para la segunda fase de pipelines de recuperación.
- Soporte multilingüe real en chino, japonés, coreano, tailandés, inglés e indonesio (este último solo en evaluación zero-shot).
- Integración con las principales pilas RAG: LangChain, LlamaIndex y Haystack 3, con ejemplos de código verificados en la model card.
- Ejecución en navegador y Node mediante transformers.js con ONNX int8, sin necesidad de servidor.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- Carga tanto en transformers 4.x como en sentence-transformers mediante CrossEncoder.
- No es un generador de texto: no produce respuestas, solo puntuaciones de relevancia.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; su función es exclusivamente de ranking.

## Casos de uso

- Reordenación en pipelines RAG sobre documentación en chino, japonés o coreano: se recuperan candidatos con BM25 o un modelo de embeddings y el reranker refina el top-k antes de pasarlo al LLM generador, mejorando la precisión de las respuestas con un coste adicional bajo.
- Búsqueda empresarial multilingüe en intranets asiáticas: el modelo puntúa resultados de búsqueda en varios idiomas dentro de una misma consulta, lo que resulta útil en organizaciones con documentación repartida entre zh, ja y ko.
- Atención al cliente automatizada: se usa como filtro de relevancia sobre la base de conocimiento antes de que el LLM redacte la respuesta, reduciendo alucinaciones al garantizar que el contexto inyectado es pertinente.
- Despliegue en el navegador con transformers.js: gracias al ONNX int8 de 230 MB, permite construir demos o herramientas internas de búsqueda semántica que se ejecutan íntegramente en cliente sin enviar datos a un servidor.
- Sistemas de preguntas y respuestas sobre normativa o documentación pública en chino: el modelo está entrenado mayoritariamente en este idioma y rinde de forma consistente en consultas de tipo administrativo.
- Filtrado previo en motores de búsqueda de comercio electrónico en la región asiática: reordena los resultados de búsqueda por producto según la consulta del usuario, con latencia compatible con CPU.
- Evaluación y experimentación académica: al ser Apache-2.0 y estar disponible en ONNX, sirve como baseline reproducible para investigaciones sobre reranking multilingüe sin necesidad de GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MIRACL reranking (nDCG@10):

| Modelo | zh | ja | ko | th | id | en | avg |
|---|---|---|---|---|---|---|---|
| Este modelo (141M) | 0,525 | 0,716 | 0,727 | 0,788 | 0,608 | 0,629 | 0,666 |
| BAAI/bge-reranker-v2-m3 (568M, profesor) | 0,546 | 0,738 | 0,722 | 0,813 | 0,658 | 0,649 | 0,688 |
| hotchpotch/japanese-reranker-cross-encoder-small-v1 (118M) | 0,510 | 0,678 | 0,696 | 0,785 | 0,580 | 0,609 | 0,643 |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (118M) | 0,498 | 0,640 | 0,679 | 0,768 | 0,552 | 0,580 | 0,620 |
| BAAI/bge-reranker-base (278M) | 0,460 | 0,561 | 0,586 | 0,686 | 0,508 | 0,552 | 0,559 |

Comparación directa con el otro reranker small basado en mmBERT, sobre las mismas 100 consultas por idioma y ejecución en CPU:

| Modelo | zh | ja | ko | th | id | en | avg |
|---|---|---|---|---|---|---|---|
| Este modelo | 0,534 | 0,707 | 0,719 | 0,786 | 0,567 | 0,650 | 0,661 |
| Horizon-Labs/multilingual-reranker-small | 0,527 | 0,701 | 0,693 | 0,779 | 0,567 | 0,649 | 0,653 |

Según el autor, ambos modelos están a la par y solo la diferencia en coreano supera el ruido estadístico con 100 consultas. El modelo de Horizon-Labs se entrenó con el split de entrenamiento de MIRACL, mientras que este no. La versión ONNX int8 mantiene un nDCG dentro de 0,003 del modelo en PyTorch para zh, ja y ko.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 y 0,3 GB en int8, más el espacio del tokenizador y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 no suponen cuello de botella. El entrenamiento se realizó en una L40.
- Cabe holgadamente en GPU consumer e incluso en CPU: la model card indica explícitamente que funciona en CPU.
- Despliegue: sentence-transformers, transformers.js (ONNX int8), text-embeddings-inference, endpoints de Hugging Face, LangChain, LlamaIndex y Haystack 3.
- Latencia y throughput: el autor indica que es 3,7 veces más rápido que bge-reranker-v2-m3, pero no publica valores absolutos de latencia ni de throughput, por lo que no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | avg nDCG@10 (MIRACL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 141M | 8k (entrenado a 384) | 0,666 | Apache-2.0 | HF, ONNX, transformers.js |
| BAAI/bge-reranker-v2-m3 | 568M | no disponible | 0,688 | Apache-2.0 | HF |
| hotchpotch/japanese-reranker-cross-encoder-small-v1 | 118M | no disponible | 0,643 | no disponible | HF |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118M | no disponible | 0,620 | no disponible | HF |
| BAAI/bge-reranker-base | 278M | no disponible | 0,559 | Apache-2.0 | HF |

Frente al profesor, este modelo pierde 0,022 puntos de media pero reduce el tamaño en un factor de cuatro y multiplica por 3,7 la velocidad. Frente a las alternativas small de 118M, gana en todos los idiomas evaluados, con especial ventaja en chino y coreano. La comparación con Horizon-Labs/multilingual-reranker-small es prácticamente un empate, con ventaja mínima en coreano para este modelo.

## Limitaciones y advertencias

- No es un retriever: debe usarse sobre los resultados de BM25 o de un modelo de embeddings, nunca como sistema de recuperación autónomo.
- El entrenamiento está desbalanceado hacia el chino (77% de los grupos), por lo que el rendimiento en otros idiomas puede ser menos consistente.
- El indonesio no formó parte del entrenamiento; su resultado es zero-shot y debe interpretarse con cautela.
- No se ha evaluado en dominios legal, médico ni de código, por lo que su uso en esos entornos requiere validación propia.
- Riesgo de alucinación no aplica directamente, pero sí de falsos positivos o negativos en la puntuación de relevancia, que pueden degradar la calidad del RAG si el umbral no se calibra.
- Los logits son crudos; si se necesita un umbral fijo, hay que aplicar sigmoid y calibrar sobre el dominio concreto.
- La longitud de entrenamiento es de 384 tokens; aunque el contexto máximo es de 8k, el rendimiento en pasajes muy largos no está validado.
- No se han publicado análisis de sesgos demográficos o culturales; al entrenarse sobre Wikipedia y T2Ranking, puede heredar los sesgos de esas fuentes.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene conservar la atribución indicada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/reranker-chinese-japanese-korean-multilingual-small
- Demo en el navegador: https://huggingface.co/spaces/CheezOne/reranker-cjk-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/CheezOne/reranker-train-chinese-japanese-korean
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Profesor (bge-reranker-v2-m3): https://huggingface.co/BAAI/bge-reranker-v2-m3
- Colección MIRACL reranking: https://huggingface.co/datasets/mteb/MIRACLReranking
- Otro modelo del autor (prompt injection guard): https://huggingface.co/CheezOne/prompt-injection-guard-chinese-japanese-korean-english-small
- Otro modelo del autor (paraphrase multilingual): https://huggingface.co/CheezOne/paraphrase-multilingual-MiniLM-L12-v2-zh-ja-ko-en
- Otro modelo del autor (pixel art sprite generator): https://huggingface.co/CheezOne/pixel-art-sprite-generator-16x16
