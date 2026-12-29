# ggufvault/Qwen3-1.7B-Base-GGUF

## Resumen
`ggufvault/Qwen3-1.7B-Base-GGUF` es el repositorio de pesos GGUF cuantizados de **Qwen/Qwen3-1.7B-Base**, publicado por el usuario/coleccion ggufvault. Ofrece las versiones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con llama.cpp, lo que permite ejecutar el modelo de forma local en runtimes como Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo base es un transformer causal de 1,72 mil millones de parametros con ventana de contexto de 32.768 tokens y arquitectura `Qwen3ForCausalLM`. Es una version "Base" (pre-instruct), pensada para generacion de texto y para servir de punto de partida en ajuste fino; el template ChatML incluido en el GGUF, no obstante, permite usarlo con formato conversacional y con tool calling en runtimes compatibles.

Su relevancia actual radica en que pone un modelo Qwen3 de casi 2B a disposicion de hardware no profesional: `Q4_K_M` ocupa del orden de 1,3-1,4 GB en disco, de modo que cabe en una GPU consumer modesta o incluso en CPU, con licencia Apache 2.0 y sin friccion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (y variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF) |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (conversion estatica K-Quant via llama.cpp); repo de 5,9 GB |

## Arquitectura y entrenamiento
La arquitectura declarada es `Qwen3ForCausalLM`, un transformer causal denso de 1,72B parametros con una ventana maxima de 32.768 tokens. El template de chat embebido en el GGUF es ChatML ("Qwen / Thinking-Ready"), tomado de `Qwen/Qwen3-1.7B-Base`, de 4.116 caracteres y compatible con `--jinja`; incluye los tokens de parada ` <|im_end|> ` y ` <|im_start|> `, y soporta el formato de tool calling con bloques ` <tool_call> ` y ` <tool_response> `. El template contempla ademas etiquetas think y multi-step tool calling.

No se publica en la informacion proporcionada el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF, DPO o SFT; al tratarse de la variante Base, lo habitual en la familia Qwen3 es que no este optimizada para seguir instrucciones sin post-entrenamiento. Lo que si esta documentado es el corpus de calibracion usado para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en multilinea conversacional, function calling, matematicas y codigo tras la cuantizacion K-Quant.

## Capacidades
- Generacion de texto autoregresiva con ventana de 32.768 tokens.
- Uso en formato conversacional ChatML mediante el template embebido (` <|im_start|> ` / ` <|im_end|> `).
- Tool calling / function calling multi-paso segun el template: definiciones en ` <tools> `, llamadas con nombre y argumentos JSON en ` <tool_call> ` y respuestas en ` <tool_response> `.
- Soporte de agente y multi-step reasoning a traves del campo `reasoning_content` y de las etiquetas think presentes en el template.
- Capacidades orientadas a matematicas y codigo por la calibracion empleada (GSM8K, Python code instructions), aunque no se aportanmetricas.
- Capacidades multilingues: no disponible (sin listado de idiomas verificable).
- Vision, audio, embeddings y otras modalidades: no disponibles; el pipeline declarado es text-generation.
- Ajuste fino o continuacion de pre-entrenamiento como base pretrained, al ser una variante Base.

## Casos de uso
- Asistente local en CPU o GPU consumer: ejecutar `Q4_K_M` con llama.cpp u Ollama para un chatbot offline con 32K de contexto, util en entornos sin acceso a API externa.
- Prototipado de agentes con function calling: el template ChatML permite definir herramientas en ` <tools> ` y parsear llamadas JSON en ` <tool_call> `, por lo que puede actuar como router de acciones en un flujo automatizado pequeño.
- Generacion de codigo en pipelines internos: la calibracion incluye `python_code_instructions_18k_alpaca`; puede usarse para autocompletado, generacion de tests o documentacion en herramientas de escritorio.
- Base para fine-tuning especifico de dominio: al ser modelo Base de 1,72B y licencia Apache 2.0, es un punto de partida economico para SFT/LoRA en tareas concretas (clasificacion, extraccion, resumen).
- Evaluacion de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M para comparar perdida de calidad frente a pesos en BF16 en un mismo hardware.
- Despliegue en LM Studio o Jan para pruebas de investigadores: interfaz grafica, seleccion de archivo GGUF y uso de 32K de contexto para analisis de documentos cortos.
- Tool calling en asistentes de soporte tecnico: el formato de llamadas permite conectar el modelo a una base de conocimiento o a una API interna mediante un servidor local (llama.cpp server, Ollama).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion (`bartowski_v6`), sin metricas cuantitativas (MMLU, HumanEval, GSM8K u otras) ni comparativas de perplejidad entre cuantizaciones.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,2-1,4 GB para `Q4_K_M`, 1,5-1,7 GB para `Q5_K_M`, 1,8-2,0 GB para `Q6_K` y 2,4-2,8 GB para `Q8_0`, sumando margen para KV cache proporcional a la longitud de contexto (32K tokens incrementan apreciablemente el consumo).
- GPU recomendadas: sin datos especificos en la informacion; para 1,72B en cuantizacion de 4 a 8 bits basta una GPU consumer con 4-8 GB de VRAM. En entornos de servidor cabe holgadamente en A100, H100, L40S o RTX 4090, pero estan sobredimensionadas para este modelo.
- GPU consumer: cabe en RTX 3050/3060, GTX 1650 4 GB (con Q4_K_M y contexto reducido), Apple Silicon con 8 GB unificados; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card), y servidores compatibles con GGUF; la libreria declarada en Hub es `transformers`, con tag `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-Base-GGUF | 1,72B | 32K | apache-2.0 | GGUF (Q8_0 a Q4_K_M) | Cuantizacion de Qwen3-1.7B-Base; calibracion bartowski_v6 |
| Qwen/Qwen3-1.7B-Base | 1,72B | 32K | apache-2.0 | safetensors | Modelo original (pre-instruct) |
| ggufvault/Qwen3-1.7B-Base-i1-GGUF | 1,72B | 32K | apache-2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizacion iMatrix de mayor compresion |
| Modelos Llama 3.2 1B (terceros, GGUF) | aprox. 1,2B | no disponible | Llama 3.2 Community License | GGUF | Alternativa de tamano similar, licencia mas restrictiva; sin datos comparativos publicados aqui |

No hay en la informacion disponible resultados de benchmark que permitan comparar rendimiento; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias
- Es una variante **Base** (no Instruct): sin ajuste posterior, la calidad de seguimiento de instrucciones puede ser pobre aunque se use el template conversacional; conviene evaluar antes de produccion o aplicar SFT.
- Riesgo de alucinacion: no se ha publicado evaluacion de fiabilidad; modelos de 1,72B tienen mayor propension a fabricar hechos, y no se aportan metricas.
- Idiomas soportados no documentados en la ficha; no asumir cobertura multilingue sin verificar.
- Cuantizacion: las K-Quant (Q4_K_M, Q5_K_M) introducen perdida de precision respecto a los pesos BF16 del modelo base; no hay tablas de perplejidad ni comparativa entre cuantizaciones.
- Contexto de 32K: la ventana maxima no implica calidad uniforme a lo largo de toda la longitud; el KV cache a 32K consume VRAM adicional.
- Licencia apache-2.0: permite uso comercial, pero el repo es una cuantizacion de terceros (`ggufvault`); no es una publicacion oficial de Qwen/Alibaba, por lo que conviene contrastar con `Qwen/Qwen3-1.7B-Base`.
- Tool calling: el soporte depende de que el runtime respete el template ChatML y sus etiquetas; las etiquetas think y el campo `reasoning_content` pueden no estar gestionados por todos los clientes.
- Sin informacion sobre sesgos, datos de pre-entrenamiento ni conformidad regulatoria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante iMatrix GGUF: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Dataset de calibracion de referencia: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de calibracion de referencia: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion de referencia: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
