# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP es un modelo de lenguaje de tipo transformer con arquitectura propietaria de JetBrains (`MellumForCausalLM`), presentado como modelo denso/MoE híbrido de 12,15B parámetros totales con unos 2,5B parámetros activos por token. Esta ficha corresponde a la versión cuantizada en GGUF publicada por el usuario `ggufvault`, creada el 23 de diciembre de 2026 a partir del checkpoint original de JetBrains, con pesos en formato estático K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo está orientado a tres focos principales: razonamiento con modo thinking, capacidad de agente y uso de herramientas (*tool calling*), y tareas de código y matemáticas. Integra además soporte de MTP (*multi-token prediction*), pensado para decodificación especulativa y para reducir latencia en generación autoregresiva. Su ventana de contexto alcanza los 131.072 tokens (128K), lo que lo sitúa como opción viable para repositorios completos, sesiones de agente largas y análisis de documentos extensos en local.

La relevancia actual reside en que combina un tamaño manejable (12B totales, pero activando solo una fracción) con rendimiento competitivo frente a modelos de referencia como Qwen3.5 9B o Gemma 4 E4B en benchmarks de código, agentes y tool use. La licencia Apache 2.0 facilita su adopción comercial, y la disponibilidad en GGUF lo hace desplegable en hardware de consumo de gama alta sin infraestructura dedicada. No obstante, el soporte idiomático declarado se limita al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer, según checkpoint base; no se detalla en la información si es MoE o híbrida SSM) |
| Parámetros totales | 12,15B |
| Parámetros activos | aproximadamente 2,5B activos por token (deducido de la nomenclatura A2.5B; confirmar en model card de JetBrains) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes estáticas); familia iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `tokenizer.chat_template` embebido, formato ChatML estilo Qwen) |

## Arquitectura y entrenamiento

La información proporcionada identifica la arquitectura como `MellumForCausalLM`, nombre propio del linaje Mellum de JetBrains. El modelo declara 12,15B parámetros totales y la nomenclatura del repositorio indica un régimen de ~2,5B parámetros activos, coherente con una arquitectura dispersa (MoE) o con atención selectiva por bloques. El contexto máximo es de 131.072 tokens. El checkpoint incluye soporte de MTP (*multi-token prediction*), componente clave para la decodificación especulativa nativa, lo que permite generar varios tokens por paso y amortiguar la latencia en cargas interactivas.

La cuantización GGUF la ha realizado `ggufvault` mediante conversión estática K-Quant con llama.cpp, calibrando con el corpus `bartowski_v6` (mezcla híbrida de chat multi-turno, tool calling, código y cadenas de razonamiento). La composición del dataset de calibración incluye `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, usando los parámetros `--chunks 40` y `--chunk 512` (unas 20.480 tokens de calibración). La model card no especifica el número de tokens de entrenamiento previo del modelo base ni si hubo etapas de RLHF o DPO; para esos datos sería necesario consultar la ficha original de JetBrains.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 128K tokens.
- Razonamiento explícito en modo *thinking* (etiquetas think), con bloques internos de cadena de pensamiento antes de la respuesta final.
- Capacidad de código: generación, depuración y resolución de tareas sobre repositorios (validado en el linaje por SWE-bench Verified y LiveCodeBench v6).
- Matemáticas de competición y razonamiento numérico (evaluado en AIME 25/26 y GSM-Plus).
- Soporte de *tool calling* / *function calling* con plantilla ChatML y bloques `<tool_call>` con JSON `{"name":..., "arguments":{...}}`.
- Uso como agente con planificación multi-paso, validado en BFCL v4, WorkBench y ToolHop.
- Decodificación especulativa mediante MTP para reducir la latencia percibida.
- Compatibilidad con Ollama, llama.cpp, LM Studio, Jan y Open WebUI (según la model card).
- Capacidad multilingüe: limitada al inglés según los metadatos (`language: en`).

## Casos de uso

- Generación de código asistida en local: el modelo puede completar funciones, refactorizar módulos o resolver bugs dentro de un editor de código o plugin de IDE que use llama.cpp como backend, manteniendo los datos del desarrollador en su propia máquina.
- Revisión automática de pull requests: integrado en un pipeline de CI/CD, el modelo analiza el diff completo (hasta 128K tokens) y devuelve comentarios de revisión con *tool calls* al sistema de control de versiones.
- Agentes de desarrollo autónomos: con soporte de tool calling y planificación multi-paso, se puede emplear como núcleo de agentes que ejecutan comandos, leen archivos y validan resultados en un sandbox.
- Asistente técnico para documentación interna: el contexto de 128K permite cargar manuales, especificaciones o bases de conocimiento completas para responder preguntas técnicas de forma contextualizada.
- Resolución de problemas matemáticos y analíticos: su rendimiento en AIME y GSM-Plus lo hace apto para tareas educativas como resolución paso a paso de problemas, con salida en modo thinking para auditar el razonamiento.
- Chat técnico en herramientas locales de escritorio (Ollama + Open WebUI): equipo de desarrollo puede tener un asistente sin conexión a servicios en la nube, útil en entornos con requisitos de confidencialidad.
- Evaluación e investigación de decodificación especulativa: investigadores pueden comparar el efecto del MTP frente a una inferencia autoregresiva clásica usando los mismos pesos Q8_0/Q6_K.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base antes de la cuantización; no hay benchmarks específicos de la versión GGUF publicados en la información disponible.

| Benchmark | Mellum2.1 Thinking (12B-A2.5B) | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (pass@1) | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ (pass@1) | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ (pass@1) | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 (exact match) | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus (exact match) | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified (resolved rate) | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 (resolved rate) | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro (resolved rate) | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 (accuracy) | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench (task completion) | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop (accuracy) | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval (accuracy) | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-13 GB en Q8_0, 9-10 GB en Q6_K, 8-9 GB en Q5_K_M y 6,5-7,5 GB en Q4_K_M (cifras orientativas a partir de 12,15B parámetros × bits por peso más overhead del KV-cache). Con contexto de 128K las necesidades se incrementan notablemente; conviene reducir la ventana o cuantizar la caché KV.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 6000 Ada para cargas concurrentes; RTX 4090 / 3090 (24 GB) como máxima opción de consumo razonable para Q8_0 con contexto moderado.
- Cabe en GPU de consumo: RTX 4090, RTX 3090, RTX 4080 (16 GB) con Q4_K_M o Q5_K_M; GPUs de 8 GB pueden ejecutar Q4_K_M con ventana corta.
- Opciones de despliegue: llama.cpp (compilación nativa), Ollama, LM Studio, Jan, Open WebUI. El repositorio declara compatibilidad con el runtime de llama.cpp y los formatos ChatML.
- Latencia y throughput: no disponible en la información proporcionada. El soporte MTP sugiere mejoras en latencia en comparación con generación autoregresiva clásica, pero no se han publicado cifras concretas para esta versión GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Nota de comparación |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-MTP (este) | 12,15B totales / ~2,5B activos | 128K | Apache 2.0 | GGUF (llama.cpp/Ollama/LM Studio); base en HF | Buen equilibrio en código, agentes y tool use con 12B; rendimiento inferior a Qwen3.5 9B en razonamiento y conocimiento general |
| Qwen3.5 9B | ~9B | no disponible en la información | no disponible en la información | no disponible en la información | Mejor GPQA y SWE-bench Verified según la tabla; más difícil de cuantizar por su tamaño menor pero con mayor densidad |
| Gemma 4 E4B | ~4B efectivos | no disponible en la información | no disponible en la información | no disponible en la información | Más pequeño, apto para equipos modestos; pierde claramente en agentes y código frente a Mellum2.1 |
| Mellum2 Thinking (versión anterior) | 12B / 2,5B | no disponible en la información | no disponible en la información | no disponible en la información | La 2.1 mejora drásticamente en SWE-bench (47 vs 2) y mantiene cifras similares en tool use |

## Limitaciones y advertencias

- Idiomas soportados: únicamente inglés según los metadatos; no se garantiza calidad en castellano.
- Sesgos conocidos: no disponible información específica sobre sesgos del modelo; XSTest (88,8) y HarmBench (8,5) indican un comportamiento de seguridad razonable pero no exento de riesgo.
- Riesgo de alucinación: los modelos en modo thinking pueden generar cadenas de razonamiento plausibles pero incorrectas; conviene validar las salidas con tests o verificación humana en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; se debe mantener el aviso de copyright y la atribución al modelo base de JetBrains.
- Cuantización: los cuantizados GGUF introducen pérdida de precisión frente al checkpoint original; las cifras de benchmarks reportadas corresponden al modelo sin cuantizar y pueden variar en Q4_K_M o Q5_K_M.
- Contexto: aunque la ventana es de 128K tokens, la calidad en ventanas extremadamente largas puede degradarse; probar en el caso de uso concreto.
- MTP: la ventaja de decodificación especulativa depende del runtime; en llama.cpp está soportado de forma parcial y puede no activarse por defecto. No se han publicado cifras de aceleración para esta versión.
- Plantilla de chat: el GGUF incluye plantilla ChatML embebida; herramientas que no la respeten (prompts manuales sin etiquetas correctas) pueden obtener respuestas pobres.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- Modelo base (JetBrains): https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Linaje anterior (JetBrains/Mellum2-12B-A2.5B-Base): https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Repositorio iQuant del cuantizador: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: no disponible en la información proporcionada (mencionado como runtime compatible en la model card)
- LM Studio: no disponible en la información proporcionada (mencionado como runtime compatible)
