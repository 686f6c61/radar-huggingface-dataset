# ggufvault/DASD-4B-Thinking-i1-GGUF

## Resumen

DASD-4B-Thinking-i1-GGUF es la version cuantizada en formato GGUF del modelo Alibaba-Apsara/DASD-4B-Thinking, publicada por ggufvault. El modelo base es un transformer causal de tipo Qwen3ForCausalLM con 4.022.468.096 parametros (unos 4,02 B) orientado a razonamiento explicito y generacion de cadenas de pensamiento, disenado para resolver tareas de matematicas, ciencia y programacion en entornos donde el razonamiento intermedio se evalua como parte del proceso.

La relevancia de esta ficha reside en la cuantizacion: el repositorio ofrece ficheros GGUF con cuantizacion no lineal IQ4_XS generada con llama.cpp e iMatrix (corpus de calibracion bartowski_v6, perfil `kaggle_27b_q8`), con proteccion de los tensores de salida y de embeddings en Q8_0. Eso permite ejecutar un modelo de razonamiento de 4 B en hardware de consumo, usando Ollama, llama.cpp, LM Studio o Jan, con una ventana de contexto declarada de 262.144 tokens.

El modelo base se entreno sobre los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob, y la licencia declarada es Apache 2.0. La ficha compara el rendimiento del modelo base pre-cuantizacion frente a alternativas de 3 B a 32 B en AIME24, AIME25, LiveCodeBench v5/v6 y GPQA-D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, clase `Qwen3ForCausalLM` (lineal densidad, sin MoE) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256 K) segun el autor de la cuantizacion |
| Tipos de cuantizacion | IQ4_XS (iMatrix / IQ no lineal, perfil `kaggle_27b_q8`, salida y embeddings en Q8_0). Los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en un repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros para llama.cpp, Ollama, LM Studio, Jan, Open WebUI); metadatos de Hub indican `transformers` y `gguf` |
| Plantilla de chat | ChatML tipo Qwen, compatible con etiquetas think y con `--jinja` (4.040 caracteres) |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Defaults de muestreo (generation_config.json) | temperature=1.0, top_p=1.0 |
| Tamano del repositorio | 2,4 GB |
| Modelo base | Alibaba-Apsara/DASD-4B-Thinking |
| Libreria / pipeline | transformers / text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer causal convencional de la familia Qwen3 (`Qwen3ForCausalLM`), con 4,02 B de parametros habituales (no MoE, por lo que no aplica la fila de parametros activos). El punto diferencial declarado es el tratamiento del razonamiento: el modelo se presenta como "Thinking", con soporte de etiquetas think en la plantilla de chat, lo que indica que el razonamiento interno se genera como texto estructurado antes de la respuesta final, al estilo de los modelos de razonamiento de Qwen3.

El entrenamiento se vincula a dos datasets del propio autor del modelo base: `Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b` y su variante `Superior-Reasoning-SFT-gpt-oss-120b-Logprob`. Es decir, se trata de un ajuste supervisado de razonamiento (SFT) alimentado por trazas generadas o seleccionadas con un modelo gpt-oss-120b, con una variante adicional con log-probabilidades (lo que sugiere seleccion por probabilidad de las trazas). No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica de este repositorio concreto es la cuantizacion: cuantizacion IQ4_XS construida con iMatrix sobre un corpus de calibracion hibrido denominado `bartowski_v6` (Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), busqueda de un perfil estratificado que cubre conversacion multi-turno, tool calling, matematicas con cadena de pensamiento y codigo, y proteccion de tensores de salida y embeddings en Q8_0.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML tipo Qwen.
- Razonamiento explicito mediante modo thinking (generacion de cadena de pensamiento antes de la respuesta final).
- Razonamiento matematico competitivo y problemas de alta dificultad (AIME24, AIME25).
- Razonamiento cientifico de tipo GPQA-D.
- Generacion de codigo y tareas de programacion evaluadas en LiveCodeBench v5 y v6.
- Soporte de tool calling / function calling mediante bloque `<tools>` y llamada estructurada `<tool_call>` con argumentos JSON.
- Compatible con plantillas Jinja2 (`--jinja` en llama.cpp) y con integraciones de agentes que explotan la plantilla de herramientas.
- Contexto largo declarado de hasta 262.144 tokens (util para documentos extensos, aunque no confirmado funcionalmente en cuantizacion IQ4_XS).
- Despliegue local en runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la informacion facilita.

## Casos de uso

- Ejecucion local de un modelo de razonamiento en portatil o estacion de trabajo: al estar cuantizado en IQ4_XS y pesar el repositorio unos 2,4 GB, se puede cargar en llama.cpp u Ollama en equipos con 8 GB de VRAM o incluso en CPU con 8-16 GB de RAM, para razonamiento matematico y generacion de codigo sin depender de la nube.
- Agente de desarrollo con function calling: la plantilla admite bloque `<tools>` y `<tool_call>` con argumentos JSON, por lo que se puede exponerle un catalogo de herramientas (por ejemplo, consultar repositorios o ejecutar tests) y encadenar varias llamadas en un flujo de edicion de codigo.
- Asistente de investigacion con documentos largos: con el contexto declarado de 262 K tokens, resulta apto para preguntas y respuestas sobre documentacion tecnica extensa o varios ficheros de codigo pasados en un unico prompt, aunque el rendimiento real en contextos muy largos tras cuantizacion no esta medido.
- Generacion de codigo en pipelines CI/CD: se puede invocar via llama.cpp o el servidor compatible con OpenAI de Ollama para explicar fallos de tests, proponer parches o resumir diffs, ya que el calibrado incluye instrucciones de codigo Python.
- Tutor de matematicas de competicion: el modelo base puntua alto en AIME24/AIME25 (88,5 y 83,3 segun la tabla del autor), por lo que puede resolver y explicar problemas de nivel olimpiada paso a paso en un chat local.
- Motor de razonamiento para prototipos de agentes multi-paso: con 4 B de parametros cabe en una sola GPU de consumo y permite ejecutar ciclos de pensar-actuar repetidos sin coste de API.
- Despliegue embebido en herramientas de escritorio: la disponibilidad de GGUF para LM Studio, Jan y Ollama facilita integrarlo en asistentes de escritorio para desarrolladores que quieren tool calling local y razonamiento en castellano o en otros idiomas (idiomas no confirmados).

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base pre-cuantizacion, copiados por el autor del repositorio desde Alibaba-Apsara/DASD-4B-Thinking. La columna "Data" indica si el modelo comparable uso datos de entrenamiento propietarios o adicionales (marca en la tabla original).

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
| **DASD-4B-Thinking (base original)** | **88,5** | **83,3** | **69,3** | **67,5** | **68,4** |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS (no disponible). La perdida de calidad típica de IQ4_XS frente al modelo base en BF16 no esta cuantificada en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 2,5-3,5 GB de pesos efectivos mas cache KV. Con contexto de 8.192 tokens y 36 capas tipo Qwen3-4B, el cache KV anade del orden de 1-2 GB, llevando el total a 4-5 GB.
- Con contexto maximos declarados (262 K) el cache KV crece de forma proporcional y excede ampliamente lo utilizable en GPU de consumo; en la practica es necesario activar cuantizacion del cache KV (K/V Q4/Q8) o limitar el contexto.
- GPU recomendadas: en consumo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en servidor, A10, L4, A100, H100. Para 4 B e IQ4_XS cualquier GPU con al menos 8 GB es suficiente para contexto moderado.
- Ejecucion en CPU: viable con llama.cpp (AVX2/AVX-512) con aproximadamente 8-16 GB de RAM y velocidades del orden de 10-30 tokens/s, aunque no se han publicado cifras concretas (no disponible).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; llama-cpp-python para integraciones; no esta confirmado el export a vLLM o TGI (no disponible).
- Latencia y throughput estimados: no disponible en la informacion facilitada. La cuantizacion IQ4_XS suele ofrecer un ancho de banda de memoria reducido respecto a Q4_K_M y, por tanto, mayor velocidad de generacion en tasas altas de batch pequeno, pero el repositorio no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME24 | AIME25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DASD-4B-Thinking (base) | 4,02 B | 262 K | 88,5 | 83,3 | Apache 2.0 | Hugging Face (original y GGUF) |
| Qwen3-4B-Thinking-2507 | ~4 B | No disponible | - | 81,3 | Apache 2.0 | Hugging Face |
| POLARIS-4B-Preview | ~4 B | No disponible | 81,2 | 79,4 | No disponible | Hugging Face |
| NVIDIA-OpenReasoning-Nemotron-7B | 7 B | No disponible | 84,7 | 78,2 | No disponible | Hugging Face |
| Qwen3-32B | 32,8 B | No disponible | 81,4 | 72,9 | Apache 2.0 | Hugging Face |

La comparativa muestra que DASD-4B-Thinking, con la mitad de parametros que Nemotron-7B o un octavo de Qwen3-32B, lidera la tabla en AIME24, AIME25 y LiveCodeBench v6 segun los datos del autor del modelo; el dato proviene del propio autor y debe leerse con esa cautela. En contexto, el autor declara 262 K tokens, superior a muchos modelos de la misma categoría cuyos datos exactos no se detallan en la informacion facilitada.

## Limitaciones y advertencias

- Los benchmarks presentados son del modelo base pre-cuantizacion y han sido publicados por el propio autor del modelo; la cuantizacion IQ4_XS introduce degradacion no medida, especialmente en tareas de razonamiento muy lejanas a la distribucion de calibracion.
- Riesgo de alucinacion inherente a modelos de razonamiento: el modo thinking puede generar cadenas de pensamiento plausibles pero incorrectas, sin señal de confianza. En entornos de produccion conviene validacion externa (tests, ejecucion de codigo, comprobacion de fuentes).
- La ventana de contexto de 262 K tokens no esta verificada tras la cuantizacion IQ4_XS; el rendimiento a contextos largos suele caer con cuantizacion de 4 bits y con cache KV en precision baja.
- Idiomas soportados: no disponible. La model card original y esta cuantizada no detallan la cobertura linguistica, por lo que el rendimiento en castellano no esta garantizado.
- La plantilla de chat ChatML incluye soporte para etiquetas think; si el cliente o runtime no respeta la plantilla (por ejemplo si se usa un chat template por defecto distinto), el rendimiento puede degradarse.
- Dependencia de los valores de muestreo por defecto (temperature=1.0, top_p=1.0): son valores altos que pueden producir variabilidad elevada; no hay recomendaciones alternativas documentadas.
- Las cuantizaciones static K-quant (Q4_K_M, Q5_K_M, Q6_K, Q8_0) estan en un repositorio separado; si se necesita maxima fidelidad respecto al base, conviene usar Q8_0 o el modelo original en BF16.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero al derivar de un modelo de Alibaba-Apsara conviene revisar las condiciones del modelo base y de los datasets usados (Superior-Reasoning-SFT-gpt-oss-120b y su variante Logprob) antes de redistribuir.
- No hay mediciones de sesgos ni de robustez en dominios sensibles en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (cuantizacion IQ4_XS): https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Repositorio de cuantizaciones K-quant estaticas: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Dataset 1 (SFT de razonamiento): https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset 2 (variante con log-probabilidades): https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
- Dataset de calibracion (Chat + Tool + Code + CoT): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion (matematicas): https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion (codigo): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
