# Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft-GGUF

## Resumen

Sindhi-Gemma-4-E2B-it-132k-v2-sft-GGUF es la distribucion cuantizada oficial en formato GGUF del modelo `Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft`, un modelo de lenguaje de 3.268.959.779 parametros (3,27B) especializado en sindhi, una lengua indoaria de bajos recursos escrita en alfabeto perso-arabe de 52 letras. Lo desarrolla el autor independiente Kashif786 y deriva de la familia Gemma 4, concretamente de la variante E2B, sobre la que se ha aplicado un proceso de continuacion de preentrenamiento y ajuste supervisado orientado al dominio sindhi.

El modelo resuelve el problema de la escasez de LLM funcionales en sindhi: los modelos multilingues generalistas rara vez mantienen una ortografia perso-arabe correcta ni un rendimiento aceptable en tareas de comprension, generacion y recuperacion aumentada (RAG) en esta lengua. La propuesta es un modelo de texto, ultracompacto, con un vocabulario de 132.000 tokens adaptado al sindhi, pensado para ejecutarse en portatiles, GPUs de 4 GB, Macs con Apple Silicon y equipos solo-CPU.

Esta publicacion aporta los checkpoints GGUF oficiales (Q8_0, Q5_K_M y Q4_K_M) listos para llama.cpp, Ollama, LM Studio y llama-cpp-python, con un checkpoint recomendado Q5_K_M de 2,32 GiB que, segun la model card, alcanza 111,5 palabras sindhi por segundo (190,8 tok/s) en una GPU L40S manteniendo una pureza ortografica de 100/100 sin fugas de caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 4 E2B (detalles internos no disponibles) |
| Parametros totales | 3.268.959.779 (3,27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 132k de vocabulario; ventana de contexto no especificada de forma explicita (los ejemplos de despliegue usan `-c 8192` y `n_ctx=8192`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | sindhi (sd), ingles (en), urdu (ur) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |
| Tamano del repo | 8,3 GB |
| Pipeline | text-generation |
| Modalidad | solo texto |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 4, en su variante E2B, con 3,27B parametros y un vocabulario ampliado a 132.000 tokens para cubrir de forma eficiente el sindhi en escritura perso-arabe. Sobre esa base se aplico un proceso de continuacion de preentrenamiento (CPT) con corpus sindhi y un ajuste supervisado (SFT) posterior, segun se deduce de los datasets declarados: `sindhi-gemma4-nextgen-cpt-corpus`, `sindhi-gemma4-nextgen-sft-v3`, `Sindhi-Wikipedia-Clean-CPT-2026`, ademas de conjuntos orientados a RAG, QA multitarea, resumen abstractivo y evaluacion de instrucciones y pureza ortografica.

La innovacion tecnica mas destacada que reporta la model card es la pureza ortografica perso-arabe: el modelo mantiene 100/100 en la metrica de pureza de 52 letras con 0 fugas, es decir, no introduce caracteres de otros alfabetos ni formas incorrectas en la salida sindhi. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La distribucion GGUF anade cuantizaciones K-quant de llama.cpp optimizadas para inferencia en el borde (edge-llm).

## Capacidades

- Generacion de texto y conversacion multi-turno en sindhi, con soporte de system prompt en sindhi para forzar respuestas en ortografia pura de 52 letras.
- Comprension y generacion en ingles y urdu, segun los idiomas declarados.
- Respuesta a preguntas factuales y de conocimiento enciclopedico (evaluado con SIB-200 y benchmarks de Wikipedia).
- RAG (retrieval-augmented generation): los datasets MultiChunk-Edge-RAG y MultiTask-RAG-QA indican entrenamiento especifico para responder sobre contexto recuperado.
- Resumen abstractivo (dataset Sindhi-Abstractive-Summarization-100).
- Reconocimiento de entidades nombradas (SiNER), con F1 reportado de 56,70 y 80,62 en la variante @Matched.
- Etiquetado gramatical (POS) segun las recomendaciones de decodificacion de la model card.
- Escritura creativa y redaccion abierta con temperatura recomendada de 0,3.
- Soporte de API compatible con OpenAI mediante `llama-server`, lo que permite integrarlo en pipelines existentes.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Atencion al cliente en sindhi: el modelo puede gestionar conversaciones multi-turno con un system prompt en sindhi y decodificacion a temperatura 0 para respuestas factuales, desplegado en un servidor `llama-server` con API compatible con OpenAI sobre una GPU de 4 GB.
- RAG sobre Wikipedia en sindhi: dado que fue entrenado con corpus RAG multitarea y multichunk, es adecuado para responder preguntas cerradas sobre pasajes recuperados, con F1 de 59,65 en WikiRAG y 66,74 en MultiTask-RAG-QA.
- Resumen de documentos en sindhi: el dataset de resumen abstractivo y la recomendacion de temperatura 0,3 para escritura lo hacen util para condensar articulos, actas o noticias en sindhi.
- Extraccion de entidades en textos sindhi: con F1 de 56,70 en SiNER, sirve como componente de NER en pipelines de analisis documental o indexacion.
- Despliegue en el borde y dispositivos sin GPU: el checkpoint Q4_K_M (2,14 GiB) cabe en 4 GB de RAM unificada, lo que permite ejecutarlo en portatiles modestos, Raspberry Pi de gama alta o moviles mediante Ollama o llama.cpp con `-ngl 0`.
- Prototipado e investigacion en NLP de bajos recursos: al ser un modelo pequeno con licencia Gemma y pesos GGUF, es adecuado para experimentar con tecnicas de adaptacion al dominio, evaluacion ortografica y comparacion de cuantizaciones sin grandes presupuestos de computo.
- Asistente educativo local en sindhi: un modelo de 2,3 GiB que corre en CPU permite ofrecer tutoria o respuesta a preguntas en escuelas con hardware limitado, manteniendo la ortografia correcta.
- Traduccion y normalizacion linguistica sd-en-ur: los tres idiomas declarados permiten tareas de transliteracion, normalizacion ortografica y traduccion asistida de bajo volumen.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint Q5_K_M (comparados con el padre BF16 cuando se indica):

| Benchmark | Metrica | Q5_K_M | Padre BF16 |
|---|---|---|---|
| WikiRAG | F1 | 59,65% | igual o inferior |
| MultiTask-RAG-QA | F1 | 66,74% | igual o inferior |
| SIB-200 | exactitud | 80,88% | igual o inferior |
| SiNER | Entity F1 | 56,70% | igual o inferior |
| SiNER | Entity F1 @Matched | 80,62% | igual o inferior |
| Pureza ortografica perso-arabe | puntuacion | 100/100 (0 fugas) | 100/100 |

Rendimiento de inferencia en L40S segun la model card:

| Cuantizacion | Disco (GiB) | VRAM pico | Velocidad |
|---|---|---|---|
| Q8_0 | 3,25 | 3,10 GB | 95,0 palabras/s (162 tok/s) |
| Q5_K_M | 2,32 | 2,44 GB | 111,5 palabras/s (190,8 tok/s) |
| Q4_K_M | 2,14 | 2,26 GB | 107,1 palabras/s (184 tok/s) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,26 GB (Q4_K_M), 2,44 GB (Q5_K_M) y 3,10 GB (Q8_0) en GPU.
- RAM minima en CPU o Apple Silicon: 4 GB (Q4_K_M), 4-6 GB (Q5_K_M) y 6 GB o mas (Q8_0).
- GPUs recomendadas: cualquier GPU con 4 GB o mas de VRAM; los datos de velocidad se han medido en NVIDIA L40S. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y en Macs con Apple Silicon mediante Metal.
- Opciones de despliegue: Ollama (incluye `ollama run hf.co/...`), llama.cpp (`llama-server`, `llama-cli`), llama-cpp-python, LM Studio y Jan.
- Latencia y throughput: 111,5 palabras/s (190,8 tok/s) para Q5_K_M en L40S con 1,64 J por palabra; en CPU el rendimiento sera sustancialmente menor y no se reporta en la informacion disponible.
- El modelo base en BF16 requiere mas memoria que las cuantizaciones; para produccion en el borde se recomienda Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sindhi-Gemma-4-E2B-it-132k-v2-sft-GGUF (este) | 3,27B | ventana no especificada (ejemplos a 8192) | sd, en, ur | Gemma | GGUF | Especializado en sindhi, pureza ortografica 100/100, RAG y NER |
| Gemma 4 E2B base (familia) | ~2B-3B segun variante | no disponible | multilingue generalista | Gemma | safetensors, GGUF | Mayor cobertura de idiomas pero menor rendimiento especifico en sindhi |
| Modelos multilingues pequenos tipo Qwen o Llama de 3B | ~3B | 8k-32k tipico | decenas de idiomas | variable | safetensors, GGUF | Cobertura amplia pero sindhi marginal y sin garantia ortografica perso-arabe |

No se dispone de datos de benchmarks comparativos directos con otros modelos en la informacion proporcionada; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo de 3,27B parametros: la capacidad de razonamiento complejo, matematicas avanzadas y codigo es limitada en comparacion con modelos de mayor tamano; no se han publicado resultados en esos dominios.
- Riesgo de alucinacion en preguntas factuales fuera del corpus sindhi de entrenamiento; se recomienda temperatura 0 y RAG para QA factual.
- Cobertura linguistica restringida a sindhi, ingles y urdu; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- La ventana de contexto efectiva no se declara de forma explicita; los ejemplos de despliegue usan 8192 tokens, por lo que no debe asumirse un contexto mayor sin verificacion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de licencia de Google Gemma, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- El autor es un desarrollador independiente y el modelo tiene 0 likes y 756 descargas en el momento de la ficha; no hay evidencia de validacion externa independiente de los benchmarks reportados.
- No se declara soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos agenticos.
- La pureza ortografica de 100/100 se ha medido en el conjunto de evaluacion del autor; puede degradarse con prompts fuera de distribucion o temperaturas altas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft-GGUF
- Modelo base (BF16): https://huggingface.co/Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft
- Dataset CPT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-cpt-corpus
- Dataset SFT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-sft-v3
- Dataset Wikipedia CPT: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-Clean-CPT-2026
- Dataset RAG multichunk: https://huggingface.co/datasets/Kashif786/Sindhi-MultiChunk-Edge-RAG-45
- Dataset RAG QA multitarea: https://huggingface.co/datasets/Kashif786/Sindhi-MultiTask-RAG-QA-80
- Benchmark RAG Wikipedia: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-RAG-Benchmark-100
- Benchmark de instrucciones y pureza: https://huggingface.co/datasets/Kashif786/Sindhi-Instruct-And-Purity-Bench-200
- Dataset de resumen abstractivo: https://huggingface.co/datasets/Kashif786/Sindhi-Abstractive-Summarization-100
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
