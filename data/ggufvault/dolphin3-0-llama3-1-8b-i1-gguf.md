# ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF

## Resumen

Dolphin3.0-Llama3.1-8B-i1-GGUF es la cuantizacion en formato GGUF del modelo Dolphin3.0-Llama3.1-8B de dphn, publicada por ggufvault el 22 de diciembre de 2026. Dolphin3.0 es un ajuste fino del Llama 3.1 8B de Meta, orientado a instrucciones, conversacion multi-turno, matemáticas y llamada a funciones. El linaje original suma 8.030.277.696 parametros y una ventana de contexto de 131.072 tokens.

La aportacion de este repositorio concreto es la familia de cuantizaciones i1, no lineales y guiadas por matriz de importancia (imatrix), en los formatos IQ4_NL (5,15 GB) e IQ4_XS (4,94 GB). Se protegen tensores de salida y embeddings en Q8_0, con corpus de calibracion mixto de chat, herramientas, codigo y cadena de razonamiento (bartowski_v6). El modelo base completo en FP16 ocupa varios gigabytes mas y necesita una GPU de gama alta, mientras que estas variantes de 4 bits permiten ejecucion local en GPU de consumo.

Es relevante ahora porque la distribucion sigue la licencia llama3.1, que permite uso comercial con condiciones, y los archivos estan listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El volumen de descargas (2.099) y la fecha de actualizacion confirman mantencion activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.277.696 (8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | GGUF i1: IQ4_NL (5,15 GB) e IQ4_XS (4,94 GB); K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (tokenizer y plantilla ChatML embebidos; compatible con --jinja) |
| Plantilla de chat | ChatML (system / user / assistant) |
| Corpus de calibracion | bartowski_v6 (chat multi-turno, tool calling, CoT matematico y codigo) |
| Tamano total del repositorio | 10,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: transformer decoder-only denso, sin mezcla de expertos, con 8.030 millones de parametros. Dolphin3.0 se obtiene mediante ajuste supervisado sobre ese modelo base usando los datasets OpenCoder-LLM/opc-sft-stage1 y opc-sft-stage2, microsoft/orca-agentinstruct-1M-v1, microsoft/orca-math-word-problems-200k, NousResearch/hermes-function-calling-v1 y AI-MO/NuminaMath-CoT. La model card recoge esos seis conjuntos como origen de entrenamiento, sin detallar el numero de tokens, las fases de RLHF/DPO ni hiperparametros; todos esos datos quedan como no disponibles.

La innovacion de esta ficha reside en la cuantizacion, no en el modelo subyacente. ggufvault aplica cuantizacion no lineal IQ* con una matriz de importancia derivada de un corpus calibrado con peso ponderado por capa, y protege los tensores de salida y embeddings en Q8_0 (perfil sota_protect). Segun la model card, IQ4_NL rinde por encima de Q4_K_S a tamano parecido. La cuantizacion IQ4_XS reduce a ~4,25 bits por peso y la IQ4_NL a ~4,50 bits por peso.

## Capacidades

- Generacion de texto en ingles con estilo conversacional y control mediante prompt de sistema.
- Razonamiento en cadena de pensamiento, reforzado con NuminaMath-CoT y orca-math en el ajuste.
- Resolucion de problemas matematicos de nivel escolar y superior con el formato esperado.
- Generacion y comprension de codigo, con datos procedentes de la familia OpenCoder-SFT.
- Llamada a funciones y herramientas (tool calling) por el entrenamiento con hermes-function-calling-v1 y orca-agentinstruct.
- Flujos de agente y razonamiento multi-paso, gracias al componente agent-instruct del dataset.
- Conversacion multi-turno con ventana de 131.072 tokens, aunque el modelo original esta entrenado con esa longitud y no debe superarse.
- Plantilla ChatML embebida en el GGUF y plantilla Jinja2 lista para llama.cpp --jinja.
- No soporta vision, audio ni modalidades distintas de texto.

## Casos de uso

- Asistente conversacional local en ingles: desplegando IQ4_XS en llama.cpp u Ollama con la plantilla ChatML, se obtiene un chat multi-turno de 128K tokens de ventana sin salida a la nube, adecuado para equipos con GPU de 8-12 GB.
- Llamada a herramientas en agentes personales: el ajuste sobre hermes-function-calling-v1 y orca-agentinstruct permite que el modelo emita llamadas estructuradas a APIs; se integraria como nucleo de un agente de escritorio en Ollama con function calling.
- Tutor de matematicas en terminal o escritorio: el modelo esta entrenado con orca-math y NuminaMath-CoT, asi que puede resolver y explicar problemas paso a paso en LM Studio o interfaz web local.
- Generacion de codigo asistida offline: como copiloto en entornos con requisitos de privacidad, la variante IQ4_NL (5,15 GB) mantiene razonable la calidad de codigo con apenas ~6,2 GB de memoria.
- Evaluacion rapida de prompts y prototipado de pipelines: la cuantizacion IQ4_XS a 4,94 GB permite cargar y descargar el modelo en pocos segundos en un portatil, ideal para pruebas A/B de prompts sin coste por token.
- Chat integrado en Open WebUI o Jan para uso personal con historillo persistente, aprovechando los 131.072 tokens de contexto para conversaciones largas o pegado de documentos extensos.
- Clasificacion y extraccion estructurada en lote: aunque no es un modelo de embeddings, su ChatML con system prompt permitido permite peticiones repetitivas de resumen o extraccion de entidades en CPU/GPU modestas.

## Benchmarks y rendimiento

Los datos disponibles son del modelo base sin cuantizar (cifras copiadas de dphn/Dolphin3.0-Llama3.1-8B); la model card no aporta evaluaciones propias de las variantes i1.

| Benchmark | Resultado del modelo base (%) |
|---|---:|
| IFEval (0-shot, accuracy media) | 76,21 |
| BBH (3-shot, accuracy normalizada) | 27,63 |
| MATH Level 5 (4-shot, exact match) | 10,50 |
| GPQA (0-shot, acc_norm) | 4,36 |
| MuSR (0-shot, acc_norm) | 8,97 |
| MMLU-PRO (5-shot, accuracy) | 22,13 |
| Promedio | 24,97 |

No se han publicado resultados de benchmarks comparativos de las cuantizaciones IQ4_XS e IQ4_NL dentro de la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~6,0 GB para IQ4_XS y ~6,2 GB para IQ4_NL, segun la model card (minimo RAM/VRAM). Con contexto completo de 128K la memoria KV aumenta de forma considerable; para uso realista en 8-12 GB conviene limitar el contexto a 8K-32K.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A10, L4 o A100. Tambien cabe en GPU de 8 GB si se reduce el contexto.
- Ejecucion en CPU: posible con llama.cpp y RAM de 8-12 GB; el throughput depende del número de nucleos y no se han publicado cifras.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien vLLM o TGI si se convierte a safetensors, aunque el repositorio ofrece unicamente GGUF.
- Latencia y throughput: no disponibles; la model card no publica mediciones.
- Opcion de cuantizacion extra: las K-quants (Q8_0 a Q4_K_M) estan en ggufvault/Dolphin3.0-Llama3.1-8B-GGUF para quien priorice otra relacion calidad/rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (referencia) |
|---|---:|---:|---|---|
| Dolphin3.0-Llama3.1-8B (base de esta ficha) | 8,03 B | 128K | llama3.1 | IFEval 76,21; MMLU-PRO 22,13; MATH L5 10,50 |
| Llama 3.1 8B Instruct (meta-llama) | 8,03 B | 128K | llama3.1 | No disponible en este documento |
| Mistral 7B Instruct v0.3 | ~7,3 B | 32K | Apache 2.0 | No disponible en este documento |
| Qwen2.5-7B-Instruct | ~7,6 B | 128K | Apache 2.0 | No disponible en este documento |
| Gemma 2 9B IT | ~9,2 B | 8K | Gemma terms | No disponible en este documento |

Dolphin3.0 presumiblemente mejora el ajuste a instrucciones y tool calling respecto a Llama 3.1 Instruct por los datasets de entrenamiento, pero no se dispone de una comparativa directa publicada. Frente a Mistral o Qwen, la ventaja practica es la ventana de 128K y el ecosistema GGUF maduro; la desventaja es la licencia llama3.1 (menos permisiva que Apache 2.0) y el soporte exclusivo de ingles.

## Limitaciones y advertencias

- Solo ingles: la model card declara language: en; no hay evaluacion multilingue y el uso en castellano puede degradar calidad.
- Riesgo de alucinacion en tareas abiertas y matematicas: las puntuaciones de MATH (10,50) y GPQA (4,36) del modelo base son bajas, por lo que no es fiable para tareas de precision sin verificacion.
- Sesgos no evaluados: no hay informacion sobre sesgos de genero, raza ni seguridad; el alineamiento del ajuste Dolphin no se documenta en esta ficha.
- Contexto de 128K solo soportado por la arquitectura original; en cuantizaciones de 4 bits y con VRAM escasa la ventana efectiva sera mucho menor.
- Licencia llama3.1: uso comercial permitido con obligaciones (atribucion, cumplimiento de la politica de uso aceptable, aviso de licencia). Usar mas alla de 700 millones de usuarios mensuales requiere licencia de Meta.
- Cuantizaciones i1 no evaluadas frente a K-quants por el autor; la recomendacion IQ4_NL sobre Q4_K_S es una afirmacion de la model card que no se acompana de numeros.
- Servicio solo de generacion de texto: no hay soporte de vision, audio ni embeddings.
- Version del GGUF ligada a llama.cpp; versiones antiguas del runtime pueden no leer los formatos IQ*, lo que exige actualizar binarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Archivo IQ4_XS: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_NL.gguf
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Linaje original: https://huggingface.co/meta-llama/Llama-3.1-8B
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
