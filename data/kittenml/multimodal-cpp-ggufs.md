# KittenML/multimodal.cpp-ggufs

## Resumen

`KittenML/multimodal.cpp-ggufs` no es un modelo único, sino un repositorio agregador de pesos cuantizados en formato GGUF y ONNX para el runtime [Multimodal.cpp](https://github.com/KittenML/multimodal.cpp), una biblioteca en C++ nativo (sobre GGML) que ejecuta modelos de voz, transcripción, imagen y vídeo en local. Lo publica KittenML y su propósito es ofrecer los artefactos listos para `multimodal pull` / `multimodal run`, de modo que un desarrollador pueda desplegar TTS, ASR, generación de imagen y de vídeo sin cadenas de dependencias Python.

El repositorio empaqueta más de 30 modelos base de terceros (Kokoro-82M, Whisper-large-v3-turbo, Qwen3-ASR, Qwen3-TTS, FLUX.3-Image-Klein, LTX-2.5, Wan2.2-TI2V-5B, Cohere Transcribe 2.0, IndicConformer-600M, entre muchos otros) convertidos a precisiones como `f32`, `bf16`, `f16`, `q8_0`, `q4_k` o `iq3_xxs`. El tamaño total del repositorio es de 749,1 GB, lo que refleja la suma de todas las variantes de todos los modelos, no el peso de un único artefacto.

Su relevancia actual radica en el enfoque *on-device*: permite inferencia multimodal cuantizada en CPU y GPU de consumo mediante un runtime C++ autocontenido. La licencia del repositorio es `other`, y cada modelo hereda la licencia de su modelo original (MIT, Apache-2.0, licencias comunitarias o de investigación no comercial), por lo que el uso comercial debe verificarse modelo a modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio agregador de pesos GGUF/ONNX para distintos modelos: TTS, ASR, difusión de imagen y vídeo) |
| Parametros totales | Variable según el modelo incluido (desde 82M en Kokoro-82M hasta varios miles de millones en FLUX.3-Image-Klein, LTX-2.5 o Wan2.2-TI2V-5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `f32`, `bf16`, `f16`, `q8_0`, `q4_k`, `int8`, `int4`, `iq3_xxs`, ternario (según el modelo) |
| Idiomas soportados | No disponibles (dependen de cada modelo base; p. ej. IndicConformer cubre lenguas índicas, Whisper-large-v3-turbo es multilingüe) |
| Licencia | `other` en el repositorio; cada modelo mantiene la licencia de su modelo original (MIT, Apache-2.0, BreezeBlue Non-Commercial, Fish Audio Community, FLUX Kommunity, etc.) |
| Formato de pesos | GGUF y ONNX |
| Tamano del repo | 749,1 GB (suma de todas las variantes) |
| Libreria | gguf |
| Pipeline | text-to-speech (etiqueta principal); también ASR, text-to-image y text-to-video |

## Arquitectura y entrenamiento

Este repositorio no entrena modelos propios: actúa como espejo de conversión y cuantización de modelos de terceros hacia GGUF/ONNX para el runtime Multimodal.cpp, construido sobre GGML. Las arquitecturas subyacentes son heterogéneas: modelos de difusión para imagen (FLUX.3-Image-Klein) y vídeo (LTX-2.5, Wan2.2-TI2V-5B), modelos TTS neuronales (Kokoro-82M, Breeze-TTS-2, Chatterbox-Turbo, Qwen3-TTS, Drama-3, KittenTTS), y modelos ASR basados en Conformer (IndicConformer-600M) o en arquitecturas tipo Whisper/Parakeet (Whisper-large-v3-turbo, Parakeet-TDT-0.6B-v3, Cohere-Transcribe-2.0, KittenASR).

No se dispone de información sobre datasets de entrenamiento, número de tokens, composición del corpus ni uso de RLHF/DPO, ya que esos detalles pertenecen a cada modelo original y no se documentan en esta model card. La innovación técnica destacable es la propia cadena de conversión: exportación a GGUF con cuantizaciones agresivas (`q4_k`, `iq3_xxs`, ternario) y un runtime C++ nativo que unifica TTS, ASR, imagen y vídeo bajo una única interfaz de línea de comandos (`multimodal pull`, `multimodal run`).

## Capacidades

- Text-to-speech (TTS) con múltiples motores: Kokoro, KittenTTS (mini/nano/pico/micro), Breeze-TTS-2, Chatterbox-Turbo (con clonación de voz), Qwen3-TTS, Drama-3, VieNeu-TTS.
- Reconocimiento automático de habla (ASR): Whisper-large-v3-turbo, Cohere-Transcribe-2.0 y su variante Nano, Parakeet-TDT-0.6B-v3, IndicConformer-600M multilingüe, KittenASR (tiny/small/medium).
- Generación de imagen texto-a-imagen con FLUX.3-Image-Klein y Qwen-Image-2.1.
- Generación de vídeo texto-a-vídeo e imagen-a-vídeo con LTX-2.5 y Wan2.2-TI2V-5B.
- Ejecución on-device en C++ nativo sobre GGML, sin dependencias de Python.
- Cuantización configurable por modelo (`f32` a `q4_k`/`iq3_xxs`/ternario) para ajustar el equilibrio precisión/memoria.
- Interfaz de línea de comandos unificada: `multimodal pull <modelo>` y `multimodal run <modelo> "<texto>" -o salida.wav`.
- No se documentan capacidades de razonamiento textual, tool calling, agentes ni matemáticas: el foco es multimodal generativo (voz, imagen, vídeo).

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio: integrar KittenTTS (615,6 MB en total, con variantes `int8`/`int4`) para leer notificaciones o contenido en local sin enviar texto a la nube.
- Clonación de voz para audiolibros o doblaje: usar Chatterbox-Turbo-Clone (3,4 GB en `f32`) con la variante de clonación para generar narraciones con una voz de referencia.
- Transcripción de reuniones y notas de voz: desplegar Whisper-large-v3-turbo o Cohere-Transcribe-2.0-Nano (1,8 GB en `q4_k`) en un portátil para transcribir audio sin conexión.
- ASR para lenguas índicas: IndicConformer-600M (variante multilingüe o NeMo-Hi) permite transcribir audio en hindi y otras lenguas índicas con un modelo de 600M parámetros.
- Generación de imágenes en pipelines de diseño: FLUX.3-Image-Klein en `q4_k` (62,3 GB el paquete completo de precisiones) para prototipado visual local con control de coste.
- Generación de clips de vídeo cortos: Wan2.2-TI2V-5B o LTX-2.5 para crear vídeos a partir de texto o imagen en estaciones de trabajo con GPU de gama alta.
- Agentes de voz embebidos en dispositivos: combinar KittenASR-tiny (1,8 GB) con KittenTTS para asistentes de voz de baja latencia en hardware limitado.
- Evaluación comparativa de motores TTS: el repositorio agrupa varios motores (Kokoro, KittenTTS, Breeze, Drama-3) en un mismo formato, lo que facilita benchmarks de calidad y latencia con el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy variable según el modelo elegido. KittenTTS cabe en menos de 1 GB (615,6 MB en total); KittenASR-Tiny en 1,8 GB; Cohere-Transcribe-2.0-Nano en 1,8 GB; IndicConformer-600M en 2,5-6,4 GB; Chatterbox-Turbo en 3,4-6,1 GB; Breeze-TTS-2 en 41,0 GB; FLUX.3-Image-Klein en 62,3 GB; LTX-2.5 y Wan2.2-TI2V-5B requieren GPUs de gama alta.
- GPU recomendadas: RTX 4090 o superior para modelos de imagen/vídeo (FLUX.3-Image-Klein, LTX-2.5, Wan2.2-TI2V-5B); A100/H100 para Breeze-TTS-2 (41 GB) y para ejecutar varias instancias en servidor; GPUs de consumo medias (RTX 3060 en adelante) para KittenTTS, KittenASR y Cohere-Transcribe-2.0-Nano.
- Cabe en GPU de consumo: sí, para los modelos pequeños y medianos (KittenTTS, KittenASR, IndicConformer, Chatterbox-Turbo, Cohere-Transcribe-2.0-Nano). Los modelos de imagen y vídeo requieren VRAM alta.
- Opciones de despliegue: runtime propio Multimodal.cpp (instalación vía `install.sh` desde el repositorio GitHub), con soporte de GGUF y ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / repositorio | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KittenML/multimodal.cpp-ggufs | Agregador multimodal on-device (TTS, ASR, imagen, vídeo) | Variable (82M a varios B) | No disponible | `other` (hereda licencias por modelo) | Hugging Face + runtime C++ propio |
| hexgrad/Kokoro-82M | TTS | 82M | No disponible | Apache-2.0 | Hugging Face, runtime Python |
| openai/whisper-large-v3-turbo | ASR | ~809M | No disponible | MIT | Hugging Face, runtime Python |
| Qwen/Qwen3-ASR-0.6B | ASR | 0,6B | No disponible | Apache-2.0 (según modelo base) | Hugging Face |

La ventaja diferencial del repositorio de KittenML es la unificación de motores heterogéneos bajo un runtime C++ nativo con cuantizaciones GGUF; los modelos individuales comparados ofrecen runtimes en Python más maduros pero sin la portabilidad on-device de Multimodal.cpp.

## Limitaciones y advertencias

- El repositorio es un agregador: no existe un único modelo con especificaciones uniformes, por lo que cualquier evaluación debe hacerse modelo a modelo.
- Licencia `other` en el repositorio y licencias dispares en los modelos base: Breeze-TTS-2 es de investigación no comercial, Fish Audio Community License y FLUX Kommunity License imponen restricciones; algunos modelos (KittenASR-Medium-Enhanced, KittenASR-Tiny) no declaran licencia, lo que bloquea su uso comercial seguro.
- Riesgo de alucinación en ASR: los modelos de transcripción pueden inventar contenido en audio ruidoso o silencioso; es necesario validar en producción.
- Los modelos de generación de imagen y vídeo (FLUX.3, LTX-2.5, Wan2.2) tienen sesgos de representación y riesgo de contenido inapropiado; requieren filtros y moderación.
- Tamaño del repositorio de 749,1 GB: no es viable clonarlo completo; hay que descargar solo la carpeta del modelo deseado.
- Idiomas no declarados en el repositorio: la cobertura lingüística depende del modelo base (p. ej. IndicConformer para lenguas índicas, Whisper para multilingüe).
- El runtime Multimodal.cpp es un proyecto joven; la madurez, el soporte y la comunidad son menores que en ecosistemas como llama.cpp o vLLM.
- No se documentan benchmarks ni latencias, por lo que el rendimiento en producción debe medirse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KittenML/multimodal.cpp-ggufs
- Runtime Multimodal.cpp (GitHub): https://github.com/KittenML/multimodal.cpp
- Modelo base BreezeBlue/Breeze-TTS-2: https://huggingface.co/BreezeBlue/Breeze-TTS-2
- Modelo base ResembleAI/chatterbox-turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Modelo base CohereLabs/cohere-transcribe-2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base fishaudio/drama-3: https://huggingface.co/fishaudio/drama-3
- Modelo base black-forest-labs/flux-3-image-klein: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Modelo base ai4bharat/indic-conformer-600m-multilingual: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Modelo base hexgrad/Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base openai/whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo base Qwen/Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base Qwen/Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Wan-AI/Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base Lightricks/LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
