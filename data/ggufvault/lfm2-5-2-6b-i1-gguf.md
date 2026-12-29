# ggufvault/LFM2.5-2.6B-i1-GGUF

## Resumen

LFM2.5-2.6B-i1-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-2.6B, una familia de modelos de lenguaje conversacionales orientados a despliegue en el borde (edge) y en entornos con recursos limitados. La cuantizacion la realiza ggufvault mediante el metodo iMatrix (i1-GGUF) con llama.cpp, generando ficheros IQ4_NL, IQ4_XS e IQ3_M protegidos con tensores Q8_0 en embeddings y salida. El modelo base tiene 2,70 mil millones de parametros y una ventana de contexto maxima de 131.072 tokens, lo que lo situa en una categoria poco comun: un modelo de menos de 3B con contexto de 128K.

El modelo esta disenado para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con soporte de chat template ChatML (estilo Qwen) listo para modo thinking y tool calling. La relevancia actual radica en la combinacion de tamano reducido (apto para GPU de consumo y CPU), contexto muy largo y prestaciones competitivas en benchmarks de instrucciones, tool calling y agentes frente a modelos de mayor tamano como gemma-4-E2B/E4B o Qwen3.5-4B/9B.

El repositorio incluye plantilla de chat Jinja embebida en `tokenizer.chat_template`, opciones de cuantizacion IQ no lineales con proteccion de tensores, y una corpus de calibracion mixto (chat, herramientas, codigo y cadena de pensamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Lfm2ForCausalLM) |
| Parametros totales | 2.697.198.592 (~2,70B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo iMatrix, proteccion Q8_0 en embeddings y salida); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en el repo separado ggufvault/LFM2.5-2.6B-GGUF |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it |
| Licencia | other (ver terminos del modelo base) |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `LiquidAI/LFM2.5-2.6B`, derivado de `LiquidAI/LFM2.5-2.6B-Base`, con arquitectura causal tipo `Lfm2ForCausalLM` (familia LFM2). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF/DPO. La plantilla de chat es ChatML (estilo Qwen) con soporte para modo thinking y herramientas, con tokens EOS `<|im_end|>` y `<|im_start|>`.

La cuantizacion i1-GGUF de ggufvault emplea calibracion con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool calling + codigo + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Se aplica proteccion de tensores (`sota_protect`, referencia `bartowski_v6`) con tensores Q8_0 en embeddings y salida, y cuantizaciones IQ no lineales compactas para reducir huella manteniendo calidad. Los valores por defecto de muestreo del modelo base son `temperature=0.1`, `top_k=50` y `repetition_penalty=1.1`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo "thinking" (etiquetas think) y razonamiento en cadena, segun la plantilla thinking-ready.
- Function calling y tool calling con formato `<tool_call>` y bloque `<tools>` en JSON.
- Razonamiento matematico (AIME25), codigo (LiveCodeBenchv6), seguimiento de instrucciones (IFBench, Multi-IF, IFStruct).
- Uso en agentes: BFCLv4, ToolSandbox, τ³-Bench Banking, BrowseComp+ (OpenClaw), PinchBench.
- Capacidades multilingues en ocho idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.
- Contexto largo de 131.072 tokens para documentos extensos y conversaciones largas.
- Soporte de vision/audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en atencion al cliente multi-turno: con 131.072 tokens de contexto puede mantener historicos extensos y politicas de negocio en la ventana, con muestreo de baja temperatura (0.1) y penalizacion de repeticion (1.1) para respuestas estables.
- Agentes locales con tool calling: el modelo soporta BFCLv4 (56,88) y ToolSandbox (77,83), por lo que puede orquestar llamadas a funciones desde Ollama o llama.cpp en escritorio sin depender de la nube.
- Automatizacion de tareas agenticas de navegacion y banca en simulacion: resultados como BrowseComp+ (26,89) y τ³-Bench Banking (5,67) lo hacen adecuado para prototipado de agentes en entornos controlados.
- Generacion y revision de codigo en asistentes de IDE locales: LiveCodeBenchv6 (59,41) frente a Qwen3.5-4B (60,85) y gemma-4-E4B-it (63,77), adecuado para autocompletado y edicion en flujos con LM Studio o Jan.
- Razonamiento matematico y problemas tipo competicion: AIME25 (51,87), por encima de gemma-4-E2B (26,33) y gemma-4-E4B (34,27); util en tutoria y generacion de pasos de resolucion en modo thinking.
- Clasificacion y extraccion de instrucciones estructuradas: IFStruct (85,49) y Multi-IF (80,07) indican buen desempeno en tareas de formato estricto, como extraccion a JSON o tablas.
- Despliegue en borde con recursos restringidos: las cuantizaciones IQ3_M/IQ4_XS permiten ejecutar el modelo en portatiles o equipos sin GPU dedicada mediante llama.cpp u Ollama, con privacidad por diseno al no salir los datos del dispositivo.
- Atencion multiligue en producto: ocho idiomas soportados (incluidos arabe, hindi e indonesio) permiten asistentes regionales con un unico modelo local.

## Benchmarks y rendimiento

Datos copiados de la ficha del modelo base (pre-cuantizacion):

| Benchmark | LFM2.5-2.6B (2.6B) | gemma-4-E2B-it (5.1B) | gemma-4-E4B-it (8B) | Qwen3.5-4B (4.7B) | Qwen3.5-9B (9.7B) |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29,50 | -74,47 | -49,03 | -54,30 | -50,43 |
| AA-Omni-Public Acc | 8,13 | 6,37 | 8,33 | 17,63 | 21,30 |
| AA-Omni-Public Non-hallu | 59,04 | 13,67 | 37,42 | 12,66 | 8,84 |
| AIME25 | 51,87 | 26,33 | 34,27 | 49,33 | 56,07 |
| LiveCodeBenchv6 | 59,41 | 54,92 | 63,77 | 60,85 | 69,86 |
| IFBench | 59,17 | 34,08 | 39,24 | 48,40 | 56,47 |
| Multi-IF | 80,07 | 69,44 | 77,35 | 55,67 | 62,55 |
| IFStruct | 85,49 | 64,85 | 76,65 | 36,25 | 78,50 |
| BFCLv4 | 56,88 | 36,98 | 46,39 | 50,56 | 60,13 |
| ToolSandbox | 77,83 | 52,40 | 65,00 | 75,55 | 76,44 |
| τ³-Bench Banking | 5,67 | 3,35 | 4,12 | 5,45 | 5,15 |
| Claw-Eval average (EN) | 62,85 | 53,14 | 58,02 | 62,28 | 66,53 |
| PinchBench | 68,22 | 44,24 | 55,09 | 71,26 | 71,45 |
| BrowseComp+ (OpenClaw) | 26,89 | 8,31 | 15,90 | 24,46 | 27,23 |

No hay resultados de benchmarks especificos de las versiones cuantizadas IQ4_NL, IQ4_XS e IQ3_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~1,6-1,7 GB en IQ3_M, ~2,0-2,2 GB en IQ4_XS y ~2,1-2,4 GB en IQ4_NL (estimacion a partir de 2,70B parametros y bits por peso; el KV cache para 128K tokens anade varios GB adicionales segun el runtime).
- Con contexto completo de 131.072 tokens, el KV cache puede superar los 8-16 GB segun implementacion; se recomienda reducir la ventana o usar cuantizacion de KV en GPU de consumo.
- GPU recomendadas: A100 40GB, H100 80GB para maximo contexto; RTX 4090, RTX 3090, RTX 4080 sobradas para el modelo con contexto moderado; portatiles con 8-16 GB de RAM pueden ejecutar IQ3_M/IQ4_XS en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con >=4 GB de VRAM dedicada (GTX 1650, RTX 3050 o superior), con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con `--jinja` habilitado para la plantilla ChatML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-2.6B (i1-GGUF) | 2,70B | 131.072 | other | GGUF en HF (ggufvault) |
| gemma-4-E2B-it | 5,1B | no disponible | no disponible | HF (referencia de benchmark) |
| gemma-4-E4B-it | 8B | no disponible | no disponible | HF (referencia de benchmark) |
| Qwen3.5-4B | 4,7B | no disponible | no disponible | HF (referencia de benchmark) |
| Qwen3.5-9B | 9,7B | no disponible | no disponible | HF (referencia de benchmark) |

En terminos de rendimiento, LFM2.5-2.6B supera a gemma-4-E2B y E4B en IFStruct, Multi-IF, ToolSandbox, AIME25 y BrowseComp+, y queda por debajo de Qwen3.5-4B/9B en LiveCodeBenchv6 y AA-Omni-Public Acc, pero destaca en AA-Omni-Public Non-hallu (59,04 frente a 12,66/8,84). No se dispone de datos de contexto ni licencia para los modelos comparados.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los terminos de LiquidAI para uso comercial; no se garantiza permiso de uso comercial sin esa comprobacion.
- Riesgo de alucinacion: la metrica Non-hallu de 59,04 indica que aun hay margen de mejora; en produccion conviene validar salidas con herramientas externas.
- Sesgos: no se dispone de informacion sobre analisis de sesgos en la documentacion proporcionada.
- Contexto: aunque soporta 131.072 tokens, el rendimiento en contextos extremos y el coste de KV cache no estan documentados en la informacion disponible.
- Idiomas: los ocho idiomas listados pueden no tener la misma calidad (no hay desglose por idioma).
- Cuantizacion: las versiones IQ4_NL/IQ4_XS/IQ3_M pueden degradar ligeramente la precision respecto al modelo en BF16; los benchmarks publicados corresponden al modelo base pre-cuantizacion.
- Requiere plantilla ChatML y `--jinja` en algunos runtimes para que los tokens de control y el tool calling funcionen correctamente.
- No se ha verificado en la informacion disponible si el modelo soporta vision o audio.

## Enlaces

- Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Repo GGUF con K-Quants: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base pre-training: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
