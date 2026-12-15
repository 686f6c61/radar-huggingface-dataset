# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF

## Resumen
Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF es una cuantizacion GGUF del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, un fine-tune de 9,41 mil millones de parametros derivado de la familia Qwen3.5. El repositorio lo publica ggufvault y esta orientado a la inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones no lineales IQ4_NL e IQ4_XS con protección de tensores de embedding y salida en Q8_0.

El modelo no es una cuantizacion generica: combina una arquitectura Qwen3_5ForConditionalGeneration con un ajuste fino orientado a escritura creativa y generacion de ficcion, con etiquetas think que permiten modos de razonamiento explícito. Su valor practico es ofrecer un checkpoint de ~9B parametros con licencia Apache 2.0, bilingue ingles-chino, empaquetado en GGUF con plantilla ChatML y soporte de tool calling, lo que facilita el despliegue en hardware de consumo.

El repositorio tiene un tamano total de 12,8 GB y fue creado el 15 de diciembre de 2026. La informacion disponible sobre benchmarks y datos de entrenamiento del fine-tune es limitada, por lo que esta ficha se centra en lo verificable en la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (con tensores de salida y embedding en Q8_0); versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Modelo base | DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED |
| Linea de ascendencia | trohrbaugh/Qwen3.5-9B-heretic-v2 |
| Tamano del repositorio | 12,8 GB |
| Metodo de cuantizacion | IQ no lineal con calibracion iMatrix (corpus bartowski_v6) |

## Arquitectura y entrenamiento
La arquitectura corresponde a Qwen3_5ForConditionalGeneration, un transformer de 9,41B parametros perteneciente a la familia Qwen3.5. No se dispone de datos sobre numero de capas, dimensiones de atencion, mecanismos de atencion lineal o decodificacion especulativa en la informacion proporcionada. El modelo es un fine-tune de DavidAU sobre trohrbaugh/Qwen3.5-9B-heretic-v2, con el nombre "HERETIC-UNCENSORED" indicando un ajuste orientado a reducir rechazos y restricciones de contenido, y "Claude-4.6-HighIQ-THINKING" apuntando a un estilo de respuesta con razonamiento extendido.

La cuantizacion se realizo con llama.cpp usando iMatrix y un corpus de calibracion denominado GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo, lo que busca preservar el comportamiento en esas areas tras la cuantizacion. No se informa del numero de tokens de entrenamiento del fine-tune original ni de si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Escritura creativa y de ficcion: generacion de tramas, subtramas, escenas y continuacion de historias (segun los tags del repositorio).
- Modo de razonamiento explicito mediante etiquetas think, heredado del ajuste "THINKING".
- Soporte de tool calling / function calling con formato `<tool_call>` documentado en la model card.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con plantilla Jinja2 que incluye manejo de contenido multimodal (imagenes y video) en la definicion de la plantilla, aunque no se confirma que el modelo tenga vision operativa.
- Inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Perfil "uncensored" orientado a reducir rechazos en contenido creativo.

## Casos de uso
- Escritura de ficcion y novelas: el modelo esta ajustado especificamente para generacion de tramas, subtramas y continuacion de escenas, por lo que puede usarse como asistente de escritura con prompts largos de contexto narrativo y plantilla ChatML.
- Generacion de guiones y storytelling interactivo: su perfil creativo y el modo de razonamiento con etiquetas think permiten mantener coherencia argumental en conversaciones multi-turno.
- Asistente local de codigo: el corpus de calibracion incluye iamtarun/python_code_instructions_18k_alpaca y el modelo soporta tool calling, lo que lo hace util en entornos de desarrollo con llama.cpp u Ollama para autocompletado y explicacion de codigo.
- Razonamiento matematico asistido: la inclusion de openai/gsm8k en la calibracion sugiere capacidad para problemas de aritmetica y razonamiento paso a paso, aprovechable en tutoria o resolucion de ejercicios.
- Chatbot bilingue ingles-chino: para aplicaciones de atencion al cliente o soporte en esos dos idiomas, desplegable en local sin dependencia de API externa.
- Prototipado de agentes con function calling: el formato `<tool_call>` documentado permite integrar el modelo en pipelines de agentes que invocan herramientas externas, con la ventaja de ejecucion local y licencia Apache 2.0.
- Generacion creativa sin filtros en entornos controlados: el ajuste "uncensored" lo hace adecuado para investigacion sobre sesgos, red teaming o escritura de contenido adulto en contextos donde se asume la responsabilidad editorial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion (bartowski_v6) y no incluye metricas como MMLU, HumanEval o GSM8K para este checkpoint cuantizado ni para el modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: con cuantizacion IQ4_NL o IQ4_XS, el peso del modelo ronda los 5-6 GB, mas overhead de contexto KV; se estima un consumo total de 6-8 GB para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando IQ4_XS; con 6 GB puede requerir contexto reducido u offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja2 lista para --jinja.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF | 9,41B | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Fine-tune creativo uncensored, bilingue en/zh |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | 9,41B | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9B | no disponible | no disponible | no disponible | Linea de ascendencia del fine-tune |
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF | 9,41B | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quant estandar del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- El ajuste "uncensored" reduce los rechazos de contenido, lo que implica mayor riesgo de generar material inapropiado, sesgado o danino; requiere supervision y politicas de uso claras en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La plantilla Jinja2 menciona imagenes y video, pero no se confirma que el modelo tenga capacidades de vision operativas; no asumir multimodalidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la linea de ascendencia deben verificarse por si imponen restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- El nombre del modelo referencia "Claude-4.6", pero no hay indicacion de que sea un modelo de Anthropic; es un fine-tune de Qwen3.5 con ese nombre comercial.
- No se dispone de informacion sobre el proceso de entrenamiento del fine-tune (datos, RLHF/DPO), lo que limita la evaluacion de su calidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linea de ascendencia: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repositorio de cuantizaciones K-quant: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
