# ArifiLabs/Higgs-Audio-V2-Codec-GGUF

## Resumen

ArifiLabs/Higgs-Audio-V2-Codec-GGUF es un paquete de pesos en formato GGUF derivado de bosonai/higgs-audio-v2-tokenizer, el codec neural de audio de 24 kHz de Boson AI con ocho codebooks que combina un encoder/decoder acústico DAC con un encoder semántico HuBERT de 16 kHz. El repositorio no contiene el modelo generativo completo, sino los componentes de codec necesarios para la síntesis y la clonación de voz dentro del ecosistema llama-voice.cpp: un decoder DAC de 42,7 MiB en F16 (recomendado como vocoder por defecto), una referencia F32 de 85,2 MiB y un encoder de 316,5 MiB que permite clonar voces sin Python.

La relevancia de esta publicación es de infraestructura: permite ejecutar la parte de audio de los modelos TTS OmniVoice y Reverb-TTS en C++20 sobre Vulkan, con un vocoder de solo 42,7 MiB que alcanza 282,5 veces tiempo real y una correlación coseno de 0,99986 frente a la referencia F32. Los tres ficheros juntos suman aproximadamente 0,5 GB, frente a los 163.087.744 parámetros declarados para el tokenizer original en los metadatos del Hub.

Conviene advertir de que el autor ha marcado el repositorio como archivo histórico: planea sustituir llama-voice.cpp por Sada, un motor de audio Vulkan, y mover los modelos pequeños de menos de 300 MB a pesos sin cuantizar F16 y F32, con lo que los ficheros Q8_0 y Q5_0 quedarán obsoletos. Los ficheros actuales se mantienen en línea para no romper la versión 0.7.3 del runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codec neural de audio: encoder/decoder acústico DAC más encoder semántico HuBERT (16 kHz), 8 codebooks y 24 kHz de salida |
| Parámetros totales | 163.087.744 (metadatos del Hub, referidos al tokenizer base bosonai/higgs-audio-v2-tokenizer) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16 y F32 en este repositorio; el aviso de deprecación menciona también Q8_0 y Q5_0 |
| Idiomas soportados | No disponible |
| Licencia | Boson Higgs Audio 2 Community License (basada en Meta Llama 3 Community License); runtime y scripts de conversión de Arifi Labs bajo MITNC-1.0 |
| Formato de pesos | GGUF (ficheros higgs-codec-encoder-f16.gguf, higgs-dac-decoder-f16.gguf y higgs-dac-decoder-f32.gguf) |

## Arquitectura y entrenamiento

El componente subyacente es el tokenizer de Higgs Audio V2 de Boson AI: un codec de audio neural que empareja un encoder/decoder acústico DAC con un encoder semántico HuBERT muestreado a 16 kHz y produce representaciones discretas de 8 codebooks para audio a 24 kHz. Arifi Labs no ha reentrenado el modelo, sino que ha extraído y convertido a GGUF las partes necesarias para la síntesis: un decoder DAC en F16 de 42,7 MiB compartido por OmniVoice y Reverb-TTS, su referencia bit-exacta en F32 de 85,2 MiB y un encoder DAC acústico más HuBERT en F16 de 316,5 MiB para la clonación de voz sin Python.

La innovación técnica declarada es de ingeniería de inferencia, no de entrenamiento: el decoder F16 reproduce la salida F32 con una correlación coseno de 0,99986 y se ejecuta a 282,5 veces tiempo real sobre Vulkan, lo que permite reutilizar un único vocoder entre varios modelos TTS sin duplicar el consumo de VRAM. No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, ya que el repositorio no entrena ningún modelo. Los ficheros incluidos en el repo son tres, con tamaños de 316,5 MiB (encoder), 42,7 MiB (decoder F16) y 85,2 MiB (decoder F32), y se distribuyen junto a un fichero SHA256SUMS.txt con sus sumas de verificación.

## Capacidades

- Decodificación de tokens de audio a forma de onda PCM a 24 kHz mediante el vocoder DAC.
- Extracción de representaciones de codec (8 codebooks) a partir de audio de entrada con el encoder acústico y semántico incluido.
- Clonación de voz sin dependencias de Python: el encoder permite convertir un clip limpio de 5 a 15 segundos en un fichero de voz reutilizable.
- Integración directa como componente de los modelos TTS OmniVoice-GGUF y Reverb-TTS-GGUF, que comparten exactamente el mismo vocoder de 42,7 MiB.
- Ejecución en un runtime C++20 nativo (llama-voice.cpp) con backend Vulkan, sin pila Python.
- No incluye generación de texto, razonamiento, código, tool calling, capacidades de agente, visión ni modo de pensamiento: es exclusivamente un componente de audio.

## Casos de uso

- Síntesis de voz en local con OmniVoice o Reverb-TTS: el decoder F16 de 42,7 MiB actúa como vocoder por defecto y convierte los tokens del modelo TTS en audio a 24 kHz con 282,5 veces tiempo real, lo que permite generar en tiempo real en GPU de consumo.
- Clonación de voz sin Python: el encoder higgs-codec-encoder-f16.gguf permite convertir un clip limpio de 5 a 15 segundos en un fichero de voz y reutilizarlo en el pipeline de síntesis, sin necesidad de instalar PyTorch ni dependencias de audio en Python.
- Despliegue en dispositivos con VRAM limitada: al compartir un único vocoder entre varios modelos TTS, el consumo de memoria del componente acústico se mantiene constante en unos 42,7 MiB, lo que facilita servir varios modelos de voz en la misma GPU.
- Integración en aplicaciones de escritorio o embebidas en C++: el runtime C++20 con Vulkan permite enlazar el codec dentro de una aplicación nativa sin arrastrar un entorno Python, algo útil para clientes de escritorio, plugins de DAW o sistemas embebidos.
- Evaluación y validación de pipelines de audio: la referencia F32 bit-exacta sirve como patrón para comprobar que una implementación propia del decoder reproduce la salida esperada, y las sumas SHA-256 publicadas permiten verificar la integridad de los ficheros descargados.
- Investigación sobre codecs neurales: el par encoder/decoder permite analizar cómo se comportan las representaciones de 8 codebooks a 24 kHz y comparar reconstrucciones entre cuantizaciones y backends de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento declarados por el autor son la velocidad del decoder F16 (282,5 veces tiempo real sobre Vulkan) y su fidelidad frente a la referencia F32 (correlación coseno de 0,99986).

## Requisitos de hardware

- Decoder DAC F16: 42,7 MiB de pesos; cabe holgadamente en cualquier GPU de consumo, incluida una iGPU con soporte Vulkan.
- Decoder DAC F32: 85,2 MiB de pesos; también cabe en cualquier GPU de consumo.
- Encoder completo (DAC más HuBERT): 316,5 MiB de pesos; cabe en GPUs de consumo de gama media y alta, como una RTX 3060 o superior, y en muchas iGPU modernas.
- Repositorio completo en disco: aproximadamente 0,5 GB.
- Backends de despliegue: llama-voice.cpp v0.7.3 con Vulkan; llama-voice-cli para la descarga de los paquetes higgs-dac y higgs-encoder. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM de texto.
- Rendimiento: 282,5 veces tiempo real sobre Vulkan para el decoder F16. No se dispone de cifras de latencia por petición ni de throughput en lotes.

## Comparativa con modelos similares

| Modelo | Función | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/Higgs-Audio-V2-Codec-GGUF | Vocoder y encoder de codec (GGUF) | 163.087.744 (tokenizer base) | No disponible | Boson Higgs Audio 2 Community License | Hugging Face, GGUF |
| bosonai/higgs-audio-v2-tokenizer | Codec neural original (DAC + HuBERT) | 163.087.744 | No disponible | Boson Higgs Audio 2 Community License | Hugging Face |
| qwen3-tts-decoder-12hz-q8_0.gguf | Vocoder BigVGAN para Qwen3-TTS y Breeze-TTS-2 | No disponible | No disponible | No disponible | Hugging Face (colección ArifiLabs) |

## Limitaciones y advertencias

- El repositorio está marcado por el autor como archivo histórico: los ficheros Q8_0 y Q5_0 se depreciarán cuando se publique el motor Sada, que pasará los modelos de menos de 300 MB a F16 y F32 sin cuantizar.
- Este repositorio no contiene un modelo generativo de voz: sin OmniVoice-GGUF o Reverb-TTS-GGUF (o un encoder y un generador compatibles) no puede producir habla por sí solo.
- No es compatible con Qwen3-TTS ni con Breeze-TTS-2, que usan un vocoder BigVGAN distinto (qwen3-tts-decoder-12hz-q8_0.gguf, 165 MiB).
- La licencia es la Boson Higgs Audio 2 Community License, basada en la Meta Llama 3 Community License, con "Built with Meta Llama 3" y condiciones de atribución y restricciones de uso que deben revisarse en el fichero LICENSE antes de cualquier despliegue comercial; el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0.
- La clonación de voz con el encoder está pensada para clips limpios de 5 a 15 segundos; la información disponible no detalla el comportamiento con audio ruidoso, con varias voces o con duraciones fuera de ese rango.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluación de calidad subjetiva (MOS) de la reconstrucción.
- Los datos de parámetros provienen de los metadatos del Hub referidos al tokenizer base, no de una medición sobre los pesos GGUF incluidos, por lo que conviene verificarlos contra el repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
- Modelo base: https://huggingface.co/bosonai/higgs-audio-v2-tokenizer
- Repositorio del runtime: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Portal del proyecto: https://arifilabs.com/llama-voice-cpp/
