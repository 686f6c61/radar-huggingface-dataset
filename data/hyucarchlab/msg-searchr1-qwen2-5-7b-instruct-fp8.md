# HYUCarchLab/MSG-SearchR1-Qwen2.5-7B-Instruct-FP8

## Resumen

MSG-SearchR1-Qwen2.5-7B-Instruct-FP8 es un checkpoint derivado de Search-R1, un modelo de la familia Qwen2.5-7B-Instruct afinado para busqueda y razonamiento multi-paso (RAG con tool calling). Lo publica el usuario HYUCarchLab como parte de los experimentos MSG (Multi-Step Generation o similar, el autor no lo explicita) y su valor diferencial es que el autor lo ha destilado y exportado en formato FP8 W8A8 mediante compressed-tensors, reduciendo el peso del repositorio a 8,7 GB frente a los aproximadamente 15 GB de un checkpoint BF16 equivalente.

El modelo base es PeterJinGo/SearchR1-nq_hotpotqa_train-qwen2.5-7b-it-em-ppo, un afinado de Qwen2.5-7B-Instruct entrenado con PPO sobre los conjuntos NQ y HotpotQA para aprender a intercalar llamadas a un motor de busqueda con generacion de respuestas. La arquitectura subyacente es un transformer decoder-only denso de 7.615.616.512 parametros (segun safetensors), con la ventana de contexto de 32.768 tokens que Qwen2.5-7B-Instruct soporta de serie.

Es relevante ahora porque combina tres piezas muy demandadas en produccion: un modelo de razonamiento con busqueda integrada, un formato de pesos cuantizado en FP8 listo para servir con vLLM o TGI en GPUs con soporte de tensor cores FP8 (H100, L40S, Ada Lovelace), y una licencia Apache 2.0 que permite uso comercial. La contrapartida es que la documentacion es minima, el modelo tiene traccion practicamente nula (27 descargas, 0 likes) y no se publican resultados de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | FP8 W8A8 (compressed-tensors); el modelo base admite cuantizaciones adicionales tipo GGUF/AWQ/GPTQ no publicadas en este repo |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta oficialmente ingles y chino, con cobertura parcial de otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 W8A8, compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Qwen2.5-7B-Instruct: transformer decoder-only denso con atencion de causal estandar, RoPE, GQA (grouped-query attention) y SwiGLU en las capas feed-forward. Sobre esa base, el modelo original de PeterJinGo aplica un ciclo de reinforcement learning con PPO sobre tareas de question answering con busqueda (NQ y HotpotQA), donde el modelo aprende a emitir llamadas a un retriever, incorporar los documentos devueltos y razonar sobre ellos antes de responder. El nombre del checkpoint (em-ppo) sugiere un reward basado en exact match.

El autor de este repositorio ha aplicado una destilacion adicional (no especifica de que profesor ni con que datos) y ha exportado los pesos en FP8 W8A8 con la libreria compressed-tensors. No se documentan ni el numero de tokens de entrenamiento, ni la composicion del dataset de destilacion, ni hiperparametros de RL, ni si hubo DPO o RLHF adicional tras el PPO original. La model card se limita a indicar que el checkpoint acompana a los experimentos MSG RAG del autor.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Qwen2.5-7B-Instruct.
- Razonamiento multi-paso con busqueda: el modelo esta entrenado para intercalar llamadas a un motor de busqueda externo con la generacion, en el estilo de Search-R1.
- Tool calling / function calling: el formato de busqueda de Search-R1 se apoya en etiquetas especiales de invocacion de herramienta; la model card no detalla el esquema exacto.
- Question answering sobre documentos recuperados (NQ, HotpotQA), incluyendo preguntas multi-hop.
- Capacidades multilingues: no confirmadas para este checkpoint; las del modelo base Qwen2.5 incluyen ingles y chino como idiomas principales.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- RAG con busqueda iterativa: el modelo puede emitir una consulta a un buscador, leer los resultados y decidir si necesita otra busqueda antes de responder, lo que encaja en pipelines de atencion al cliente sobre bases documentales cambiantes.
- Asistente de investigacion sobre noticias o documentacion tecnica: al estar afinado con NQ y HotpotQA, es adecuado para preguntas que requieren combinar dos o tres fuentes distintas (multi-hop).
- Servicio de inferencia de bajo coste en GPU con FP8: el formato W8A8 permite desplegarlo en H100 o L40S con vLLM o TGI aprovechando los tensor cores FP8, reduciendo el coste por token frente a un BF16 equivalente.
- Verificacion de hechos en pipelines editoriales: el modelo puede formular consultas de busqueda para contrastar afirmaciones y devolver la respuesta con el contexto recuperado.
- Prototipado de agentes de busqueda en investigacion academica: sirve como baseline reproducible de Search-R1 en FP8 para comparar tecnicas de RL con retrieval.
- Generacion de respuestas sobre bases de conocimiento internas: integrado con un retriever corporativo (Elasticsearch, OpenSearch), el modelo puede responder preguntas de soporte interno citando los documentos recuperados.
- Evaluacion de tecnicas de cuantizacion: al ser un checkpoint FP8 de un modelo de razonamiento con tool use, es util para medir la degradacion de la precision en tareas de busqueda multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP8 W8A8: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para secuencias cortas y bastante mas con contextos largos.
- En BF16 (modelo base): unos 15,3 GB de pesos, lo que exige 18-20 GB de VRAM para inferencia comoda.
- GPU recomendadas para FP8: H100, L40S, L4 y cualquier Ada Lovelace o Hopper con soporte de FP8 en tensor cores (RTX 4090 incluida).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con FP8 o en RTX 3090/4080 (16 GB) con cuantizaciones de 4-8 bits del modelo base; en GPUs sin soporte nativo de FP8 el checkpoint se de-cuantiza a BF16 en tiempo de carga.
- Opciones de despliegue: vLLM y TGI soportan compressed-tensors FP8; llama.cpp y Ollama requeririan una conversion a GGUF que no se distribuye en este repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSG-SearchR1-Qwen2.5-7B-Instruct-FP8 | 7,6 B | 32.768 (heredado) | RAG con busqueda + FP8 | Apache 2.0 | Hugging Face, 27 descargas |
| PeterJinGo/SearchR1-nq_hotpotqa_train-qwen2.5-7b-it-em-ppo | 7,6 B | 32.768 | RAG con busqueda (PPO) | Apache 2.0 | Hugging Face, modelo base |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Instruct generalista | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Search-R1 (checkpoints oficiales, varios tamanos) | 3 B a 7 B | 32.768 | RAG con busqueda (RL) | Apache 2.0 | Hugging Face y GitHub |

## Limitaciones y advertencias

- Documentacion minima: la model card no describe el proceso de destilacion, los datos usados ni el esquema exacto de tool calling, lo que dificulta reproducir el entrenamiento.
- Traccion practicamente nula: 27 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el checkpoint.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido aunque tenga documentos recuperados delante; el entrenamiento con reward de exact match no elimina este comportamiento.
- Dependencia del retriever: el rendimiento en produccion depende criticamente de la calidad del motor de busqueda con el que se empareje; el modelo no incluye el retriever.
- Idiomas no confirmados: no se documenta que idiomas mantiene tras la destilacion; el modelo base esta optimizado para ingles y chino, por lo que el rendimiento en castellano es incierto.
- FP8 y precision: la cuantizacion W8A8 puede degradar tareas sensibles a la precision numerica (matematicas, razonamiento multi-hop); no se han publicado evaluaciones comparativas frente al modelo base en BF16.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia upstream para los terminos completos; conviene revisar el fichero LICENSE del repositorio antes de desplegar.
- Fecha de creacion futura (2026-12-01) en los metadatos de Hugging Face, lo que sugiere un repositorio reciente o con metadatos inconsistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HYUCarchLab/MSG-SearchR1-Qwen2.5-7B-Instruct-FP8
- Modelo base: https://huggingface.co/PeterJinGo/SearchR1-nq_hotpotqa_train-qwen2.5-7b-it-em-ppo
- Repositorio Search-R1 (GitHub): https://github.com/PeterGriffinJin/Search-R1
- Paper Search-R1: https://arxiv.org/abs/2503.09516
- Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
