# AustinJiangH/voixful-canary-qwen-2.5b

## Resumen

voixful-canary-qwen-2.5b es una conversión del modelo de reconocimiento automático del habla nvidia/canary-qwen-2.5b al formato Core AI de Apple (`.aimodel`), realizada por el desarrollador AustinJiangH para el motor Voixful y la aplicación de dictado PrivoVoice. El modelo original de NVIDIA combina un codificador FastConformer con un decodificador basado en Qwen3-1.7B y un adaptador LoRA de ASR, y produce transcripciones en inglés con puntuación y mayúsculas.

Esta conversión no entrena el modelo de nuevo: reexpresa los pesos como funciones Core AI, fusiona el adaptador LoRA de ASR en una segunda copia de las proyecciones `q_proj` y `v_proj`, y aplica cuantización int8 a los pesos con activaciones en fp16. El objetivo es la inferencia totalmente local en Apple Silicon, sin dependencia de la nube, con una huella de memoria muy reducida y una latencia interactiva.

La relevancia de esta ficha es doble: documenta un caso real de portado de un modelo de voz a un runtime propietario de Apple y ofrece cifras concretas de velocidad, precisión y consumo de memoria frente a la compilación anterior, lo que permite evaluar si el enfoque Core AI resulta competitivo para dictado en dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer + decodificador LLM Qwen3-1.7B con adaptador LoRA de ASR (modelo de voz aumentado) |
| Parámetros totales | 2.5B (modelo base canary-qwen-2.5b) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 en pesos (una escala por cada 32 canales de entrada en el codificador), activaciones fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core AI (`.aimodel`: `main.mlirb`, `main.hash`, `metadata.json`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un sistema de ASR aumentado con LLM: un codificador FastConformer procesa las ventanas mel y proyecta las representaciones de audio (1024 → 2048) hacia un decodificador Qwen3-1.7B, que genera la transcripción token a token. El adaptador LoRA de ASR original modifica únicamente `q_proj` y `v_proj`; en esta conversión se fusiona en una segunda copia de esas matrices, de modo que el bucle de decodificación conserva ambos juegos de pesos por capa y elige uno según el modo (transcripción o pase `--bullets`). Esto añade unos 235 M parámetros int8 sin coste medible en velocidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo original de NVIDIA y no se documentan en la model card de esta conversión. La innovación técnica destacable está en el portado: el codificador usa FastConformer en fp16 con pesos int8, q/k/v fusionados, el término de posición relativa como máscara de atención, BatchNorm plegado y convoluciones pointwise convertidas en capas Lineales. La decodificación codiciosa completa se ejecuta como una única función en grafo (`decode_cq`) con un bucle externo sobre bloques de 16 pasos, un bucle interno que arrastra un bloque K/V de 16 filas, un kernel Metal personalizado de atención grouped-query por capa y RoPE en el grafo, en lugar de un dispatch por token como en la compilación anterior.

## Capacidades

- Reconocimiento automático del habla en inglés con transcripciones puntuadas y con mayúsculas correctas.
- Manejo de ventanas de audio de 10,4, 16, 20,8, 26,4, 32 y 40 segundos mediante funciones de codificación y prefill dimensionadas a cada ventana.
- Pase opcional `--bullets` que reformatea la transcripción como lista de viñetas Markdown usando el modelo Qwen3 plano (sin el adaptador de ASR).
- Decodificación codiciosa hasta 384 tokens por pasada.
- Ejecución totalmente local en Apple Silicon mediante Core AI, sin llamadas a servicios externos.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento explícito.

## Casos de uso

- Dictado en dispositivo para aplicaciones de productividad: la aplicación PrivoVoice usa el modelo para transcribir voz a texto sin enviar audio a la nube, con una huella de 2,4 GB de memoria pico que permite mantenerlo cargado junto a otras aplicaciones en un Mac con Apple Silicon.
- Transcripción de notas de voz y reuniones cortas: las ventanas de hasta 40 segundos y la latencia de 297–302 ms para un clip de 10 segundos hacen viable la transcripción casi en tiempo real de fragmentos de audio.
- Subtitulado y actas con formato: el pase `--bullets` convierte una transcripción en una lista Markdown, útil para generar resúmenes estructurados de entrevistas o clases sin un paso posterior de posprocesado.
- Automatización de flujos de accesibilidad: integración en herramientas de voz a texto para usuarios con movilidad reducida, aprovechando que el modelo funciona sin conexión y con una carga en caliente de 1,6 segundos.
- Procesamiento por lotes de audio en local: el modelo puede transcribir colecciones de clips FLEURS o grabaciones propias en un Mac M5 Pro, con un coste de decodificación de 8,5–9,5 ms por token.
- Evaluación de runtimes de Apple: sirve como referencia para medir el rendimiento de Core AI frente a alternativas como MLX o llama.cpp en tareas de voz, dado que no existe un port de MLX de este modelo concreto.
- Prototipado de asistentes de voz sin infraestructura: equipos que quieran validar un pipeline de ASR más LLM en local antes de invertir en GPUs pueden usar esta conversión como banco de pruebas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech, etc.). Los datos publicados son medidas de velocidad y fidelidad frente al modelo original:

| Métrica | Compilación anterior (palette4) | Esta compilación (int8) |
|---|---|---|
| Clip de 10,0 s (pasada en caliente) | 3565–3670 ms | 297–302 ms (unas 12× más rápido) |
| Clip de 25,7 s (pasada en caliente) | 6356–6365 ms | 481–516 ms (unas 12–13× más rápido) |
| Transcripciones idénticas a NeMo `SALM.generate` (23 clips) | 1 / 23 | 22 / 23 |
| Tamaño de descarga | 3669 MB | 3329 MB |
| Memoria pico | 9–10 GB | 2,4 GB |
| Carga en frío + primera pasada de 5,5 s | 16,7 s con especialización cacheada / 88 s en frío | 1,6 s cacheado / 34 s en frío |

Desglose de la pasada de 25,7 s en esta compilación: 34–49 ms en el codificador, 49–68 ms en el prefill del prompt y 366–407 ms decodificando 43 tokens (8,5–9,5 ms por token). El pase `--bullets` añade 345 ms (clip de 10,0 s) y 427 ms (clip de 25,7 s). La única discrepancia de transcripción frente al original es el clip `en_us-1782`, donde esta compilación escribe "60 years" y el original "sixty years". Las medidas se tomaron en un Apple M5 Pro de 64 GB con macOS 27, con la GPU al 90–98 % de utilización por otras aplicaciones, por lo que los valores absolutos son conservadores.

## Requisitos de hardware

- Memoria pico de 2,4 GB en inferencia, frente a los 9–10 GB de la compilación anterior.
- Requiere macOS 27 sobre Apple Silicon; no se contemplan GPUs NVIDIA ni AMD.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para convivir con otras aplicaciones.
- Despliegue mediante el motor Voixful 0.7.0 o superior; las versiones anteriores no pueden cargar esta compilación. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia de 297–302 ms para un clip de 10 s y de 481–516 ms para uno de 25,7 s en un M5 Pro, con carga en caliente de 1,6 s y carga en frío de 34 s.
- El modelo se descarga con `hf download` y se ejecuta con `voixful transcribe clip.wav --model canary-qwen-2.5b-v2.aimodel`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| voixful-canary-qwen-2.5b (esta ficha) | 2.5B | no disponible | CC-BY-4.0 | Core AI para Apple Silicon | Compilación int8 optimizada para Core AI, solo inglés |
| nvidia/canary-qwen-2.5b | 2.5B | no disponible | CC-BY-4.0 | NeMo, PyTorch | Modelo original; requiere GPU o CPU con NeMo |
| Canary-1B-v2 | 1B | no disponible | no disponible | MLX Audio (`canary`) | Alternativa más pequeña disponible en MLX; no es el mismo modelo |
| Whisper large-v3 | 1.55B | 30 s de audio | MIT | Múltiples runtimes (whisper.cpp, MLX, etc.) | Multilingüe, ecosistema más amplio; no comparable en arquitectura de voz aumentada con LLM |

No existe un port de MLX de Canary-Qwen 2.5B a fecha de 10 de diciembre de 2026, según la model card, por lo que la comparación directa con MLX no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- Riesgo de alucinación y de errores en números y estilo: la propia model card documenta una discrepancia ("60 years" frente a "sixty years") y la compilación anterior perdía mayúsculas y estilo numérico.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución a NVIDIA como autor de los pesos originales y a AustinJiangH por la conversión.
- Dependencia estricta de macOS 27, Apple Silicon y Voixful 0.7.0 o superior; no es portable a otros runtimes ni a GPUs de otros fabricantes.
- El rendimiento medido se obtuvo con la GPU al 90–98 % de utilización por otras aplicaciones, por lo que las cifras absolutas pueden variar según la carga del sistema.
- El pase `--bullets` usa el modelo Qwen3 sin el adaptador de ASR y puede introducir diferencias de formato respecto a la transcripción original.
- No se han publicado evaluaciones de sesgo, robustez ante ruido o acentos distintos del inglés estadounidense.
- El repositorio tiene muy poca tracción (7 descargas, 0 likes), lo que reduce la validación comunitaria y el soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-canary-qwen-2.5b
- Modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b
- Motor Voixful: https://github.com/AustinJiangH/voixful
- Aplicación PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
- Dataset FLEURS (usado en las mediciones): no disponible como enlace en la información proporcionada
