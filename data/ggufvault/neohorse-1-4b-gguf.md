# ggufvault/NeoHorse-1-4B-GGUF

## Resumen

NeoHorse-1-4B es un modelo de lenguaje de 4,21 mil millones de parametros desarrollado por TokenRhythm, cuya arquitectura declarada es `Qwen3_5ForCausalLM` (`qwen3_5_text`), con un linaje upstream que la model card atribuye a Qwen/Qwen3.5-4B. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por ggufvault, un tercero que convierte los pesos originales a formatos estaticos K-Quant para su uso en entornos locales.

El modelo esta orientado a generacion de texto conversacional, razonamiento, codigo, instrucciones y uso de herramientas (tool calling), con una ventana de contexto maxima declarada de 262.144 tokens y una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think). La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4B con contexto muy largo en hardware de consumo mediante llama.cpp, Ollama o LM Studio, sin depender de infraestructura de servidor.

La publicacion es reciente (creada y actualizada el 27 de diciembre de 2026) y no registra descargas ni valoraciones en el momento de redactar esta ficha, por lo que no existen datos de calidad independientes para la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal |
| Parametros totales | 4.205.751.296 (~4,21B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-Quants); variantes iMatrix en repo separado `ggufvault/NeoHorse-1-4B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp); repo con `library_name: transformers` |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, con soporte `--jinja` |
| Tokens de parada | `<|im_start|>`, `<|im_end|>` |
| Tamano del repositorio | 14,5 GB |
| Modelo base | TokenRhythm/NeoHorse-1-4B |
| Lineaje upstream declarado | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Qwen3_5ForCausalLM`, es decir, un transformer causal de tipo decoder-only perteneciente a la familia de plantillas `qwen3_5_text`. No se especifican en la informacion disponible el numero de capas, la dimension del modelo, el tipo de atencion (estandar o con mecanismos de atencion lineal/GQA), ni si se emplea alguna innovacion como decodificacion especulativa. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si el ajuste posterior incluyo RLHF, DPO u otro esquema de alineamiento.

Lo unico documentado sobre datos es el corpus de calibracion empleado por el cuantizador ggufvault para generar los GGUF: el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla estratificada de chat multi-turno, function/tool calling, cadenas de razonamiento matematicas y codigo Python. Es importante señalar que este corpus afecta a la conversion a cuantizacion, no al entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en modo multi-turno con plantilla ChatML.
- Razonamiento con modo "thinking-ready": la plantilla admite etiquetas think para separar razonamiento interno de la respuesta final.
- Generacion de codigo, con el tag `coding` en la model card.
- Resolucion de problemas matematicos, evidenciado por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Tool calling / function calling: la plantilla documenta un bloque `<tools>` con JSON y emision de llamadas en bloques `<tool_call>`.
- Seguimiento de instrucciones (instruction-following) y uso en entornos agenticos (`agentic`).
- Compatibilidad con endpoints y herramientas del ecosistema: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- La plantilla Jinja incrustada incluye logica de conteo y marcado de imagenes y videos (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), heredada de la plantilla del modelo upstream. Sin embargo, la model card de esta version GGUF no declara capacidades multimodales en el pipeline (que es `text-generation`), por lo que debe considerarse una caracteristica de la plantilla y no una capacidad confirmada de este checkpoint.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Asistente conversacional local con contexto largo: con 262.144 tokens de ventana, el modelo puede mantener historiales extensos o cargar documentacion completa de proyecto sin truncado agresivo, lo que resulta util para chat tecnico en un portatil o estacion de trabajo sin GPU dedicada.
- Agente de tool calling en automatizacion interna: la plantilla documenta la emision de llamadas a funciones en formato JSON dentro de bloques `<tool_call>`, lo que permite orquestar APIs (consulta de bases de datos, envio de correo, operaciones sobre ficheros) desde un runtime local como Ollama.
- Generacion de codigo integrada en el editor: los tags `coding` y las variantes de cuantizacion Q4_K_M/Q5_K_M permiten servir el modelo en herramientas tipo LM Studio o continuar.dev en una workstation con 8-16 GB de VRAM.
- Razonamiento sobre repositorios grandes: la combinacion de ventana de 256K tokens y modo thinking permite analizar varios ficheros de codigo a la vez, resumir arquitecturas o detectar problemas de integracion en un proyecto mediano.
- Prototipado offline de cadenas CoT: el modelo puede usarse en entornos aislados (sin conexion) para generar y validar cadenas de razonamiento sobre tareas matematicas o logicas, empaquetado como GGUF y ejecutado con llama.cpp.
- Soporte a la documentacion tecnica: con plantilla ChatML y modo conversacional, el modelo puede generar borradores de guias, resumir tickets y contestar preguntas frecuentes sobre una base de conocimiento larga cargada en contexto.
- Evaluacion comparativa de cuantizaciones: al publicarse Q8_0, Q6_K, Q5_K_M y Q4_K_M en un mismo repo (y las variantes iMatrix en otro), permite medir degradacion de calidad frente a tamano de fichero en una tarea concreta del usuario.

## Benchmarks y rendimiento

La model card de esta version GGUF no incluye tablas numericas de resultados; se limita a referenciar una figura (`4B_head_fig.jpg`) publicada en el repo del modelo base `TokenRhythm/NeoHorse-1-4B`, cuyos valores concretos no se transcriben en la informacion disponible y, por tanto, no pueden reproducirse aqui.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, en funcion del fichero GGUF elegido): Q8_0 ~4,5-5 GB; Q6_K ~3,5-4 GB; Q5_K_M ~3,2-3,5 GB; Q4_K_M ~2,6-3 GB. A estos valores hay que sumar la cache KV, que crece linealmente con la ventana de contexto empleada; con 256K tokens el consumo de KV puede dominar sobre los propios pesos.
- GPU recomendadas: el modelo cabe en GPU de gama media-alta de consumo y en GPU profesionales. En Q8_0 funciona con holgura en una RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090 24 GB, L40S o A100/H100; en cuantizaciones Q4_K_M cabe en una RTX 3060 12 GB o incluso en tarjetas de 8 GB si se limita la ventana de contexto.
- Ejecucion en CPU: totalmente viable con llama.cpp en CPU moderna (AVX2 o superior), aunque la latencia depende mucho del numero de nucleos y de la longitud del contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es posible servir el GGUF con otros runtimes compatibles (por ejemplo, servidores basados en llama.cpp). No se documenta integracion con vLLM o TGI especificamente para estos GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada (dependera del hardware, de la cuantizacion elegida y de la longitud de contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| NeoHorse-1-4B-GGUF (esta ficha) | ~4,21B | 262.144 tokens | apache-2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Version cuantizada de TokenRhythm/NeoHorse-1-4B; linaje Qwen3.5-4B |
| TokenRhythm/NeoHorse-1-4B (modelo base) | ~4,21B | 262.144 tokens (segun esta model card) | apache-2.0 | safetensors/transformers | Referencia sin cuantizar; rendimiento ligeramente superior pero mayor requisito de VRAM |
| Qwen/Qwen3.5-4B | ~4B (declarado) | no disponible en esta informacion | no disponible en esta informacion | disponible en el Hub de Qwen | Modelo upstream declarado; referencia natural de comparacion |
| ggufvault/NeoHorse-1-4B-i1-GGUF | ~4,21B | 262.144 tokens | apache-2.0 | IQ4_NL, IQ4_XS, IQ3_M y otras | Variantes iMatrix con calibracion ponderada; mismo modelo base |

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero como modelo de 4B sin informacion sobre datos de entrenamiento, cabe esperar sesgos propios de datos web y riesgo de alucinacion en tareas de razonamiento complejo.
- La ventana nominal de 262.144 tokens es grande; sin embargo, la calidad real en contextos muy largos no esta verificada por benchmarks publicados en esta informacion, y la cache KV puede consumir mas memoria que los propios pesos.
- El modo "thinking-ready" depende de que el runtime respete la plantilla ChatML y las etiquetas think; provocar su emision fuera de ese flujo puede degradar la calidad de las respuestas.
- No se documentan idiomas soportados; el uso en castellano no esta validado y el rendimiento puede ser inferior al de modelos multilingues especificos.
- La plantilla Jinja incluye logica de imagenes y videos heredada del upstream, pero este checkpoint es de texto (`pipeline: text-generation`): no cabe suponer capacidad multimodal efectiva.
- La licencia apache-2.0 permite uso comercial, con las obligaciones habituales de atribucion; conviene revisar tambien la licencia del modelo base y del upstream declarado por si difiere.
- Este es un repo de terceros (ggufvault), creado el 27 de diciembre de 2026, sin descargas ni likes; su fiabilidad depende de que la conversion a GGUF sea fiel y de que el corpus de calibracion no introduzca sesgos apreciables. No se ofrece informacion sobre QA de cuantizacion ni evaluaciones comparativas.
- No se debe interpretar que el repositorio ofrezca garantias de continuidad o soporte; el cuantizador no es el autor original del modelo.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/ggufvault/NeoHorse-1-4B-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Variantes iMatrix del cuantizador: https://huggingface.co/ggufvault/NeoHorse-1-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Upstream declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
