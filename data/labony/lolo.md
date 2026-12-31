# Labony/Lolo

## Resumen

Lolo (SillyLM + SillyRAG v1.0) es un asistente conversacional personal de codigo abierto desarrollado desde cero por Labony Sur, estudiante de Ingenieria en Informatica con especializacion en IA en la Universidad Internacional Daffodil. Se compone de dos piezas: SillyLM, un transformer decoder-only de 11.015.040 parametros inicializado aleatoriamente y entrenado sin pesos preentrenados ni APIs externas, y SillyRAG v1.0, un motor de recuperacion hibrido (BM25, TF-IDF, n-gramas de caracteres y fusion RRF con grafos) que no depende de modelos de embeddings preentrenados.

El modelo resuelve un caso de uso muy acotado: responder preguntas sobre el portfolio profesional de su autora (formacion, investigacion publicada, proyectos y saludos basicos) en ingles, banglish y bengali. Su relevancia no reside en el rendimiento bruto, sino en demostrar que es posible construir un pipeline completo de LLM + RAG desde cero con recursos muy limitados: entrenamiento en una unica GPU Tesla T4 de Kaggle, checkpoint de 44,08 MB y exportacion float16 de 22,03 MB.

La arquitectura emplea RMSNorm, RoPE, Grouped-Query Attention con cache KV, FFN SwiGLU y weight tying, con una ventana de contexto de 512 tokens y un tokenizador BPE a nivel de byte propio de 4.096 tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only |
| Parametros totales | 11.015.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`block_size`) |
| Tipos de cuantizacion | No disponible (exportacion en float16; sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Ingles y bengali (con soporte de banglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`lolo_sft_ckpt.pt`) y binario plano float16 (`lolo_float16.bin`) |

Detalles adicionales de configuracion: `vocab_size` 4.096, `n_layer` 6, `n_head` 6, `n_kv_head` 2 (GQA), `n_embd` 384, `ffn_hidden_dim` 1.024 (SwiGLU), normalizacion RMSNorm con `eps=1e-6`, RoPE con `theta=10000.0` y weight tying activado (`tok_emb.weight` = `lm_head.weight`). La exportacion float16 contiene 56 tensores verificados.

## Arquitectura y entrenamiento

SillyLM es un transformer causal decoder-only de 6 capas con dimension de embedding 384, atencion de consulta agrupada (6 cabezas de consulta y 2 de clave/valor) con cache KV, FFN SwiGLU de dimension oculta 1.024, RMSNorm y codificacion posicional rotatoria RoPE. El tokenizador es un BPE a nivel de byte implementado en Python puro, con 4.096 tokens de vocabulario y 3.832 merges, que cubre ingles, bengali, puntuacion y emojis con decodificacion round-trip exacta.

El entrenamiento se realizo en dos fases sobre una GPU Tesla T4 de Kaggle con PyTorch 2.11.0+cu130. La fase 1 de preentrenamiento uso 21.605.353 tokens de entrenamiento y 1.127.299 tokens de validacion estrictamente no vistos, durante 12.000 pasos (aproximadamente 74 minutos, 0,350 s/paso, pico de VRAM de 5,68 GB); la perdida de entrenamiento bajo de 8,3501 a 1,4515 y la de validacion no vista de 2,6136 a 1,5576. La fase 2 de SFT uso 8.146 muestras de entrenamiento y 200 de validacion durante 8 epocas, con perdida enmascarada solo en tokens del asistente (`-100` en tokens de sistema y usuario) y truncado seguro prompt-first; la mejor perdida de validacion general fue 3,0464 en la epoca 5, y el checkpoint guardado corresponde a la epoca 8 con `personal_loss=0.0403`.

Los datos de entrenamiento provienen de corpus de texto publicos (`roneneldan/TinyStories`, un corpus sintetico en ingles generado por GPT y `databricks/databricks-dolly-15k` bajo CC-BY-SA-3.0), usados estrictamente como texto crudo. No se emplearon pesos preentrenados ni APIs externas. SillyRAG v1.0 anade chunking jerarquico, coincidencia de triplets, enrutado de consultas y fusion RRF inspirada en entropia sobre BM25, TF-IDF y n-gramas de caracteres.

## Capacidades

- Generacion de texto conversacional en ingles, banglish y bengali.
- Recuperacion aumentada (RAG) sobre una base de conocimiento personal en JSONL, con chunking jerarquico y triplets.
- Enrutado de consultas y abstencion deliberada ante preguntas fuera de dominio.
- Coincidencia relacional y compuesta mediante triplets y fusion RRF.
- Tokenizacion multilingue propia con soporte de emojis y round-trip exacto.
- Guardia frente a consultas sensibles (comprobacion incluida en la evaluacion de recuperacion).
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Asistente de portfolio personal: responde preguntas sobre formacion, investigacion y proyectos de la autora usando SillyRAG sobre la base de conocimiento, con abstencion cuando la consulta queda fuera del corpus.
- Demostracion educativa de LLM desde cero: sirve como referencia reproducible para ensenar tokenizacion BPE, arquitectura transformer, SFT con perdida enmascarada y evaluacion de retrieval sin dependencias de modelos preentrenados.
- Chatbot bilingue de bajo coste: atiende saludos y consultas basicas en ingles, banglish y bengali en un espacio de 0,1 GB de repo, desplegable en CPU o en GPU de gama baja.
- Evaluacion de sistemas de recuperacion: su conjunto de ablacion de SillyRAG (BM25, TF-IDF, RRF, jerarquico, grafo) permite comparar tecnicas de retrieval sobre un corpus pequeno y controlado.
- Integracion en backend ligero: el paquete `lolo` expone `LoloEngine.ask()` con rutas a checkpoint, tokenizador, knowledge base y triplets, adecuado para un Space de Hugging Face o un servicio personal.
- Pruebas de regresion multilingue: incluye `lolo_test_results.json` con 12/12 pruebas bilingues superadas, util como base para validar cambios en tokenizador o retrieval.
- Prototipado de asistentes de dominio acotado: el patron checkpoint + RAG + abstencion es replicable para otros corpus personales o tematicos de tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion cuantitativa es la ablacion de recuperacion de SillyRAG v1.0 sobre un conjunto propio de 40 consultas (39 de retrieval y 1 de guardia sensible), 22 documentos, 73 chunks jerarquicos y 34 triplets:

| Experimento | Recall@3 | Precision@3 | Recall@5 | Precision@5 | MRR@10 | nDCG@10 | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BM25 (Fixed/Section) | 0,949 | 0,342 | 0,987 | 0,215 | 0,941 | 0,947 | 0,016 |
| TF-IDF (Fixed/Section) | 0,949 | 0,342 | 0,987 | 0,215 | 0,928 | 0,937 | 0,032 |
| RRF Hybrid (Section) | 0,949 | 0,342 | 0,987 | 0,215 | 0,928 | 0,941 | 0,327 |
| Hierarchical + Entropy RRF | 0,974 | 0,350 | 0,987 | 0,215 | 0,906 | 0,925 | 1,014 |
| Hier + Graph RRF + Triplets | 0,974 | 0,350 | 0,987 | 0,215 | 0,902 | 0,920 | 1,209 |
| Full Adaptive SillyRAG | 1,000 | 0,367 | 1,000 | 0,221 | 0,936 | 0,949 | 1,375 |

En generacion, la model card solo reporta perdidas de entrenamiento y validacion (validacion no vista final de 1,5576 en preentrenamiento; mejor perdida general de SFT de 3,0464) y 12/12 pruebas de regresion bilingues superadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (22,03 MB de pesos mas cache KV para 512 tokens y overhead de runtime); el pico de entrenamiento reportado fue de 5,68 GB en una Tesla T4.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el entrenamiento se completo en una Tesla T4.
- Cabe holgadamente en GPU consumer y en CPU; el cuello de botella no es el modelo sino el motor de retrieval en Python.
- Opciones de despliegue: el paquete `lolo` con `LoloEngine` sobre PyTorch; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF.
- Latencia y throughput: no disponibles para generacion; la recuperacion completa de SillyRAG tarda 1,375 ms por consulta en el conjunto de evaluacion.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la informacion disponible: Lolo es un modelo de 11M parametros entrenado desde cero para un dominio personal, sin benchmarks estandar que permitan situarlo frente a alternativas. Como referencia de categoria, los modelos de menos de 50M parametros orientados a texto (por ejemplo, variantes pequenas de GPT-2 o TinyStories) difieren en proposito, datos y licencia, y no se dispone de datos de rendimiento comparables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Lolo (SillyLM) | 11.015.040 | 512 | Apache 2.0 | Hugging Face (`Labony/Lolo`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Con 11,02M de parametros y un corpus personal pequeno, Lolo no es un asistente de proposito general y se abstiene deliberadamente ante trivia no relacionada.
- Riesgo de alucinacion en preguntas fuera del corpus; el diseno mitiga parte del problema mediante RAG y abstencion, pero no lo elimina.
- La evaluacion de retrieval se realizo sobre un benchmark propio de 40 consultas, no sobre un conjunto externo grande, por lo que las metricas no son directamente comparables con sistemas estandar.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Soporte limitado a ingles, banglish y bengali; no hay datos de calidad en otros idiomas.
- El checkpoint SFT guardado corresponde a la epoca 8 (`personal_loss=0.0403`) y no al mejor checkpoint de validacion general (epoca 5, perdida 3,0464), lo que puede implicar sobreajuste al corpus personal.
- No se publican pesos cuantizados ni formatos GGUF, y no hay integracion con servidores de inferencia estandar.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen `databricks/databricks-dolly-15k` bajo CC-BY-SA-3.0, cuyas obligaciones de atribucion y comparticibilidad conviene revisar antes de un uso comercial.
- El modelo no dispone de tool calling, vision ni razonamiento multi-paso, lo que descarta su uso en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Labony/Lolo
- Repositorio GitHub: https://github.com/labonysur-cloud/Lolo
- Backend en Hugging Face Spaces: https://huggingface.co/spaces/Labony/lolo
- Portfolio de la autora: https://labony-sur.vercel.app
