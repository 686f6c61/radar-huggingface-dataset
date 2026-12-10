# Glimpse-Dictation/Whisper-Large-V3-coreml

## Resumen

Whisper-Large-V3-coreml es un paquete de artefactos derivados de OpenAI Whisper Large V3, preparado por Glimpse-Dictation para acelerar la transcripcion automatica de voz en Apple Silicon. No se trata de un modelo nuevo: es una redistribucion del checkpoint original de OpenAI (1.543.516.688 parametros) en formatos optimizados, incluyendo un encoder compilado en Core ML para el Neural Engine de Apple, decoders GGUF sin encoder y copias completas en GGUF y ggml.

El problema que resuelve es practico: el encoder de Whisper Large V3 es la parte mas costosa computacionalmente en inferencia, y ejecutarlo en el Neural Engine de los chips M-series reduce latencia y consumo energetico en aplicaciones de dictado en dispositivo. El repositorio separa encoder y decoder para evitar descargar dos veces los mismos pesos y permite reutilizar el encoder Core ML junto a otros ficheros de decoder.

Es relevante para desarrolladores que construyen aplicaciones de dictado o transcripcion en macOS con hardware Apple Silicon y quieren aprovechar Core ML sin renunciar a los formatos portables (GGUF, ggml) en otras plataformas. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large V3), encoder convertido a Core ML con layout de transformer para Neural Engine |
| Parametros totales | 1.543.516.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por inferencia |
| Tipos de cuantizacion | F16, Q8_0, Q5_0 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Whisper Large V3) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`mlmodelc` compilado), GGUF (F16, Q8_0), ggml (F16, Q5_0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper Large V3, entrenado originalmente por OpenAI. Este repositorio no entrena ni ajusta el modelo: solo convierte y empaqueta los pesos. El encoder se obtuvo a partir del fichero F16 `ggml-large-v3.bin` de whisper.cpp mediante el script `convert-whisper-gguf-to-coreml.py` del fork transcribe.cpp, y se compila para Core ML siguiendo el layout de transformer de Apple, computando en FP16. Debido a que el compilador del Neural Engine rechaza un unico programa de ese tamano y cae a CPU, el encoder se divide en programas Core ML encadenados.

Los decoders-only GGUF se generan con `extract-coreml-decoder.py`, que copia byte a byte los tensores del decoder, el tokenizer y los metadatos, omite los tensores del encoder y marca `stt.whisper.decoder_only=true`. Los GGUF completos son copias sin modificar de handy-computer/whisper-large-v3-gguf (commit `274ad1d1`), y los `.bin` son copias sin modificar de ggerganov/whisper.cpp (commit `5359861c`). No hay informacion sobre datos de entrenamiento, RLHF o DPO en este repositorio, ya que corresponde al modelo original de OpenAI.

## Capacidades

- Transcripcion automatica de voz (ASR) sobre ventanas de audio de 30 segundos.
- Ejecucion del encoder en el Neural Engine de Apple Silicon mediante Core ML, con calculo en FP16.
- Uso del encoder Core ML junto a un GGUF completo de Whisper o un modelo ggml de whisper.cpp.
- Empaquetado decoder-only para evitar descargar dos veces los pesos del encoder.
- Compatibilidad multiplataforma mediante los ficheros completos GGUF y ggml (Windows, Intel Macs, CPU/GPU).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada; dependen del modelo base Whisper Large V3.

## Casos de uso

- Dictado en dispositivo en macOS: la aplicacion Glimpse usa el encoder Core ML para acelerar el dictado en Apple Silicon, reduciendo la latencia percibida por el usuario al ejecutar la parte mas costosa en el Neural Engine.
- Transcripcion de reuniones en local: con el fichero GGUF completo o el par encoder Core ML + decoder-only GGUF, se puede procesar audio por ventanas de 30 segundos sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Aplicaciones de notas de voz en Windows o Intel Mac: los ficheros `whisper-large-v3-F16.gguf` y `ggml-large-v3.bin` permiten desplegar ASR de alta calidad en plataformas sin Core ML.
- Integracion en pipelines de transcripcion por lotes: el formato ggml Q5_0 (`ggml-large-v3-q5_0.bin`, 1,08 GB) reduce el espacio en disco y permite procesar archivos largos divididos en ventanas con whisper.cpp.
- Prototipado rapido con transcribe.cpp: el decoder-only GGUF requiere una build de transcribe.cpp con soporte de Whisper decoder-only, lo que facilita experimentar con el decoder separado del encoder en entornos de investigacion.
- Optimizacion de tamano de descarga en apps distribuidas: al separar encoder y decoder, una aplicacion puede reutilizar el mismo encoder Core ML entre distintas cuantizaciones del decoder, reduciendo el peso total de la distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder Core ML ocupa 1,18 GB comprimido; el decoder Q8_0, 969 MB; el GGUF F16 completo, 3,11 GB; el ggml Q5_0, 1,08 GB; el ggml F16, 3,10 GB. El repo completo ocupa 9,4 GB.
- El paquete Core ML requiere Apple Silicon (Neural Engine); no funciona en Windows ni en Intel Macs.
- En plataformas sin Core ML deben usarse los ficheros completos GGUF o ggml, que no necesitan encoder companion.
- GPUs recomendadas: no disponible en la informacion proporcionada; el foco del repositorio es Apple Silicon y ejecucion en CPU/GPU generica mediante GGUF/ggml.
- Cabe en hardware consumer: los ficheros Q5_0 (1,08 GB) y Q8_0 (969 MB de decoder) son aptos para equipos con poca memoria; los F16 (3,1 GB) requieren mas margen.
- Opciones de despliegue: Core ML (via Glimpse-Speech), transcribe.cpp (para decoder-only GGUF), whisper.cpp (para ficheros ggml), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no se proporcionan cifras concretas; la model card solo indica que el encoder acelera el dictado en dispositivo en Apple Silicon. Core ML puede ejecutar algunas operaciones en CPU, sin garantia de ejecucion exclusiva en Neural Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Large-V3-coreml (este) | 1.543.516.688 | ventana de 30 s | Core ML, GGUF, ggml | Apache 2.0 | Hugging Face, 612 descargas |
| openai/whisper-large-v3 | 1.543.516.688 | ventana de 30 s | safetensors, PyTorch | Apache 2.0 | Hugging Face (oficial) |
| handy-computer/whisper-large-v3-gguf | 1.543.516.688 | ventana de 30 s | GGUF | Apache 2.0 | Hugging Face (origen de los GGUF completos) |
| ggerganov/whisper.cpp | 1.543.516.688 | ventana de 30 s | ggml | MIT (Whisper) | Hugging Face (origen de los `.bin`) |

Los cuatro comparten los mismos pesos de Whisper Large V3; la diferencia esta en el empaquetado, la optimizacion para Neural Engine y los formatos de despliegue. No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo nuevo ni un ajuste: solo convierte y replica pesos de OpenAI Whisper Large V3; cualquier sesgo o limitacion del original se hereda.
- El paquete Core ML requiere Apple Silicon; en Windows, Intel Macs o entornos sin Core ML hay que usar los ficheros completos.
- Un decoder-only GGUF no funciona sin el encoder companion; la sesion falla si falta.
- Los decoder-only GGUF necesitan una build de transcribe.cpp con soporte especifico de Whisper decoder-only.
- Core ML puede delegar operaciones a la CPU; no hay garantia de ejecucion exclusiva en el Neural Engine.
- La ventana de procesamiento es de 30 segundos por inferencia; audios mas largos requieren segmentacion.
- Idiomas soportados no documentados en este repositorio; consultar la model card original de OpenAI.
- Riesgo de alucinacion en transcripciones de audio ruidoso o silencioso, inherente a Whisper; no se documentan mitigaciones especificas.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio no es una release oficial de OpenAI y no ofrece garantias adicionales.
- El repositorio tiene 0 likes y 612 descargas, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Glimpse-Dictation/Whisper-Large-V3-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Origen de los GGUF completos: https://huggingface.co/handy-computer/whisper-large-v3-gguf
- Origen de los `.bin`: https://huggingface.co/ggerganov/whisper.cpp
- Fork transcribe.cpp: https://github.com/LegendarySpy/transcribe.cpp
- Aplicacion Glimpse: https://tryglimpse.cc
- Codigo fuente de Glimpse: https://github.com/glimpse-hq/Glimpse
