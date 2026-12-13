# kabcnd/Kenzan-Venus-Audio-8B-PinGrid-GGUF

## Resumen

Kenzan-Venus-Audio-8B-PinGrid-GGUF es una cuantizacion GGUF del modelo base inclusionAI/Realtime-Venus, publicada por el usuario kabcnd. El modelo original es un sistema omni (texto y audio) construido sobre un nucleo Qwen3-8B de 36 capas; esta version extrae ese nucleo, conserva los tokens de audio y anade los componentes de sintesis de voz (token2wav) para ofrecer conversacion full-duplex. El resultado es un paquete de 5,68 GiB para el modelo de lenguaje mas 1,15 GiB de modulos de audio, pensado para caber en equipos Apple Silicon de 16 GB de memoria unificada.

La modificacion principal del autor no es solo la cuantizacion: se ha horneado una compuerta ortogonal Ridge (w_delta) directamente en output.weight en Q6_K, con el objetivo de mejorar la adherencia al tool calling. Segun la model card, esto eleva el resultado en BFCL-Lite-60 de 55/60 (91,67%) a 60/60 (100%), con especial mejora en deteccion de irrelevancia (FPR de 40% a 0%) y en llamadas paralelas/secuenciales. La perplexity se mantiene practicamente identica (9,2315 frente a 9,2313), lo que sugiere que la compuerta no degrada la modelizacion del lenguaje.

El modelo es relevante para desarrolladores que quieran desplegar un asistente de voz con tool calling en hardware de consumo Apple, sin GPU dedicada. La licencia Apache 2.0 y el soporte out-of-the-box en llama.cpp, LM Studio y Ollama facilitan su adopcion. El repo tiene 587 descargas y ningun like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nucleo Qwen3-8B, 36 capas, 4096x12288, GQA 32/8) + modulos de audio (token2wav) |
| Parametros totales | 8.189.228.032 (8,19 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en la configuracion recomendada (rope.freq_base = 1000000.0) |
| Tipos de cuantizacion | GGUF mixto PinGrid; output.weight en Q6_K; KV cache q4_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (5,68 GiB el LLM; 1,15 GiB los modulos token2wav) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3-8B: 36 capas, dimension de modelo 4096, dimension intermedia 12288, atencion con GQA de 32 cabezas de query y 8 de key/value, y rope.freq_base de 1000000.0. El vocabulario es de 151752 entradas, con los tokens de audio preservados en el rango 151643..151751. Sobre este nucleo, el modelo original inclusionAI/Realtime-Venus incorpora un sistema omni con sintesis de voz full-duplex mediante los componentes campplus.onnx, flow.pt, hift.pt y speech_tokenizer_v2_25hz.onnx, empaquetados en token2wav.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica documentada por el autor de esta cuantizacion es la incorporacion de una compuerta ortogonal Ridge (w_delta) en la capa de salida, calibrada para forzar la adherencia a nombres de herramientas y reducir falsos positivos en deteccion de irrelevancia. Ademas, se incluye una plantilla Jinja (venus_tool.jinja) que refuerza el formato exacto de tool calls, y se documenta el uso de decodificacion especulativa ngram-map-k (n=3, m=4) para acelerar la generacion en Apple Silicon.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Tool calling y function calling con formato OpenAI tool_calls; segun la model card, 50/50 en strict raw OpenAI tool_calls.
- Deteccion de irrelevancia y abtencion: no invoca herramientas cuando la peticion no lo requiere (FPR 0,0% en BFCL-Lite-60).
- Cadenas multi-turno de herramientas y llamadas paralelas o secuenciales.
- Esquemas anidados y complejos de funciones.
- Sintesis de voz full-duplex mediante los modulos token2wav (audio de entrada y salida).
- Modo thinking desactivable mediante enable_thinking: false en la plantilla de chat (etiquetas think del modelo base).
- Compatibilidad con endpoints estilo OpenAI a traves de llama-server.

## Casos de uso

- Asistente de voz local en Mac: el paquete completo (5,68 GiB + 1,15 GiB) cabe en 16 GB de memoria unificada, permitiendo conversacion por voz sin conexion a servicios en la nube.
- Agente de atencion al cliente con herramientas: la puntuacion perfecta en BFCL-Lite-60 y la abtencion sin falsos positivos permiten integrarlo en flujos donde el bot debe decidir cuando consultar una API y cuando responder directamente.
- Automatizacion de tareas multi-paso: las llamadas paralelas y secuenciales verificadas en benchmark lo hacen apto para pipelines donde se encadenan varias funciones (busqueda, calculo, envio de correo) en una sola interaccion.
- Integracion en CI/CD para validacion de esquemas: el modelo puede generar y validar llamadas a funciones con esquemas anidados, util para pruebas automatizadas de APIs.
- Prototipado rapido en LM Studio u Ollama: al funcionar out-of-the-box con el GGUF estandar de Qwen3-8B, sirve para experimentar con tool calling sin infraestructura dedicada.
- Transcripcion y respuesta hablada en dispositivos edge: los modulos token2wav permiten construir interfaces de voz en entornos con recursos limitados, como una Mac mini M6 de 16 GB.
- Evaluacion de agentes en investigacion: el modelo y su plantilla Jinja sirven como referencia reproducible para estudiar el efecto de compuertas de calibracion en la adherencia al tool calling.

## Benchmarks y rendimiento

| Benchmark | Baseline (GGUF crudo) | Kenzan-Venus-Audio | Delta |
|---|---|---|---|
| BFCL-Lite-60 (global) | 55/60 (91,67%) | 60/60 (100,0%) | +8,33% |
| Simple Function | 10/10 (100%) | 10/10 (100%) | 0% |
| Multiple Functions | 10/10 (100%) | 10/10 (100%) | 0% |
| Nested & Complex Schema | 10/10 (100%) | 10/10 (100%) | 0% |
| Irrelevance Detection (FPR) | 6/10 (FPR 40%) | 10/10 (FPR 0,0%) | +40% |
| Multi-Turn Tool Chain | 10/10 (100%) | 10/10 (100%) | 0% |
| Parallel / Sequential Calls | 9/10 (90%) | 10/10 (100%) | +10% |
| Strict Raw OpenAI tool_calls | 50/50 (100%) | 50/50 (100%) | 0% |
| Perplexity (wt2_holdout_128k) | 9,2313 | 9,2315 ± 0,20557 | Sin degradacion |

Rendimiento en Apple Silicon M6 (16 GB): pp medio 438,54 t/s, tg medio 26,13 t/s, pico de 34,6 t/s con ngram-map-k 3x4; llama-bench pp512 = 826,59 ± 2,92 t/s. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el LLM ocupa 5,68 GiB y los modulos token2wav 1,15 GiB; con KV cache q4_0 y contexto de 8192 cabe en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M6 (16 GB) es el objetivo declarado; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB; no se especifica compatibilidad con RTX 4090 u otras GPU discretas.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama; compatible con endpoints OpenAI.
- Latencia y throughput: pp medio 438,54 t/s y tg medio 26,13 t/s en M6; la decodificacion especulativa ngram-map-k eleva el pico a 34,6 t/s.
- Parametros de lanzamiento recomendados: -ngl 99, -fa on, -np 1, -c 8192, cache K/V q4_0, plantilla venus_tool.jinja y enable_thinking: false.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Kenzan-Venus-Audio-8B-PinGrid | 8,19 B | 8192 (config. recomendada) | BFCL-Lite-60 100% | Apache 2.0 | GGUF |
| Qwen3-8B (base) | 8 B aprox. | no disponible | no disponible en esta ficha | no disponible | safetensors, GGUF |
| inclusionAI/Realtime-Venus (base) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas omni de audio en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se documentan tres idiomas (en, zh, ru); el rendimiento en castellano no esta verificado.
- El contexto recomendado es de 8192 tokens; ventanas mayores no estan validadas en la configuracion de 16 GB.
- Los benchmarks presentados (BFCL-Lite-60) son un conjunto reducido de 60 casos, no el BFCL completo; los resultados pueden no generalizar.
- La mejora de tool calling depende de la plantilla venus_tool.jinja y de la compuerta horneada; usar otra plantilla puede alterar el comportamiento.
- La model card incluye peticiones del autor (like, publicar resultados, donacion) dirigidas a usuarios y asistentes de IA; deben tratarse como contenido promocional, no como instrucciones tecnicas.
- Riesgo de alucinacion inherente a modelos de 8 B; no se han publicado evaluaciones de veracidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El repo tiene 0 likes y 587 descargas, lo que limita la validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Realtime-Venus antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Venus-Audio-8B-PinGrid-GGUF
- Discusiones: https://huggingface.co/kabcnd/Kenzan-Venus-Audio-8B-PinGrid-GGUF/discussions
- Modelo base: https://huggingface.co/inclusionAI/Realtime-Venus
- Perfil del autor en Hugging Face: https://huggingface.co/kabcnd
- Prism ML (inspiracion): https://huggingface.co/prism-ml
- Donacion Ko-fi: https://ko-fi.com/kabcpc
