# ggufvault/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la version cuantizada en formato GGUF del modelo SmolSwarm-9B, desarrollado por HuggingFaceSwarms y cuantizado por ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text con 8.953.803.264 parametros (aproximadamente 9,41B segun la model card) orientado a razonamiento matematico mediante una arquitectura de enjambre multi-agente. Su modelo base es HuggingFaceSwarms/SmolSwarm-9B, que a su vez deriva de Qwen/Qwen3.5-9B, y ha sido ajustado con SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math.

La relevancia de este repositorio radica en que pone a disposicion del ecosistema local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) cuantizaciones estaticas K-Quant en Q6_K, Q5_K_M y Q4_K_M, calibradas con un corpus hibrido de chat, herramientas, codigo y chain-of-thought. El modelo destaca por su capacidad de organizar "equipos" de agentes que se comunican mediante un tablero compartido para resolver problemas matematicos, superando en las cifras publicadas al modelo base Qwen3.5-9B en tareas como AoPS-400 y SmallMath-600 con configuraciones Team@4.

La ficha describe un modelo de licencia Apache 2.0, entrenado principalmente en ingles, con soporte de vision a traves de un proyector multimodal (mmproj) y compatibilidad con plantillas de chat ChatML de Qwen con modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub); 9,41B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

Otros datos tecnicos relevantes: tamano del repositorio 22,0 GB; libreria declarada transformers; pipeline image-text-to-text; plantilla de chat ChatML (Qwen / thinking-ready) embebida en `tokenizer.chat_template`; tokens de parada `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo temperature=1.0, top_p=1.0, top_k=40.

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes, con un proyector de vision (mmproj) que permite la entrada image-text-to-text. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni sobre el proceso de entrenamiento del modelo base original (numero de tokens, composicion del dataset o tecnicas de RLHF/DPO), mas alla de que SmolSwarm-9B fue ajustado con SFT sobre HuggingFaceSwarms/FineSwarms-Math.

La innovacion principal descrita es el enfoque de enjambre multi-agente ("agent swarm"): el modelo puede coordinar varios agentes que publican mensajes en un tablero comun, se mencionan entre si con @mentions y consolidan una respuesta final. En la cuantizacion, ggufvault aplica una conversion estatica K-Quant mediante llama.cpp con el corpus de calibracion `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, pensada para preservar el rendimiento en chat multiturno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multilenguaje limitada al ingles, con soporte de conversaciones multiturno.
- Razonamiento matematico y resolucion de problemas, con modo thinking mediante etiquetas think en la plantilla ChatML.
- Razonamiento multi-agente y coordinacion en enjambre: equipos de hasta 16 agentes que comunican mediante tablero compartido y @mentions (segun las figuras de la model card).
- Tool calling / function calling mediante formato `<tool_call>` con JSON de nombre y argumentos.
- Capacidades de vision: entrada de imagenes en pipeline image-text-to-text mediante mmproj.
- Generacion de codigo, reforzada por el dataset de instrucciones Python en la calibracion y por el ajuste SFT.
- Compatibilidad con plantilla de chat ChatML de Qwen y modo `--jinja` en llama.cpp.
- Despliegue local en runtimes de inference: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno en ingles con soporte de tool calling para consultar sistemas externos (por ejemplo, estado de pedidos) y con una plantilla ChatML estable para integrar en backends de chat.
- Resolucion de problemas matematicos en produccion: con modo thinking y el ajuste SFT sobre FineSwarms-Math puede resolver ejercicios de nivel competitivo (AoPS-400, SmallMath-600) como asistente de plataformas educativas o bancos de preguntas.
- Coordinacion multi-agente en pipelines de razonamiento: la arquitectura de enjambre permite desplegar varios agentes que debaten y consolidan respuestas, util en tareas de verificacion o generacion de planes complejos.
- Asistentes de codigo con function calling: el soporte `<tool_call>` y los datos de calibracion con instrucciones Python permiten integrarlo en IDE asistidos o bots de revision de PR.
- Analisis de imagenes y documentos: gracias al pipeline image-text-to-text y el mmproj, se pueden construir asistentes que describen o responden preguntas sobre capturas y diagramas en ingles.
- Despliegue local en portatiles y estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU consumer con Ollama o LM Studio, habilitando asistentes personales sin conexion.
- Evaluacion comparativa de tecnicas de swarm: el modelo es un banco de pruebas para estudiar protocolos de comunicacion entre agentes (publicaciones en tablero, @mentions) y su efecto en la latencia y precision.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base pre-cuantizacion y no al GGUF directamente. Se recogen a continuacion tal cual:

| Benchmark | Metodo | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50,5 | 58,0 |
| AoPS-400 | Serial solo (token-matched) | 65,5 | 65,0 |
| AoPS-400 | Team@4 | 67,7 | 76,0 |
| SmallMath-600 (unseen) | Solo | 69,9 | 73,8 |
| SmallMath-600 (unseen) | Serial solo (token-matched) | 78,8 | 80,3 |
| SmallMath-600 (unseen) | Team@4 | 80,5 | 85,2 |

Comportamiento del tablero en Team@4:

| Metrica | AoPS-400 (Base -> SmolSwarm) | SmallMath-600 (Base -> SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62,2% -> 88,1% | 33,8% -> 82,0% |
| Respuesta final publicada en el tablero | 38,8% -> 62,1% | 28,3% -> 72,6% |
| @mentions seguidas de respuesta | 55,2% -> 62,8% | 51,7% -> 59,1% |
| Publicaciones por problema | 6,1 -> 9,1 | 2,5 -> 7,1 |

No se han publicado resultados de benchmarks especificos de las cuantizaciones GGUF (Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parametros, aproximada): Q8_0 alrededor de 10 GB de pesos; Q6_K en torno a 8 GB; Q5_K_M en torno a 6,5-7 GB; Q4_K_M en torno a 5,5-6 GB, sin contar el contexto KV y el proyector de vision mmproj.
- GPU recomendadas: para Q6_K o Q8_0 con contexto amplio, RTX 4080/4090 (16-24 GB) o superiores; A100/H100 para despliegues de servidor y equipos multi-agente concurrentes.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con Q4_K_M o Q5_K_M y contexto reducido; tarjetas de 12 GB permiten Q5_K_M o Q6_K con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); no se documenta despliegue con vLLM ni TGI en GGUF.
- Latencia y throughput: no disponible. La plantilla recomienda `--jinja` para ChatML y valores de muestreo temperature=1.0, top_p=1.0, top_k=40.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-GGUF (este repo) | 9,41B | no disponible | AoPS-400 Team@4: 76,0; SmallMath-600 Team@4: 85,2 | apache-2.0 | Hugging Face (GGUF) |
| SmolSwarm-9B (base) | 9,41B | no disponible | mismos valores pre-cuantizacion | apache-2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | AoPS-400 Team@4: 67,7; SmallMath-600 Team@4: 80,5 | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos de tamanos similares para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion en respuestas matematicas y factuales, especialmente en cuantizaciones agresivas como Q4_K_M.
- Las cifras de benchmarks corresponden al modelo base sin cuantizar; la cuantizacion puede degradar el rendimiento de forma no documentada.
- El modo thinking requiere la plantilla ChatML de Qwen y `--jinja` en llama.cpp; sin ello el modelo puede responder de forma degradada.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que debe validarse antes de usarlo en conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia de Qwen3.5-9B y de los datasets de calibracion (`teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`) por las condiciones que impongan.
- El enfoque multi-agente y de tablero compartido implica sobrecostes de tokens y latencia; no es adecuado para aplicaciones con requisitos estrictos de tiempo real.
- La entrada de vision depende del archivo mmproj, que debe cargarse correctamente en el runtime para habilitar image-text-to-text.
- La model card indica que las variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) se publican en un repositorio separado; no estan en este.

## Enlaces

- Repository Hugging Face: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Lineage upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes iQuant: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
