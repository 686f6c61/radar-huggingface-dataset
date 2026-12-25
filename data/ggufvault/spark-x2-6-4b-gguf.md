# ggufvault/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la version cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, un modelo de lenguaje de 4,11 mil millones de parametros orientado a generacion de texto y conversacion. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, ofreciendo los niveles estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M, listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo destaca por su ventana de contexto declarada de 1.048.576 tokens (1024K), muy superior a la de la mayoria de modelos de su tamano, y por su soporte de un modo de razonamiento configurable mediante las variables `thinking_effort` (valores `high` y `low`) y `enable_thinking` en su plantilla de chat Jinja2. Esta pensado para flujos conversacionales y de agentes, con soporte de llamadas a herramientas (tools) integrado en la plantilla.

Su relevancia actual reside en que combina un tamano pequeno (adecuado para GPU de consumo), una licencia permisiva Apache 2.0, contexto de un millon de tokens y capacidad de razonamiento en varias etapas, todo en un unico archivo GGUF ejecutable con llama.cpp. La model card, sin embargo, no publica datos de entrenamiento, arquitectura detallada ni resultados de benchmarks, lo que limita la evaluacion tecnica exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (custom code, transformers) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (via llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Spark2_5ForCausalLM`, una clase personalizada (tag `custom_code`) que el repositorio cuantizado no detalla mas alla del nombre. No se especifica si emplea atencion estandar, atencion lineal, atencion dispersa ni si combina capas transformer con estado recurrente; la unica indicacion es la ventana de contexto de 1.048.576 tokens y la etiqueta `sparkx2_5` / `spark2_5`, que apunta a una linea de modelos propia del desarrollador XHToken.

En cuanto al entrenamiento, la model card del cuantizado no aporta datos sobre tokens de entrenamiento, composicion del dataset, ni sobre si se aplico RLHF o DPO. Si se describe el proceso de calibracion utilizado por ggufvault para generar los GGUF: un corpus denominado `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat, herramientas, codigo y cadena de pensamiento), formado por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, ejecutado con `--chunks 40` y `--chunk 512` ( aproximadamente 20.480 tokens de calibracion). La innovacion tecnica visible es el modo de razonamiento controlable (`thinking_effort` alto o bajo) embebido en la plantilla de chat, junto con la integracion de herramientas mediante etiquetas `<tools>` y `<｜end▁of▁sentence｜>` como token de parada.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto declarada de hasta 1.048.576 tokens.
- Razonamiento en modo "thinking" con etiquetas think, con dos niveles de esfuerzo configurables (`high` y `low`) y posibilidad de desactivarlo con `enable_thinking`.
- Soporte de llamadas a herramientas (tool calling) mediante una seccion `## Tools` y bloque `<tools>` en la plantilla Jinja2, apto para agentes multi-paso.
- Capacidades multilingues limitadas a ingles y chino (`en`, `zh`) segun los metadatos del modelo.
- Plantilla de chat Jinja2 embebida en el GGUF (4.766 caracteres, compatible con `--jinja`) con prompt de sistema por defecto.
- Contexto de razonamiento y cadena de pensamiento (CoT) como modo por defecto (`enable_thinking=true`).
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional local: el modelo se ejecutaria via Ollama o LM Studio integrado en una aplicacion de escritorio para chats multi-turno, aprovechando su contexto de un millon de tokens para mantener el historial completo de la conversacion sin truncar.
- Agente con herramientas en entornos de desarrollo: usando la plantilla Jinja2 con bloque `<tools>` y `--jinja`, el modelo puede invocar funciones (buscar en ficheros, ejecutar comandos, consultar APIs) en flujos multi-paso; es adecuado por el soporte nativo de tool calling en la plantilla.
- Analisis de documentos extensos en ingles o chino: la ventana de 1.048.576 tokens permite cargar libros completos, informes o repositorios de codigo de gran tamano en un solo prompt.
- Razonamiento matematico y de codigo en local: con `thinking_effort=high` el modelo destina mas tokens al canal de razonamiento, util para resolver problemas tipo GSM8K o tareas de programacion en Python sin enviar datos a la nube (licencia Apache 2.0 y pesos descargables).
- Despliegue en portatil o workstation sin GPU dedicada: con cuantizacion Q4_K_M y llama.cpp en CPU, un modelo de 4,11B puede ejecutarse con RAM modesta, sirviendo como asistente offline.
- Prototipado rapido en I+D: al cargar directamente con `llama.cpp` u Ollama sin servidor GPU, un equipo puede validar prompts, plantillas Jinja2 y estrategias de razonamiento con coste de infraestructura nulo.
- Generacion de codigo asistida en IDE: integrar el modelo como backend de autocompletado o generacion de snippets en Python usando los datos de calibracion de codigo que el cuantizador empleo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q8_0 (pesos 4,11B ~ 4,1 GB + overhead), ~3,5 GB en Q6_K, ~3,0 GB en Q5_K_M y ~2,6 GB en Q4_K_M, mas overhead de contexto KV (que crece con la ventana usada; no se conoce el tamano por token del contexto en la documentacion).
- GPU recomendadas para Q8_0: NVIDIA RTX 3060 6 GB o superior (RTX 4070, RTX 4090, A100, H100). Para Q4_K_M cabe en GPUs de 4 GB como GTX 1650, RTX 3050 4 GB o RX 6500 XT.
- Cabe en GPU de consumo: si, en la mayoria de RTX 30/40 y GPUs AMD modernas con 4-8 GB de VRAM, y en configuracion CPU+RAM sin GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con pesos safetensors del modelo base (repo no GGUF).
- Latencia y throughput estimados: no disponible. Los parametros de generacion por defecto son `temperature=1.0`, `top_p=0.95`, `top_k=-1`, `repetition_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-GGUF (este) | 4,11B | 1.048.576 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) + i1-GGUF |
| Modelos comparables de 4B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria; el desarrollador XHToken/Spark2_5 no figura en las fuentes consultadas, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card no publica datos de entrenamiento, composicion del dataset ni detalles de arquitectura; la evaluacion tecnica del modelo es limitada.
- Idiomas soportados solo ingles y chino (`en`, `zh`); el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion y de razonamiento incorrecto en modo `thinking_effort=high` con contextos muy largos: no hay benchmarks publicados que cuantifiquen fiabilidad.
- El contexto nominal de 1.048.576 tokens puede no ser efectivo en su totalidad (efectividad del contexto largo no verificada); el KV cache a esa longitud puede consumir grandes cantidades de memoria.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias; conviene revisar la licencia del modelo base XHToken/Spark-X2.6-4B (la model card indica apache-2.0, aunque las tags mencionan `custom_code`).
- El tag `custom_code` implica que la arquitectura requiere codigo personalizado en transformers; llama.cpp solo la soporta si el archivo GGUF esta correctamente convertido (no verificable desde la ficha).
- Requiere plantilla Jinja2 (`--jinja`) para que funcionen el tool calling y el modo de razonamiento; sin ella, el comportamiento puede degradarse.
- El `qwen`/`llama`-like sampling por defecto (`temperature=1.0`) puede producir respuestas creativas o inconsistentes si no se ajusta a tareas deterministas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio i1-GGUF (cuantizacion iQuants): https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion (OpenHermes-2.5): https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de calibracion (GSM8K): https://huggingface.co/openai/gsm8k
- Dataset de calibracion (Python code instructions): https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca
