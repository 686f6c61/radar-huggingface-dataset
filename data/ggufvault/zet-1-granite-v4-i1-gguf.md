# ggufvault/zet-1-granite-v4-i1-GGUF

## Resumen

zet-1-granite-v4-i1-GGUF es la version cuantizada en formato GGUF del modelo dryson/zet-1-granite-v4, un modelo de lenguaje de 3,66 mil millones de parametros derivado de ibm-granite/granite-4.2-3b y afinado mediante fusion de modelos (merged-model) por el autor dryson. La cuantizacion la publica ggufvault, un repositorio especializado en conversiones GGUF optimizadas con iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) pensadas para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura GraniteForCausalLM con una ventana de contexto de 131.072 tokens y una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas (tool calling). Su licencia Apache 2.0 y su tamano compacto lo convierten en una opcion practica para despliegue en hardware de consumo, orientada a tareas de revision de codigo, correccion de errores y conversacion multi-turno con contexto largo.

La relevancia actual del modelo radica en combinar un contexto de 128K con cuantizaciones no lineales de bajo bit (IQ3_M, IQ4_XS, IQ4_NL) que reducen el peso en disco a un rango aproximado de 1,5 a 2,5 GB, permitiendo ejecutar un modelo de calidad Granite en GPUs consumer y portatiles sin perder la proteccion de tensores criticos (embeddings y salida en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/zet-1-granite-v4-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | dryson/zet-1-granite-v4 |
| Linaje upstream | ibm-granite/granite-4.2-3b |
| Tamano del repositorio | 6,6 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 9.012 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=1.0, top_p=0.95 |
| Perfil de cuantizacion | Tensor-protected (`sota_protect`, corpus de referencia `bartowski_v6`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GraniteForCausalLM, un transformer decoder-only de 3,66B de parametros con ventana de contexto de 131.072 tokens. Hereda el diseno de ibm-granite/granite-4.2-3b, del que procede el linaje upstream, y ha sido sometido a un proceso de fusion de modelos (merged-model) por dryson para producir la variante zet-1-granite-v4. La plantilla de chat es ChatML con soporte de modo de razonamiento (etiquetas think) y de llamadas a funciones mediante bloques `<tool_call>`, lo que indica que el afinado incluye datos de conversacion, uso de herramientas y razonamiento encadenado.

No se dispone de datos publicados sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de preentrenamiento ni la existencia de fases de RLHF o DPO en la informacion proporcionada. La cuantizacion GGUF se ha realizado con llama.cpp empleando iMatrix y un corpus de calibracion denominado GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus estratifica dominios de conversacion multi-turno, llamadas a herramientas, matematicas con cadena de pensamiento y fragmentos de codigo, lo que sugiere un perfil de uso orientado a asistencia de codigo y agentes conversacionales. La cuantizacion incluye proteccion de tensores criticos (`sota_protect`) con embeddings y capa de salida en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con modo de pensamiento (etiquetas think) y control de esfuerzo mediante parametros `enable_thinking`, `low_effort` y `reasoning_effort`.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` y plantilla Jinja con seccion `# Tools`.
- Capacidad de agentes y razonamiento multi-paso derivada del formato de herramientas y del modo de pensamiento.
- Enfoque especifico en revision de codigo y correccion de errores (tags `code-review`, `bugfix`).
- Razonamiento matematico y cadenas de pensamiento (el corpus de calibracion incluye gsm8k).
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Revision de codigo automatizada en pipelines de CI: el modelo puede analizar diffs y sugerir correcciones aprovechando su enfoque en code-review y bugfix, con 128K de contexto para revisar ficheros completos o varios ficheros en una sola pasada.
- Asistente de correccion de errores en IDE: integrado via Ollama o llama.cpp, el modelo recibe el fragmento de codigo y el mensaje de error y devuelve una propuesta de parche, aprovechando el formato ChatML y el bajo consumo de VRAM de las cuantizaciones IQ.
- Agente conversacional con tool calling: la plantilla incluye soporte de `<tools>` y `<tool_call>`, por lo que puede invocar funciones externas (busqueda, calculo, consultas a API) en flujos de agentes multi-paso.
- Atencion al cliente con contexto largo: los 131.072 tokens permiten mantener historiales extensos de conversacion sin truncar, util en soporte tecnico con multiples interacciones.
- Razonamiento matematico asistido: el modo de pensamiento y los datos de calibracion con gsm8k permiten resolver problemas paso a paso, ajustando el esfuerzo de razonamiento con `reasoning_effort`.
- Despliegue local en portatil o estacion de trabajo: las cuantizaciones IQ3_M e IQ4_XS caben en GPUs consumer de 4-8 GB, permitiendo uso offline en LM Studio, Jan o Open WebUI sin depender de la nube.
- Generacion de documentacion tecnica y resumenes de repositorios: con 128K de contexto puede procesar READMEs, ficheros de configuracion y documentacion extensa en una sola llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para IQ3_M, 2-2,5 GB para IQ4_XS e IQ4_NL (estimacion a partir de 3,66B parametros y bit-depth de las cuantizaciones; no se proporcionan cifras oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones IQ; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en GPUs de 4 GB o mas con las cuantizaciones IQ3_M e IQ4_XS; con Q8_0 o Q6_K del repo hermano se requiere mas VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas soportadas segun la model card); el formato GGUF es compatible con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles.
- Nota: el contexto de 131.072 tokens incrementa el consumo de memoria KV cache proporcionalmente a la longitud de la secuencia; para contextos muy largos se recomienda cuantizar la KV cache o reducir la ventana efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| zet-1-granite-v4-i1-GGUF (este) | 3,66B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face, llama.cpp, Ollama, LM Studio |
| ibm-granite/granite-4.2-3b (upstream) | ~3B | no disponible en la informacion | Apache 2.0 (heredada) | safetensors | Hugging Face |
| dryson/zet-1-granite-v4 (base sin cuantizar) | 3,66B | 131.072 (heredado) | Apache 2.0 | safetensors | Hugging Face |
| ggufvault/zet-1-granite-v4-GGUF (K-Quants) | 3,66B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Granite 4.2, es previsible que herede los sesgos del modelo base, pero no se documentan explicitamente.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; como todo modelo de 3,66B, el riesgo de alucinacion en tareas factuales es relevante y debe mitigarse con verificacion externa.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto de 131.072 tokens puede degradar la calidad en ventanas muy largas y aumenta el consumo de memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base (dryson/zet-1-granite-v4) y del upstream (ibm-granite/granite-4.2-3b) por si anaden terminos adicionales.
- Caveat de cuantizacion: las cuantizaciones IQ de bajo bit (especialmente IQ3_M) introducen perdida de precision que puede afectar a tareas de razonamiento o codigo; para produccion con requisitos altos se recomienda Q4_K_M o superior del repo hermano.
- El modelo es una fusion (merged-model) sin documentacion detallada del proceso de fusion ni de los datasets de afinado, lo que dificulta auditar su comportamiento.
- No se han publicado evaluaciones de seguridad, toxicidad ni jailbreak en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Modelo base: https://huggingface.co/dryson/zet-1-granite-v4
- Linaje upstream: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repo hermano con K-Quants: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
