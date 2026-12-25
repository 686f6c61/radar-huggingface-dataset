# ggufvault/DASD-4B-Thinking-i1-GGUF

## Resumen

DASD-4B-Thinking-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo Alibaba-Apsara/DASD-4B-Thinking, publicada por el usuario ggufvault el 22 de diciembre de 2026. Se trata de un modelo de lenguaje de 4.022 millones de parametros con arquitectura Qwen3ForCausalLM, orientado a generacion de texto con razonamiento explicito (modo thinking) y con una ventana de contexto de 262.144 tokens. El peso de la cuantizacion recae en el perfil IQ4_XS, generado con llama.cpp e imatrix y con proteccion de tensores de salida y embeddings en Q8_0.

La relevancia de esta ficha radica en que ofrece una via de despliegue local y de bajo coste para un modelo de razonamiento de 4B que, segun las cifras pre-cuantizacion copiadas de la model card del modelo base, supera en AIME24 (88,5), AIME25 (83,3), LiveCodeBench v6 (67,5) y GPQA-D (68,4) a alternativas de mayor tamano como Qwen3-14B, Qwen3-32B o GLM-Z1-32B. El repositorio ocupa 2,4 GB, lo que lo hace viable en GPU de consumo, y declara compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo deriva de un proceso de destilacion sobre datos de razonamiento (los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y su variante con logprobs) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, clase Qwen3ForCausalLM |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (perfil i1-GGUF con imatrix); tensores de salida y embeddings protegidos en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3 (Qwen3ForCausalLM), con 4.022 millones de parametros y sin componentes de mezcla de expertos. El modelo base ha sido entrenado mediante ajuste supervisado sobre datos de razonamiento de alta calidad: los datasets de Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob, orientados a cadenas de pensamiento (CoT) de tipo thinking. No se dispone de informacion sobre el numero total de tokens vistos, la composicion detallada del dataset ni el uso de RLHF o DPO.

La innovacion destacable de esta publicacion concreta es el proceso de cuantizacion: se ha empleado llama.cpp con calibracion por imatrix sobre un corpus hibrido denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratifica conversacion multi-turno, llamada a funciones, razonamiento matematico y codigo, lo que busca preservar la calidad en esos dominios tras comprimir los pesos a IQ4_XS. La plantilla de chat es ChatML de Qwen, lista para modo thinking y con soporte de `--jinja`, y los tokens de parada declarados son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML de Qwen y modo thinking habilitado.
- Razonamiento explicito de tipo cadena de pensamiento, con un rendimiento destacado en problemas matematicos de competicion (AIME24 y AIME25) y en preguntas cientificas de nivel doctoral (GPQA-D).
- Generacion y resolucion de problemas de codigo, avalada por resultados de LiveCodeBench v5 y v6.
- Llamada a herramientas y funciones, con formato documentado `<tool_call>` con nombre y argumentos JSON.
- Uso en agentes y razonamiento multi-paso, gracias al soporte de tool calling y a la ventana de contexto extensa.
- Procesamiento de contextos muy largos de hasta 262.144 tokens.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Capacidades especiales: no se declaran vision, audio ni decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de un cliente y documentacion asociada sin truncado, y activar tool calling para consultar sistemas internos de pedidos o incidencias.
- Asistentes de programacion en local: la combinacion de LiveCodeBench v6 de 67,5 y soporte de tool calling lo hace apto para autocompletado y refactorizacion en IDE, integrandose en pipelines de CI/CD mediante llamadas a una API local de llama.cpp o Ollama.
- Resolucion de problemas matematicos y cientificos: sus cifras en AIME24 (88,5) y GPQA-D (68,4) lo sitúan como candidato para tutoria academica y generacion de soluciones paso a paso, comparando frente a soluciones de referencia.
- Agentes autonomos con acceso a herramientas: el formato `<tool_call>` documentado permite construir agentes que consulten APIs, bases de datos o buscadores en escenarios de razonamiento multi-paso.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite resumir, extraer entidades y responder preguntas sobre contratos, informes o bases de codigo largas en una sola pasada.
- Prototipado y evaluacion local de modelos de razonamiento: investigadores que necesiten comparar metodos de cuantizacion (IQ4_XS frente a K-quants estandar) sin disponer de GPUs de datacenter pueden usar este repositorio con herramientas de escritorio como LM Studio o Ollama.

## Benchmarks y rendimiento

Los datos siguientes estan copiados de la model card del modelo base Alibaba-Apsara/DASD-4B-Thinking y corresponden a cifras pre-cuantizacion. No se han publicado resultados de benchmarks especificos para la version GGUF IQ4_XS.

| Modelo | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | - | 81,3 | - | 55,2 | 65,8 |
| Qwen3-14B | 79,3 | 70,4 | 63,5 | - | 64,0 |
| Qwen3-32B | 81,4 | 72,9 | 65,7 | - | 68,4 |
| DeepSeek-R1-0528-Qwen3-8B | 86,0 | 76,3 | 60,5 | - | 61,1 |
| GLM-Z1-32B-0414 | 80,8 | 63,6 | 59,1 | - | 66,1 |
| GLM-Z1-9B-0414 | 76,4 | 56,6 | 51,8 | - | 58,5 |
| Mistral3-3B | - | 72,1 | 54,8 | - | 53,4 |
| Mistral3-8B | - | 78,7 | 61,6 | - | 66,8 |
| AM-thinking-v1 | 85,3 | 74,4 | 70,3 | - | - |
| POLARIS-4B-Preview | 81,2 | 79,4 | - | - | - |
| OpenThoughts3-7B | 69,0 | 53,3 | 51,7 | - | 53,7 |
| Pai-DistillQwen-ThoughtY-4B | 76,7 | - | - | - | 56,1 |
| Pai-DistillQwen-ThoughtY-8B | 76,7 | - | - | - | 62,1 |
| NVIDIA-OpenReasoning-Nemotron-7B | 84,7 | 78,2 | 63,9 | - | 61,4 |
| NVIDIA-Nemotron-Ultra-253B | 80,8 | 72,5 | 68,1 | - | 76,0 |
| DASD-4B-Thinking (Ours) | 88,5 | 83,3 | 69,3 | 67,5 | 68,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 2,4 GB; con la cuantizacion IQ4_XS, la memoria de pesos ronda los 2,2 a 2,4 GB, a la que se deben sumar los tensores en Q8_0 de embeddings y salida (protegidos) y la cache KV. Para un contexto largo, la cache KV crece de forma apreciable y puede superar los pesos.
- GPU recomendadas: cualquier GPU moderna con entre 6 y 8 GB de VRAM puede ejecutar el modelo con contexto moderado. Una RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 lo ejecutan con margen amplio a contextos medios. Para el contexto maximo de 262.144 tokens se recomienda una GPU con 24 GB o mas, como RTX 4090, A100 40 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para contexto moderado; con 6 GB puede funcionar si se reduce el contexto y la cache KV.
- Opciones de despliegue: llama.cpp (proyecto de referencia), Ollama, LM Studio, Jan y Open WebUI, todos ellos declarados como compatibles en la model card. No se menciona soporte explicito de vLLM ni TGI para este fichero GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME24 | AIME25 | LiveCodeBench v6 | GPQA-D | Licencia |
|---|---|---|---|---|---|---|---|
| DASD-4B-Thinking (i1-GGUF) | 4,02B | 262.144 | 88,5 | 83,3 | 67,5 | 68,4 | Apache 2.0 |
| Qwen3-4B-Thinking-2507 | ~4B | no disponible | - | 81,3 | 55,2 | 65,8 | no disponible en la informacion |
| GLM-Z1-9B-0414 | ~9B | no disponible | 76,4 | 56,6 | - | 58,5 | no disponible en la informacion |
| Qwen3-32B | 32B | no disponible | 81,4 | 72,9 | - | 68,4 | no disponible en la informacion |

Los modelos Qwen3-4B-Thinking-2507 y GLM-Z1-9B-0414 son comparables en tamano; Qwen3-32B y NVIDIA-OpenReasoning-Nemotron-7B sirven como referencia de modelos de mayor tamano en razonamiento. Las cifras de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada. La ventaja declarada de DASD-4B-Thinking radica en que, con 4B de parametros, iguala o supera a modelos de 8B a 32B en los benchmarks mostrados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta informacion sobre sesgos en la model card.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en dominios fuera de los datos de calibracion y ajuste.
- Limitaciones de contexto o idioma: no se especifican los idiomas soportados, por lo que el comportamiento multilingue no esta garantizado. En contextos muy cercanos a 262.144 tokens puede haber degradacion y el consumo de memoria crece de forma notable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion siempre que se incluya aviso de copyright y licencia; no impone restricciones de campos de uso.
- Caveat importante para produccion: las cifras de benchmarks son anteriores a la cuantizacion; no hay validacion publicada de la perdida de precision de IQ4_XS frente a los pesos originales en estos benchmarks. Para tareas sensibles a la precision conviene comparar contra la referencia en FP16/BF16 o contra los K-quants estandar publicados en ggufvault/DASD-4B-Thinking-GGUF.
- El repositorio tiene pocas descargas (499) y cero likes en el momento de la consulta, y esta publicado por un tercero (ggufvault) y no por el autor del modelo base; conviene verificar integridad de hashes y procedencia antes de usarlo en produccion.
- La model card contiene etiquetas think en la plantilla de chat; al usar herramientas deben respetarse los tokens de parada `<|im_end|>` y `<|im_start|>`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Version con K-quants estandar: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset de razonamiento con logprobs: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets
