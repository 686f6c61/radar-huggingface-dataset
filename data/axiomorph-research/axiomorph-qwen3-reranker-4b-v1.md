# axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1

## Resumen

Axiomorph-Qwen3-Reranker-4B-v1 es un modelo de reranking (cross-encoder) derivado de Qwen/Qwen3-Reranker-4B, publicado por axiomorph-research bajo licencia Apache 2.0. Mantiene la arquitectura Qwen3ForCausalLM, el recuento de parametros (4.021.784.576) y el formato de prompt del modelo base, con una ventana de contexto de 32.768 tokens. Su proposito es puntuar pares consulta-documento en pipelines de recuperacion en dos etapas (RAG, busqueda semantica), sustituyendo al modelo base sin cambios en el codigo de inferencia.

El modelo se presenta como un reemplazo directo ("drop-in") con paridad bit-exacta en tokenizer, vocabulario, tokens especiales (yes/no) y formas de los tensores. Los cambios se centran en la calibracion global de puntuaciones entre consultas, la estabilidad bajo cuantizacion 4-bit con group_size=64 y la robustez frente a ruido de formato y keyword stuffing fuera de tema. Se distribuye en formato safetensors y se evalua en tareas de reranking de MTEB (AskUbuntuDupQuestions) y BEIR (SciFact, NFCorpus, TREC-COVID).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), 36 capas, hidden_size 2560, FFN intermedio 9728, GQA con 32 cabezas de query y 8 de KV, head_dim 128 |
| Parametros totales | 4.021.784.576 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16/FP16 (~8,0 GB), INT8 (~4,0 GB), 4-bit affine group quantization con group_size=64 (~2,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-Reranker-4B: un transformer decoder-only de 36 capas con hidden_size 2560, anchura intermedia de FFN de 9728 y atencion con grouped-query attention (32 cabezas de query, 8 de KV, head_dim 128). El reranking se realiza como un cross-encoder generativo: se construye un prompt con las secciones `<Instruct>`, `<Query>` y `<Document>` y se compara la probabilidad de los tokens "yes" y "no" en la salida para obtener la puntuacion de relevancia.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el ajuste mejora la calibracion entre consultas (Global AP), la estabilidad bajo cuantizacion 4-bit y la resistencia a ruido de formato y keyword stuffing, pero no detalla el procedimiento seguido. La evaluacion se realiza en condiciones emparejadas con el modelo base (transformers, bfloat16 y 4-bit affine group quantization con group_size=64) sobre el 100 % de los splits de test oficiales, con 28.410 pares consulta-documento en total.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder con puntuacion por probabilidad de los tokens "yes"/"no".
- Integracion en pipelines de recuperacion en dos etapas (retrieval + reranking) para RAG y busqueda.
- Prompt configurable mediante instrucciones (`<Instruct>`), lo que permite adaptar el criterio de relevancia a la tarea.
- Compatibilidad bit-exacta con el tokenizer, vocabulario y tokens especiales del modelo base.
- Estabilidad de ranking bajo cuantizacion 4-bit affine con group_size=64.
- Robustez frente a ruido de extraccion de PDF, cambios de espacios y puntuacion, y resistencia a keyword stuffing fuera de tema.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- RAG en produccion: reranking del top-k recuperado por un modelo de embeddings (por ejemplo, Axiomorph-Qwen3-Embedding-8B-v1) antes de pasar el contexto al generador, con la ventana de 32.768 tokens para documentos largos.
- Busqueda empresarial sobre documentacion interna: puntuacion de fragmentos extraidos de PDF con ruido de formato, aprovechando la robustez declarada frente a artefactos de extraccion.
- Busqueda legal o cientifica: reranking de pasajes de BEIR (SciFact, NFCorpus) donde la calibracion entre consultas (Global AP) importa para umbrales de relevancia.
- Despliegue en equipos con GPU de 8 GB o Mac con memoria unificada de 16 GB: uso en 4-bit (~2,2 GB de pesos) junto al indice local y un generador pequeno.
- Pipelines de QA sobre COVID-19 o literatura biomedica: reranking de candidatos TF-IDF top-50 como en la evaluacion TREC-COVID.
- Sustitucion directa del Qwen3-Reranker-4B en servicios existentes: misma latencia, tokenizer y formato de prompt, sin cambios de codigo (trust_remote_code=False).

## Benchmarks y rendimiento

Evaluacion emparejada en bfloat16 (28.410 pares, splits de test oficiales):

| Modelo (bfloat16) | AskUbuntu (nDCG@10 / MAP) | SciFact (nDCG@10 / GAP) | NFCorpus (nDCG@10 / GAP) | TREC-COVID (nDCG@10 / GAP) | Media nDCG@10 / Global AP |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Reranker-4B (base) | 75,92 / 70,25 | 73,98 / 67,52 | 34,39 / 53,61 | 63,21 / 86,55 | 61,88 / 66,48 |
| Axiomorph-Qwen3-Reranker-4B-v1 | 76,58 / 70,68 | 74,55 / 69,48 | 34,40 / 53,73 | 61,55 / 85,72 | 61,77 / 67,01 (+0,53) |

Evaluacion emparejada en 4-bit affine group quantization (group_size=64):

| Modelo (4-bit affine g64) | AskUbuntu (nDCG@10 / MAP) | SciFact (nDCG@10 / GAP) | NFCorpus (nDCG@10 / GAP) | TREC-COVID (nDCG@10 / GAP) | Media nDCG@10 / Global AP |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Reranker-4B (base) | 74,74 / 69,27 | 74,05 / 67,21 | 34,49 / 54,68 | 61,47 / 84,62 | 61,19 / 65,83 |
| Axiomorph-Qwen3-Reranker-4B-v1 | 75,00 / 69,37 | 73,86 / 68,03 | 34,68 / 54,25 | 61,29 / 84,53 | 61,21 (+0,02) / 66,23 (+0,40) |

Mejoras destacadas declaradas por el autor: +1,96 puntos de Global AP en SciFact (bfloat16) y +0,66 puntos de nDCG@10 en AskUbuntuDupQuestions. En TREC-COVID el modelo base obtiene mejor nDCG@10 en ambas precisiones.

## Requisitos de hardware

- VRAM estimada (cifras del autor, no verificadas en hardware): ~8,0 GB en BF16/FP16, ~4,0 GB en INT8, ~2,2 GB en 4-bit con group_size=64.
- GPU recomendadas: 12-16 GB o mas para BF16 (workstation o datacenter); 8 GB para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizacion 4-bit; en BF16 requiere 12-16 GB.
- Sistemas con memoria unificada de 16 GB (por ejemplo, Apple Silicon Mac Mini con MLX en 4-bit) pueden alojar el modelo junto al indice y un generador.
- Opciones de despliegue: transformers >= 4.51.0 (trust_remote_code=False); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Optimizacion de memoria: pasar logits_to_keep=1 evita materializar los logits de vocabulario de toda la secuencia y reduce el pico de VRAM.
- Latencia y throughput: el autor afirma latencia de inferencia identica al modelo base; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (media nDCG@10 bfloat16) | Disponibilidad |
|---|---:|---:|---|---:|---|
| Axiomorph-Qwen3-Reranker-4B-v1 | 4,02 B | 32.768 | Apache 2.0 | 61,77 | Hugging Face |
| Qwen/Qwen3-Reranker-4B | 4,02 B | 32.768 | Apache 2.0 | 61,88 | Hugging Face |
| Axiomorph-Qwen3-Reranker-0.6B-v1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (indicado por el autor) |
| Axiomorph-Qwen3-Embedding-8B-v1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (indicado por el autor) |

El modelo base es la referencia directa: mismo tamano, contexto y licencia. El modelo de embedding de 8B del mismo autor se propone como primera etapa de recuperacion, no como alternativa de reranking. No se dispone de datos de otros rerankers de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos ni sobre los datos de entrenamiento, por lo que no se pueden evaluar riesgos de sesgo.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero las puntuaciones de relevancia son probabilidades de "yes"/"no" y pueden ser poco fiables fuera de la distribucion de entrenamiento.
- Idiomas soportados no documentados; las evaluaciones se limitan a ingles (MTEB(eng, v2) y BEIR).
- En TREC-COVID el modelo obtiene peor nDCG@10 que el base (61,55 frente a 63,21 en bfloat16; 61,29 frente a 61,47 en 4-bit), por lo que la mejora no es uniforme entre dominios.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales ni obligaciones de atribucion mas alla de la licencia.
- Las cifras de hardware son estimaciones arquitectonicas del autor, no mediciones en hardware real.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; el modelo es reciente y carece de validacion independiente.
- Requiere transformers >= 4.51.0 para cargar el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Embedding complementario: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1
- Reranker compacto: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-0.6B-v1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
