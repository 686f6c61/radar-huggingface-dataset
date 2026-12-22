# KittenML/multimodal.cpp-ggufs

## Resumen

KittenML/multimodal.cpp-ggufs es un repositorio de pesos cuantizados en formato GGUF y ONNX para la librería multimodal.cpp, un runtime en C++ nativo que agrupa modelos de voz, transcripción, imagen y vídeo. Lo desarrolla KittenML y no se trata de un modelo único, sino de una colección de decenas de conversiones (quantized) de modelos base de terceros: TTS (Kokoro, KittenTTS, Chatterbox, Breeze-TTS-2, Drama-3), ASR (Whisper large-v3-turbo, Cohere Transcribe 2.0, Parakeet, IndicConformer, KittenASR), clasificación de audio (AST-AudioSet), generación de imagen (FLUX.3 Image Klein, Qwen-Image 2.1) y vídeo (LTX-2.5, Wan2.2-TI2V-5B).

Su relevancia radica en que ofrece una vía de despliegue on-device y sin dependencias de Python para modelos multimodales, con cuantizaciones que van desde f32/bf16/f16 hasta q8_0, q4_k, iq3_xxs e int4. El repo ocupa 760,3 GB y acumula 23.110 descargas, lo que refleja un uso orientado a integración en aplicaciones locales más que a investigación de un modelo concreto.

La ficha describe el repositorio en su conjunto, ya que la información disponible no permite atribuir arquitectura, parámetros o contexto a un único modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea de modelos (conformer para ASR, modelos TTS, difusión para imagen y vídeo); no disponible una arquitectura única |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de los pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | f32, bf16, f16, q8_0, q4_k, iq3_xxs, int8, int4 (Q4_K_M + Q8_0), FP16-expanded |
| Idiomas soportados | No disponibles de forma agregada; dependen de cada modelo base (p. ej. IndicConformer es multilingüe para lenguas índicas, kyutai/tts-1.6b-en_fr cubre inglés y francés) |
| Licencia | other (agregada); cada submodelo conserva su licencia original (MIT, Apache-2.0, BSD-3-Clause, BreezeBlue Non-Commercial, Fish Audio Community License, FLUX Kommunity License, o sin licencia declarada) |
| Formato de pesos | GGUF y ONNX |
| Tamaño del repositorio | 760,3 GB |
| Librería | gguf |
| Pipeline | text-to-speech (etiqueta principal; el repo cubre además ASR, clasificación de audio, imagen y vídeo) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: es un conjunto de conversiones a GGUF/ONNX de modelos base de terceros para su ejecución con multimodal.cpp, un runtime escrito en C++ sobre ggml. Por tanto, no hay una arquitectura única ni un proceso de entrenamiento común. Cada carpeta corresponde a un modelo base distinto con su propia arquitectura: conformers para reconocimiento de voz (IndicConformer-600M, Parakeet TDT 0.6B, Cohere Transcribe), modelos de síntesis de voz (Kokoro-82M, KittenTTS en variantes mini/nano/pico/micro, Chatterbox-Turbo, Breeze-TTS-2, Drama-3, Qwen3-TTS), clasificadores de audio (AST-AudioSet) y modelos generativos de imagen y vídeo (FLUX.3 Image Klein, Qwen-Image 2.1, LTX-2.5, Wan2.2-TI2V-5B).

La innovación técnica del proyecto es el propio runtime: ejecución nativa en C++ con backend ggml, soporte de cuantización por bloques (q4_k, q8_0, iq3_xxs) y un flujo de instalación y descarga mediante CLI (`multimodal pull` / `multimodal run`). No se dispone de datos sobre tokens de entrenamiento, composición de datasets ni técnicas de alineación (RLHF/DPO) de los modelos base en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) con múltiples motores: Kokoro, KittenTTS (mini, nano, pico, micro), Chatterbox-Turbo (incluye clonación de voz), Breeze-TTS-2, Drama-3, Qwen3-TTS y VieNeu-TTS.
- Reconocimiento automático de voz (ASR): Whisper large-v3-turbo, Cohere Transcribe 2.0 y su variante nano, Parakeet TDT 0.6B v3, Nemotron 3.5 ASR streaming 0.6B, IndicConformer 600M multilingüe y KittenASR (tiny, small-enhanced, medium-enhanced).
- Clasificación de audio con AST-AudioSet (AudioSet).
- Generación de imagen con FLUX.3 Image Klein y Qwen-Image 2.1.
- Generación de vídeo texto-a-vídeo e imagen-a-vídeo con LTX-2.5 y Wan2.2-TI2V-5B.
- Ejecución on-device mediante cuantización (int8, int4, q4_k, q8_0, iq3_xxs).
- Interfaz de línea de comandos para descarga y ejecución de modelos (`multimodal pull`, `multimodal run`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio: usar Kokoro o KittenTTS (615,6 MB en el conjunto KittenTTS) para generar audio local sin depender de APIs en la nube, con latencia baja al ejecutarse en C++ nativo.
- Transcripción de reuniones y notas de voz: emplear Whisper large-v3-turbo o Cohere Transcribe 2.0 Nano (1,8 GB) para pasar audio a texto en local, con opción de cuantización q4_k para reducir huella de memoria.
- Subtitulado y accesibilidad: combinar ASR (KittenASR o Parakeet) con TTS para generar subtítulos y pistas de audio en aplicaciones educativas o de vídeo.
- Clonación de voz para doblaje: Chatterbox-Turbo-Clone (3,4 GB) permite replicar timbres de voz para doblaje o audiolibros, con licencia MIT del modelo base.
- Generación de imágenes en pipelines de diseño: FLUX.3 Image Klein en cuantización q4_k para prototipado visual local, evitando costes de API en entornos con GPU consumer.
- Generación de vídeo corto en local: Wan2.2-TI2V-5B o LTX-2.5 para crear clips a partir de texto o imagen en estaciones de trabajo con GPU de gama alta.
- Clasificación de eventos sonoros: AST-AudioSet (0,3 GB en f32) para etiquetar audio en aplicaciones de monitorización o accesibilidad.
- Procesamiento de voz en lenguas índicas: IndicConformer-600M para transcripción multilingüe en contextos de India o comunidades con esas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del submodelo. Como referencia orientativa, los tamaños de carpeta publicados van de 0,3 GB (AST-AudioSet f32) a 62,3 GB (FLUX.3 Image Klein con todas las precisiones) y 41,0 GB (Breeze-TTS-2).
- GPU recomendadas: no disponible; los modelos pequeños (Kokoro, KittenTTS, AST-AudioSet) pueden ejecutarse en CPU o GPU consumer; los modelos de imagen y vídeo (FLUX.3, LTX-2.5, Wan2.2) requieren GPU de gama alta (A100, H100 o RTX 4090) según cuantización.
- Cabe en GPU consumer: sí para los submodelos pequeños y cuantizados (q4_k, int4); no disponible confirmación para los modelos grandes.
- Opciones de despliegue: multimodal.cpp (runtime nativo en C++ sobre ggml), con instalación vía script (`install.sh`) y CLI `multimodal`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | KittenML/multimodal.cpp-ggufs | llama.cpp (repos GGUF) | ONNX Runtime GenAI | Whisper.cpp |
|---|---|---|---|---|
| Tipo | Colección multimodal (voz, imagen, vídeo) | Runtime LLM en C++ | Runtime ONNX en C++/Python | Runtime ASR en C++ |
| Formatos | GGUF y ONNX | GGUF | ONNX | GGML/GGUF |
| Cobertura | TTS, ASR, audio, imagen, vídeo | LLM de texto | LLM y modelos ONNX | ASR |
| Licencia | other (por submodelo) | MIT | MIT | MIT |
| Disponibilidad | Hugging Face (760,3 GB) | GitHub + HF | GitHub + HF | GitHub + HF |

La comparativa es orientativa: multimodal.cpp se distingue por cubrir varias modalidades en un único runtime C++, mientras que llama.cpp y whisper.cpp se centran en texto y ASR respectivamente.

## Limitaciones y advertencias

- El repositorio no es un modelo único: agregar métricas, parámetros o contexto a nivel de repo induce a error; cada carpeta debe evaluarse por separado.
- Licencias heterogéneas: Breeze-TTS-2 usa una licencia de investigación y no comercial; Drama-3 usa Fish Audio Community License; FLUX.3 usa FLUX Kommunity License; KittenASR-Medium-Enhanced y KittenASR-Tiny no declaran licencia. Verificar antes de uso comercial.
- El tamaño del repo (760,3 GB) implica un coste de almacenamiento y descarga elevado; conviene descargar solo las carpetas necesarias.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; depende de cada modelo base.
- Idiomas: no hay lista agregada; la cobertura lingüística varía por submodelo.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir VRAM.
- No se documentan benchmarks ni latencias, lo que dificulta comparar rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KittenML/multimodal.cpp-ggufs
- Runtime multimodal.cpp (GitHub): https://github.com/KittenML/multimodal.cpp
- Modelo base Breeze-TTS-2: https://huggingface.co/BreezeBlue/Breeze-TTS-2
- Modelo base IndicConformer-600M: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Modelo base FLUX.3 Image Klein: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Chatterbox-Turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo base Drama-3: https://huggingface.co/fishaudio/drama-3
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
