# EryriLabs/pocket-tts-en-GGUF

## Resumen

Pocket TTS es un modelo de texto a voz (TTS) desarrollado por Kyutai, disenado para sintetizar habla de forma eficiente en CPU sin necesidad de GPU. Con aproximadamente 100 millones de parametros en su variante estandar (y unos 300 millones en la variante francesa de 24 capas), emplea una arquitectura transformer combinada con el codec de audio Mimi y un codificador de hablante. Esta ficha corresponde a la conversion a formato GGUF realizada por EryriLabs, pensada para ejecutarse directamente con `llama-tts` de llama.cpp.

La relevancia de esta publicacion radica en que, segun el autor, se trata de las primeras conversiones GGUF completas que incluyen tanto el modelo como el proyector multimodal (`mmproj`, que contiene el codec Mimi y el codificador de hablante). Sin ese proyector, las conversiones previas no podian ejecutarse en el soporte nativo de Pocket TTS de llama.cpp. El repositorio empaqueta un modelo independiente por idioma (ingles, frances, aleman, italiano, portugues, espanol y gales), con pesos en precision F16/F32 sin cuantizacion adicional.

Ademas, el repositorio incluye una variante en gales entrenada desde cero por EryriLabs con 173 horas de audio bajo licencia abierta, lo que la convierte, segun sus autores, en el primer TTS en gales capaz de hablar con una voz personalizada a partir de unos segundos de audio de referencia y ejecutarse localmente en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codec de audio Mimi y codificador de hablante (proyector multimodal `mmproj`) |
| Parametros totales | 79.623.168 (metadatos del Hub); ~100 M en la variante estandar, ~300 M en la francesa de 24 capas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16/F32 (sin cuantizacion adicional en la conversion) |
| Idiomas soportados | Ingles, frances, aleman, italiano, portugues, espanol y gales (un modelo independiente por idioma) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (pares modelo + `mmproj` por idioma) |

## Arquitectura y entrenamiento

Pocket TTS combina un transformer (16 capas en las variantes estandar, 24 en la francesa) con el codec de audio Mimi de Kyutai y un codificador de hablante. La generacion produce audio WAV mono a 24 kHz con una tasa de aproximadamente 12,5 frames por segundo. Cada idioma dispone de su propio par de archivos: el modelo (`pocket-tts-<idioma>.gguf`) y el proyector multimodal (`mmproj-pocket-tts-<idioma>.gguf`), que debe mantenerse emparejado con su modelo correspondiente.

Las conversiones de los seis idiomas de Kyutai se generaron con `convert_hf_to_gguf.py` de llama.cpp (commit `9f0d017`) a partir de los checkpoints base `kyutai/pocket-tts` (`languages/<nombre>`, y `french_24l` para frances), con tensores F16/F32 tal como los emite el conversor. La variante en gales es un modelo comunitario entrenado desde cero por EryriLabs sobre 173 horas de habla galesa con licencia abierta, usando la receta de Pocket TTS y el codec Mimi congelado de Kyutai; no contiene pesos de idioma de Kyutai. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz (texto a audio) en siete idiomas con un modelo independiente por idioma.
- Clonacion de voz por referencia: un clip de audio de unos segundos define el timbre; el idioma lo fijan los pesos, no la referencia.
- Ejecucion en CPU sin GPU, con factores de tiempo real superiores a 1 en escritorio.
- Salida en WAV mono a 24 kHz, ~12,5 frames por segundo.
- Integracion nativa con `llama-tts` de llama.cpp (soporte fusionado en upstream desde el commit `9f0d017`).
- Servidor HTTP compatible con OpenAI (`POST /v1/audio/speech`) mediante `llama-tts-server`.
- Encadenamiento con modelos de audio de entrada para asistentes de voz locales (por ejemplo, Gemma 4 audio-in hacia Pocket TTS, ~1,3 s hasta el primer audio).

## Casos de uso

- Asistentes de voz locales en CPU: el modelo sintetiza a ~5,5-6x tiempo real en CPU de escritorio (frances ~2,9x), lo que permite montar un asistente conversacional completo sin GPU combinando un modelo de audio de entrada con `llama-tts-server`.
- Lectura de contenido en aplicaciones de accesibilidad: conversion de texto a voz en tiempo real en equipos modestos, con salida WAV a 24 kHz y latencia baja gracias a la ejecucion en CPU.
- Generacion de audio para videojuegos y prototipos: clonacion de timbre a partir de clips de referencia propios, con un modelo por idioma para doblaje o voces de personajes.
- Doblaje y localizacion multilingue: un mismo flujo puede generar voz en ingles, frances, aleman, italiano, portugues o espanol manteniendo el timbre de una referencia en ingles, ya que la referencia solo aporta timbre.
- Integracion en pipelines de CI/CD o servicios backend: el servidor compatible con OpenAI permite sustituir llamadas a APIs de TTS por inferencia local con licencia CC-BY-4.0.
- Preservacion linguistica y aplicaciones en gales: la variante entrenada desde cero permite TTS en gales con voz personalizada en CPU, util para contenido educativo o medios en lengua galesa.
- Sistemas embebidos y edge: la edicion Jetson de `jetson-voice-assistant` demuestra el despliegue en hardware de borde con la cadena completa de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (como MMLU o WER sobre conjuntos publicos) en la informacion disponible. Los unicos datos de rendimiento aportados son factores de tiempo real medidos con `llama-tts`:

| Medicion | Valor |
|---|---|
| Ingles en CPU de escritorio | ~5,5-6x tiempo real |
| Frances en CPU de escritorio | ~2,9x tiempo real |
| Gales (i9-13900K, 1 hilo) | Real time factor 0,65 (~1,5x tiempo real) |
| Gales (i9-13900K, 8 hilos) | Real time factor 0,24 (~4x tiempo real) |
| Calidad gales vs. original PyTorch | WER equivalente dentro del ruido de muestreo |
| Tasa de fallo de voicing en gales | ~40 % de las muestras, mayoritariamente frases largas |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para ejecutarse en CPU.
- Tamano en disco por par modelo + `mmproj`: 152 MB en ingles, aleman, italiano, portugues y espanol; 584 MB en frances (24 capas); 613 MB en gales. El repositorio completo ocupa 2,4 GB.
- GPU recomendadas: no aplica; el caso de uso principal es CPU. Existen portes a ONNX, CoreML y MLX para otras plataformas.
- Encaje en GPU de consumo: irrelevante para el flujo principal, al estar orientado a CPU.
- Despliegue: `llama-tts` de llama.cpp oficial (commit `9f0d017` o posterior), `llama-tts-server` para un servidor HTTP compatible con OpenAI, y `jetson-voice-assistant` para NVIDIA Jetson.
- Latencia y throughput: ~5,5-6x tiempo real en ingles y ~2,9x en frances en CPU de escritorio; en gales, ~4x tiempo real con 8 hilos en un i9-13900K; ~1,3 s hasta el primer audio en la cadena completa de asistente de voz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS (esta conversion GGUF) | ~100 M (~300 M en frances) | No disponible | Si, ~5,5-6x tiempo real | CC-BY-4.0 | Hugging Face, llama.cpp |
| Pocket TTS original (Kyutai) | ~100 M (~300 M en frances) | No disponible | Si (disenado para CPU) | No disponible en la informacion | Hugging Face |
| Portes ONNX / CoreML / MLX de Pocket TTS | ~100 M | No disponible | Si (segun plataforma) | No disponible en la informacion | No disponible |
| Otras conversiones GGUF de Pocket TTS | ~100 M | No disponible | Si | No disponible en la informacion | Sin `mmproj`, no ejecutan en `llama-tts` |

No se dispone de datos sobre otros modelos TTS comparables (como familias de codigo abierto alternativas) en la informacion proporcionada.

## Limitaciones y advertencias

- Un archivo de referencia de hablante es practicamente obligatorio: sin el, el modelo apenas produce audio.
- La variante en gales falla una comprobacion de voicing en aproximadamente el 40 % de las muestras, sobre todo en frases largas; se recomienda dividir el texto en frases, generar varias muestras y usar `--temp 0.3`.
- En espanol, evitar prompts que empiecen por `¡`, ya que puede truncar la generacion tras una fraccion de segundo.
- Los archivos `mmproj` son especificos de cada idioma y deben emparejarse con su modelo; mezclarlos produce resultados incorrectos.
- La referencia de voz solo aporta timbre; el idioma lo determinan los pesos. Las voces de referencia deben ser propias o usarse con permiso.
- El repositorio se distribuye "AS IS" como proyecto hobby e investigacion independiente de EryriLabs (Dwain Barnes), sin garantias ni soporte comercial.
- La licencia CC-BY-4.0 exige atribucion; conviene revisar las condiciones de los clips de voz de referencia y de los datos de entrenamiento del modelo en gales (detallados en `welsh/README.md`).
- No hay datos publicados sobre sesgos, tasas de alucinacion o comportamiento fuera de los siete idiomas soportados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/pocket-tts-en-GGUF
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Voces de referencia: https://huggingface.co/kyutai/tts-voices
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Servidor compatible con OpenAI: https://github.com/dwain-barnes/llama-tts-server
- Edicion para Jetson: https://github.com/dwain-barnes/jetson-voice-assistant
- Paper referenciado (arXiv:2509.06926): https://arxiv.org/abs/2509.06926
- Detalles del modelo en gales: https://huggingface.co/EryriLabs/pocket-tts-en-GGUF/blob/main/welsh/README.md
