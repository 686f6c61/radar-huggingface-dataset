# localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF

## Resumen

Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF es una cuantizacion GGUF de tipo IQ4_XS del modelo Qwen4-35B-A3B, un Mixture-of-Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). La publica el usuario localweights sobre el checkpoint oficial Qwen/Qwen4-35B-A3B, bajo licencia Apache 2.0. El objetivo de esta cuantizacion es doble: reducir el modelo base (que en BF16 ronda los 113 GB) hasta un shard de GPU de 19,99 GB que quepa en una unica tarjeta de 24 GB con contexto completo de 131.072 tokens, y preservar la cabeza de decodificacion especulativa MTP (Multi-Token Prediction) para no perder velocidad en generacion en streaming.

La relevancia de esta release radica en que combina calibracion con imatrix, GPTQ con compensacion de error (QEP) y descenso coordinado alternante sobre la rejilla GGUF, reinvirtiendo presupuesto de sensibilidad de las capas iniciales en las proyecciones down de las capas finales (L26/32 a L34/36-39). El resultado declara una perplexity de 7,3690 en WikiText-2, 87,37 % en GPQA Diamond, 93,33 % en AIME 2025 y 100 % en Tool Calling, con una velocidad sostenida de 209,9 tok/s (1x) y 328,7 tok/s (4x) bajo vLLM en una RTX 3090 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con cabeza MTP de decodificacion especulativa (nextn) y tabla de embeddings n-gram por capa (PLE) |
| Parametros totales | 35B (Qwen4-35B-A3B); metadatos del Hub: 99.759.009 tensores de pesos |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | 131.072 tokens (declarado en la model card) |
| Tipos de cuantizacion | IQ4_XS (red principal), IQ4_NL (shard de embeddings PLE), q8_0 (KV cache), Q8nextn (cabeza MTP a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard de GPU 19,99 GB + shard de embeddings de 31,51 GB total; repo completo 88,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y aproximadamente 3B activos por token. Incluye dos componentes singulares: una tabla de embeddings n-gram por capa (PLE) de unos 41 GB en precision completa, que se descarga en CPU y se lee desde disco o page cache durante la inferencia, y una cabeza MTP (Multi-Token Prediction, tambien llamada nextn) que actua como modelo borrador para decodificacion especulativa en generacion de un solo stream.

La cuantizacion de localweights se apoya en calibracion imatrix sobre code, prosa, tool calling y razonamiento matematico, aplicando GPTQ con compensacion de error (QEP) y descenso coordinado alternante directamente sobre la rejilla GGUF. Se reinvierte presupuesto de sensibilidad desde las capas iniciales hacia las proyecciones down de las capas tardias (L26/32 a L34/36-39), se mantienen los 256/256 expertos de la cabeza MTP a Q8 y se comprime el shard de embeddings descargado a CPU en dos ficheros (IQ4_NL). No se dispone de datos sobre el dataset de entrenamiento original del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con razonamiento de multiples pasos, potenciada por la cabeza MTP y decodificacion especulativa.
- Razonamiento cientifico y matematico de alto nivel (GPQA Diamond 87,37 %, AIME 2025 93,33 %).
- Generacion de codigo (LiveCodeBench 53,14 %) y capacidad de seguir instrucciones estrictas (IFEval 77,63 % prompt-strict, 84,77 % instruction-strict).
- Tool calling / function calling completo (100 % en la evaluacion declarada de 24 muestras).
- Soporte de agentes y razonamiento multi-step, facilitado por la ventana de 131.072 tokens.
- Decodificacion especulativa con aceptacion declarada de 79,93 % para k=1 y 71,23 % para k=2 dinamico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de larga duracion gracias a su contexto de 131.072 tokens, manteniendo el historial completo sin truncar y con tool calling para consultar sistemas internos (pedidos, tickets, CRM).
- Generacion de codigo en produccion: con LiveCodeBench de 53,14 % y tool calling al 100 %, puede integrarse en pipelines de CI/CD como generador de parches, revision de pull requests o agente de correccion de tests, ejecutando herramientas de compilacion y test desde el propio bucle del agente.
- Asistentes de razonamiento matematico y cientifico: el rendimiento de 87,37 % en GPQA Diamond y 93,33 % en AIME 2025 lo hace adecuado para tutoria de nivel universitario, resolucion de problemas de olimpiada o asistencia en analisis tecnico de documentos cientificos.
- Agentes autonomos de investigacion: la combinacion de contexto largo, tool calling y decodificacion especulativa permite bucles de planificacion-ejecucion-verificacion sobre corpus extensos, con latencia de 200-330 tok/s en una unica GPU de 24 GB.
- Despliegue en estaciones de trabajo o edge con una sola GPU: al caber en 24 GB con contexto completo (20.985 MiB de KV q8_0 a 131k), es viable ejecutarlo en un servidor pequeno o workstation con RTX 4090/3090 Ti sin necesidad de multi-GPU ni sidecar containers.
- Generacion de codigo asistida en IDE con baja latencia: los 209,9 tok/s (1x) en RTX 3090 Ti bajo vLLM permiten completado en tiempo real en editores y asistentes interactivos.
- Evaluacion de politicas de instrucciones y agentes: el 77,63 % prompt-strict / 84,77 % instruction-strict en IFEval permite usarlo como modelo de referencia para validar prompts de sistema y guardarrailes en pipelines de agentes.

## Benchmarks y rendimiento

| Benchmark | LocalWeights IQ4_XS v2 | LocalWeights IQ4_XS v1 | Unsloth UD-IQ4_XS | LocalWeights IQ3 | BF16 (referencia publicada) |
|---|---:|---:|---:|---:|---:|
| WikiText-2 PPL (↓) | 7,3690 | 7,4010 | ~7,60 | 7,4303 | ~7,52 |
| GPQA Diamond | 87,37 % (173/198) | 86,87 % (172/198) | 86,36 % (171/198) | 84,34 % (167/198) | 86,9 % |
| AIME 2025 (32k -> 128k) | 86,7 % -> 93,3 % | 86,7 % -> 90,0 % | 86,7 % -> 100,0 % | 86,7 % -> 96,7 % | ~96,3 % |
| LiveCodeBench | 53,14 % (93/175) | 51,43 % (90/175) | no disponible | 49,71 % (87/175) | no disponible |
| IFEval prompt-strict | 77,63 % | 80,41 % | no disponible | no disponible | no disponible |
| Tool Calling | 100 % (24/24) | 100 % | no disponible | no disponible | no disponible |
| Velocidad RTX 3090 Ti (vLLM, 1x) | 209,9 tok/s | 201,7 tok/s | 203 tok/s (AIME 4x) | 210,1 tok/s | no disponible |
| Velocidad RTX 3090 Ti (vLLM, 4x) | 328,7 tok/s | 341,6 tok/s | no disponible | 318,5 tok/s | no disponible |

Notas de la model card: la fila de Unsloth UD-IQ4_XS se midio en vLLM con sidecar FP8; las filas de LocalWeights v2, v1 e IQ3 usan runtime llama.cpp identico, KV cache q8_0, seed=42 y PLE IQ4_NL. Divergencia KL de 3 dominios en v2: prosa 0,06691, codigo 0,03817, heldout 0,06548 (frente a 0,06871, 0,03914 y 0,06728 en v1).

## Requisitos de hardware

- VRAM estimada para inferencia: shard de GPU de 19,99 GB; pico medido de 24.113 MiB en RTX 3090 Ti con KV cache q8_0 y 184.471 tokens FP8; KV cache q8_0 a 131.072 tokens ocupa 20.985 MiB.
- GPU recomendadas: RTX 3090 Ti, RTX 4090, RTX 5090 o superiores con 24 GB o mas; para BF16 completo se requiere multi-GPU o CPU (~113 GB).
- Cabe en consumer GPU: si, en cualquier GPU de 24 GB (RTX 3090, 3090 Ti, 4090, 5090). Para GPUs de 16 GB existe la release companion IQ3 (shard de 15,99 GB, contexto 64k).
- Opciones de despliegue: llama.cpp, vllm-gguf-plugin (vLLM con plugin GGUF), y presumiblemente cualquier runtime compatible con GGUF (Ollama, LM Studio, TGI con soporte GGUF); la model card menciona explicitamente llama.cpp y vllm-gguf-plugin.
- Latencia y throughput estimados: 209,9 tok/s (1x) y 238,5 tok/s a 32k de contexto, 328,7 tok/s (4x agregado) en RTX 3090 Ti con vLLM y decodificacion especulativa dinamica k=2->1; 201,8 tok/s con k=1 y aceptacion MTP de 79,93 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-2 PPL | GPQA Diamond | AIME 2025 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| LocalWeights IQ4_XS v2 (este) | 35B totales / ~3B activos | 131.072 | 7,3690 | 87,37 % | 93,3 % | Apache 2.0 | GGUF en HF |
| LocalWeights IQ4_XS v1 | 35B / ~3B | 131.072 | 7,4010 | 86,87 % | 90,0 % | Apache 2.0 | GGUF en HF (tag v1) |
| Unsloth UD-IQ4_XS | 35B / ~3B | 131.072 | ~7,60 | 86,36 % | 100,0 % (128k) | Apache 2.0 | GGUF en HF |
| Q8_0 | 35B / ~3B | 131.072 | 7,5171 | no disponible | no disponible | Apache 2.0 | GGUF en HF |
| LocalWeights IQ3 | 35B / ~3B | 131.072 | 7,4303 | 84,34 % | 96,7 % | Apache 2.0 | GGUF en HF |

Todas las variantes derivan del mismo modelo base Qwen/Qwen4-35B-A3B y comparten licencia Apache 2.0; las diferencias estan en el metodo de cuantizacion y el compromiso entre tamano, calidad y velocidad. Este v2 supera a v1, Unsloth UD-IQ4_XS y Q8_0 en perplexity, y mejora a v1 en GPQA, AIME y LiveCodeBench.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion de un modelo base, hereda los sesgos del modelo original, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la model card; el modelo declara 87,37 % en GPQA Diamond, lo que implica un 12,63 % de respuestas incorrectas en ese benchmark.
- Limitaciones de contexto o idioma: la model card no detalla la lista de idiomas soportados; el contexto maximo declarado es 131.072 tokens, pero el KV cache q8_0 a esa longitud consume 20.985 MiB, dejando poco margen en GPUs de 24 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar las obligaciones de la licencia (aviso de copyright, inclusion de la licencia).
- Caveats para produccion: la cabeza MTP y la tabla PLE requieren runtimes con soporte especifico (llama.cpp reciente o vllm-gguf-plugin); el shard de embeddings se lee desde disco o page cache, por lo que el rendimiento depende del almacenamiento. Las metricas de Tool Calling e IFEval se basan en conjuntos pequenos (24 y ~175 muestras), con varianza estadistica apreciable. El repo completo ocupa 88,7 GB, aunque el shard de GPU sea de 19,99 GB.

## Enlaces

- Hugging Face: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release companion IQ3: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ3-Q8nextn-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio vLLM: https://github.com/vllm-project/vllm
