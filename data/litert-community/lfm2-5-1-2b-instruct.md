# litert-community/LFM2.5-1.2B-Instruct

## Resumen

LFM2.5-1.2B-Instruct es un modelo de lenguaje de 1.200 millones de parámetros desarrollado por Liquid AI, pensado para ejecución en dispositivo (on-device) y entornos edge. Esta ficha corresponde a la conversión publicada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) de Google, el runtime on-device sucesor de TensorFlow Lite, lo que permite ejecutarlo en Android, iOS, macOS, Linux y Raspberry Pi mediante el runtime LiteRT-LM y el conversor `litert-torch`.

El modelo emplea una arquitectura híbrida que combina bloques de convolución corta con compuertas (gated short-convolution) y atención con grouped-query attention (GQA), una aproximación que reduce el coste de atención en secuencias largas manteniendo calidad de razonamiento. Según la model card del modelo base, supera a Qwen3-1.7B y Gemma 3 1B en benchmarks de conocimiento y seguimiento de instrucciones con una huella menor.

La relevancia actual radica en que el repositorio ofrece recetas de cuantización verificadas (int8 e int4) con tamaños de 736 MB a 1,25 GB y mediciones reales de rendimiento en Pixel 8a, Galaxy S26 y Raspberry Pi 5, lo que facilita desplegar un LLM instruct con soporte de tool calling en hardware de consumo sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques de convolución corta con compuertas + grouped-query attention (GQA) |
| Parámetros totales | 1,2 mil millones (1.2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens máximo (KV cache, configurable con `--max-num-tokens`; en iOS se recomienda 1024) |
| Tipos de cuantización | int8 dinámico (linears + convs + embedding); int4 blockwise-32 + OCTAV en linears, embedding int8 y convs en float; variantes `_v0200` para LiteRT-LM 0.20.0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base está en el repositorio LiquidAI/LFM2.5-1.2B-Instruct |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida denominada "hybrid conv-attention": intercala bloques de convolución corta con compuertas, orientados a extraer características locales de forma eficiente, con capas de atención agrupada (GQA) que aportan comprensión de contexto global. Este diseño busca reducir el coste computacional y de memoria frente a un transformer puramente atencional, algo crítico en inferencia on-device.

La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la model card del modelo base de Liquid AI y no está incluida en la información disponible. Sí se indica que el modelo base es `LiquidAI/LFM2.5-1.2B-Instruct` y que esta conversión se realizó con `litert-torch` (antes `ai-edge-torch`), con una fidelidad medida de 4e-7 frente al original en un Galaxy S26 con LiteRT 2.2.0.

La conversión incluye la plantilla de chat completa en el propio archivo, con soporte de lista de herramientas (tool-list) y declaración de canal de razonamiento mediante etiquetas think. Las recetas de cuantización aplican int8 dinámico o int4 blockwise-32 con OCTAV en las capas lineales, manteniendo las convoluciones en float en la receta int4.

## Capacidades

- Generación de texto y seguimiento de instrucciones en modo chat.
- Razonamiento con modo de pensamiento (canal think declarado en la plantilla).
- Soporte de tool calling / function calling mediante la plantilla de chat con lista de herramientas.
- Razonamiento matemático: la model card reporta un 81 % en GSM8K (n=100) con la cuantización int8, superior al 79 % de la referencia bf16.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Ejecución on-device en CPU y GPU (Android OpenCL, macOS, iOS Metal en el archivo `_int4_gpu`; GPU con LiteRT-LM 0.20.0 para los archivos `_v0200`).
- Compatibilidad con Google AI Edge Gallery en Android.

## Casos de uso

- Asistentes conversacionales sin conexión en Android e iOS: el modelo cabe en 736 MB (int4) o 1,25 GB (int8) y funciona en CPU, lo que permite integrar un chatbot instruct en aplicaciones móviles sin depender de la nube; la plantilla de chat incluida en el archivo simplifica la integración.
- Automatización de tareas con herramientas en el dispositivo: el soporte de tool-list en la plantilla permite que el modelo invoque funciones locales (calendario, contactos, cálculos) en flujos de agentes de un solo paso o multi-paso, con la ventaja de que los datos no salen del terminal.
- Razonamiento matemático y resolución de problemas en edge: con un 81 % en GSM8K en int8, es adecuado para asistentes de cálculo, tutores de matemáticas o validación de operaciones en aplicaciones educativas offline.
- Prototipado y evaluación en Raspberry Pi 5: las mediciones reportadas (9,3 tok/s de decode en int4 y 7,0 tok/s en int8 con 4 hilos) permiten usar el modelo en proyectos de robótica, domótica o kioscos con hardware de bajo coste.
- Clasificación y extracción de información local: para pipelines de procesamiento de texto en dispositivos (resúmenes, etiquetado, extracción de campos) donde la latencia de red o la privacidad son críticas.
- Integración en Google AI Edge Gallery: permite probar y demostrar el modelo en un Android real con una aplicación lista para usar, útil para validar casos de uso antes de integrarlo en una app propia.
- Evaluación comparativa de runtimes: los archivos `_v0200` y `_int4_gpu` permiten comparar CPU frente a GPU (OpenCL, Metal, WebGPU) en el mismo modelo, útil para ingeniería de rendimiento en dispositivos.

## Benchmarks y rendimiento

Resultados de GSM8K (n=100) reportados en la model card para esta conversión:

| Archivo | Receta | Tamaño | GSM8K (n=100) |
|---|---|---|---|
| `LFM2.5-1.2B-Instruct_int8.litertlm` | int8 dinámico (linears + convs + embedding) | 1,25 GB | 81 % (referencia bf16: 79 %) |
| `LFM2.5-1.2B-Instruct_int4.litertlm` | int4 blockwise-32 + OCTAV, embedding int8, convs float | 736 MB | 72 % |
| `LFM2.5-1.2B-Instruct_int4_gpu.litertlm` | misma receta int4, reexportada para GPU | 736 MB | igual que `int4` |
| `LFM2.5-1.2B-Instruct_int8_v0200.litertlm` | int8 en linears + embedding, convs float, export con composites GPU | 1,25 GB | no medido |
| `LFM2.5-1.2B-Instruct_int4_v0200.litertlm` | receta int4 sobre export separado | 737 MB | no medido |

Mediciones on-device reportadas (LiteRT-LM, CPU salvo indicación):

| Dispositivo | Archivo | Decode | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26 (CPU) | int8 | 41,0 tok/s | 491 tok/s | 440 ms |
| Pixel 8a (CPU) | int8 | 20,4 tok/s | 143 tok/s | 1,48 s |
| Raspberry Pi 5, 4 hilos | int8 | 7,0 tok/s | 75 tok/s | 3,56 s |
| Raspberry Pi 5, 4 hilos | int4 | 9,3 tok/s | 54 tok/s | 4,84 s |
| Galaxy S26 (GPU) | int4 | no ejecutó: `engine_create_failed` | — | — |

No se han publicado en la información disponible resultados de benchmarks como MMLU o HumanEval para esta conversión.

## Requisitos de hardware

- VRAM/RAM estimada: 736 MB para los archivos int4 y 1,25 GB para los int8, más el overhead del runtime y la KV cache (contexto máximo 4096 tokens).
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el soporte GPU es vía LiteRT-LM en Android OpenCL, macOS (WebGPU en litert-lm 0.20.0) e iOS Metal (archivo `_int4_gpu`, con `maxNumTokens` fijado a 1024 en iOS).
- Cabe en GPU de consumo y en dispositivos móviles: verificado en Pixel 8a, Galaxy S26 y Raspberry Pi 5; también se ejecutó en un Mac M4 Max con litert-lm 0.20.0.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` con `--from-huggingface-repo`, backend CPU o GPU), Google AI Edge Gallery en Android, y conversión desde PyTorch con `litert-torch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; en Raspberry Pi 5 con int4 se obtienen 9,3 tok/s de decode y 4,84 s de TTFT; en Galaxy S26 con int8, 41,0 tok/s y 440 ms de TTFT.
- Requisitos de software: litert-lm ≥ 0,15 para los archivos sin sufijo `_v0200`; litert-lm 0,20,0 (Python ≥ 3,10) para los archivos `_v0200`; litert-lm ≥ 0,16,0 para `_int4_gpu` en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (LiteRT-LM) | 1,2B | 4096 | GSM8K 81 % (int8); supera a Qwen3-1.7B y Gemma 3 1B según el modelo base | LFM Open License v1.0 | Hugging Face (litert-community) |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | referencia de comparación citada por Liquid AI | no disponible en esta ficha | no disponible en esta ficha |
| Gemma 3 1B | 1B | no disponible en esta ficha | referencia de comparación citada por Liquid AI | no disponible en esta ficha | no disponible en esta ficha |

La comparación se limita a las referencias mencionadas en la model card; no se dispone de datos de contexto, licencia ni benchmarks detallados de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo pequeño, es esperable una mayor sensibilidad a sesgos de los datos de entrenamiento, pero no hay datos concretos.
- Riesgo de alucinación: no cuantificado en la model card; en modelos de 1,2B es un riesgo relevante en tareas de conocimiento factual.
- Contexto limitado a 4096 tokens, y a 1024 en iOS por una incompatibilidad de `maxNumTokens` que rompe la creación del motor.
- Idiomas soportados no especificados; el rendimiento multilingüe no está garantizado.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de uso comercial; la model card la etiqueta como `other`.
- Caveats de despliegue: los archivos `_v0200` con litert-lm 0.19.2 en GPU producen texto corrupto sin error (usar 0.20.0); el archivo `_int4_gpu` no ejecutó en GPU en un Galaxy S26 con LiteRT-LM 0.16.0 (`engine_create_failed`); descargas incompletas pueden quedar en la caché de litert-lm sin comprobación de tamaño y provocar fallos (borrar el archivo y reintentar).
- La cuantización int4 reduce GSM8K del 81 % al 72 %, una pérdida de 9 puntos frente a int8.
- El repositorio ocupa 17 GB por incluir múltiples variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de mediciones edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int4/CARD.md
- Registro de mediciones edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int8/CARD.md
- Benchmark de runtimes en Apple Silicon/Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
