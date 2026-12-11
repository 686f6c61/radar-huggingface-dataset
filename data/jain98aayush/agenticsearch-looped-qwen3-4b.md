# jain98aayush/AgenticSearch-Looped-Qwen3-4B

## Resumen

AgenticSearch-Looped-Qwen3-4B es un adaptador LoRA de rango 32 (alpha=64) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por Aayush Jain en el marco de su proyecto de investigacion AgenticSearch. El adaptador convierte el transformer estandar de Qwen3-4B en un transformer recurrente ("looped transformer"): las 36 capas fisicas se particionan en un preludio de 8 capas, un nucleo compartido de 20 capas con pesos atados y una coda de 8 capas, de modo que el nucleo puede ejecutarse multiples veces para aumentar la profundidad efectiva sin incrementar el numero de parametros.

El modelo esta especializado en recuperacion agentica de pasajes (passage retrieval) multi-salto: dado un corpus indexado con BM25, el modelo genera consultas de busqueda iterativas y selecciona pasajes relevantes para responder preguntas que requieren razonamiento sobre multiples documentos. El checkpoint publicado corresponde al mejor resultado del "Experimento 2" del autor y se entrena con GRPO (Group Relative Policy Optimization) para optimizar directamente metricas de recuperacion como Recall@10 y nDCG@10.

La innovacion principal es un mecanismo de compuerta ligero denominado LoopGate (1,98M parametros en float32, un 0,05% del backbone) que controla la mezcla de contexto de entrada y la combinacion residual de salida entre pasadas sucesivas del nucleo recurrente. El modelo esta pensado para servir en vLLM con bancos de KV-cache virtuales aislados por pasada (36, 56 o 76 slots), y su profundidad efectiva optima es de 2 pasadas (56 capas equivalentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped) sobre Qwen3-4B-Instruct-2507; preludio 8L + nucleo compartido 20L + coda 8L; adaptador LoRA r=32, alpha=64; compuerta LoopGate (5.120 → 128 → 2.560, RMSNorm + SiLU + sigmoid) |
| Parametros totales | No disponible (adaptador LoRA de 264,3 MB; LoopGate de 1.981.696 parametros; backbone Qwen3-4B de referencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del backbone y del runtime) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y loop_gate.safetensors), mas adapter_config.json, loop_config.json y ficheros de tokenizer |

## Arquitectura y entrenamiento

El backbone es Qwen3-4B-Instruct-2507, con 36 capas de decoder fisicas y hidden_size de 2.560. El adaptador reorganiza el flujo en tres tramos: preludio (capas 00-07), nucleo compartido con pesos atados (capas 08-27, 20 capas) y coda (capas 28-35). El nucleo se ejecuta 1, 2 o 3 veces, dando profundidades efectivas de 36, 56 o 76 capas; la configuracion entrenada y optima es 2 pasadas (56 capas). El adaptador LoRA es un unico conjunto de pesos de rango 32 compartido entre todas las pasadas del nucleo recurrente.

El entrenamiento emplea GRPO sobre tareas de recuperacion agentica multi-salto, evaluado sobre MuSiQue-Ans v1.0 (2.061 preguntas retenidas, indice BM25 Lucene sobre 101.962 parrafos) y 2WikiMultiHopQA fuera de distribucion (123 preguntas sobre 21M pasajes de Wikipedia). La compuerta LoopGate se mantiene en float32 con sesgo de inicializacion de salida de -1,5 y sesgo de entrada de 0,0, y modula la mezcla de contexto y el blending residual a partir de la segunda pasada. El serving en vLLM usa bancos de KV-cache virtuales aislados por pasada (36/56/76 slots) con paridad codigo a codigo de 95/95 tokens frente a PyTorch y 5/5 en paridad de prefix-cache multi-turno.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso orientado a recuperacion de informacion.
- Recuperacion agentica de pasajes: genera consultas BM25 iterativas y selecciona pasajes relevantes para preguntas multi-salto.
- Razonamiento sobre multiples documentos y cadenas de evidencia (hasta 4 saltos en las evaluaciones).
- Control de profundidad efectiva en tiempo de inferencia: 1, 2 o 3 pasadas del nucleo recurrente sobre los mismos pesos.
- Soporte de prefix-cache multi-turno en vLLM con bancos de KV virtuales por pasada.
- Capacidad de razonamiento heredada del modelo base Qwen3-4B-Instruct-2507 (matematicas, codigo y conocimiento general), aunque el adaptador esta especializado en retrieval.
- Soporte de tool calling y function calling: no documentado de forma explicita en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Busqueda documental multi-salto en corpus empresariales: el modelo encadena consultas BM25 sobre un indice de parrafos y compone evidencia de varios documentos para responder preguntas complejas, aprovechando su entrenamiento especifico en MuSiQue y 2WikiMultiHopQA.
- Asistentes de investigacion bibliografica: dado un corpus de articulos indexado, el modelo formula consultas sucesivas y extrae los pasajes que sustentan una respuesta con trazabilidad de fuentes (IDs de pasaje).
- QA sobre bases de conocimiento internas: integrado en un pipeline RAG con indice Lucene o similar, sustituye al recuperador denso por un agente que decide que consultar en cada paso, reduciendo la dependencia de embeddings precalculados.
- Verificacion de hechos con evidencia multiple: el modelo puede recuperar y contrastar pasajes de varias fuentes para tareas de fact-checking, con la ventaja de que la profundidad efectiva de 2 pasadas mejora el recall en cadenas de 4 saltos (49,03% R@10 frente a 46,78% del base).
- Serving de bajo coste en produccion: al ser un adaptador LoRA sobre un backbone de 4B, se puede desplegar en vLLM con cuantizacion del backbone y mantener el adaptador en precision nativa, con latencia y VRAM muy inferiores a modelos de 30B o mas para tareas de retrieval.
- Experimentacion academica en arquitecturas recurrentes: sirve como referencia reproducible para estudiar transformers looped con compuertas de mezcla, ya que publica los pesos de la compuerta en float32, la configuracion y los resultados de ablacion (1x, 2x, 3x) con intervalos de confianza bootstrap.
- Evaluacion de agentes de busqueda en entornos controlados: util para comparar estrategias de RL (GRPO) frente a controles no looped, dado que el autor publica el checkpoint de control emparejado.

## Benchmarks y rendimiento

Resultados sobre 2.061 preguntas retenidas de MuSiQue-Ans v1.0 (BM25 Lucene, 101.962 parrafos) y 123 preguntas OOD de 2WikiMultiHopQA (21M pasajes), con intervalos bootstrap de 10.000 remuestreos (semilla 20261130):

| Brazo | MuSiQue R@10 | MuSiQue nDCG@10 | Cobertura completa | Tokens medios | 4-Hop R@10 | 2Wiki nDCG@10 | 2Wiki EM |
|---|---:|---:|---:|---:|---:|---:|---:|
| Arm 1 · Base R2b (1x) | 67,31% | 64,76% | 38,82% | 65.157 | 46,78% | 72,14% | 26,83% |
| Arm 2 · Control no looped (1x) | 69,99% | 66,42% | 42,75% | 66.076 | 48,44% | 72,60% | 29,27% |
| Arm 3 · Looped (1x, loop off) | 70,23% | 66,23% | 41,24% | 69.953 | 47,69% | 73,13% | 26,83% |
| Arm 3 · Looped (2x) ★ | 71,24% | 67,30% | 43,62% | 64.244 | 49,03% | 74,74% | 32,52% |
| Arm 3 · Looped (3x, zero-shot) | 70,20% | 66,65% | 42,79% | 63.859 | 50,30% | 73,92% | 33,33% |

Ganancias de Arm 3 (2x) frente a Arm 1 Base R2b: +3,93 puntos de Recall@10 (IC [+2,98, +4,88]) y +2,54 de nDCG@10 (IC [+1,81, +3,26]). Frente al control RL no looped emparejado (Arm 2): +1,25 de Recall@10 (IC [+0,39, +2,11]). Frente a su propia ablacion 1x: +1,01 de Recall@10 (IC [+0,15, +1,87]) generando 5.708 tokens menos por episodio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, el backbone Qwen3-4B-Instruct-2507 en fp16 requiere aproximadamente 8 GB solo para pesos, mas KV-cache; el adaptador LoRA (264,3 MB) y la compuerta (7,93 MB) anaden una sobrecarga minima.
- GPU recomendadas: no documentadas por el autor. Por tamano del backbone, una RTX 4090 (24 GB) o A100/H100 son suficientes para servir el modelo en fp16; GPUs de 16 GB pueden requerir cuantizacion del backbone.
- Cabe en GPU de consumo: si, en GPUs con al menos 12-16 GB de VRAM dependiendo de la cuantizacion del backbone y de la longitud de contexto; no confirmado explicitamente por el autor.
- Opciones de despliegue: vLLM con soporte de bancos de KV-cache virtuales por pasada (36/56/76 slots) es el runtime documentado; el autor publica implementacion PyTorch y vLLM en el repositorio de GitHub. Otros runtimes (llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor reporta que la configuracion 2x genera 5.708 tokens menos por episodio que la 1x, lo que reduce coste de inferencia, pero no se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgenticSearch-Looped-Qwen3-4B | Adaptador LoRA sobre backbone de 4B | No disponible | Retrieval agentico multi-salto con transformer looped | Apache 2.0 | Hugging Face (adaptador) |
| AgenticSearch-Looped-Control-Qwen3-4B | Adaptador LoRA sobre backbone de 4B | No disponible | Control RL no looped del mismo experimento | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |

La comparativa con recuperadores densos tipo E5, BGE o ColBERT no esta disponible en la informacion proporcionada; el autor solo compara contra el modelo base y su control emparejado.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado para recuperacion agentica de pasajes en ingles sobre indices BM25; su rendimiento en generacion general, codigo o matematicas puede degradarse respecto al modelo base.
- Solo ingles: la model card declara unicamente el idioma en; no hay evidencia de rendimiento multilingue.
- Dependencia del indice y del retriever: los resultados de benchmarks asumen un indice BM25 Lucene concreto (101.962 parrafos en MuSiQue, 21M pasajes en 2Wiki); el rendimiento en otros corpus o retrievers no esta validado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir pasajes o IDs de evidencia inexistentes; en produccion conviene validar los IDs devueltos contra el indice.
- Complejidad de serving: requiere el runtime especifico con bancos de KV-cache virtuales por pasada; no es compatible directamente con runtimes estandar sin la implementacion del autor.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre Qwen3-4B-Instruct-2507, se deben respetar tambien los terminos del modelo base.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; el checkpoint es un resultado de investigacion, no un modelo validado en produccion a gran escala.
- La compuerta LoopGate se publica en float32; convertirla a precision reducida puede alterar el comportamiento de mezcla y romper la paridad con PyTorch reportada por el autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jain98aayush/AgenticSearch-Looped-Qwen3-4B
- Articulo interactivo (Experimento 2): https://huggingface.co/spaces/jain98aayush/AgenticSearch-Looped
- Vision general de la serie: https://huggingface.co/spaces/jain98aayush/AgenticSearch-Overview
- Articulo 01 (Swarm RL): https://huggingface.co/spaces/jain98aayush/AgenticSearch-Research
- Checkpoint de control emparejado: https://huggingface.co/jain98aayush/AgenticSearch-Looped-Control-Qwen3-4B
- Codigo fuente (PyTorch y vLLM): https://github.com/Aayush-Jain/AgenticSearch
- Implementacion del modulo looped: https://github.com/Aayush-Jain/AgenticSearch/tree/main/training/src/sid_train/looped
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
