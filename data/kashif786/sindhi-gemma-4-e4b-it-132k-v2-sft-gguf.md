# Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft-GGUF

## Resumen

Sindhi-Gemma-4-E4B-it-132k-v2-sft-GGUF es la distribucion oficial en formato GGUF del modelo Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft, un modelo de lenguaje de 5.738.630.442 parametros (5,74B) especializado en sindhi, una lengua indoaria de bajos recursos escrita en alfabeto perso-arabe de 52 letras. Lo desarrolla el autor independiente Kashif786 y parte de la familia Gemma 4, adaptada mediante entrenamiento continuado y ajuste supervisado sobre corpus propios en sindhi.

El modelo resuelve un problema concreto: la mayoria de los LLM genericos producen texto en sindhi con contaminacion ortografica (mezcla de caracteres arabes, urdu y sindhi, uso incorrecto de formas contextuales). Esta version declara una pureza ortografica de 100/100 (0 fugas) sobre el benchmark de 52 letras perso-arabes, y esta optimizada para tareas de RAG y QA factual en sindhi con decodificacion determinista.

Los pesos se ofrecen cuantizados en Q8_0, Q5_K_M y Q4_K_M para llama.cpp, Ollama y LM Studio, lo que permite ejecucion en GPU de consumo desde 6 GB de VRAM. La licencia es Gemma, con los terminos de uso de Google asociados. El contexto de entrenamiento declarado es de 132k (vocabulario de 132k tokens, segun la nomenclatura del autor), y el modelo es solo texto, con soporte de sindhi, ingles y urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, adaptacion E4B) |
| Parametros totales | 5.738.630.442 (5,74B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible de forma explicita; los ejemplos de despliegue usan `-c 8192` y `-c 4096` |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | sd (sindhi), en (ingles), ur (urdu) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamano del repo | 14,3 GB |
| Vocabulario | 132k tokens (segun nomenclatura del autor) |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 4 en variante E4B, con 5,74B parametros y un vocabulario ampliado a 132k tokens para cubrir el alfabeto perso-arabe sindhi de 52 letras y reducir la fragmentacion de tokens en esta lengua. El autor no detalla en la informacion disponible la composicion exacta de capas, el numero de cabezas de atencion ni si emplea atencion lineal o decodificacion especulativa.

El entrenamiento combina un preentrenamiento continuado (CPT) sobre corpus sindhi propios (sindhi-gemma4-nextgen-cpt-corpus, Sindhi-Wikipedia-Clean-CPT-2026) y un ajuste supervisado (SFT) sobre sindhi-gemma4-nextgen-sft-v3, complementado con datasets de RAG multichunk, QA multitarera, resumen abstractivo y benchmarks de instruccion y pureza ortografica. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es la optimizacion explicita de la pureza ortografica perso-arabe (100/100, 0 fugas) y la preservacion de esa pureza tras la cuantizacion a Q5_K_M.

## Capacidades

- Generacion de texto en sindhi con ortografia perso-arabe de 52 letras y pureza declarada de 100/100 (0 fugas).
- Respuesta a preguntas factuales y QA sobre contexto recuperado (RAG), con rendimiento declarado de 97,78% (44/45) en MultiChunk-Edge-RAG-45 y F1 de 69,81% en MultiTask-RAG-QA-80.
- Resumen abstractivo en sindhi (dataset Sindhi-Abstractive-Summarization-100).
- Capacidades multilingues limitadas a sindhi, ingles y urdu.
- Conversacion multi-turno mediante plantilla de chat (pipeline text-generation, tag conversational).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.
- No se declara soporte explicito de etiquetas think.

## Casos de uso

- Atencion al cliente en sindhi: el modelo puede gestionar conversaciones multi-turno en sindhi con un system prompt que fuerce la ortografia de 52 letras, desplegado con llama-server y API compatible con OpenAI para integrarse en un frontend web.
- RAG documental sobre Wikipedia en sindhi: con temperatura 0.0 y top_p 0.95, el modelo responde preguntas factuales sobre pasajes recuperados, aprovechando su entrenamiento especifico en MultiChunk-Edge-RAG y su alta puntuacion en QA con contexto.
- Resumen automatico de articulos y documentos sindhi: el modelo se entreno sobre un dataset de resumen abstractivo, por lo que puede condensar textos largos en sindhi para boletines o archivos digitales.
- Educacion y traduccion asistida sindhi-ingles: util para generar material didactico o borradores de traduccion en entornos con pocos recursos linguisticos, con revision humana obligatoria.
- Despliegue en portatiles y equipos sin GPU dedicada: la cuantizacion Q4_K_M (3,61 GiB) permite inferencia en CPU con 6-8 GB de RAM unificada, adecuada para prototipos y demos locales con Ollama o LM Studio.
- Procesamiento por lotes de corpus sindhi: con Q8_0 en GPU de 8 GB o superior se puede ejecutar a 57,7 palabras/s (98 tok/s) en L40S para tareas de normalizacion ortografica y limpieza de texto.
- Investigacion en NLP de bajos recursos: el modelo sirve como linea base para experimentos de pureza ortografica, QA y resumen en sindhi, con pesos abiertos y cuantizaciones reproducibles.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Q5_K_M | Q8_0 | Q4_K_M |
|---|---|---|---|
| Pureza ortografica (52 letras) | 100/100 (0 fugas) | no disponible | no disponible |
| MultiChunk-Edge-RAG-45 | 97,78% (44/45) | no disponible | no disponible |
| MultiTask-RAG-QA-80 (F1) | 69,81% | no disponible | no disponible |
| Velocidad en L40S | 72,6 palabras/s (124 tok/s) | 57,7 palabras/s (98 tok/s) | 79,7 palabras/s (134 tok/s) |
| Eficiencia energetica | 2,77 J/palabra | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. El autor afirma que Q5_K_M iguala o supera al modelo BF16 completo en las tareas RAG principales con un 2,68x menos de tamano en disco.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 4,37 GB; Q5_K_M 4,76 GB; Q8_0 6,15 GB (pico en GPU).
- RAM minima en CPU o Apple Silicon: 6-8 GB para Q4_K_M; 8 GB para Q5_K_M y Q8_0.
- GPU recomendadas: L40S (datos de velocidad del autor), A100 y H100 para mayor throughput; RTX 4090 y RTX 3090 para Q8_0 con holgura.
- Cabe en GPU de consumo: si, desde 6 GB de VRAM con Q4_K_M y desde 8 GB con Q5_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (incluida ejecucion directa desde Hugging Face con `ollama run hf.co/...`), LM Studio, Jan y llama-cpp-python. No se menciona soporte de vLLM ni TGI para este repo GGUF.
- Latencia y throughput: 72,6 palabras/s (124 tok/s) en L40S con Q5_K_M; 57,7 palabras/s (98 tok/s) con Q8_0; 79,7 palabras/s (134 tok/s) con Q4_K_M. No se aportan datos de latencia por peticion.
- Contexto de despliegue recomendado: `-c 8192` en llama-server y `-c 4096` en llama-cli segun los ejemplos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sindhi-Gemma-4-E4B-it-132k-v2-sft-GGUF | 5,74B | no disponible (ejemplos a 8k) | sd, en, ur | Gemma | GGUF | Especializado en sindhi, pureza ortografica 100/100 declarada |
| Gemma 4 E4B base (familia) | ~5,7B (variante E4B) | no disponible | multilingue | Gemma | safetensors, GGUF | Modelo generalista; menor pureza ortografica en sindhi segun el autor |
| Modelos multilingues genericos de ~7B (p. ej. Qwen, Llama) | ~7B | variable | multilingue | variable | safetensors, GGUF | Cobertura sindhi limitada y sin optimizacion ortografica especifica |

No se dispone de datos comparativos verificados de benchmarks frente a alternativas en la informacion proporcionada. La comparativa se limita a categoria, tamano y licencia.

## Limitaciones y advertencias

- Modelo solo texto: no soporta vision, audio ni modalidades adicionales.
- Cobertura linguistica restringida a sindhi, ingles y urdu; el rendimiento fuera de estos idiomas no esta documentado.
- Riesgo de alucinacion en QA factual pese a la alta pureza ortografica; el F1 de 69,81% en MultiTask-RAG-QA-80 indica margen de error apreciable en respuestas multitarera.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente; no hay resultados de MMLU, HumanEval ni GSM8K.
- La licencia Gemma impone restricciones y obligaciones de uso comercial definidas por Google; es necesario revisar los terminos antes de un despliegue en produccion.
- El contexto maximo real no se declara de forma explicita; los ejemplos usan 4k-8k, por lo que no debe asumirse una ventana de 132k (ese valor corresponde al vocabulario en la nomenclatura del autor).
- No se declara soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos.
- La cuantizacion puede degradar tareas distintas de las evaluadas (RAG y pureza ortografica); Q4_K_M no tiene datos de pureza publicados.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre corpus sindhi propios, puede heredar sesgos de esas fuentes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft-GGUF
- Modelo base (safetensors): https://huggingface.co/Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft
- Dataset CPT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-cpt-corpus
- Dataset SFT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-sft-v3
- Dataset Wikipedia CPT: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-Clean-CPT-2026
- Dataset RAG multichunk: https://huggingface.co/datasets/Kashif786/Sindhi-MultiChunk-Edge-RAG-45
- Dataset QA multitarera: https://huggingface.co/datasets/Kashif786/Sindhi-MultiTask-RAG-QA-80
- Benchmark RAG Wikipedia: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-RAG-Benchmark-100
- Benchmark de instruccion y pureza: https://huggingface.co/datasets/Kashif786/Sindhi-Instruct-And-Purity-Bench-200
- Dataset de resumen abstractivo: https://huggingface.co/datasets/Kashif786/Sindhi-Abstractive-Summarization-100
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
