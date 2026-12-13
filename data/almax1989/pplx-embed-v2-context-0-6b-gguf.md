# almax1989/pplx-embed-v2-context-0.6b-GGUF

## Resumen

pplx-embed-v2-context-0.6b-GGUF es una conversión no oficial a formato GGUF del modelo de embeddings contextuales `perplexity-ai/pplx-embed-v2-context-0.6b`, publicada por el usuario almax1989. El objetivo es permitir la ejecución del modelo en llama.cpp estándar (sin forks ni parches), lo que facilita su despliegue en infraestructura CPU y en pipelines de recuperación de información sin depender de PyTorch o de la pila de Transformers.

El modelo original es un encoder de embeddings orientado a recuperación (retrieval) con embeddings contextuales: distingue mediante tokens especiales entre consultas y documentos, y aplica una proyección posterior para generar vectores de 1024 dimensiones normalizados para búsqueda por similitud coseno. Cuenta con aproximadamente 493,7 millones de parámetros en el tronco de texto, con una ventana de contexto práctica de 2048 tokens según la configuración recomendada por el conversor.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de embeddings de 0,6B en CPU con un consumo de memoria del orden de 1,1-1,2 GB para el servicio de consultas, manteniendo una fidelidad numérica verificada frente a la implementación de referencia (coseno ≥ 0,9994 en Q8_0). Es una opción interesante para sistemas RAG ligeros, búsqueda semántica local y entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (arquitectura `qwen35` en llama.cpp, atención no causal: `qwen35.attention.causal = false`) |
| Parametros totales | 493.728.704 (dato real de safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuración recomendada (`-c 2048 -b 2048 -ub 2048`); 256 tokens suficientes para consultas |
| Tipos de cuantizacion | Q8_0 (536 MB, recomendada) y F16 (999 MB, precisión de referencia) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; incluye una prueba interna en ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); incluye `contextual_head.safetensors` en F32 (4 MB) con la proyección 1024×1024 |

## Arquitectura y entrenamiento

El tronco de texto es un transformer bidireccional basado en la arquitectura que llama.cpp identifica como `qwen35`, con atención no causal (`causal = false`), lo que lo hace adecuado para producir representaciones contextuales de secuencias completas en lugar de generación autoregresiva. El GGUF contiene únicamente el tronco de texto: el vision tower, la cabeza MTP y la proyección contextual no se escriben en el archivo GGUF. La proyección se distribuye aparte en `contextual_head.safetensors`, con la matriz original `contextual_projection` de 1024×1024 en F32 sin modificar.

El pipeline de inferencia reproduce la implementación de referencia `modeling_pplx_contextual.py` en tres pasos fuera de llama.cpp: tokenización con tokens especiales (`[Q]` con id 248077 para consultas; `[D] ` como texto plano para documentos, con separador `<|chunk_sep|>` entre fragmentos), pooling por media de filas de tokens (todas las filas para consultas, las del fragmento para documentos) y proyección `vector = mean @ W.T` seguida de normalización L2. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información no está disponible.

La innovación destacable es la fidelidad de la conversión: el autor verifica que los tokens de consulta coinciden 503/503 con el tokenizador de referencia, los de documento 1000/1000, y que los vectores F16 alcanzan coseno ≥ 0,9999996 frente a la referencia (top-5 retrieval 100 %), mientras que Q8_0 alcanza coseno ≥ 0,9994 y top-5 retrieval 97,3 %. La conversión se realiza con el conversor sin modificar de llama.cpp mediante un script que registra un cargador y una clase basada en `Qwen3_5TextModel`.

## Capacidades

- Generación de embeddings de texto para recuperación de información (feature-extraction), con una fila de 1024 dimensiones por token antes de pooling.
- Embeddings contextuales que distinguen rol de consulta y de documento mediante tokens especiales (`[Q]` y `[D]`).
- Segmentación de documentos en fragmentos (chunks) separados por `<|chunk_sep|>`, con pooling independiente por fragmento.
- Salida compatible con búsqueda por similitud coseno tras normalización L2.
- Soporte de salida int8 en la implementación de referencia (`round(tanh(projection) * 127)`), reproducible con el pipeline numpy incluido.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidades multilingües: no declaradas formalmente; la model card solo documenta una prueba interna en ruso.
- No incluye visión, audio ni modo de razonamiento (el vision tower queda fuera del GGUF).

## Casos de uso

- Búsqueda semántica local en CPU: el servicio completo de consultas consume aproximadamente 1,1-1,2 GB de memoria en CPU, de los cuales cerca de la mitad son pesos mapeados en memoria, lo que permite desplegarlo en máquinas sin GPU.
- RAG ligero sobre documentación técnica: el modelo genera embeddings de fragmentos de documentos con pooling por chunk, adecuado para indexar manuales y recuperar pasajes relevantes en pipelines de generación aumentada.
- Recuperación en dominios especializados: la prueba interna del autor sobre 400 partidas de presupuesto frente a 4000 fichas de normativa de construcción reporta Recall@10 de 0,27 frente a 0,195 de Qwen3-Embedding-0.6B Q8_0, lo que sugiere buen comportamiento en corpus técnicos densos.
- Deduplicación y agrupación de textos: los vectores normalizados permiten clustering y detección de near-duplicates en corpus de documentación o tickets.
- Búsqueda en bases de conocimiento internas con llama.cpp: al integrarse en `llama-server` con `--embeddings --pooling none`, se puede exponer como endpoint HTTP compatible con flujos existentes.
- Clasificación y filtrado semántico: los embeddings sirven como características para clasificadores ligeros de intención o de relevancia en atención al cliente.
- Evaluación comparativa de embeddings: la fidelidad verificada frente a la referencia PyTorch lo hace útil como baseline reproducible en experimentos de recuperación sin depender de GPU.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Tokens de consulta vía `/tokenize` + `[Q]` frente a tokenizador de referencia | 503 / 503 idénticos |
| Tokens de documento y span de chunk vía `/tokenize("[D] "+text)` | 1000 / 1000 idénticos |
| Vectores F16 frente a referencia (20 docs × 6 chunks, 30 consultas) | Coseno ≥ 0,9999996; int8 idéntico en 98,6 % (resto ±1); top-5 retrieval 100 % |
| Vectores Q8_0 frente a referencia | Coseno ≥ 0,9994; int8 dentro de ±5 sobre 127; top-5 retrieval 97,3 % |
| Pipeline numpy del repo frente a referencia con Q8_0 | Coseno ≥ 0,9999998 (503 consultas, 300 documentos) |
| Recuperación interna en ruso (400 partidas → 4000 fichas, un chunk por ficha) | Recall@10 0,27 frente a 0,195 de Qwen3-Embedding-0.6B Q8_0 |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. En GPU, Q8_0 ocupa 536 MB de pesos más overhead de contexto.
- Memoria en CPU: aproximadamente 1,1-1,2 GB para el servicio completo de consultas (cerca de la mitad son pesos mapeados en memoria); con `-c/-b/-ub 256` para solo consultas se reduce a la mitad.
- GPU recomendadas: no disponibles; cualquier GPU con al menos 1-2 GB libres podría ejecutar la versión Q8_0, aunque no se documentan pruebas en GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con 2 GB o más de VRAM, aunque no hay mediciones publicadas.
- Despliegue: llama.cpp versión b12977 o superior (versiones anteriores fallan con `tensor 'blk.0.ssm_beta.weight' not found`), mediante `llama-server` con `--embeddings --pooling none`; el pipeline de pooling y proyección se ejecuta con numpy en `examples/embed_llama_server.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pplx-embed-v2-context-0.6b (este GGUF) | 493,7 M | 2048 tokens (config. recomendada) | GGUF Q8_0/F16 | MIT | Embeddings contextuales con tokens de rol; Recall@10 0,27 en prueba interna rusa |
| Qwen3-Embedding-0.6B | No disponible en la información | No disponible | No disponible (se cita Q8_0) | No disponible | Baseline en la prueba interna del autor; Recall@10 0,195 en el mismo corpus |
| Modelo original perplexity-ai/pplx-embed-v2-context-0.6b | 493,7 M | No disponible | PyTorch/safetensors | MIT | Implementación de referencia con vision tower, MTP head y proyección; requiere PyTorch |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Perplexity; el autor declara que todo el crédito del modelo corresponde a los autores originales.
- El GGUF contiene solo el tronco de texto; el vision tower, la cabeza MTP y la proyección no están incluidos. La proyección debe cargarse desde `contextual_head.safetensors` aparte.
- Requiere pasos externos a llama.cpp (tokenización con tokens especiales, pooling y proyección); no funciona como un endpoint de embeddings estándar sin ese pipeline.
- Los inputs más largos que el contexto deben dividirse manualmente: nada se trunca de forma silenciosa, lo que puede provocar errores si no se gestiona.
- Dependencia de versión: llama.cpp b12977 o superior; versiones anteriores fallan al cargar el modelo.
- Idiomas soportados no declarados formalmente; la única evidencia multilingüe es una prueba interna en ruso, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir recuperaciones irrelevantes en dominios alejados del entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT, que permite uso comercial, pero al ser una conversión de terceros conviene verificar los términos del modelo base antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- [Hugging Face: almax1989/pplx-embed-v2-context-0.6b-GGUF](https://huggingface.co/almax1989/pplx-embed-v2-context-0.6b-GGUF)
- [Modelo base: perplexity-ai/pplx-embed-v2-context-0.6b](https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b)
