# KittenML/multimodal.cpp-ggufs

## Resumen

Multimodal.cpp-ggufs es un repositorio de pesos cuantizados en formato GGUF y ONNX para el runtime Multimodal.cpp, desarrollado por KittenML. No se trata de un modelo único, sino de una colección de conversiones de más de treinta modelos de audio, imagen y vídeo a un formato común ejecutable en C++ nativo sobre ggml, orientado a inferencia on-device sin dependencias de Python ni de frameworks de deep learning completos.

El repositorio cubre tres grandes familias de tareas: síntesis de voz (text-to-speech), reconocimiento automático de voz (ASR) y generación de imagen y vídeo. Entre los modelos convertidos figuran Kokoro-82M, Whisper-large-v3-turbo, Qwen3-TTS, Chatterbox-Turbo, FLUX.3-Image-Klein, Wan2.2-TI2V-5B y varios modelos propios de KittenML (KittenTTS, KittenASR). La relevancia actual reside en la posibilidad de desplegar pipelines multimodales de audio y visión en hardware de consumo o en entornos embebidos mediante un único runtime en C++.

El repositorio ocupa 738,8 GB e incluye múltiples precisiones por modelo (f32, bf16, f16, q8_0, q4_k y variantes int8/int4/ternary). Cada subcarpeta corresponde a un modelo con su propia licencia, que en varios casos es no comercial, por lo que la licencia global del repositorio se declara como "other".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: TTS (difusión, autoregresiva, flow matching), ASR (Conformer, transformer encoder-decoder), generación de imagen (difusión) y vídeo (difusión) |
| Parametros totales | Variable por modelo; el conjunto incluye desde 82M (Kokoro) hasta varios miles de millones (FLUX.3-Image-Klein, Wan2.2-TI2V-5B); no disponible un total agregado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32, bf16, f16, q8_0, q4_k, iq3_xxs, int8, int4 (Q4_K_M), ternary, f32-multilingual |
| Idiomas soportados | no disponibles (depende de cada modelo base; varios son multilingües, p. ej. IndicConformer, Whisper, Kyutai TTS en/fr) |
| Licencia | other (cada modelo mantiene su licencia original: MIT, Apache-2.0, CC BY 4.0, FLUX Kommunity License, Fish Audio Community License, BreezeBlue Non-Commercial, Stellon Labs Community License) |
| Formato de pesos | GGUF y ONNX |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrupa conversiones de modelos preexistentes al formato GGUF de ggml y a ONNX para su ejecución con Multimodal.cpp. Cada subcarpeta contiene los pesos de un modelo base concreto con sus precisiones disponibles. Por ejemplo, Kokoro-82M-GGUF ofrece f32, bf16, f16, q4_k y una variante f32-multilingual; KittenTTS agrupa varios modelos pequeños (mini, nano, pico, micro) en f32, int8 e int4; y Breeze-TTS-2-GGUF incluye f32, bf16, f16, q8_0 y q4_k con un total de 41,0 GB.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que el repositorio es únicamente de conversión y cuantización. La innovación técnica principal es la propia cadena de conversión a ggml, que permite ejecutar modelos de difusión, TTS y ASR en C++ nativo con cuantizaciones agresivas (int4, ternary, iq3_xxs) manteniendo un único runtime.

## Capacidades

- Síntesis de voz (TTS) con múltiples voces y modelos: Kokoro, KittenTTS, Chatterbox-Turbo, Kyutai TTS, Qwen3-TTS, Drama3, Breeze-TTS-2.
- Clonación de voz con Chatterbox-Turbo-Clone.
- Reconocimiento automático de voz (ASR) con Whisper-large-v3-turbo, IndicConformer, Parakeet, Qwen3-ASR y la familia KittenASR.
- Generación de imagen texto-a-imagen con FLUX.3-Image-Klein y Qwen-Image-2.1.
- Generación de vídeo texto-a-vídeo e imagen-a-vídeo con Wan2.2-TI2V-5B y LTX-2.5.
- Ejecución on-device en C++ nativo mediante el runtime Multimodal.cpp.
- Soporte de cuantización a int4, int8 y ternary para reducir huella de memoria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje conversacional).
- Capacidades multilingües: dependen del modelo base; varios son multilingües (IndicConformer, Whisper, Kyutai TTS en/fr, Kokoro multilingual).

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio y móviles: Kokoro-82M-GGUF (2,1 GB en f32, menor en q4_k) permite generar audio en tiempo real en CPU sin GPU dedicada, adecuado para lectores de pantalla y asistentes locales.
- Transcripción de reuniones y notas de voz: Whisper-large-v3-turbo y KittenASR convierten audio a texto en local, evitando enviar datos a servicios en la nube y cumpliendo requisitos de privacidad.
- Clonación de voz para doblaje y accesibilidad: Chatterbox-Turbo-Clone (3,4 GB en f32, licencia MIT) permite generar voces personalizadas con fines comerciales sin restricciones de licencia.
- Generación de imágenes en pipelines de diseño: FLUX.3-Image-Klein-GGUF (62,3 GB) y Qwen-Image-2.1 permiten integrar texto-a-imagen en herramientas creativas locales con cuantización q4_k para reducir VRAM.
- Generación de vídeo corto en estaciones de trabajo: Wan2.2-TI2V-5B y LTX-2.5 habilitan prototipos de vídeo generativo on-device, útil para previsualización de storyboards.
- Reconocimiento de voz para lenguas de la India: IndicConformer-600M-GGUF (6,4 GB, licencia MIT) cubre ASR multilingüe índico en aplicaciones de atención ciudadana y transcripción regional.
- Despliegue embebido y edge computing: el runtime C++ con pesos int4/ternary permite ejecutar TTS y ASR en dispositivos con recursos limitados (Raspberry Pi, sistemas empotrados) sin Python.
- Subtitulado automático de vídeo: combinación de Whisper o KittenASR para transcribir y un modelo TTS para doblar, todo dentro del mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada muy variable según el modelo elegido: desde menos de 1 GB para KittenTTS en int4 hasta más de 60 GB para FLUX.3-Image-Klein en f32.
- Modelos pequeños (Kokoro-82M, KittenTTS, KittenASR-Tiny): ejecutables en CPU y en GPU de consumo como RTX 3060, RTX 4060 o superiores; Kokoro en q4_k ocupa del orden de 1 GB.
- Modelos medianos (Whisper-large-v3-turbo, Chatterbox-Turbo, Kyutai-TTS-1.6B, IndicConformer-600M): recomendables GPU con 8-16 GB de VRAM (RTX 4070, RTX 4080, A10).
- Modelos grandes (FLUX.3-Image-Klein, Wan2.2-TI2V-5B, Breeze-TTS-2): requieren GPU de 24 GB o más (RTX 4090, A100, H100) o cuantizaciones agresivas para caber en consumer.
- Despliegue: runtime Multimodal.cpp (C++ nativo sobre ggml); también compatible con el ecosistema GGUF (llama.cpp no aplica a estos modelos, pero el formato es el mismo). Soporte ONNX para algunos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Multimodal.cpp-ggufs (este repo) | TTS, ASR, imagen, vídeo | Variable (82M a varios miles de millones) | no disponible | other (mixta por modelo) | GGUF, ONNX |
| Kokoro-82M (original) | TTS | 82M | no disponible | Apache-2.0 | safetensors |
| Whisper-large-v3-turbo (original) | ASR | ~809M | 30 s de audio | MIT | safetensors |
| Chatterbox-Turbo (original) | TTS + clonación | no disponible | no disponible | MIT | safetensors |

La ventaja del repositorio frente a los originales es la disponibilidad en GGUF con cuantizaciones int4/int8/ternary y un runtime C++ común; la desventaja es que hereda las restricciones de licencia de cada modelo base y no ofrece pesos en safetensors propios.

## Limitaciones y advertencias

- Licencia mixta: aunque el repositorio declara "other", cada subcarpeta tiene su propia licencia; Breeze-TTS-2 es no comercial, Drama3 usa Fish Audio Community License, FLUX.3 usa FLUX Kommunity License y KittenTTS-2 usa Stellon Labs Community License. Verificar antes de uso comercial.
- KittenASR-Medium-Enhanced y KittenASR-Tiny no declaran licencia ("No licence stated"), lo que impide asumir permisos de uso.
- No es un modelo de lenguaje: no soporta razonamiento textual, tool calling ni agentes; las expectativas deben limitarse a audio, imagen y vídeo.
- Riesgo de alucinación en ASR (transcripciones inventadas en audio ruidoso) y en TTS (prosodia incorrecta en textos largos o idiomas no entrenados).
- Sesgos: heredados de cada modelo base; los modelos de voz pueden reproducir sesgos de acento, género o idioma de sus datasets originales.
- Limitaciones de idioma: dependen del modelo base; varios son solo inglés o un conjunto reducido de idiomas.
- El tamaño del repositorio (738,8 GB) implica descargas parciales obligatorias; no conviene clonar completo.
- Compatibilidad: el runtime Multimodal.cpp es joven y puede no cubrir todas las operaciones de los modelos convertidos; verificar soporte por modelo antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KittenML/multimodal.cpp-ggufs
- Runtime Multimodal.cpp: https://github.com/KittenML/multimodal.cpp
- Breeze-TTS-2: https://huggingface.co/BreezeBlue/Breeze-TTS-2
- Chatterbox-Turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Drama-3: https://huggingface.co/fishaudio/drama-3
- FLUX.3-Image-Klein: https://huggingface.co/black-forest-labs/flux-3-image-klein
- IndicConformer-600M: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Kyutai TTS 1.6B: https://huggingface.co/kyutai/tts-1.6b-en_fr
- Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Qwen3-ASR: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- KittenTTS-2: https://huggingface.co/KittenML/kitten-tts-2
- Licencia MIT: https://opensource.org/license/mit
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
