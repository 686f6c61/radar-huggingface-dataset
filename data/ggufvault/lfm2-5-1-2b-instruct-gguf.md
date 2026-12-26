# ggufvault/LFM2.5-1.2B-Instruct-GGUF

## Resumen

LFM2.5-1.2B-Instruct es un modelo de lenguaje conversacional de 1,17 milliards de parametros desarrollado por LiquidAI, disenado para despliegue en el borde (edge) y entornos con recursos limitados. Esta ficha corresponde a la version cuantizada en GGUF publicada por ggufvault, que facilita su ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura Lfm2ForCausalLM y ofrece una ventana de contexto de hasta 128.000 tokens, un valor notable para su tamano. Soporta ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol) y esta orientado a generacion de texto, conversacion multi-turno, llamada a herramientas (tool calling) y razonamiento encadenado.

La relevancia actual radica en su combinacion de contexto largo, soporte multilingue y rendimiento competitivo frente a modelos de tamano similar como Qwen3-1.7B, Granite 4.0-1B o Llama 3.2 1B, todo ello en un paquete cuantizado listo para ejecutarse en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL/IQ4_XS/IQ3_M en repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Lfm2ForCausalLM, un transformer causal de 1,17B de parametros. La model card del repositorio cuantizado no detalla la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base LiquidAI/LFM2.5-1.2B-Instruct y no se incluyen en la informacion disponible.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. La calibracion empleo el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla chat, herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que preserve el rendimiento en conversacion multi-turno, function calling, matematicas y codigo tras la cuantizacion. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte de `--jinja` en llama.cpp.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de hasta 128.000 tokens.
- Razonamiento encadenado (cadena de pensamiento) gracias a la plantilla ChatML "Thinking-Ready", con etiquetas think.
- Llamada a herramientas y funciones (tool calling / function calling) mediante el formato `<tool_call>` documentado en la model card.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K en la calibracion y en AIME25 en benchmarks).
- Generacion y comprension de codigo, incluyendo fragmentos de Python.
- Multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se documentan capacidades de vision, audio ni modalidades distintas de texto en la informacion disponible.

## Casos de uso

- Asistente conversacional local en el portatil o estacion de trabajo del desarrollador: el modelo cabe en GPU de consumo y puede ejecutarse con Ollama o LM Studio para tareas de chat sin conexion.
- Procesamiento de documentos largos: con 128.000 tokens de contexto puede resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Automatizacion de atencion al cliente multilingue: soporta ocho idiomas y conversaciones multi-turno, adecuado para respuestas en espanol, ingles, frances o arabe en entornos con recursos limitados.
- Agentes de llamada a herramientas (function calling): la plantilla ChatML incluye un formato `<tool_call>` documentado, lo que permite integrar el modelo en pipelines de agentes que invocan APIs externas.
- Generacion de codigo asistida en editores locales: la calibracion incluye codigo Python y la plantilla soporta plantillas de chat con `--jinja`, util para plugins tipo Continue o extensiones de VS Code.
- Tareas de razonamiento matematico paso a paso: la capacidad de cadena de pensamiento permite resolver problemas aritmeticos y algebraicos en entornos educativos o de validacion automatica.
- Clasificacion y extraccion de informacion en entornos con privacidad estricta: al ejecutarse localmente con formatos Q4_K_M o Q5_K_M, los datos no salen del dispositivo, lo que encaja en sectores regulados.
- Prototipado rapido de aplicaciones con Open WebUI o Jan: el repositorio incluye cuantizaciones listas para usar, lo que reduce el tiempo de puesta en marcha de demos.

## Benchmarks y rendimiento

Los resultados siguientes corresponden al modelo base LiquidAI/LFM2.5-1.2B-Instruct antes de la cuantizacion, segun la model card:

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

No se han publicado resultados de benchmarks especificos de las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB con Q4_K_M, 0,9 GB con Q5_K_M, 1,0 GB con Q6_K y 1,3 GB con Q8_0, excluyendo overhead del runtime y la KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores permiten ejecutar el modelo con contexto amplio. En entornos de servidor, A100, H100 o L40S son innecesarias por sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con GGUF. El repositorio tambien indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 1,17B | 128.000 | other | HF (base + GGUF) | MMLU-Pro 44,35; IFEval 86,23; BFCLv3 49,12 |
| Qwen3-1.7B (instruct) | 1,7B | no disponible en la ficha | no disponible | HF | MMLU-Pro 42,91; IFEval 73,68; BFCLv3 46,30 |
| Granite 4.0-1B | 1B | no disponible en la ficha | no disponible | HF | MMLU-Pro 33,53; IFEval 79,61; BFCLv3 52,43 |
| Llama 3.2 1B Instruct | 1B | no disponible en la ficha | no disponible | HF | MMLU-Pro 20,80; IFEval 52,37; BFCLv3 21,44 |
| Gemma 3 1B IT | 1B | no disponible en la ficha | no disponible | HF | MMLU-Pro 14,04; IFEval 63,25; BFCLv3 16,64 |

LFM2.5-1.2B-Instruct destaca en MMLU-Pro e IFEval frente a sus contemporaneos, mientras que Granite 4.0-1B obtiene mejor BFCLv3 (52,43 frente a 49,12), lo que sugiere ventaja de Granite en tool calling segun esos datos.

## Limitaciones y advertencias

- Los benchmarks reportados corresponden al modelo base antes de la cuantizacion; las cifras de las versiones Q4_K_M o Q5_K_M pueden degradarse ligeramente.
- El modelo es de 1,17B de parametros, por lo que el riesgo de alucinacion en tareas de conocimiento factual es mayor que en modelos de mayor tamano.
- Aunque soporta razonamiento encadenado, su capacidad en tareas complejas (AIME25: 14,00) es limitada; para problemas matematicos dificiles conviene validar las respuestas.
- La licencia "other" exige revisar los terminos de LiquidAI para uso comercial antes de desplegar en produccion.
- La ventana de 128.000 tokens nominal no garantiza calidad equivalente en todo el rango; el rendimiento en contextos muy largos no esta documentado en la informacion disponible.
- La cuantizacion Q4_K_M reduce calidad respecto a Q8_0; para tareas sensibles a precision conviene emplear cuantizaciones superiores.
- El repositorio iQuants (IQ4_NL, IQ4_XS, IQ3_M) es independiente y puede presentar requisitos de hardware o degradacion distintos.
- No se documentan capacidades multimodales; el modelo es estrictamente de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base (preentrenamiento): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repositorio iQuant separado: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
