# ggufvault/DASD-4B-Thinking-i1-GGUF

## Resumen

DASD-4B-Thinking-i1-GGUF es la version cuantizada en formato GGUF del modelo Alibaba-Apsara/DASD-4B-Thinking, un modelo de lenguaje de 4.022 millones de parametros orientado a razonamiento con modo de pensamiento (etiquetas think) y arquitectura Qwen3ForCausalLM. La cuantizacion ha sido realizada por ggufvault con el metodo iMatrix (perfil `kaggle_27b_q8`, corpus de calibracion `bartowski_v6`) y se distribuye principalmente en cuantizacion no lineal IQ4_XS, con proteccion de tensores de embedding y salida en Q8_0.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de 4B en hardware local mediante llama.cpp, Ollama, LM Studio o Jan, manteniendo una ventana de contexto de 262.144 tokens. Su relevancia actual radica en que reproduce, en un tamano apto para GPU de consumo, resultados competitivos en tareas de matematicas y programacion (AIME24 88.5, AIME25 83.3, LiveCodeBench v6 67.5, GPQA-D 68.4 segun los datos del modelo base).

La ficha describe el artefacto cuantizado; los datos de entrenamiento, capacidades y benchmarks provienen del modelo base Alibaba-Apsara/DASD-4B-Thinking y de la model card del repositorio GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix, no lineal) con embeddings y salida en Q8_0; los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 4,02B parametros con ventana de contexto de 262.144 tokens y plantilla de chat ChatML compatible con modo de pensamiento (etiquetas think). El repositorio GGUF no aporta detalles adicionales sobre capas, atencion o dimensiones internas.

El entrenamiento del modelo base se realizo sobre los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob, orientados a SFT de razonamiento. No se dispone de informacion sobre numero total de tokens, composicion exacta del dataset ni si hubo RLHF o DPO. La cuantizacion i1-GGUF utiliza calibracion imatrix con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo, a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con proteccion Q8_0 en tensores de embedding y salida.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo de razonamiento (etiquetas think).
- Razonamiento matematico avanzado y resolucion de problemas de competicion (AIME24/AIME25 en los benchmarks del modelo base).
- Generacion y resolucion de codigo (LiveCodeBench v5/v6).
- Razonamiento cientifico de nivel de posgrado (GPQA-D).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` en la plantilla de chat.
- Capacidad de agentes y razonamiento multi-paso, apoyada en la ventana de 262.144 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia matematica y resolucion de problemas paso a paso: el modo de pensamiento y los resultados en AIME permiten usarlo como tutor o verificador de soluciones en entornos educativos locales.
- Generacion de codigo en pipelines de desarrollo: con tool calling y 262.144 tokens de contexto puede analizar repositorios completos y proponer parches integrables en flujos de CI/CD.
- Agentes locales con herramientas: la plantilla ChatML con bloque `<tool_call>` permite conectar el modelo a APIs y funciones en entornos Ollama o llama.cpp sin salida a la nube.
- Analisis de documentos largos: la ventana de 262.144 tokens admite resumen y preguntas sobre contratos, informes tecnicos o bases de codigo extensas.
- Razonamiento cientifico asistido: su rendimiento en GPQA-D (68,4 en el modelo base) lo hace util para revision de hipotesis y explicacion de conceptos tecnicos.
- Despliegue en estaciones de trabajo sin GPU dedicada: al estar en GGUF IQ4_XS cabe en CPU con llama.cpp u Ollama para prototipado y pruebas de razonamiento.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de IQ4_XS frente a K-quants en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

Datos del modelo base (pre-cuantizacion), copiados de la model card de Alibaba-Apsara/DASD-4B-Thinking:

| Modelo | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | - | 81.3 | - | 55.2 | 65.8 |
| Qwen3-14B | 79.3 | 70.4 | 63.5 | - | 64.0 |
| DeepSeek-R1-0528-Qwen3-8B | 86.0 | 76.3 | 60.5 | - | 61.1 |
| GLM-Z1-9B-0414 | 76.4 | 56.6 | 51.8 | - | 58.5 |
| Mistral3-8B | - | 78.7 | 61.6 | - | 66.8 |
| POLARIS-4B-Preview | 81.2 | 79.4 | - | - | - |
| NVIDIA-OpenReasoning-Nemotron-7B | 84.7 | 78.2 | 63.9 | - | 61.4 |
| DASD-4B-Thinking | 88.5 | 83.3 | 69.3 | 67.5 | 68.4 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB; con IQ4_XS y 4,02B parametros se espera un uso de aproximadamente 2,5-3,5 GB de VRAM o RAM, mas la cache KV, que crece con el contexto (hasta 262.144 tokens).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para contextos cortos; para contextos muy largos se recomienda 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM (GTX 1660, RTX 3060, RTX 4060) para contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla Jinja admite `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo por defecto del modelo base: temperature=1.0, top_p=1.0; tokens de parada `<|im_end|>` y `<|im_start|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME24 / AIME25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DASD-4B-Thinking (base) | 4,02B | 262.144 | 88.5 / 83.3 | apache-2.0 | Hugging Face (safetensors) |
| DASD-4B-Thinking-i1-GGUF | 4,02B | 262.144 | no medido en cuantizado | apache-2.0 | Hugging Face (GGUF) |
| Qwen3-4B-Thinking-2507 | ~4B | no disponible | - / 81.3 | no disponible | Hugging Face |
| POLARIS-4B-Preview | ~4B | no disponible | 81.2 / 79.4 | no disponible | Hugging Face |
| NVIDIA-OpenReasoning-Nemotron-7B | ~7B | no disponible | 84.7 / 78.2 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de datos SFT de razonamiento puede heredar sesgos de los datasets de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; el modo de pensamiento no elimina errores en dominios fuera de matematicas y codigo.
- Limitaciones de contexto o idioma: la ventana de 262.144 tokens exige mucha memoria para cache KV; los idiomas soportados no estan documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; conviene revisar las condiciones del modelo base y de los datasets.
- Caveats de produccion: la cuantizacion IQ4_XS introduce perdida de precision frente a K-quants; para tareas sensibles se recomienda comparar con Q5_K_M o Q6_K del repositorio hermano. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- K-quants estaticos: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Superior-Reasoning-SFT-gpt-oss-120b: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset Superior-Reasoning-SFT-gpt-oss-120b-Logprob: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
