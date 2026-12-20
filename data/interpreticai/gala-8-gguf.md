# InterpreticAI/GALA-8-GGUF

## Resumen

GALA-8-GGUF es una edicion de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada por INTERPRETIC AI sobre el modelo base de Thinking Machines. Se trata de un transformer con mezcla de expertos (MoE) de 26.428.473.856 parametros totales, cuantizado en formato GGUF para su despliegue en GPUs de consumo de 12 GB y 16 GB. Su principal innovacion es un mecanismo de KV cache modificado en las capas de atencion completa que reduce el consumo de memoria de 18 KiB por token a 2,25 KiB por token, un factor de 8x.

Esta reduccion permite mantener una ventana de contexto de 1.048.576 tokens con solo 2,25 GiB de KV cache de atencion completa, sin eviction, pruning ni ventanas deslizantes: todos los tokens permanecen en cache. Segun la model card, el modelo mantiene el rendimiento del original (GSM8K 96,7% frente a 96,4%, MMLU 79,0% frente a 78,4%) y logra unos 6.000 tokens/s de prefill hasta 1M de contexto en una RTX 3090 con los parches de vLLM.

El modelo es relevante porque demuestra que es posible escalar el contexto a un millon de tokens en hardware de consumo mediante compresion del KV cache, aunque requiere parches especificos de llama.cpp y no funciona con instalaciones estandar de LM Studio u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion completa y mecanismo KV modificado (GALA-8), mas proyector de vision |
| Parametros totales | 26.428.473.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q2_K-IQ4NL (11,86 GB), IQ2_S-MX4 (10,86 GB), proyector de vision F16 (0,64 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | GGUF (imatrix), con parche de llama.cpp para el layout KV |

## Arquitectura y entrenamiento

GALA-8-GGUF es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos y capacidades multimodales (image-text-to-text). La modificacion principal respecto al original se aplica en las capas de atencion completa: el mecanismo KV cache de GALA-8 almacena 2,25 KiB por token en lugar de los 18 KiB del Inkling 2 Mini con KV en FP8, lo que equivale a 8x menos memoria. Para contextos extremos existe una opcion de compresion adicional mediante la variable de entorno `LLAMA_INKLING2_NATIVE_MLA_KV=1`, que almacena solo el latente comprimido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es de tipo "thinking": genera razonamiento antes de la respuesta, por lo que requiere un cliente o servidor que aplique correctamente la plantilla de chat. La cuantizacion se realizo con imatrix y se ofrecen dos builds: Q2_K-IQ4NL (recomendada para GPUs de 12 GB y 16 GB) e IQ2_S-MX4 (la mas pequena, para GPUs de 12 GB). Segun la model card, la perplexidad de Q2_K-IQ4NL es de 3,027 frente a 3,009 del Q8_0 de referencia (+0,6%), e IQ2_S-MX4 de 3,087 (+2,6%).

## Capacidades

- Generacion de texto y razonamiento en modo thinking (escribe su razonamiento antes de la respuesta).
- Procesamiento multimodal image-text-to-text mediante el proyector de vision `mmproj-GALA-8-F16.gguf`.
- Contexto largo de hasta 1.048.576 tokens con recuperacion tipo needle entre 250K y 1M tokens (12 de 12 aciertos segun la model card).
- Razonamiento matematico (GSM8K 96,7%) y conocimiento general (MMLU 79,0%).
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar libros completos, expedientes legales o bases de codigo de hasta 1M de tokens sin perder informacion, gracias a que todos los tokens permanecen en el KV cache sin eviction ni ventanas deslizantes.
- Recuperacion de informacion en contexto masivo (needle in a haystack): adecuado para tareas de QA sobre corpora muy grandes donde la respuesta esta en una posicion arbitraria del contexto, con 12 de 12 aciertos entre 250K y 1M tokens.
- Asistente conversacional con memoria larga: conversaciones multi-turno con historial de cientos de miles de tokens manteniendo coherencia, aprovechando el bajo coste de memoria del KV cache (2,25 KiB por token).
- Procesamiento de imagenes con contexto textual largo: combinando el proyector de vision con la ventana de 1M tokens, util para analisis de documentos escaneados, capturas o diagramas acompanados de texto extenso.
- Razonamiento matematico y resolucion de problemas: con GSM8K del 96,7%, es util para tutoria automatica, generacion de ejercicios resueltos y verificacion de calculos.
- Despliegue en hardware de consumo: al caber en GPUs de 12 GB y 16 GB con las cuantizaciones Q2_K-IQ4NL e IQ2_S-MX4, permite ejecutar un modelo MoE multimodal de 26B en equipos de gama alta para desarrollo local.
- Evaluacion e investigacion de tecnicas de compresion de KV cache: el modelo y sus parches sirven como referencia reproducible para estudiar el impacto de la compresion de KV en calidad y velocidad.

## Benchmarks y rendimiento

Resultados de calidad comparados con el modelo original (segun la model card; medidos sobre GALA-8-NVFP4 en los conjuntos de test oficiales):

| Benchmark | GALA-8 | Inkling 2 Mini | Diferencia |
|---|---:|---:|---:|
| GSM8K | 96,7% | 96,4% | +0,3 pp |
| MMLU | 79,0% | 78,4% | +0,6 pp |
| CTI-MCQ | 73,6% | 72,0% | +1,6 pp |
| Needle retrieval (250K-1M) | 12/12 | no disponible | no disponible |

Rendimiento de las cuantizaciones GGUF (llama-bench, una GPU de 16 GB, offload completo, flash attention):

| Build | Tamano | Perplexidad | vs. Q8_0 | Prompt (4.096 tokens) | Generacion |
|---|---:|---:|---:|---:|---:|
| Q8_0 (referencia, no incluida) | 26,28 GiB | 3,009 ± 0,105 | – | – | – |
| Q2_K-IQ4NL | 11,03 GiB | 3,027 ± 0,104 | +0,6% | 1.280 tok/s | 75,6 tok/s |
| IQ2_S-MX4 | 10,10 GiB | 3,087 ± 0,108 | +2,6% | 1.272 tok/s | 71,8 tok/s |

Rendimiento de contexto largo con los parches de vLLM en una RTX 3090: unos 6.000 tokens/s de prefill desde 128K hasta 983K tokens sin degradacion, frente a una caida del 28% entre 128K y 256K del modelo original, que no puede sostener 512K en esa GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,86 GB (Q2_K-IQ4NL) o 10,86 GB (IQ2_S-MX4), mas 0,64 GB del proyector de vision si se usa entrada de imagen.
- GPU recomendadas: RTX 3090 (usada para las mediciones de vLLM), GPUs de 12 GB y 16 GB para las cuantizaciones GGUF. No se indican requisitos para A100 u H100.
- Cabe en GPU de consumo: si, en GPUs de 12 GB y 16 GB con las cuantizaciones incluidas.
- Opciones de despliegue: llama.cpp con el parche `gala8-llama.cpp.patch` (base `ggml-org/llama.cpp@53e4a1a`) y vLLM con los parches GALA-8. LM Studio y Ollama estandar no pueden cargar el layout KV de GALA-8.
- Latencia y throughput estimados: generacion de 75,6 tok/s (Q2_K-IQ4NL) y 71,8 tok/s (IQ2_S-MX4) en una GPU de 16 GB; prompt de 4.096 tokens a 1.280 tok/s; prefill de unos 6.000 tokens/s hasta 1M de contexto en RTX 3090 con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GALA-8-GGUF | 26.428.473.856 | 1.048.576 | GSM8K 96,7%, MMLU 79,0% | Apache 2.0 | GGUF en Hugging Face, requiere parche de llama.cpp |
| Inkling 2 Mini (original) | no disponible | no disponible (soporta 512K con dificultades en RTX 3090) | GSM8K 96,4%, MMLU 78,4% | Apache 2.0 | Hugging Face thinkingmachines/Inkling-2-Mini |
| GALA-8-NVFP4 | no disponible | 1.048.576 | mismos resultados que GALA-8 | Apache 2.0 | Hugging Face InterpreticAI/GALA-8-NVFP4 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el parche `gala8-llama.cpp.patch` (o los parches de vLLM); las instalaciones estandar de llama.cpp, LM Studio y Ollama no pueden cargar el layout KV de GALA-8.
- Es un modelo de tipo thinking: genera razonamiento antes de la respuesta, lo que incrementa los tokens de salida y exige un cliente que aplique la plantilla de chat.
- Las cuantizaciones de 2 bits introducen perdida de calidad medible: +0,6% de perplexidad en Q2_K-IQ4NL y +2,6% en IQ2_S-MX4 respecto a Q8_0.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como cualquier modelo generativo, puede producir contenido incorrecto.
- La licencia Apache 2.0 esta sujeta a la politica de uso aceptable de Thinking Machines Lab, que debe consultarse para uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- Para contextos maximos hay que activar `LLAMA_INKLING2_NATIVE_MLA_KV=1`, que almacena solo el latente comprimido; no se documentan los efectos de calidad de esa opcion.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/GALA-8-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version NVFP4: https://huggingface.co/InterpreticAI/GALA-8-NVFP4
- Repositorio del parche de llama.cpp: https://github.com/INTERPRETIC/gala-8-llama.cpp
- Commit base de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/53e4a1aa6f88a40e9046d23f43b28e9d6c32b8ee
- Web del autor: https://interpretic.ai
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
