# ggufvault/DASD-4B-Thinking-GGUF

## Resumen

DASD-4B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo Alibaba-Apsara/DASD-4B-Thinking, un modelo de lenguaje de 4.022 millones de parametros orientado al razonamiento explicito (modo thinking) y publicado bajo licencia Apache 2.0. La cuantizacion la realiza ggufvault mediante llama.cpp con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutarlo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de datacenter.

El modelo base emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto de 262.144 tokens y una plantilla de chat ChatML de Qwen preparada para etiquetas think. Su relevancia actual radica en que combina un tamano de 4B parametros, manejable en GPU de consumo, con resultados de razonamiento competitivos frente a modelos de 8B a 32B en tareas de matematicas de competicion (AIME) y generacion de codigo (LiveCodeBench).

El repositorio ocupa 9,0 GB e incluye la plantilla Jinja embebida en la metadata del GGUF, lista para usar con el flag --jinja, junto con ejemplos de prompt para system/user/assistant y para tool calling mediante bloques <tools> y <tool_call>.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantized, compatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Qwen3 (clase Qwen3ForCausalLM) con 4,02 B de parametros y ventana de contexto de 262.144 tokens. El ajuste fino se realizo sobre los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob, orientados a supervised fine-tuning de razonamiento con cadenas de pensamiento. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion a GGUF se ha generado con llama.cpp mediante el metodo Static K-Quant con un corpus de calibracion hibrido `bartowski_v6` de GGUFVault, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca` para cubrir chat multiturno, tool calling, matematicas con cadena de pensamiento y codigo. Los valores de muestreo por defecto del original son temperature=1.0 y top_p=1.0, y los tokens de parada son `<|im_end|>` y `<|im_start|>`. La variante con iMatrix/iQuant ponderados se publica de forma independiente en ggufvault/DASD-4B-Thinking-i1-GGUF.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen.
- Razonamiento explicito en modo thinking mediante etiquetas think, con cadenas de pensamiento antes de la respuesta final.
- Razonamiento matematico avanzado: el modelo base reporta 88,5 en AIME24 y 83,3 en AIME25.
- Generacion de codigo y resolucion de problemas de programacion competitiva (69,3 en LiveCodeBench v5, 67,5 en v6).
- Razonamiento cientifico de nivel posgrado: 68,4 en GPQA-D.
- Soporte de tool calling y function calling mediante bloques XML `<tools>` y `<tool_call>`, con la plantilla Jinja incluida en el GGUF.
- Ejecucion local con --jinja en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Ventana de contexto larga de hasta 262.144 tokens para documentos extensos y conversaciones multiturno.
- Capacidades multilingues: no se especifican idiomas soportados en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con hasta 262.144 tokens de contexto, suficiente para mantener el historial completo de una sesion junto con la documentacion de producto, y la plantilla ChatML facilita la integracion en backends de chat.
- Generacion de codigo asistida en local: la variante Q4_K_M o Q5_K_M se ejecuta en una GPU de consumo y produce codigo con razonamiento previo (etiquetas think), util para autocompletado y explicacion de fragmentos en entornos sin acceso a la nube.
- Agentes con function calling: el prompt de tool calling documentado con `<tools>` y `<tool_call>` permite conectar el modelo a APIs externas y orquestar tareas de varios pasos en pipelines de agentes.
- Tutor de matematicas y ciencias: los resultados de AIME y GPQA-D del modelo base lo hacen adecuado para resolver y explicar problemas de competicion y nivel universitario, mostrando el razonamiento paso a paso.
- Procesamiento de documentos largos: con 256K tokens de contexto puede resumir, extraer entidades y responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Prototipado offline en estaciones de trabajo: al distribuirse en GGUF con Q4_K_M y Q5_K_M, cabe en portatiles con GPU integrada o Apple Silicon, lo que permite desarrollar y evaluar un modelo de razonamiento sin infraestructura cloud.
- Fine-tuning y evaluacion de referencia: al ser una cuantizacion de un modelo Apache 2.0, sirve como linea base reproducible para comparar pipelines de cuantizacion (K-Quant frente a iQuant) en tareas de razonamiento.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base sin cuantizar, copiados de su model card como referencia previa a la cuantizacion. No hay cifras publicadas para las variantes GGUF concretas.

| Modelo | Datos de razonamiento | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | No | - | 81,3 | - | 55,2 | 65,8 |
| Qwen3-14B | No | 79,3 | 70,4 | 63,5 | - | 64,0 |
| Qwen3-32B | No | 81,4 | 72,9 | 65,7 | - | 68,4 |
| DeepSeek-R1-0528-Qwen3-8B | No | 86,0 | 76,3 | 60,5 | - | 61,1 |
| GLM-Z1-32B-0414 | No | 80,8 | 63,6 | 59,1 | - | 66,1 |
| GLM-Z1-9B-0414 | No | 76,4 | 56,6 | 51,8 | - | 58,5 |
| Mistral3-3B | No | - | 72,1 | 54,8 | - | 53,4 |
| Mistral3-8B | No | - | 78,7 | 61,6 | - | 66,8 |
| AM-thinking-v1 | Si | 85,3 | 74,4 | 70,3 | - | - |
| POLARIS-4B-Preview | Si | 81,2 | 79,4 | - | - | - |
| OpenThoughts3-7B | Si | 69,0 | 53,3 | 51,7 | - | 53,7 |
| Pai-DistillQwen-ThoughtY-4B | Si | 76,7 | - | - | - | 56,1 |
| Pai-DistillQwen-ThoughtY-8B | Si | 76,7 | - | - | - | 62,1 |
| NVIDIA-OpenReasoning-Nemotron-7B | Si | 84,7 | 78,2 | 63,9 | - | 61,4 |
| NVIDIA-Nemotron-Ultra-253B | Si | 80,8 | 72,5 | 68,1 | - | 76,0 |
| DASD-4B-Thinking (base) | Si | 88,5 | 83,3 | 69,3 | 67,5 | 68,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M aproximadamente 2,5-3 GB de pesos mas la cache KV; con Q5_K_M en torno a 3 GB; con Q6_K alrededor de 3,5 GB; con Q8_0 cerca de 4,5 GB. La cache KV crece de forma lineal con el contexto: a 262.144 tokens completos exigira decenas de GB adicionales, por lo que en equipos de consumo conviene limitar el contexto con `--ctx-size` o activar cuantizacion de la cache (`-ctk q8_0 -ctv q8_0`).
- GPU recomendadas: cualquier GPU con 6-8 GB o mas para cuantizaciones Q4_K_M/Q5_K_M; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para Q6_K y Q8_0 con contextos moderados. En datacenter cabe con holgura en A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con 4-6 GB para Q4_K_M con contexto reducido; en Apple Silicon (M1/M2/M3 con 16 GB o mas) funciona igualmente mediante llama.cpp u Ollama con Metal.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla de chat embebida), Ollama, LM Studio, Jan, Open WebUI y cualquier servidor compatible con la API de llama.cpp; los tags `endpoints_compatible` y `lmstudio` del repo indican compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no se han publicado mediciones de latencia ni tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF disponible | Notas |
|---|---|---|---|---|---|
| DASD-4B-Thinking-GGUF (este) | 4,02 B | 262.144 | Apache 2.0 | Si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mejores cifras de AIME y LiveCodeBench v6 entre los 4-8B de la tabla |
| Qwen3-4B-Thinking-2507 | ~4 B | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | 81,3 en AIME25 y 55,2 en LiveCodeBench v6, por debajo de DASD-4B-Thinking |
| POLARIS-4B-Preview | ~4 B | no disponible | no disponible | no disponible en la fuente | 79,4 en AIME25; el DASD base llega a 83,3 |
| NVIDIA-OpenReasoning-Nemotron-7B | 7 B | no disponible | no disponible | no disponible en la fuente | 78,2 en AIME25 y 61,4 en GPQA-D; DASD-4B-Thinking obtiene 83,3 y 68,4 con la mitad de parametros |
| Pai-DistillQwen-ThoughtY-4B | 4 B | no disponible | no disponible | no disponible en la fuente | 76,7 en AIME24 y 56,1 en GPQA-D; DASD base reporta 88,5 y 68,4 |

## Limitaciones y advertencias

- Alucinaciones: como todo modelo de razonamiento auto-regresivo, puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente en tareas fuera de los dominios de entrenamiento (matematicas, codigo y ciencia).
- Las cifras de benchmarks corresponden al modelo base sin cuantizar; las variantes Q4_K_M o Q5_K_M pueden perder precision frente al original, sobre todo en problemas de cadena de pensamiento larga.
- Datos de idiomas no disponibles: el repo no especifica que idiomas soporta el modelo, por lo que el uso en castellano u otros idiomas debe validarse antes de produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion sin obligaciones copyleft, pero conviene revisar las condiciones de redistribucion del modelo base y de los datasets de ajuste fino.
- Contexto de 262.144 tokens: aunque el modelo admite esa ventana, la atencion de larga distancia y los requisitos de memoria KV son elevados, por lo que el contexto efectivo puede degradarse y la inferencia en GPU de consumo debe acotarse.
- Modo thinking: genera etiquetas think y razonamiento intermedio antes de la respuesta, lo que incrementa el coste de tokens y la latencia; no es apropiado para tareas que requieran respuestas inmediatas y cortas.
- Tool calling: el soporte depende de inyectar la lista de herramientas en el prompt (bloques XML `<tools>`) y de usar la plantilla Jinja con `--jinja`; sin ello el modelo puede emitir texto libre en vez de invocaciones validas.
- Repositorio de cuantizaciones no oficial: ggufvault replica y cuantiza; conviene verificar integridad de ficheros y plantilla antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Variante iQuant: https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset de entrenamiento (logprob): https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
- llama.cpp: https://github.com/ggml-org/llama.cpp
