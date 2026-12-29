# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF es la version cuantizada en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, publicada por ggufvault. Se trata de un modelo de generacion de texto de tipo Mixture-of-Experts con 12,15B de parametros totales y 2,5B activos por token, disenado para razonamiento con modo "thinking" y decodificacion especulativa mediante Multi-Token Prediction (MTP). La arquitectura declarada es MellumForCausalLM con una ventana de contexto de 131.072 tokens.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en entornos locales con llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M, calibradas con un corpus hibrido de chat, tool calling, codigo y chain-of-thought. El modelo original obtiene resultados destacados en tareas de codigo y agentes (LiveCodeBench v6 82,0; SWE-bench Verified 47,0), lo que lo convierte en una opcion fiable para asistencia de programacion y flujos agenteicos.

La licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles, por lo que no hay soporte oficial documentado para castellano ni otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (Mixture-of-Experts) |
| Parametros totales | 12,15B |
| Parametros activos | 2,5B (modelo MoE, segun denominacion A2.5B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (verificado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 12,15B parametros totales con 2,5B activos, bajo la arquitectura propietaria de JetBrains denominada MellumForCausalLM. Incorpora Multi-Token Prediction (MTP), que habilita decodificacion especulativa para reducir la latencia de inferencia, y una variante "Thinking" orientada a razonamiento explicito con etiquetas think. La ventana de contexto es de 131.072 tokens, lo que permite procesar repositorios y conversaciones largas.

No se han detallado en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset original. Si se documenta que el proceso de cuantizacion de este repositorio GGUF utilizo el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). El modelo base deriva de JetBrains/Mellum2-12B-A2.5B-Base. No se han confirmado en la informacion disponible los detalles sobre etapas de RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento con modo thinking (etiquetas think) y cadenas de pensamiento antes de la respuesta final.
- Programacion y resolucion de tareas de codigo: generacion, correccion y parcheo verificado (por ejemplo, SWE-bench Verified 47,0).
- Tool calling y function calling nativos, con un formato de prompt especifico basado en `<tools>` y `<tool_call>`.
- Razonamiento agenteico multi-paso (SWE-bench Pro 28,0; WorkBench 44,6; Terminal-Bench 2.1 17,4).
- Razonamiento matematico avanzado (AIME 25/26 83,3; GSM-Plus 88,3).
- Decodificacion especulativa via Multi-Token Prediction (MTP) para reducir la latencia en despliegues locales.
- Cumplimiento de instrucciones y dialogo conversacional multilingue no disponible: solo documentado en ingles.
- Plantilla de chat ChatML (compatible con Qwen) integrada en el GGUF mediante `tokenizer.chat_template` (4.849 caracteres).

## Casos de uso

- Asistencia a la programacion en local: el modelo alcanza 91,5 en HumanEval+ y 82,0 en LiveCodeBench v6, por lo que puede generar y revisar codigo con calidad de produccion ejecutandose via llama.cpp u Ollama en una estacion de trabajo equipada.
- Agentes de reparacion de repositorios (SWE-agent): con 131.072 tokens de contexto puede cargar multiples ficheros de un repositorio, localizar el bug y proponer un parche; su SWE-bench Verified de 47,0 lo hacen competitivo con modelos de mayor tamano.
- Implementacion de tool calling en pipelines RAG o automatizacion interna: el formato nativo de function calling (`<tools>`/`<tool_call>`) permite integrarlo directamente con frameworks tipo Open WebUI o LangChain sin adaptadores adicionales.
- Razonamiento matematico asistido: AIME 25/26 de 83,3 lo hace adecuado para tutoria STEM o resolucion de problemas competitivos con explicacion detallada (modo thinking).
- Agentes conversacionales multi-turno con contexto extendido: la ventana de 131K tokens permite mantener conversaciones largas con memoria de mensajes previos sin truncado.
- Analisis y explicacion de codigo en notebooks o informes tecnicos: su IFEval de 90,6 garantiza cumplimiento de instrucciones de formato, util para generar resumenes estructurados de cambios en un PR.
- Automatizacion de tareas de terminal y scripting (Terminal-Bench 2.1 17,4): util dentro de un agente controlado por un orquestador que ejecuta comandos y verifica resultados.
- Despliegue en entornos sin GPU de gama alta mediante cuantizacion Q4_K_M, manteniendo calidad suficiente para asistencia diaria de desarrollo.

## Benchmarks y rendimiento

Los siguientes resultados proceden del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP antes de cuantizacion y se comparan con Mellum2 Thinking, Gemma 4 (E4B) y Qwen3.5 (9B):

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| **Coding** | | | | |
| LiveCodeBench v6 | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ | 79,4 | 75,4 | 70,9 | 69,8 |
| **Math** | | | | |
| AIME 25/26 | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus | 88,3 | 87,1 | 87,4 | 91,4 |
| **Agentic** | | | | |
| SWE-bench Verified | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro | 28,0 | 0,0 | 4,0 | 38,0 |
| **Tool use** | | | | |
| BFCL v4 | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop | 49,1 | 46,7 | 39,9 | 52,0 |
| **Conversational** | | | | |
| IFEval | 90,6 | 79,5 | 90,8 | 92,4 |
| **Knowledge** | | | | |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| **Safety** | | | | |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

No se han publicado resultados de benchmarks especificos para la version cuantizada de este repositorio; los datos anteriores corresponden al modelo base sin cuantizar y deben interpretarse como referencia maxima.

## Requisitos de hardware

- VRAM aproximada para el modelo cuantizado en Q8_0 (el archivo mas grande del repositorio): en torno a los 13 GB solo de pesos; el repositorio completo ocupa 24,8 GB porque contiene varias cuantizaciones.
- Para Q4_K_M se espera un consumo cercano a 7-8 GB de VRAM, apto para GPU de consumo tipo RTX 4090 (24 GB) o incluso RTX 4070 Ti/4080 con margen.
- Q8_0 y Q6_K pueden cargarse en 16-24 GB de VRAM (RTX 4090, RTX 3090, A5000, A6000). Para servidores con multiples usuarios se recomienda A100/H100 80 GB con particionado por lotes.
- En GPUs con menos de 12 GB conviene usar cuantizaciones iQuant (IQ4_NL, IQ4_XS) publicadas en el repositorio i1-GGUF, o bien descargar capas a CPU con `llamafile`/llama.cpp en modo `-ngl` parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La decodificacion especulativa MTP requiere soporte en el runtime (llama.cpp admite decodificacion especulativa, aunque la implementacion concreta de MTP debe verificarse en la version usada).
- No se han documentado cifras de latencia ni throughput medido en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-MTP (GGUF) | 12,15B (2,5B activos) | 131K | Apache 2.0 | Este repositorio | Referencia; muy fuerte en codigo y agentes (SWE-bench V 47,0) |
| Mellum2-12B-A2.5B-Base / Mellum2 Thinking | 12,15B (2,5B activos) | 131K | Apache 2.0 | HF JetBrains | Peor en agentic (SWE-bench V 2,0) |
| Gemma 4 (E4B) | ~4B efectivos | no disponible | licencia Gemma | HF Google | Inferior en codigo (LiveCodeBench 69,4) y agentic (SWE-bench V 23,0) |
| Qwen3.5 (9B) | ~9B | no disponible | no disponible | HF Qwen | Superior en conocimiento (GPQA 77,8) y cercano en codigo; ligeramente superior en agentic (SWE-bench V 50,0) |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles (`en`). El rendimiento en castellano no esta garantizado y puede degradarse notablemente.
- Alucinacion: como todos los modelos de 12B activando 2,5B, el riesgo de confabular es apreciable en tareas de conocimiento abierto; en benchmarks de conocimiento obtiene 64,6 en GPQA Diamond y 46,4 en MixEval-Hard, por debajo de modelos mas potentes.
- Seguridad: XSTest de 88,8 (inferior a Gemma 4 y Qwen 3.5) y HarmBench de 8,5; no garantiza rechazo fiable ante prompts adversarios.
- Cuantizacion estatica K-Quant: puede introducir perdida de rendimiento respecto al modelo base en tareas de razonamiento largo; no hay benchmarks propios publicados para esta version cuantizada.
- Modo thinking: requiere etiquetas think y aumenta el consumo de tokens; sin control de longitud de pensamiento puede agotar el presupuesto de contexto en tareas largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones y atribucion del modelo base JetBrains.
- Decodificacion especulativa MTP: depende del runtime (llama.cpp debe soportar la comprobacion de consistencia de tokens) y no funciona en todos los backends por igual.
- Repositorio de 24,8 GB con varias cuantizaciones: conviene descargar solo el archivo necesitado; no confundir el tamano del repo con el tamano del modelo en inferencia.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Linea base original: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
