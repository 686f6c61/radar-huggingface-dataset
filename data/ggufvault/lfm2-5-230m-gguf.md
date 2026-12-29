# ggufvault/LFM2.5-230M-GGUF

## Resumen

LFM2.5-230M es un modelo de lenguaje de 230 millones de parametros desarrollado por LiquidAI, disenado para despliegue en el borde (edge) y entornos con recursos limitados. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por ggufvault, que facilita su ejecucion local mediante llama.cpp, Ollama, LM Studio y otras herramientas compatibles con GGUF. El modelo emplea la arquitectura `Lfm2ForCausalLM` y soporta una ventana de contexto de hasta 128.000 tokens, lo que resulta notable para un modelo de este tamano.

La relevancia de esta version radica en que permite ejecutar un modelo conversacional con soporte multilingue (ocho idiomas, incluido el espanol) y capacidad de tool calling en hardware muy modesto, incluyendo CPU y GPUs de gama baja. Al estar cuantizado en formatos como Q8_0, Q6_K, Q5_K_M y Q4_K_M, reduce significativamente el espacio en disco y la memoria necesaria respecto a los pesos originales en precision completa.

El modelo base esta orientado a tareas conversacionales y de instrucciones, con soporte para function calling y un template de chat compatible con el formato ChatML de Qwen, lo que facilita su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (generado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `Lfm2ForCausalLM`, un transformer causal disenado por LiquidAI para despliegue eficiente en el borde. Con 230 millones de parametros y una ventana de contexto de 128.000 tokens, esta optimizado para tareas conversacionales y de instrucciones en entornos con restricciones de memoria y computo. La informacion disponible no detalla la composicion exacta del dataset de entrenamiento del modelo base ni si se emplearon tecnicas de RLHF o DPO.

La version GGUF ha sido generada mediante conversion estatica K-Quant con llama.cpp. La calibracion se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. El template de chat embebido en el GGUF es ChatML (Qwen / Thinking-Ready), con tokens de parada `<|im_end|>` y `<|im_start|>`, y admite `--jinja` para function calling.

## Capacidades

- Generacion de texto conversacional multi-turno con template ChatML.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Razonamiento de multiples pasos y modo "thinking-ready" segun el template de chat.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Generacion de codigo y resolucion de problemas matematicos basicos (segun la calibracion y benchmarks).
- Contexto largo de hasta 128.000 tokens, adecuado para documentos extensos y conversaciones largas.
- Compatibilidad con endpoints y runtimes estandar de GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistentes conversacionales en dispositivos locales: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 128.000 tokens, lo que permite mantener historiales largos sin truncar en aplicaciones de escritorio o moviles con recursos limitados.
- Atencion al cliente automatizada en el borde: al soportar tool calling y function calling, puede integrarse en flujos que consultan APIs o bases de datos internas, ejecutandose en hardware modesto sin depender de la nube.
- Generacion de codigo asistida en entornos de desarrollo local: con cuantizaciones Q4_K_M o Q5_K_M puede ejecutarse en portatiles y ofrecer autocompletado o explicacion de fragmentos de codigo sin conexion.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Chatbots multilingues para mercados europeos y asiaticos: el soporte de espanol, frances, aleman, chino, japones, coreano y arabe lo hace adecuado para aplicaciones de atencion en varios idiomas con un unico modelo.
- Prototipado rapido de agentes: su bajo requisito de memoria y su compatibilidad con Ollama y llama.cpp permiten levantar agentes de prueba en portatiles o Raspberry Pi antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion estructurada: mediante prompts con formato JSON y tool calling puede extraer campos de texto libre en pipelines de procesamiento de datos.

## Benchmarks y rendimiento

Los resultados corresponden al modelo base LFM2.5-230M antes de la cuantizacion, segun la model card del repositorio.

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-230M | 25,41 | 20,25 | 71,71 | 38,40 | 37,70 |
| LFM2.5-350M | 30,64 | 20,01 | 76,96 | 40,69 | 44,92 |
| LFM2-350M | 27,58 | 19,29 | 64,96 | 18,20 | 32,92 |
| Granite 4.0-H-350M | 22,32 | 13,14 | 61,27 | 17,22 | 28,70 |
| Granite 4.0-350M | 25,91 | 12,84 | 53,48 | 15,98 | 24,21 |
| Qwen3.5-0.8B (Instruct) | 27,41 | 37,42 | 59,94 | 22,87 | 41,68 |
| Gemma 3 1B IT | 23,89 | 14,04 | 63,49 | 20,33 | 44,25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | τ²-Bench Telecom | τ²-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-230M | 22,51 | 43,26 | 21,03 | 5,26 | 13,68 |
| LFM2.5-350M | 32,45 | 44,11 | 21,86 | 18,86 | 17,84 |
| LFM2-350M | 11,67 | 22,95 | 12,29 | 10,82 | 5,56 |
| Granite 4.0-H-350M | 12,44 | 43,07 | 13,28 | 13,74 | 6,14 |
| Granite 4.0-350M | 0,84 | 39,58 | 13,73 | 2,92 | 6,14 |
| Qwen3.5-0.8B (Instruct) | 13,83 | 35,08 | 18,70 | 12,57 | 6,14 |
| Gemma 3 1B IT | 2,28 | 16,61 | 7,17 | 9,36 | 6,43 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q8_0 ~250 MB, Q6_K ~200 MB, Q5_K_M ~170 MB, Q4_K_M ~140 MB. Con la ventana de 128.000 tokens completa, la cache KV puede anadir varios cientos de MB adicionales segun el backend.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU. Para contexto largo completo se recomienda al menos 4-8 GB de VRAM o RAM.
- Cabe en GPUs de consumo como RTX 3050, RTX 4060, GTX 1660 y en iGPUs modernas; tambien en Raspberry Pi 4/5 y dispositivos moviles con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 230M, se espera una generacion muy rapida en CPU (decenas de tokens por segundo en hardware moderno).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-230M (este) | 230M | 128K | other | GGUF en HF (ggufvault y LiquidAI) |
| LFM2.5-350M | 350M | no disponible | other | HF (LiquidAI) |
| LFM2-350M | 350M | no disponible | other | HF (LiquidAI) |
| Granite 4.0-H-350M | 350M | no disponible | no disponible | HF (IBM) |
| Qwen3.5-0.8B (Instruct) | 0,8B | no disponible | no disponible | HF (Alibaba) |
| Gemma 3 1B IT | 1B | no disponible | no disponible | HF (Google) |

En rendimiento, LFM2.5-230M supera a Granite 4.0-H-350M y Granite 4.0-350M en IFEval, IFBench, Multi-IF y CaseReportBench pese a tener menos parametros, y queda por debajo de Qwen3.5-0.8B en MMLU-Pro y Multi-IF. Frente a LFM2.5-350M, el modelo de 230M es inferior en casi todas las metricas, pero ofrece un menor consumo de memoria.

## Limitaciones y advertencias

- El modelo tiene 230M de parametros, por lo que su capacidad de razonamiento complejo, matematicas avanzadas y conocimiento factual es limitada en comparacion con modelos de miles de millones de parametros.
- Riesgo de alucinacion notable en tareas que requieren conocimiento especifico o actualizado; no se debe confiar en el para datos factuales sin verificacion.
- La licencia es "other"; es necesario revisar los terminos exactos del modelo base LiquidAI/LFM2.5-230M antes de uso comercial.
- El rendimiento en contextos muy largos (cerca de 128.000 tokens) puede degradarse y consumir mas memoria de la esperada en backends con cache KV no optimizada.
- Los resultados de benchmarks corresponden al modelo base sin cuantizar; las versiones Q4_K_M y Q5_K_M pueden perder algo de precision respecto a Q8_0.
- El soporte multilingue, aunque declarado para ocho idiomas, puede ser desigual; el ingles es el idioma principal de entrenamiento.
- El template ChatML y el formato de tool calling deben respetarse estrictamente para obtener resultados correctos en function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-230M-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Modelo base (lineage): https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/LFM2.5-230M-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
