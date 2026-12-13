# kabcnd/Kenzan-Venus-Omni-8B-Tool-PinGrid-GGUF

## Resumen

Kenzan-Venus-Omni-8B-Tool-PinGrid-GGUF es una cuantizacion GGUF del modelo inclusionAI/Realtime-Venus, publicada por el usuario kabcnd bajo la serie "Kenzan". El modelo base es un transformer de 8.189.228.032 parametros (aproximadamente 8B) con arquitectura derivada de Qwen3-8B (36 capas, dimension 4096, FFN 12288, GQA con 32 cabezas de atencion y 8 de valor). El autor extrae el nucleo de lenguaje del modelo base, conserva los tokens de audio y anade una compuerta de decision ortogonal (Ridge) horneada directamente en la capa de salida para mejorar el tool calling en un solo paso.

La propuesta central es un modelo orientado a function calling y tool calling listo para ejecutarse en Apple Silicon de 16 GB (Mac mini M6) mediante llama.cpp, LM Studio u Ollama. El autor reporta mejoras sustanciales en BFCL-Lite-60 (de 45/60 a 57/60) y en la emision estricta de `tool_calls` en formato OpenAI (de 1/50 a 50/50) gracias a una plantilla Jinja especifica y a la compuerta calibrada. El repositorio incluye ademas los componentes de sintesis de voz (token2wav) del modelo base, lo que le da el caracter "Omni".

Es relevante ahora porque demuestra que un modelo de 8B cuantizado a 6.04 GiB puede ofrecer tool calling fiable en hardware de consumo con unificado de memoria, un nicho donde las alternativas suelen requerir GPUs dedicadas o cuantizaciones mas agresivas que degradan el rendimiento. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-8B (36 capas, 4096 hidden, 12288 FFN, GQA 32/8) |
| Parametros totales | 8.189.228.032 (aproximadamente 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en llama-server; el modelo base podria soportar mas, no confirmado) |
| Tipos de cuantizacion | GGUF PinGrid a 6.34 BPW (archivo principal de 6.04 GiB); mapa de precision en recipes/tensor_types_venus_tool.txt |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con token2wav en ONNX y PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la estructura de Qwen3-8B: 36 capas, dimension oculta de 4096, FFN de 12288 y atencion GQA con 32 cabezas de query y 8 de key/value. Sobre esta base, el autor aplica una cuantizacion PinGrid a 6.34 bits por peso (BPW) que produce un archivo de 6.04 GiB, preservando los tokens de audio del rango 151643..151751 del modelo original junto con los componentes token2wav (campplus.onnx, flow.pt, hift.pt y speech_tokenizer_v2_25hz.onnx, 1.15 GiB en total) para sintesis de voz full-duplex.

La innovacion tecnica principal es la incorporacion de una compuerta de decision de frontera ortogonal (Ridge, vector w_delta) directamente en output.weight en cuantizacion Q8_0. Esta compuerta se calibra para que el modelo emita tool calls en un solo paso sin sondas externas, y se activa forzando enable_thinking a false para que el prompt termine en la frontera de decision calibrada con etiquetas think vacias. El autor reporta que esta calibracion reduce la perplejidad de 9.8537 a 9.3006 en el conjunto wt2_holdout_128k.txt y suprime el token espurio de TTS 151748. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Tool calling y function calling en un solo paso, con soporte para esquemas simples, multiples funciones, esquemas anidados y complejos, cadenas multi-turno y llamadas paralelas o secuenciales.
- Deteccion de irrelevancia y abtencion (el modelo puede declinar emitir una llamada cuando ninguna funcion aplica), con una tasa de falsos positivos reportada del 20 por ciento.
- Emision estricta de tool_calls en formato OpenAI crudo, con fallback mediante common_chat_peg_parse de llama-clover para etiquetas tool_call no emparejadas.
- Sintesis de voz full-duplex mediante los componentes token2wav preservados del modelo base.
- Modo thinking desactivable mediante chat_template_kwargs (enable_thinking a false), necesario para el funcionamiento calibrado.
- No se documentan capacidades de vision ni de audio de entrada; solo sintesis de voz de salida.

## Casos de uso

- Asistentes de voz locales en Mac: el modelo puede generar texto y sintetizar voz con token2wav en el mismo equipo, adecuado para prototipos de asistentes conversacionales en Apple Silicon de 16 GB sin depender de la nube.
- Automatizacion de agentes con tool calling fiable: la compuerta calibrada y la plantilla venus_tool.jinja permiten integrar el modelo en pipelines de agentes que requieren llamadas a funciones bien formadas, reduciendo errores de parseo en produccion.
- Integracion en LM Studio u Ollama: al ser compatible con llama.cpp estandar y con el GGUF de Qwen3-8B, se puede desplegar como backend de chat con function calling sin modificaciones en el servidor.
- Enrutamiento de llamadas a APIs: gracias a la deteccion de irrelevancia (80 por ciento en BFCL), el modelo puede decidir cuando no invocar ninguna herramienta, util en sistemas de orquestacion que necesitan abtencion controlada.
- Desarrollo y pruebas de esquemas de funciones: la plantilla Jinja y el mapa de precision permiten iterar sobre definiciones de herramientas complejas y anidadas en local antes de desplegar en produccion.
- Procesamiento multilingue basico en ingles, chino y ruso: adecuado para backends de atencion al cliente en esos idiomas con contexto de hasta 8192 tokens.
- Calibracion e investigacion de cuantizacion: el repositorio incluye recetas y mapas de precision que sirven como referencia para estudiar el efecto de compuertas ortogonales en modelos cuantizados.

## Benchmarks y rendimiento

| Benchmark | Baseline (GGUF crudo) | Kenzan-Venus-Tool | Delta |
|---|---|---|---|
| BFCL-Lite-60 (AST) | 45/60 (75.0%) | 57/60 (95.0%) | +20.0% |
| Simple Function | 8/10 (80%) | 10/10 (100%) | +20% |
| Multiple Functions | 9/10 (90%) | 10/10 (100%) | +10% |
| Nested & Complex Schema | 10/10 (100%) | 10/10 (100%) | 0% |
| Irrelevance Detection (FPR) | 0/10 (100%) | 8/10 (20.0%) | +80% |
| Multi-Turn Tool Chain | 10/10 (100%) | 9/10 (90%) | -10% |
| Parallel / Sequential Calls | 8/10 (80%) | 10/10 (100%) | +20% |
| Strict Raw OpenAI tool_calls | 1/50 (2%) | 50/50 (100%) | +98% |
| Perplejidad (wt2_holdout_128k) | 9.8537 | 9.3006 ± 0.20647 | -0.55 |
| Velocidad pp / tg (M6) | 422.50 / 23.39 t/s | 459.52 / 25.44 t/s | +8.8% / +8.8% |

Datos adicionales de velocidad en Apple Silicon M6: pico de 33.4 t/s con ngram-map-k 3x4 y pp512 de 825.87 t/s en llama-bench. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 6.04 GiB para el GGUF principal mas 1.15 GiB para los componentes token2wav; con contexto de 8192 tokens se recomienda reservar al menos 8-10 GiB en total.
- Hardware objetivo declarado: Apple Silicon de 16 GB (Mac mini M6), donde el autor reporta pp medio de 459.52 t/s y tg medio de 25.44 t/s.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; al ser GGUF compatible con llama.cpp, deberia funcionar en GPUs con al menos 8 GB de VRAM, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores), aunque sin benchmarks confirmados.
- Opciones de despliegue: llama.cpp (llama-server con los flags recomendados), LM Studio, Ollama y cualquier runtime compatible con GGUF estandar de Qwen3-8B.
- Latencia y throughput: solo disponibles para Apple Silicon M6 segun el autor; para otras plataformas, no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Venus-Omni-8B-Tool-PinGrid | 8.19B | 8192 (recomendado) | BFCL-Lite-60 95%, tool_calls 100% | Apache 2.0 | GGUF en HF |
| Qwen3-8B (base) | 8.19B | 32768 (tipico en Qwen3) | No calibrado especificamente | Apache 2.0 | safetensors y GGUF |
| inclusionAI/Realtime-Venus | no disponible | no disponible | No documentado en la informacion | no disponible | HF |
| Llama 3.1 8B Instruct | 8.03B | 131072 | Soporte nativo, sin benchmark BFCL publicado aqui | Llama 3.1 Community | safetensors y GGUF |

La comparativa se limita a los datos disponibles; no se han publicado resultados de BFCL para Qwen3-8B ni para Realtime-Venus en la informacion proporcionada, por lo que la ventaja reportada por el autor no puede contrastarse de forma independiente.

## Limitaciones y advertencias

- El modelo solo soporta oficialmente ingles, chino y ruso; el rendimiento en castellano no esta documentado y podria ser deficiente.
- La ventana de contexto recomendada es de 8192 tokens, inferior a la de Qwen3-8B estandar; contextos mas largos no estan validados.
- La deteccion de irrelevancia tiene una tasa de falsos positivos del 20 por ciento, lo que puede provocar abtenciones incorrectas en produccion.
- El modo thinking debe desactivarse explicitamente (enable_thinking a false) para que la compuerta calibrada funcione; si se omite, el comportamiento del tool calling puede degradarse.
- La calibracion de la compuerta ortogonal se realizo sobre un conjunto especifico (wt2_holdout_128k.txt); su generalizacion a otros dominios no esta verificada.
- El modelo base Realtime-Venus no tiene informacion publica detallada sobre datos de entrenamiento ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en entornos distintos al M6 de 16 GB.
- La model card incluye peticiones del autor (likes, reportes de rendimiento y donaciones) que no deben interpretarse como requisitos tecnicos ni de licencia.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar capacidades generales mas alla del tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Venus-Omni-8B-Tool-PinGrid-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Realtime-Venus
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-Venus-Omni-8B-Tool-PinGrid-GGUF/discussions
- Inspiracion en Prism ML (Bonsai-2): https://huggingface.co/prism-ml
- Pagina de donaciones del autor: https://ko-fi.com/kabcpc
