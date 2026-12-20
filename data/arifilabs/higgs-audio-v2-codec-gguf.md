# ArifiLabs/Higgs-Audio-V2-Codec-GGUF

## Resumen

Higgs-Audio-V2-Codec-GGUF es una conversión a formato GGUF del tokenizador de audio `bosonai/higgs-audio-v2-tokenizer` de Boson AI, publicada por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp`. No es un modelo generativo de texto, sino un códec neuronal de audio de 8 codebooks y 24 kHz que combina un codificador/decodificador acústico DAC con un codificador semántico HuBERT de 16 kHz. La conversión separa el modelo original en tres piezas GGUF: un decodificador DAC (vocoder) en F16 de 42,7 MiB y en F32 de 85,2 MiB, y un codificador DAC+HuBERT en F16 de 316,5 MiB.

El objetivo de esta conversión es habilitar síntesis y clonación de voz sin dependencias de Python, integrándose con los modelos TTS hermanos de ArifiLabs (`OmniVoice-GGUF` y `Reverb-TTS-GGUF`), que comparten exactamente el mismo vocoder de 42,7 MiB sin duplicar VRAM. El decodificador F16 alcanza 282,5x tiempo real sobre Vulkan con una correlación coseno de 0,99986 frente a la referencia F32, lo que lo hace adecuado para inferencia de baja latencia en hardware modesto.

El modelo acumula 731 descargas y 0 likes en el Hub, con un tamaño de repositorio de 0,5 GB y 163.087.744 parámetros de pesos completos según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal de audio: encoder/decoder DAC acústico + encoder semántico HuBERT 16 kHz, 8 codebooks, 24 kHz |
| Parametros totales | 163.087.744 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F16 y F32 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | boson-higgs-audio-2-community-license (basada en Meta Llama 3 Community License) |
| Formato de pesos | GGUF |
| Tamano del repo | 0,5 GB |
| Pipeline | audio-to-audio |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al tokenizador `bosonai/higgs-audio-v2-tokenizer` de Boson AI: un códec de audio neuronal de 8 codebooks a 24 kHz que empareja un codificador/decodificador acústico DAC con un codificador semántico HuBERT de 16 kHz. La conversión de ArifiLabs extrae únicamente las piezas necesarias para síntesis y clonación: el decodificador DAC (vocoder) y el codificador DAC+HuBERT.

La conversión GGUF está implementada en el runtime `llama-voice.cpp` (C++20/ggml), con scripts de conversión `tools/convert_reverb_gguf.py`, `tools/convert_higgs_encoder_gguf.py` y la implementación `src/models/higgs_dac.cpp`. No se dispone de información sobre el entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Decodificación de audio: convierte representaciones latentes del códec (8 codebooks) en audio PCM a 24 kHz mediante el vocoder DAC.
- Codificación de audio: extrae representaciones acústicas y semánticas (DAC + HuBERT 16 kHz) de clips de voz.
- Clonación de voz: el codificador permite convertir un clip limpio de 5-15 s en un fichero `.voice` sin Python.
- Integración con TTS: el vocoder F16 es el decodificador por defecto compartido por `OmniVoice-GGUF` y `Reverb-TTS-GGUF`.
- Inferencia nativa en C++: ejecución mediante `llama-voice-cli` sin dependencias de Python.
- Aceleración Vulkan: el decodificador F16 alcanza 282,5x tiempo real en Vulkan.
- No es un modelo de generación de texto, razonamiento, código ni visión.

## Casos de uso

- Síntesis de voz local de baja latencia: el decodificador DAC F16 (42,7 MiB) se usa como vocoder en pipelines TTS (OmniVoice, Reverb-TTS) para convertir latentes en audio 24 kHz con 282,5x tiempo real en Vulkan, adecuado para aplicaciones interactivas en tiempo real.
- Clonación de voz sin Python: el codificador F16 (316,5 MiB) convierte un clip limpio de 5-15 s en un fichero `.voice` mediante `llama-voice-cli --download higgs-encoder`, habilitando pipelines de clonación de hablante en entornos C++.
- Despliegue en hardware de consumo: el vocoder de 42,7 MiB cabe en cualquier GPU con pocos cientos de MiB de VRAM, permitiendo TTS local en portátiles o equipos con GPU integrada.
- Integración en aplicaciones de escritorio o embebidas: el runtime C++20/ggml permite incrustar síntesis de voz en aplicaciones nativas sin stack de Python.
- Pipelines de audio-to-audio: el códec puede usarse como cuello de botella acústico en tareas de conversión de voz, re-síntesis o procesado de audio.
- Compartición de VRAM en stacks multi-modelo: al compartir el mismo vocoder de 42,7 MiB entre OmniVoice y Reverb-TTS, se evita duplicar memoria en despliegues con varios modelos TTS.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad del decodificador F16 en Vulkan | 282,5x tiempo real |
| Correlación coseno F16 vs F32 | 0,99986 |
| Tamano del decodificador F16 | 42,7 MiB |
| Tamano del decodificador F32 | 85,2 MiB |
| Tamano del codificador F16 | 316,5 MiB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el decodificador F16 requiere aproximadamente 42,7 MiB de pesos; el codificador F16, aproximadamente 316,5 MiB. El decodificador F32 requiere aproximadamente 85,2 MiB.
- GPU recomendadas: cualquier GPU con soporte Vulkan; el decodificador F16 alcanza 282,5x tiempo real en Vulkan.
- Cabe en GPU de consumo: sí, el vocoder de 42,7 MiB cabe en cualquier GPU consumer, incluida GPU integrada.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20/ggml con `llama-voice-cli`), con descarga mediante `llama-voice-cli --download higgs-dac` y `--download higgs-encoder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 282,5x tiempo real sobre Vulkan para el decodificador F16 (medido por el autor).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Uso |
|---|---|---|---|---|
| Higgs-Audio-V2-Codec-GGUF (este) | Códec DAC+HuBERT GGUF | 42,7 MiB (dec) / 316,5 MiB (enc) | Boson Higgs Audio 2 Community | OmniVoice y Reverb-TTS |
| qwen3-tts-decoder-12hz-q8_0.gguf | Vocoder BigVGAN GGUF | 165 MiB | no disponible | Qwen3-TTS y Breeze-TTS-2 |
| bosonai/higgs-audio-v2-tokenizer | Códec original (PyTorch) | 163.087.744 parámetros | Boson Higgs Audio 2 Community | Referencia upstream |

El vocoder de este repositorio (42,7 MiB) es notablemente más pequeño que el decodificador BigVGAN de Qwen3-TTS (165 MiB), aunque sirven a stacks TTS distintos y no son intercambiables.

## Limitaciones y advertencias

- Licencia restrictiva: Boson Higgs Audio 2 Community License, basada en Meta Llama 3 Community License; revisar los términos antes de uso comercial.
- Licencia del runtime: `llama-voice.cpp` usa MITNC-1.0 (MIT + exclusión de Anthropic/Claude), lo que puede requerir revisión en escáneres de compliance corporativos.
- No es un modelo generativo de texto: no soporta razonamiento, código, matemáticas ni visión.
- Idiomas soportados: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la calidad de la síntesis depende de la fidelidad del códec y del modelo TTS que lo alimente.
- El decodificador F16 introduce una pequeña diferencia numérica frente a F32 (cos = 0,99986), no bit-exacta; usar F32 si se requiere exactitud.
- Solo es compatible con los modelos TTS hermanos de ArifiLabs (OmniVoice, Reverb-TTS); no es intercambiable con Qwen3-TTS ni Breeze-TTS-2.
- El repositorio tiene 0 likes y 731 descargas, lo que indica adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
- Modelo original: https://huggingface.co/bosonai/higgs-audio-v2-tokenizer
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Colección de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
