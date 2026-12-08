# iamrohitkumar9/bge-small-en-v1.5-esci

## Resumen

bge-small-en-v1.5-esci es un modelo de embeddings de frases (bi-encoder) obtenido por ajuste fino de BAAI/bge-small-en-v1.5 sobre el conjunto de datos Amazon ESCI (Shopping Queries Dataset), orientado a la búsqueda de productos en comercio electrónico. Lo desarrolla el usuario iamrohitkumar9 como parte del proyecto ShelfRank, que evalúa el modelo en el benchmark WANDS de Wayfair para medir la transferencia de un catálogo de Amazon a un catálogo de artículos para el hogar.

El modelo resuelve la tarea de recuperación semántica query-producto: dado un texto de consulta, genera un vector normalizado que puede compararse por similitud coseno contra vectores de productos. Se entrenó durante una época sobre 173.440 tripletas extraídas de 20.058 consultas de entrenamiento de ESCI, con negativos duros y enmascaramiento de positivos adicionales, usando la librería sentence-transformers y pérdida de ranking con múltiples negativos.

Es relevante por su tamaño reducido (33,2 millones de parámetros, repo de 0,1 GB) y por documentar de forma explícita tanto la mejora en dominio (nDCG@10 de 0,8280 a 0,8491 en ESCI) como la transferencia limitada a otro dominio (WANDS), lo que lo convierte en un caso útil para evaluar la portabilidad de encoders de búsqueda entre catálogos. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (bi-encoder, base BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.212.160 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite del modelo base BERT); entrenado con max_query_tokens 32 y max_passage_tokens 128 |
| Tipos de cuantizacion | fp32 recomendado; exportación int8 ONNX disponible pero con pérdida de ~0,01 nDCG@10 en WANDS dev |
| Idiomas soportados | en (inglés, locale US) |
| Licencia | MIT |
| Formato de pesos | safetensors; compatible con text-embeddings-inference y endpoints |

## Arquitectura y entrenamiento

El modelo es un transformer BERT pequeño (familia bge-small) utilizado como bi-encoder: codifica consultas y productos de forma independiente y compara sus embeddings por similitud coseno. La representación empleada es el primer token (CLS) normalizado, y el archivo de pesos no incluye capa de pooling porque ese pooling no la lee. Las consultas deben llevar el prefijo de instrucción del modelo base ("Represent this sentence for searching relevant passages:").

El entrenamiento se realizó con PyTorch en fp16 sobre una GPU Colab T4, con pérdida de ranking de múltiples negativos (multiple-negatives ranking loss), batch_size 64, learning_rate 2e-05, warmup_share 0,1, weight_decay 0,01, max_grad_norm 1,0, escala 20,0 y semilla 20260. Los datos son 173.440 tripletas de 20.058 consultas de entrenamiento de ESCI: un producto Exact como positivo y, en el 58 % de los casos, un producto Irrelevant de la misma consulta como negativo duro; otros productos Exact de la misma consulta se enmascaran de los negativos in-batch. Se reservaron 500 consultas y se eliminaron 11 consultas ESCI parecidas a consultas de WANDS. No se usó ningún dato de WANDS para el entrenamiento. Solo se realizó una ejecución con una semilla.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (pipeline sentence-similarity).
- Búsqueda de productos en comercio electrónico: emparejamiento consulta-producto con vectores normalizados.
- Manejo de negativos duros y distinción entre productos Exact, Substitute, Complement e Irrelevant (taxonomía ESCI) en el espacio de embeddings.
- Soporte de instrucción de consulta mediante prefijo, heredado del modelo base.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un encoder puro, no un modelo generativo.
- Capacidad multilingüe: no disponible; solo inglés (US).

## Casos de uso

- Búsqueda semántica en catálogos de e-commerce: indexar los embeddings de productos y recuperar los más similares a la consulta del usuario mediante similitud coseno; adecuado por su tamaño reducido y su ajuste sobre datos de shopping.
- Re-ranking de resultados de un motor léxico: combinar el encoder con BM25 en fusión RRF; el autor reporta una mejora de +0,012 nDCG@10 en WANDS folds 1-4 dentro de un híbrido con BM25.
- Deduplicación y agrupación de fichas de producto: usar los embeddings para detectar productos Equivalent o casi idénticos en un catálogo y consolidar listados.
- Clasificación de relaciones query-producto: entrenar un clasificador ligero sobre los embeddings para etiquetar pares como Exact, Substitute, Complement o Irrelevant, útil en analítica de catálogo.
- Búsqueda en artículos para el hogar: el modelo transfiere desde Amazon a WANDS (mejora de +0,021 nDCG@10 en 384 consultas), por lo que sirve como punto de partida para catálogos de muebles y decoración.
- Prototipado rápido y despliegue en CPU: con 33,2 millones de parámetros y pesos fp32 de ~0,1 GB, se puede servir en entornos con recursos limitados usando sentence-transformers o text-embeddings-inference.
- Evaluación de portabilidad de encoders: usar el modelo como referencia para medir cuánto se degrada o mejora un encoder entrenado en un dominio al aplicarse a otro catálogo.

## Benchmarks y rendimiento

| Evaluacion | nDCG antes | nDCG despues | Diferencia nDCG@10 |
|---|---|---|---|
| ESCI held-out (500 consultas, in-domain) | 0,8280 | 0,8491 | no disponible (sin intervalo) |
| WANDS dev fold (96 consultas) | 0,724 | 0,724 | -0,000 [-0,038, +0,034] |
| WANDS folds 1 a 4 (384 consultas) | no disponible | no disponible | +0,021 [+0,007, +0,035] |
| WANDS folds 1 a 4 en híbrido RRF con BM25 | no disponible | no disponible | +0,012 [+0,004, +0,022] |

Las diferencias son pareadas con intervalos bootstrap del 95 % sobre consultas. En el fold dev de WANDS la ganancia no fue clara, por lo que el ranker de ShelfRank conservó el encoder original según una regla escrita antes de leer los folds de test. En las 384 consultas held-out de WANDS el modelo es mejor tanto en nDCG@10 estándar como condensado. El autor indica que un catálogo de Amazon transfiere al catálogo de artículos para el hogar de Wayfair, pero la ganancia es pequeña.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (33,2 millones de parámetros, ~0,13 GB de pesos); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el entrenamiento se hizo en una T4 de Colab, por lo que la inferencia cabe holgadamente en T4, L4, A10, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más; también funciona en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints de Hugging Face; exportación ONNX disponible pero no recomendada en int8 por la pérdida de ~0,01 nDCG@10.
- Latencia y throughput: no disponibles; no se publicaron mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| iamrohitkumar9/bge-small-en-v1.5-esci | 33,2 M | 512 tokens | MIT | Hugging Face | Ajustado en ESCI; nDCG@10 0,8491 in-domain |
| BAAI/bge-small-en-v1.5 (base) | 33,2 M | 512 tokens | MIT | Hugging Face | Sin ajuste en ESCI; nDCG@10 0,8280 en ESCI held-out |
| BAAI/bge-base-en-v1.5 | no disponible en la información | 512 tokens | MIT | Hugging Face | Mayor tamaño, misma familia; sin datos de ESCI en la información |
| Modelos de búsqueda de productos especializados | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información |

La comparación directa más fiable es contra su modelo base, ya que el autor reporta ambos resultados sobre el mismo conjunto held-out de ESCI.

## Limitaciones y advertencias

- Solo inglés y locale US; no soporta otros idiomas.
- La exportación int8 ONNX pierde aproximadamente 0,01 nDCG@10 en WANDS dev, por lo que solo se recomienda fp32.
- Una sola ejecución de entrenamiento con una sola semilla; el resultado held-out de ESCI no tiene intervalo porque no se guardaron las puntuaciones por consulta.
- La ganancia al transferir a WANDS es pequeña y en el fold dev no fue concluyente (-0,000 con intervalo [-0,038, +0,034]).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos en la recuperación: productos semánticamente cercanos pueden no ser relevantes para la consulta.
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo demográfico ni de catálogo.
- Restricciones de licencia: MIT, permite uso comercial; ESCI es Apache-2.0 (Amazon) y WANDS es MIT (Wayfair); el autor no está afiliado a ninguna de las dos empresas.
- Es un encoder, no un modelo generativo: no produce texto ni admite tool calling ni razonamiento multi-paso.
- El prefijo de instrucción en las consultas es obligatorio para reproducir el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamrohitkumar9/bge-small-en-v1.5-esci
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio ShelfRank: https://github.com/iamrohitkumaryadav9/shelfrank
- Dataset Amazon ESCI (Shopping Queries Dataset): no disponible en la información
- Benchmark WANDS (Wayfair): no disponible en la información
- Paper o blog del modelo: no disponible en la información
