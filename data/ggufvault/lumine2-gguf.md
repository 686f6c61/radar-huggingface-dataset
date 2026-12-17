# ggufvault/Lumine2-GGUF

## Resumen

Lumine2-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal LumineResearch/Lumine2, generada por el usuario ggufvault mediante llama.cpp. El modelo base es un image-text-to-text de 9.197.093.888 parametros (etiquetado como 9,65B en la model card) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con linaje declarado en Qwen/Qwen3.5-9B. Esta orientado a tareas de agente generalista y, de forma destacada, a agentes de juego con control de teclado y raton en tiempo real.

La relevancia de esta ficha radica en que ofrece una via de despliegue local (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) de un modelo multimodal de ~9B con licencia Apache 2.0, algo poco habitual en modelos de vision-lenguaje de este tamano. El repositorio incluye ficheros mmproj para el proyector de vision y una plantilla de chat ChatML compatible con modo thinking y con llamada a herramientas.

El modelo soporta ingles y chino, se distribuye en cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y declara compatibilidad con endpoints. El repositorio ocupa 31,7 GB y acumula 2.214 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 9.197.093.888 (9,65B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo image-text-to-text con un proyector de vision separado (mmproj en la distribucion GGUF). La plantilla de chat es ChatML con soporte de modo thinking, y la model card indica que el checkpoint se entreno con `add_non_thinking_prefix=False`, es decir, sin prefijo implicito de razonamiento. La plantilla incluye tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma soporte de entrada de imagenes y, al menos a nivel de plantilla, de video.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La informacion disponible sobre calibracion corresponde unicamente al proceso de cuantizacion: corpus `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y cadena de pensamiento) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). El dataset declarado del modelo base es LumineResearch/Lumine2-data.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text) mediante proyector mmproj.
- Soporte de video a nivel de plantilla de chat (tokens `<|video_pad|>`).
- Llamada a herramientas y funciones mediante formato `<tool_call>` con argumentos JSON.
- Modo thinking (razonamiento explicito) segun la plantilla "Thinking-Ready".
- Capacidades de agente generalista y de agente de juego con control de teclado y raton en tiempo real (segun los tags del repositorio).
- Razonamiento matematico y generacion de codigo (el dataset de calibracion incluye GSM8K y codigo Python, lo que sugiere cobertura de estas areas).
- Multilingue limitado a ingles y chino.

## Casos de uso

- Agente de juego automatizado: el modelo esta etiquetado como game-agent con control de teclado y raton en tiempo real, por lo que puede integrarse en bucles de observacion de pantalla (entrada de imagen) y emision de acciones de entrada, con la latencia de un modelo de 9B cuantizado en Q4_K_M o Q5_K_M.
- Atencion al cliente multimodal: permite recibir capturas o imagenes del usuario junto con texto y responder en ingles o chino, con soporte de tool calling para consultar sistemas internos.
- Asistente de escritorio local con vision: desplegado en Ollama o LM Studio, puede analizar capturas de pantalla y responder preguntas sobre el contenido, sin salida a la nube.
- Automatizacion de tareas con herramientas: la plantilla ChatML con `<tool_call>` permite orquestar funciones externas (APIs, busquedas, ejecucion de comandos) en pipelines de agentes.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios en flujos de revision documental.
- Generacion y revision de codigo asistida: el modelo base procede de la familia Qwen3.5 y el corpus de calibracion incluye instrucciones de codigo Python, por lo que es adecuado para autocompletado y explicacion de codigo en entornos locales.
- Prototipado de agentes de investigacion: el modo thinking y el soporte de tool calling permiten construir agentes multi-paso para tareas de razonamiento con acceso a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas del modelo base ni de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (9,2B parametros, solo pesos): Q8_0 ~9,8 GB; Q6_K ~7,5 GB; Q5_K_M ~6,5 GB; Q4_K_M ~5,5 GB. A esto hay que sumar el proyector mmproj y la cache KV, que dependen de la longitud de contexto (no disponible).
- GPU recomendadas: para Q8_0, GPU con 16 GB o mas (RTX 4080/4090, A100 40GB, H100). Para Q4_K_M, GPU consumer de 8-12 GB (RTX 3060 12GB, RTX 4070) puede ser suficiente segun contexto.
- Cabe en GPU consumer: si, en configuraciones Q4_K_M y Q5_K_M con GPUs de 8-12 GB; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); tambien transformers con los ficheros GGUF via llama-cpp-python.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lumine2-GGUF (este) | 9,2B | no disponible | Apache 2.0 | GGUF + mmproj | Multimodal, agente de juego, en/zh |
| Qwen3.5-9B (linaje declarado) | ~9B | no disponible | no disponible | safetensors | Modelo base del que deriva Lumine2 |
| LumineResearch/Lumine2 | 9,2B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| ggufvault/Lumine2-i1-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF (iQuants) | Misma base, cuantizaciones ponderadas IQ |

La comparativa con alternativas de otras familias (por ejemplo, modelos vision-lenguaje de ~7-9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como modelo de 9B cuantizado, el riesgo de alucinacion en tareas de vision y agentes es relevante y debe mitigarse con verificacion externa.
- Limitaciones de contexto o idioma: solo ingles y chino; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar la licencia del modelo base LumineResearch/Lumine2 y del linaje Qwen3.5-9B.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M degradan la precision respecto al modelo base; el soporte de video solo esta confirmado a nivel de plantilla, no de capacidades efectivas; el repositorio tiene solo 1 like y 2.214 descargas, por lo que la validacion comunitaria es escasa.
- La cuantizacion se realizo con un corpus de calibracion generico (bartowski_v6), no especifico para tareas de agente de juego, lo que puede afectar el rendimiento en ese dominio concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Linaje declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset del modelo base: https://huggingface.co/datasets/LumineResearch/Lumine2-data
