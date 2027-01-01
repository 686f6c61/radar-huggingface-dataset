# ggufvault/LFM2.5-230M-i1-GGUF

## Resumen

LFM2.5-230M-i1-GGUF es el repositorio de cuantizaciones GGUF publicadas por ggufvault sobre el modelo LFM2.5-230M de LiquidAI, un modelo de generacion de texto de 229.693.184 parametros (aproximadamente 230M) disenado para despliegue en el borde (edge) y ejecucion local. La cuantizacion se ha realizado con llama.cpp empleando el metodo iMatrix (i1-GGUF), con un perfil de proteccion de tensores (`sota_protect`) y corpus de calibracion `bartowski_v6`.

El modelo base pertenece a la familia LFM2.5 de LiquidAI, con arquitectura `Lfm2ForCausalLM`, ventana de contexto de hasta 128.000 tokens y soporte para ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol). La relevancia de esta ficha radica en que ofrece una variante cuantizada lista para ejecutar en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con un tamano de repositorio de 0.5 GB, lo que permite inferencia en hardware de consumo.

Este repositorio concreto contiene las variantes no lineales `IQ4_NL`, `IQ4_XS` e `IQ3_M`, orientadas a reducir el peso en disco manteniendo el tensor de salida y los embeddings en Q8_0. Las cuantizaciones K-Quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2ForCausalLM` (familia LFM2.5 de LiquidAI) |
| Parametros totales | 229.693.184 (aproximadamente 230M) |
| Parametros activos | no disponible (no se indica que sea modelo MoE) |
| Longitud de contexto | 128.000 tokens (la insignia del repositorio indica 125K) |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (metodo iMatrix, i1-GGUF) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (con plantilla Jinja2 ChatML incrustada en `tokenizer.chat_template`) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `Lfm2ForCausalLM` de LiquidAI, propia de la familia LFM2.5. No se dispone en la informacion proporcionada de detalles sobre el mecanismo de atencion concreto (atencion completa, lineal o hibrida), el numero de capas, la dimension oculta ni el esquema de entrenamiento del modelo base. Lo que si se conoce es que soporta una ventana de contexto de 128.000 tokens, un dato inusualmente alto para un modelo de 230M de parametros, y que emplea una plantilla de chat tipo ChatML descrita en el repositorio como "Qwen / Thinking-Ready", lo que sugiere que el modelo puede funcionar con modo de razonamiento o etiquetas think gestionadas por la plantilla.

Respecto al proceso de cuantizacion, el autor indica que se ha empleado el metodo iMatrix de llama.cpp sobre el modelo base LiquidAI/LFM2.5-230M, con un corpus de calibracion compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La mezcla busca cubrir chat multi-turno, llamada a funciones y herramientas, razonamiento matematico y fragmentos de codigo. El perfil de cuantizacion protege el tensor de salida y los embeddings manteniendolos en Q8_0 (`sota_protect`, corpus de referencia `bartowski_v6`). No se informa de si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Razonamiento y resolucion de problemas matematicos, con datos de calibracion que incluyen GSM8K y una familia de benchmarks que cubre GPQA Diamond y MMLU-Pro.
- Generacion de codigo, respaldada por el uso de Python code instructions en el corpus de calibracion.
- Soporte de tool calling y function calling: la plantilla de chat documentada incluye un bloque `# Tools` con `<tools>{tools_json}</tools>` y respuestas en formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Compatibilidad con agentes y razonamiento de varios pasos: los benchmarks del modelo base incluyen BFCLv3, BFCLv4, Multi-IF, IFEval, IFBench y las tareas tau2-Bench Telecom y Retail.
- Plantilla de chat ChatML "Qwen / Thinking-Ready" con tokens de parada `<|im_end|>` y `<|im_start|>`, y opcion de preservar bloques de razonamiento mediante la variable `preserve_thinking` de la plantilla Jinja2.
- No se documenta soporte de vision, audio ni otros modalidades en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en el borde y en dispositivo: el modelo ocupa 0.5 GB en su repositorio cuantizado y soporta una ventana de 128.000 tokens, por lo que puede gestionar conversaciones multi-turno largas directamente en portatiles, moviles o minipCs sin depender de la nube.
- Aplicaciones de chat local con Ollama o LM Studio: las cuantizaciones `IQ4_NL`, `IQ4_XS` e `IQ3_M` se ejecutan con llama.cpp y estan preparadas para cargarse en Ollama, LM Studio, Jan y Open WebUI, lo que simplifica la distribucion a usuarios tecnicos.
- Automatizacion de agentes con tool calling en entornos con recursos limitados: la plantilla ChatML incluye un formato explicito para herramientas, adecuado para prototipar agentes de bajo coste que invocan APIs sencillas.
- Clasificacion, extraccion y resumen de documentos cortos en varios idiomas: el soporte de ocho idiomas, incluido el espanol, permite utilizarlo en tareas multilingues de procesamiento de texto sin depender de modelos de mayor tamano.
- Razonamiento matematico en dispositivos sin conectividad: los datos de calibracion incluyen GSM8K y el modelo reporta resultados en GPQA Diamond y benchmarks de razonamiento, lo que lo hace apto para ejemplos educativos ejecutados de forma local.
- Filtrado y generacion de codigo asistida en editores y pipelines de CI/CD: el modelo puede generar fragmentos de codigo y usarse en herramientas que requieran baja latencia y sin envio de datos a terceros.
- Prototipos de evaluacion y banco de pruebas de investigacion: al ser tan ligero, permite a investigadores ejecutar pruebas repetidas en una sola GPU de consumo o incluso en CPU.

## Benchmarks y rendimiento

Los resultados siguientes corresponden a las cifras de referencia pre-cuantizacion copiadas del modelo base LiquidAI/LFM2.5-230M. No se reportan en la informacion proporcionada benchmarks propios de la version cuantizada.

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-230M | 25,41 | 20,25 | 71,71 | 38,40 | 37,70 |
| LFM2.5-350M | 30,64 | 20,01 | 76,96 | 40,69 | 44,92 |
| LFM2-350M | 27,58 | 19,29 | 64,96 | 18,20 | 32,92 |
| Granite 4.0-H-350M | 22,32 | 13,14 | 61,27 | 17,22 | 28,70 |
| Granite 4.0-350M | 25,91 | 12,84 | 53,48 | 15,98 | 24,21 |
| Qwen3.5-0.8B (Instruct) | 27,41 | 37,42 | 59,94 | 22,87 | 41,68 |
| Gemma 3 1B IT | 23,89 | 14,04 | 63,49 | 20,33 | 44,25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | tau2-Bench Telecom | tau2-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-230M | 22,51 | 43,26 | 21,03 | 5,26 | 13,68 |
| LFM2.5-350M | 32,45 | 44,11 | 21,86 | 18,86 | 17,84 |
| LFM2-350M | 11,67 | 22,95 | 12,29 | 10,82 | 5,56 |
| Granite 4.0-H-350M | 12,44 | 43,07 | 13,28 | 13,74 | 6,14 |
| Granite 4.0-350M | 0,84 | 39,58 | 13,73 | 2,92 | 6,14 |
| Qwen3.5-0.8B (Instruct) | 13,83 | 35,08 | 18,70 | 12,57 | 6,14 |
| Gemma 3 1B IT | 2,28 | 16,61 | 7,17 | 9,36 | 6,43 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 230M de parametros, una cuantizacion de 4 bits ronda los 0,15 GB de pesos y con 3 bits baja de esa cifra; en la practica la VRAM necesaria queda dominada por el contexto, que a 128.000 tokens puede suponer varios GB de cache KV.
- GPU recomendadas: el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o cualquier grafica con 4 GB o mas; tambien funciona en CPU, en Raspberry Pi y en Apple Silicon.
- Cabe en GPU de consumo: si, incluso en GPUs de gama baja e integradas; es probable que tambien quepa en la memoria de un movil moderno, aunque el repositorio no aporta mediciones concretas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags y la documentacion del repositorio. La plantilla ChatML incrustada funciona con `--jinja`.
- Latencia y throughput estimados: no disponible. El autor no publica mediciones de tokens por segundo ni de latencia con las distintas cuantizaciones.
- Ajustes recomendados por el autor para muestreo: `temperature=0.1`, `top_k=50`, `repetition_penalty=1.05`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-i1-GGUF (esta ficha) | 230M | 128K | other | GGUF en Hugging Face, despliegue local | Cuantizaciones IQ4_NL, IQ4_XS, IQ3_M; versiones K-Quants estaticas en repositorio hermano |
| LFM2.5-350M | no disponible | no disponible | no disponible | modelo base de LiquidAI | Mismo linaje, mayor tamano; mejores cifras en GPQA Diamond (30,64), IFEval (76,96) y Multi-IF (44,92) |
| LFM2-350M | 350M | no disponible | no disponible | modelo base de LiquidAI | Generacion anterior; sufre mucho mas en IFBench (18,20) y Multi-IF (32,92) que la familia LFM2.5 |
| Granite 4.0-H-350M | 350M | no disponible | no disponible | disponible en Hugging Face | Peor en MMLU-Pro (13,14) y GPQA Diamond (22,32); similar en BFCLv3 (43,07) |
| Qwen3.5-0.8B (Instruct) | 0.8B | no disponible | no disponible | disponible en Hugging Face | Mucho mejor en MMLU-Pro (37,42), pero peor en IFEval (59,94) y Multi-IF (41,68) |
| Gemma 3 1B IT | 1B | no disponible | no disponible | disponible en Hugging Face | Bueno en Multi-IF (44,25), pero peor en BFCLv3 (16,61) y case report benchmarks |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion proporcionada; al tratarse de un modelo pequeno y multilingue, es esperable un sesgo linguistico hacia el ingles en tareas de razonamiento.
- Riesgo de alucinacion: como cualquier modelo generativo de 230M, la tasa de alucinacion puede ser alta en tareas de conocimiento factual (MMLU-Pro de 20,25 en el base); no debe usarse como fuente de verdad sin verificacion.
- Rendimiento limitado en agentes: las puntuaciones en tau2-Bench Telecom (5,26) y Retail (13,68) sugieren que el modelo no es fiable todavia para tareas de agente complejas.
- El modelo solo ha sido evaluado en ocho idiomas; no hay datos de su comportamiento en otros idiomas y el castellano no aparece en los benchmarks publicados.
- Limitaciones de contexto: aunque la ventana es de 128.000 tokens, el coste en memoria de la cache KV crece de forma lineal con el contexto y puede erosionar la ventaja del tamano reducido del modelo en entornos de poca RAM.
- Restricciones de licencia: la licencia es `other` y no se especifica en la informacion disponible si permite uso comercial; es necesario consultar los terminos de LiquidAI antes de usar el modelo en produccion.
- La cuantizacion IQ3_M puede degradar de forma apreciable las capacidades de razonamiento y tool calling; el autor solo publica benchmarks del modelo base, no de las variantes cuantizadas.
- Las cifras de benchmarks proceden del modelo base antes de cuantizar y no representan el comportamiento real de los ficheros GGUF de este repositorio.
- El repositorio se actualizo el 2026-12-29 y no ha recibido muchos likes (1); no hay senales de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM2.5-230M-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Linaje base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Cuantizaciones K-Quants estaticas del mismo autor: https://huggingface.co/ggufvault/LFM2.5-230M-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de benchmarks del modelo base: https://cdn-uploads.huggingface.co/production/uploads/61b8e2ba285851687028d395/4UpNxlgfKjfgT5ByIVph0.png
