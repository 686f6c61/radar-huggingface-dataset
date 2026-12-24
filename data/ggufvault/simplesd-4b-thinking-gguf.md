# ggufvault/SimpleSD-4B-thinking-GGUF

## Resumen

SimpleSD-4B-thinking-GGUF es la version cuantizada en formato GGUF del modelo apple/SimpleSD-4B-thinking, un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen/Qwen3-4B-Thinking-2507 mediante un proceso de auto-destilacion (self-distillation) orientado a generacion de codigo. La cuantizacion la ha realizado el usuario ggufvault aplicando el metodo estatico K-Quant de llama.cpp en los niveles Q6_K, Q5_K_M y Q4_K_M, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El modelo base emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 262.144 tokens y una plantilla de chat ChatML compatible con modo thinking y con tool calling. Su relevancia practica reside en que ofrece capacidad de razonamiento y codigo de un modelo de 4B en un unico archivo GGUF de bajo peso, con mejoras reportadas de +3,3 a +4,4 puntos en benchmarks de codigo (LiveCodeBench v5 y v6) frente al Qwen3-4B-Thinking-2507 original.

La licencia apple-amlr y la ausencia de datos sobre idiomas soportados o benchmarks del modelo cuantizado son limitaciones importantes a tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso, familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (quantized), biblioteca transformers/llama.cpp |
| Tamano del repositorio | 9,0 GB |
| Modelo base | apple/SimpleSD-4B-thinking (linaje: Qwen/Qwen3-4B-Thinking-2507) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.049 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat, tool, codigo y CoT) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen3ForCausalLM de 4,02B parametros, descendiente de Qwen/Qwen3-4B-Thinking-2507. Sobre esa base, apple aplico un proceso de auto-destilacion (self-distillation) que, segun las cifras copiadas de la model card, mejora el rendimiento en tareas de generacion de codigo evaluadas con LiveCodeBench v5 y v6. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

La cuantizacion de este repositorio se ha realizado con llama.cpp mediante K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) calibrados sobre un corpus hibrido denominado bartowski_v6, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo, lo que busca minimizar la degradacion de esos dominios tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de modo thinking (etiquetas think) heredado de Qwen3-4B-Thinking-2507.
- Generacion de codigo, con mejoras reportadas en LiveCodeBench v5 y v6 frente al modelo base.
- Razonamiento matematico con cadena de pensamiento, reforzado por la inclusion de gsm8k en el corpus de calibracion.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>` definidas en la plantilla Jinja2 embebida.
- Soporte de multi-step tool calling: la plantilla gestiona respuestas de herramienta (`<tool_response>`) y multiples pasos de llamada.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub no esta informado).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en entornos sin conexion a la nube usando Ollama o LM Studio, gracias a sus cuantizaciones Q4_K_M y Q5_K_M que reducen el peso a un rango manejable en portatiles y estaciones de trabajo.
- Agente con tool calling en pipelines de automatizacion: la plantilla ChatML con etiquetas `<tool_call>` y `<tools>` permite integrar el modelo en flujos que invocan APIs o funciones externas, con soporte de multi-step reasoning para encadenar llamadas.
- Razonamiento matematico asistido: el modo thinking y el entrenamiento con datos de gsm8k lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de analisis tecnico.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas sin truncar el contexto.
- Chatbot de atencion al cliente autoalojado: la plantilla ChatML y el soporte conversacional multi-turno permiten desplegar un asistente en infraestructura propia con Open WebUI o Jan, evitando el envio de datos a terceros.
- Evaluacion e investigacion de tecnicas de cuantizacion: el repositorio incluye tres niveles K-Quant calibrados con un corpus documentado, lo que facilita comparar la degradacion de calidad entre Q6_K, Q5_K_M y Q4_K_M en tareas de codigo y razonamiento.
- Generacion de codigo en CI/CD: el modelo puede integrarse como paso de revision o generacion de tests en pipelines que ejecutan llama.cpp en servidores con GPU modesta, dada su huella de memoria reducida.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del modelo base antes de la cuantizacion, copiados de la model card de apple/SimpleSD-4B-thinking:

| Modelo | LCBv6 pass@1 | LCBv6 pass@5 | LCBv5 pass@1 | LCBv5 pass@5 |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 54,5 | 67,5 | 59,6 | 70,3 |
| SimpleSD-4B-thinking (este modelo, pre-cuantizacion) | 57,8 (+3,3) | 71,4 (+3,9) | 63,1 (+3,5) | 74,7 (+4,4) |

No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas (Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible. Tampoco hay datos de MMLU, HumanEval, GSM8K ni otras evaluaciones generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q4_K_M, 5,5 GB en Q5_K_M y 6,5 GB en Q6_K (estimacion basada en 4,02B parametros y el tamano del repositorio de 9,0 GB con tres cuantizaciones; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M y Q5_K_M; 12 GB o mas para Q6_K con contexto largo. Modelos como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son adecuados, aunque el modelo esta claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M; con contexto de 262K tokens la memoria KV cache crecera de forma significativa y puede requerir cuantizacion de la cache o GPUs con mas VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. No se menciona soporte de vLLM ni TGI para estos archivos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleSD-4B-thinking-GGUF (este) | 4,02B | 262.144 | LCBv6 pass@1 57,8; LCBv5 pass@1 63,1 (pre-cuantizacion) | apple-amlr | GGUF en Hugging Face |
| Qwen3-4B-Thinking-2507 | 4,02B (aprox.) | 262.144 (segun linaje) | LCBv6 pass@1 54,5; LCBv5 pass@1 59,6 | no disponible en la informacion | Hugging Face |
| apple/SimpleSD-4B-thinking | 4,02B | 262.144 | Mismas cifras que este modelo (es su base) | apple-amlr | Hugging Face (pesos originales) |

No se dispone de datos sobre otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: es una licencia especifica de Apple cuyos terminos no se detallan en la informacion disponible; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del ingles o del chino, idiomas habituales en la familia Qwen3.
- Riesgo de alucinacion: como todo modelo de 4B, puede generar contenido plausible pero incorrecto, especialmente en contextos largos o tareas de razonamiento complejo.
- Degradacion por cuantizacion: no hay benchmarks publicados de las versiones Q4_K_M, Q5_K_M y Q6_K; las cifras de LiveCodeBench corresponden al modelo sin cuantizar.
- Contexto de 262.144 tokens: aunque es nominal, el rendimiento real en contextos muy largos puede degradarse y la memoria KV cache necesaria es considerable.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni validacion independiente de la calidad de las cuantizaciones.
- Modelo de 4B: capacidad limitada para tareas de razonamiento muy complejo o generacion de codigo en dominios especializados frente a modelos de mayor tamano.
- La model card no documenta sesgos conocidos; se recomienda evaluar sesgos antes de desplegarlo en aplicaciones sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SimpleSD-4B-thinking-GGUF
- Modelo base: https://huggingface.co/apple/SimpleSD-4B-thinking
- Linaje Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/SimpleSD-4B-thinking-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
