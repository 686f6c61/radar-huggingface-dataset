# ggufvault/Nanbeige4-3B-Thinking-2511-GGUF

## Resumen
Nanbeige4-3B-Thinking-2511-GGUF es la distribucion cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2511, publicada por ggufvault una vez finalizada la release oficial del modelo base. Hereda de este su arquitectura LlamaForCausalLM con 3.933.637.120 parametros de pesos completos y una ventana de contexto de 65.536 tokens, lo que lo sitúa en la gama de 4B orientada a razonamiento explicito con etiquetas think y a inferencia local en hardware de consumo. La cuantizacion Lee el modelo original y lo convierte a bloques K-Quants estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) mediante llama.cpp, de modo que pueda cargarse directamente en Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de centro de datos.

El problema que resuelve es la brecha entre un modelo de razonamiento de 4B y la capacidad de ejecutarlo en portatiles o servidores sin GPU. Con las cuantizaciones K-Quants staticas y una calibracion multirregimen (chat, tool calling, matematicas chain-of-thought y codigo), se obtienen ficheros que equilibran calidad y huella de memoria, manteniendo la plantilla ChatML y el soporte de tool calling del modelo original. Es relevante ahora porque la familia Nanbeige cuenta con base de datos evaluativa propia y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales y hace atractivo integrar este GGUF en despliegues ligeros de agentes, asistentes y pipelines de codigo.

La ficha recoge tanto las especificaciones del repo cuantizado (parametros, cuantizaciones disponibles, formato) como las del modelo base (arquitectura, contexto, plantilla de chat ChatML y referencias de benchmark) tal como aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 3.933.637.120 (3,93B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos, llama.cpp); edicion i1 con IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4-3B-Thinking-2511 es un transformer decoder-only de la familia LlamaForCausalLM con 3,93B parametros, ventana de 65.536 tokens y una version "Thinking" pensada para emitir cadenas de razonamiento internas con etiquetas think. El repo GGUF no reentrena el modelo: convierte el peso original a cuantizaciones K-Quants estaticas con llama.cpp, empleando como corpus de calibracion el conjunto "bartowski_v6 — GGUFVault v6 Hybrid", quemezcla el `calibration_datav5.txt` de Bartowski con `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca` para cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

La plantilla de chat embebida en el GGUF (`tokenizer.chat_template`) es ChatML estilo Qwen, compatible con razonamiento: roles marcados por `<|im_start|>` y `<|im_end|>`, bloque `<tools>...</tools>` con los esquemas JSON y respuesta de funcion con `<tool_call>...</tool_call>`. El system prompt por defecto del modelo original indica que es un asistente de llamada a funciones cuando hay herramientas disponibles, y cuando no las hay describe a Nanbeige como un LLM desarrollado por BOSS直聘. El repo tambien indica que la plantilla es `--jinja` ready, es decir, lista para usarse con plantillas Jinja en llama.cpp.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto de 65.536 tokens.
- Modo razonamiento explicito mediante etiquetas think, orientado a problemas de matematicas y logica paso a paso.
- Tool calling / function calling: la plantilla define un bloque `<tools>` en JSON y el formato de salida `<tool_call>` con `name` y `arguments`, adecuado para agentes de varios pasos.
- Razonamiento multi-paso con cadenas de tool calls y consultas de seguimiento (el template gestiona `multi_step_tool` y ultimo indice de consulta).
- Generacion de codigo: el corpus de calibracion incluye instrucciones de Python, y el modelo base esta orientado a usos generales de desarrollo junto con chat.
- Capacidades multilingues: solo ingles y chino segun la metadata (en, zh).
- Compatibilidad con inferencia en llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante ficheros GGUF.

## Casos de uso
- Asistente de razonamiento local en portatil o estacion de trabajo sin GPU dedicada: cargando Q4_K_M con llama.cpp u Ollama se obtiene un modelo de 4B con modo pensamiento y 64K de contexto, adecuado para analisis largos sin depender de la nube.
- Gestion de conversaciones largas con documentos: la ventana de 65.536 tokens permite analizar manuales, logs o contratos extensos en una sola pasada manteniendo el modo razonamiento activo.
- Automatizacion de agentes de atencion al cliente en ingles y chino: el soporte de tool calling y el bloque `<tools>` de la plantilla permiten exponer al modelo APIs de consulta (pedidos, tickets, busqueda) y encadenar varias llamadas antes de responder.
- Generacion asistida de codigo en editores y plugins con LM Studio/Jan: el modelo responde con bloques de codigo y razonamiento, y la cuantizacion Q5_K_M o Q6_K reduce la perdida de calidad frente a Q4_K_M.
- Pipelines de matematicas y analisis paso a paso en educacion o validacion interna: el modo thinking y la calibracion sobre gsm8k favorecen problemas escolares de varios pasos y comprobaciones de razonamiento.
- Evaluacion offline de productos LLM en entornos sin internet: el GGUF permite desplegar el modelo dentro de redes aisladas mediante llama.cpp con servidor HTTP, sin exponer datos a terceros.
- Integracion con Open WebUI y Jan para prototipado interno: ofrece un modelo 4B con tool calling y chat multi-turno listo para probar usuario/agente dentro de interfaces web ya existentes.
- Clasificacion y resumen bilingue ingles/chino: muy util en contactos con proveedores o clientes de China que requieran resumen o extraccion de informacion en ambos idiomas.

## Benchmarks y rendimiento
El repo cuantizado no publica resultados numericos de benchmarks; incluye dos figuras (`nbg.png` y `nbg_performance.png`) copiadas del modelo base. En la informacion disponible no hay cifras desglosadas de MMLU, HumanEval ni GSM8K para anotar en tabla.

| Benchmark | Nanbeige4-3B-Thinking-2511 | Q8_0 / Q6_K / Q5_K_M / Q4_K_M |
|---|---|---|
| MMLU | no disponible en texto (solo figura) | no disponible |
| HumanEval | no disponible en texto | no disponible |
| GSM8K | no disponible en texto | no disponible |
| Cualquier otro | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible salvo las figuras referenciadas del modelo base, cuyo contenido numerico no se ha facilitado.

## Requisitos de hardware
- VRAM aproximada de inferencia, segun cuantizacion: Q4_K_M ronda los 2,5-3,0 GB; Q5_K_M en torno a 3,0-3,5 GB; Q6_K sobre 3,5-4,0 GB; Q8_0 aproximadamente 4,5-5,0 GB (cifras orientativas, calculadas a partir de los 3,93B parametros y la sobrecarga de contexto).
- Con 8 GB de VRAM se manejan Q8_0 y contextos muy amplios; con 4-6 GB son viables Q5_K_M y Q6_K; en portatiles con 8-16 GB de RAM se puede ejecutar Q4_K_M en CPU sin problema.
- Cabe en GPU de consumo: si, incluidas RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y Apple Silicon con 16 GB o mas; en GPUs integradas se recomienda Q4_K_M en llama.cpp.
- Opciones de despliegue: llama.cpp (servidor HTTP integrado), Ollama, LM Studio, Jan, Open WebUI, y firma compatible con endpoints OpenAI gracias a la etiqueta `endpoints_compatible` del Hub.
- Latencia y throughput: no disponibles; por tamano de 4B en cuantizacion K-Quant y hardware consumer se espera en el entorno de decenas de tokens por segundo con Q4_K_M en GPU media y menos con Q8_0, pero no hay mediciones publicadas.

## Comparativa con modelos similares
Datos disponibles solo para el propio modelo; las alternativas de la misma categoria (4B con modo razonamiento, como Qwen3-4B-Thinking, Llama-3.2-3B-Instruct o Phi-4-mini) no se han incluido en la informacion proporcionada, por lo que se comparan campos que si aparecen en el repo.

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511 (GGUF) | 3,93B | 65.536 | Apache 2.0 | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) |
| Nanbeige4-3B-Base | no disponible en texto | no disponible | no disponible | safetensors (upstream) |
| Alternativas 3-4B con modo thinking | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo contra modelos similares en la informacion disponible; la comparativa se limita a las especificaciones del modelo base y del repo GGUF.

## Limitaciones y advertencias
- Idiomas restringidos a ingles y chino: el soporte de castellano no esta garantizado y el system prompt por defecto al no haber system message viene en chino, lo que puede desplazar el tono en conversaciones en castellano.
- El modelo base integra un sesgo propio de su entrenamiento (mencion explicita a BOSS直聘 en la plantilla por defecto); conviene sobreescribir el system prompt en produccion.
- Riesgo de alucinacion tipico de modelos 4B en tareas de razonamiento largo y tool calling anidado; conviene validar argumentos JSON antes de ejecutar herramientas.
- La cuantizacion Q4_K_M introduce perdida de calidad medible respecto a Q8_0, especialmente en cadenas de razonamiento y llamadas a funciones con argumentos complejos.
- La ventana de 65.536 tokens se reduce en la practica segun la cuantizacion y el backend: en llama.cpp la memoria KV crece con el contexto y puede exigir offload parcial a RAM.
- El repo GGUF no incluye evaluaciones propias por cuantizacion; las figuras heredadas del modelo base solo son referencia general.
- Aunque la licencia Apache 2.0 permite uso comercial, el repo cuantizado puede arrastrar condiciones de redistribucion del formato GGUF de llama.cpp; conviene conservar copia de la licencia upstream junto al modelo.
- El tokenizador y la plantilla estan pensados para `--jinja` en llama.cpp; otros runtimes (Ollama, LM Studio) pueden reinterpretar los stop tokens (`<|im_end|>`, `<|im_start|>`) de forma distinta y afectar la salida.

## Enlaces
- Repo GGUF cuantizado: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Modelo base Thinking 2511: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Modelo base previo: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Edicion i1 con cuantizaciones IQ: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime referenciado): https://github.com/ggml-org/llama.cpp
