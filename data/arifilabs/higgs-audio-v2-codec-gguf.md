# ArifiLabs/Higgs-Audio-V2-Codec-GGUF

## Resumen
Higgs Audio V2 Codec (GGUF) es una cuantizacion en formato GGUF del tokenizer de audio `bosonai/higgs-audio-v2-tokenizer` de Boson AI, publicada por ArifiLabs para su runtime nativo en C++20 `llama-voice.cpp`. No es un modelo generativo de texto, sino un codec neuronal de audio de 8 libros de codigos a 24 kHz compuesto por un encoder/decoder acustico DAC y un encoder semantico HuBERT a 16 kHz, del que se ha derivado un vocoder de sintesis puro para reconstruir audio a partir de tokens discretos.

El repositorio distribuye tres variantes: `higgs-dac-decoder-f16.gguf` (42,7 MiB, vocoder recomendado por defecto, 282,5x tiempo real en Vulkan y una similitud coseno de 0,99986 frente a FP32), `higgs-dac-decoder-f32.gguf` (85,2 MiB, referencia bit-exacta) y `higgs-codec-encoder-f16.gguf` (316,5 MiB, encoder completo para clonacion de voz en formato `.voice` sin dependencias de Python). El modelo completo declarado en metadatos del Hub cuenta con 163.087.744 parametros.

La relevancia actual reside en que permite ejecutar inferencia de audio completamente en C++ sin Python y compartiendo residente en VRAM el vocoder de 42,7 MiB entre los modelos hermanos `OmniVoice-GGUF` y `Reverb-TTS-GGUF`. La licencia es la Boson Higgs Audio 2 Community License, derivada de la Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal de audio DAC (encoder/decoder acustico, 24 kHz) + encoder semantico HuBERT (16 kHz), 8 libros de codigos |
| Parametros totales | 163.087.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y F32 (variantes GGUF separadas) |
| Idiomas soportados | no disponible |
| Licencia | boson-higgs-audio-2-community-license (basada en Meta Llama 3 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base `bosonai/higgs-audio-v2-tokenizer` es un codec de audio neuronal de 8 libros de codigos a 24 kHz que combina un encoder/decoder acustico DAC con un encoder semantico HuBERT a 16 kHz. La conversion de ArifiLabs separa las funciones en artefactos especializados: un decoder DAC de sintesis pura en F16 (42,7 MiB) y F32 (85,2 MiB), y un encoder completo en F16 (316,5 MiB) que integra tanto el componente acustico DAC como el HuBERT a 16 kHz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. La innovacion tecnica destacada de esta conversion es la compactacion del decoder F16 hasta 42,7 MiB manteniendo una similitud coseno de 0,99986 frente a la referencia F32, lo que permite su uso como vocoder compartido entre modelos TTS con cero duplicacion de VRAM. El runtime `llama-voice.cpp` esta implementado en C++20 y se publica bajo licencia MITNC-1.0.

## Capacidades
- Reconstruccion (sintesis) de audio a 24 kHz a partir de tokens discretos generados por un modelo TTS.
- Codificacion de audio a tokens en 8 libros de codigos mediante el encoder DAC + HuBERT.
- Clonacion de voz sin Python: el encoder convierte un clip limpio de 5 a 15 segundos en un fichero `.voice`.
- Inferencia acelerada en Vulkan con 282,5x tiempo real en el decoder F16.
- Vocoder compartido entre `OmniVoice-GGUF` y `Reverb-TTS-GGUF`.
- Operacion nativa en C++20 via `llama-voice-cli` (descarga de modelos incluida).
- No dispone de generacion de texto, razonamiento, tool calling ni capacidades de vision.

## Casos de uso
- Sintesis de voz de baja latencia en aplicaciones de escritorio: el decoder F16 de 42,7 MiB permite reconstruir audio a 24 kHz con un factor de 282,5x tiempo real en Vulkan, lo que lo hace adecuado para asistentes locales sin Python.
- Clonacion de voz rapida: el encoder convierte un clip limpio de 5-15 s en un fichero `.voice` que los modelos TTS consumen directamente, eliminando la necesidad de un pipeline Python en produccion.
- Servidores TTS multihilo con VRAM compartida: al ser el mismo vocoder para `OmniVoice` y `Reverb-TTS`, se carga una unica instancia de 42,7 MiB en memoria y se reutiliza entre ambos modelos, reduciendo el consumo de VRAM.
- Integracion en el runtime `llama-voice.cpp`: los binarios C++20 (v0.7.3, 48/48 tests) permiten empaquetar la inferencia de audio en aplicaciones nativas sin dependencias de Python ni PyTorch.
- Comparativas y validacion de calidad: la variante F32 bit-exacta sirve como referencia para medir el impacto de cuantizacion en pipelines de evaluacion de codecs.
- Sistemas embebidos y edge: el tamano de 42,7 MiB del decoder F16 permite cargarlo en dispositivos con VRAM o memoria limitadas en comparacion con vocoders BigVGAN (165 MiB) como el usado por Qwen3-TTS.
- Prototipado en demos interactivas: la showcase en Hugging Face Spaces y el comparador web permiten probar reconstruccion de audio sin instalar el stack completo.

## Benchmarks y rendimiento

| Metrica | Higgs DAC decoder F16 | Higgs DAC decoder F32 | Referencia |
|---|---|---|---|
| Tamano | 42,7 MiB | 85,2 MiB | no disponible |
| Rendimiento (Vulkan) | 282,5x tiempo real | no disponible | no disponible |
| Similitud coseno vs F32 | 0,99986 | 1,0 (referencia) | no disponible |
| Pruebas del runtime | 48/48 tests (v0.7.3) | 48/48 tests (v0.7.3) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un codec de audio) ni metricas objetivas de calidad perceptual en la informacion disponible.

## Requisitos de hardware
- Decoder F16: 42,7 MiB de pesos, apto para cualquier GPU consumer, iGPU con Vulkan e incluso CPU.
- Decoder F32: 85,2 MiB de pesos, igualmente apto para hardware modesto.
- Encoder F16: 316,5 MiB de pesos, tambien cabe en GPUs consumer (RTX 3060, RTX 4090) y en buena parte de iGPUs.
- VRAM total estimada para un pipeline TTS completo: no disponible, depende del modelo TTS acompanahte (OmniVoice o Reverb-TTS).
- Aceleracion: Vulkan en GPUs consumer; no se reportan cifras para CUDA, Metal ni otras APIs en la informacion proporcionada.
- Despliegue: runtime nativo `llama-voice.cpp` (descarga via `llama-voice-cli --download higgs-dac` y `--download higgs-encoder`).
- Latencia/throughput: 282,5x tiempo real en Vulkan con el decoder F16; el resto de metricas no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Higgs Audio V2 Codec GGUF (este) | Codec DAC + HuBERT GGUF | 163.087.744 parametros; decoder F16 42,7 MiB | Vocoder y encoder para llama-voice.cpp | Boson Higgs Audio 2 Community License | Hugging Face (ArifiLabs) |
| bosonai/higgs-audio-v2-tokenizer | Codec DAC + HuBERT original | 163.087.744 parametros | Codec de audio 24 kHz | Boson Higgs Audio 2 Community License | Hugging Face (Boson AI) |
| qwen3-tts-decoder-12hz-q8_0.gguf | Vocoder BigVGAN | 165 MiB | Vocoder para Qwen3-TTS y Breeze-TTS-2 | no disponible en la informacion proporcionada | Hugging Face (ecosistema ArifiLabs) |

La comparativa se limita a los artefactos mencionados en la model card; no se dispone de datos de rendimiento de los modelos alternativos para comparar.

## Limitaciones y advertencias
- Es un codec/vocoder, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El decoder de sintesis puro no acepta audio de entrada; para codificar audio es imprescindible el encoder (`higgs-codec-encoder-f16.gguf`).
- Solo se ha verificado el rendimiento en Vulkan; otras APIs o CPUs no estan documentadas en la informacion proporcionada.
- La licencia Boson Higgs Audio 2 Community License esta basada en la Meta Llama 3 Community License e incluye restricciones que conviene revisar antes de uso comercial o redistribucion.
- El runtime `llama-voice.cpp` se distribuye bajo MITNC-1.0, distinta de la licencia de los pesos.
- No se documentan sesgos, cobertura linguistica ni riesgos de alucinacion para este artefacto; al ser un codec, el riesgo principal es la degradacion de calidad audio percibida en cuantizacion, mitigada por el coseno de 0,99986 declarado.
- No es compatible con los pipelines de Qwen3-TTS ni Breeze-TTS-2, que usan otro vocoder (`qwen3-tts-decoder-12hz-q8_0.gguf`).
- La informacion de idiomas no esta disponible; no asumir soporte multilingue sin verificar.

## Enlaces
- Hugging Face: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
- Modelo base: https://huggingface.co/bosonai/higgs-audio-v2-tokenizer
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Showcase en Hugging Face Spaces: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion completa de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
