# litert-community/LFM2.5-1.2B-Instruct

## Resumen

LFM2.5-1.2B-Instruct es un modelo de lenguaje de 1.200 millones de parámetros desarrollado por Liquid AI y distribuido en este repositorio por la comunidad `litert-community` en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (*on-device*). Se trata de la conversión cuantizada del modelo base `LiquidAI/LFM2.5-1.2B-Instruct`, pensada para ejecutarse con el runtime LiteRT-LM de Google (el nuevo nombre de TensorFlow Lite) en Android, iOS, macOS y placas como Raspberry Pi 5.

La arquitectura es híbrida: combina bloques de convolución corta con compuerta (*gated short-convolution*) y atención con consultas agrupadas (*grouped-query attention*), lo que reduce el coste de atención en secuencias largas y mejora la eficiencia en hardware limitado. Según la model card del modelo base, supera a Qwen3-1.7B y Gemma 3 1B en benchmarks de conocimiento y seguimiento de instrucciones con una huella menor.

Su relevancia actual radica en que demuestra que un modelo de 1.2B con razonamiento, soporte de *tool calling* y modo de pensamiento puede ejecutarse íntegramente en un móvil de gama media o en una Raspberry Pi 5 con velocidades de decodificación de entre 7 y 41 tokens por segundo según el dispositivo y la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques de convolución corta con compuerta + atención con consultas agrupadas (GQA) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens máximo (caché KV) |
| Tipos de cuantizacion | int8 dinámica (lineales + convoluciones + embedding), int4 blockwise-32 con lineales OCTAV y embedding int8, convoluciones en float |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en safetensors |
| Tamano del repo | 17.0 GB |
| Libreria | litert-lm |
| Backend | CPU (todos los ficheros); GPU con `_int4_gpu` (LiteRT-LM ≥ 0.16.0) y con los ficheros `_v0200` (LiteRT-LM 0.20.0) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que mezcla bloques de convolución corta con compuerta —un mecanismo de extracción de características locales eficiente en secuencias— con capas de atención con consultas agrupadas (*grouped-query attention*), que reducen el número de cabezas KV y por tanto el tamaño de la caché y el coste computacional de la atención. Este diseño busca combinar la eficiencia de las convoluciones en contexto local con la capacidad de modelado global de la atención, algo especialmente relevante en hardware de borde donde la memoria y el ancho de banda son limitados.

La model card del repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La información disponible indica únicamente que el modelo base es `LiquidAI/LFM2.5-1.2B-Instruct` y que la conversión a LiteRT-LM se realizó con `litert-torch` (anteriormente `ai-edge-torch`). El chat template incluido en el fichero soporta listas de herramientas (*tool-list*) y la declaración del canal de razonamiento mediante etiquetas think.

## Capacidades

- Generación de texto en modo conversacional con plantilla de chat integrada.
- Razonamiento con modo de pensamiento (*thinking mode*), declarado en el template mediante etiquetas think.
- Soporte de *tool calling* / *function calling*: el template acepta listas de herramientas.
- Razonamiento matemático: se reporta un 81 % en GSM8K (n=100) con la cuantización int8, superior al 79 % de la referencia en bf16.
- Seguimiento de instrucciones y conocimiento general, con rendimiento declarado superior a Qwen3-1.7B y Gemma 3 1B según la model card del modelo base.
- Ejecución en dispositivo (*on-device*) en Android (CPU y GPU OpenCL), iOS (Metal), macOS (WebGPU) y Raspberry Pi 5 (CPU).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- **Asistente conversacional sin conexión en móvil Android**: el modelo se integra mediante Google AI Edge Gallery o LiteRT-LM y responde en local con 20-41 tok/s en CPU de Pixel 8a o Galaxy S26, sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad y entornos sin conectividad.
- **Automatización de tareas en Raspberry Pi 5**: con 7-9 tok/s de decodificación en CPU a 4 hilos, el modelo puede gestionar asistentes de domótica, resúmenes de registros o clasificación de texto en un dispositivo de bajo coste y consumo.
- **Agentes locales con *tool calling***: el template soporta listas de herramientas, lo que permite construir agentes que invoquen funciones locales (calendario, ficheros, APIs del dispositivo) en flujos de varios pasos sin depender de un servidor.
- **Razonamiento matemático en el borde**: con un 81 % en GSM8K en int8, es viable para tutores educativos offline o calculadoras conversacionales que resuelven problemas aritméticos paso a paso en el propio dispositivo.
- **Procesamiento de texto en macOS con WebGPU**: mediante `litert-lm run --backend gpu` en LiteRT-LM 0.20.0, se puede usar como motor de generación local en aplicaciones de escritorio para resúmenes, reescritura o extracción de información.
- **Clasificación y extracción de entidades en pipelines de borde**: el contexto de 4096 tokens permite procesar documentos cortos (correos, notas, transcripciones breves) y devolver estructuras JSON mediante *function calling* en un servidor de bajo consumo.
- **Prototipado de aplicaciones de IA generativa en iOS**: el fichero `_int4_gpu` funciona en Metal con `maxNumTokens` fijado a 1024, lo que permite integrar generación de texto en apps nativas sin backend.

## Benchmarks y rendimiento

| Metrica | int8 | int4 | Referencia bf16 |
|---|---|---|---|
| GSM8K (n=100) | 81 % | 72 % | 79 % |
| Tamano del fichero | 1.25 GB | 736 MB | No disponible |

Rendimiento medido en dispositivo (edge-compat):

| Dispositivo | Cuantizacion | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | int8 | CPU | 41.0 tok/s | 491 tok/s | 440 ms |
| Pixel 8a | int8 | CPU | 20.4 tok/s | 143 tok/s | 1.48 s |
| Raspberry Pi 5 (4 hilos) | int8 | CPU | 7.0 tok/s | 75 tok/s | 3.56 s |
| Raspberry Pi 5 (4 hilos) | int4 | CPU | 9.3 tok/s | 54 tok/s | 4.84 s |
| Galaxy S26 | int4 | GPU | No disponible (fallo de creación del motor) | No disponible | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: 736 MB para la cuantización int4 y 1.25 GB para int8 (tamaño de fichero; el consumo en ejecución es algo superior por la caché KV de hasta 4096 tokens).
- **GPU recomendadas**: no se especifican GPU de escritorio; el modelo está orientado a GPU integradas de móvil (OpenCL en Android, Metal en iOS) y WebGPU en macOS.
- **Compatibilidad con GPU de consumo**: el modelo está diseñado para hardware de borde, no para GPU de escritorio. Cabe en cualquier móvil moderno con 2 GB de RAM libre; en Raspberry Pi 5 funciona en CPU.
- **Opciones de despliegue**: LiteRT-LM (CLI `litert-lm run`, con `--backend cpu` o `--backend gpu`), Google AI Edge Gallery en Android, y el runtime LiteRT-LM en iOS y macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: 41 tok/s en Galaxy S26 (int8, CPU), 20.4 tok/s en Pixel 8a (int8, CPU), 7-9.3 tok/s en Raspberry Pi 5 (CPU, 4 hilos). El TTFT oscila entre 440 ms y 4.84 s según dispositivo y cuantización.
- **Requisitos de versión**: los ficheros sin sufijo `_v0200` requieren litert-lm ≥ 0.15; los ficheros `_v0200` requieren LiteRT-LM 0.20.0 para GPU. En iOS, `maxNumTokens` debe fijarse a 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (LiteRT-LM) | 1.2B | 4096 | GSM8K 81 % (int8) | LFM Open License v1.0 | LiteRT-LM, AI Edge Gallery |
| Qwen3-1.7B | 1.7B | No disponible | Inferior según la model card de LFM2.5 | No disponible | No disponible en esta informacion |
| Gemma 3 1B | 1B | No disponible | Inferior según la model card de LFM2.5 | No disponible | No disponible en esta informacion |

La model card del modelo base afirma que LFM2.5-1.2B-Instruct supera a Qwen3-1.7B y Gemma 3 1B en conocimiento y seguimiento de instrucciones con menor huella, pero no se proporcionan cifras concretas de esos modelos en la información disponible.

## Limitaciones y advertencias

- **Contexto limitado**: 4096 tokens máximo de caché KV, insuficiente para documentos largos o conversaciones extensas sin estrategias de resumen.
- **Idiomas no documentados**: la información disponible no especifica qué idiomas soporta; no se debe asumir un multilingüismo robusto.
- **Riesgo de alucinación**: como todo modelo de 1.2B, la precisión factual en conocimiento abierto es limitada; el uso en producción debe restringirse a tareas acotadas o con verificación externa.
- **Cuantización int4 degradada**: GSM8K cae del 81 % (int8) al 72 % (int4), una pérdida de 9 puntos que puede ser inaceptable en tareas matemáticas o de razonamiento.
- **Fallo en GPU de Galaxy S26**: la medición con int4 en GPU falló en la creación del motor (LiteRT-LM 0.16.0); conviene validar el backend GPU antes de desplegar.
- **Ficheros `_v0200` y versiones**: los ficheros `_v0200` solo funcionan correctamente en GPU con LiteRT-LM 0.20.0; con 0.19.2 producen texto corrupto sin error. No se han probado en móvil con 0.20.0 ni en iOS.
- **Descargas incompletas**: el CLI de litert-lm puede conservar descargas parciales en caché sin verificar su tamaño, provocando errores de bus o "too large for file size"; hay que borrar el fichero y reintentar.
- **iOS**: es obligatorio fijar `maxNumTokens` a 1024; un valor distinto rompe la creación del motor.
- **Licencia**: LFM Open License v1.0 es una licencia "other" con condiciones específicas; es necesario revisar el fichero LICENSE antes de uso comercial.
- **Dependencia de LiteRT-LM**: el formato `.litertlm` no es portable a otros runtimes como llama.cpp o vLLM, lo que limita las opciones de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int8/CARD.md
