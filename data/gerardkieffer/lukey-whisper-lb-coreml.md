# gerardkieffer/lukey-whisper-lb-coreml

## Resumen

Este repositorio contiene conversiones a Core ML de los modelos Whisper en luxemburgués desarrollados por el proyecto LuxASR de la Universidad de Luxemburgo, empaquetadas para su uso con WhisperKit en iPhone, iPad y Mac. No se trata de modelos originales: el autor, gerardkieffer, ha convertido los pesos de `unilux/whisper-base-v1-luxembourgish`, `unilux/whisper-small-v1-luxembourgish` y `unilux/whisper-medium-v2-luxembourgish` a formato Core ML (float16) y, en el caso del medium, ha aplicado palettización de pesos a 6 bits. El objetivo es permitir el reconocimiento automático de voz en luxemburgués directamente en el dispositivo, sin conexión, dentro de la aplicación LuKey.

La relevancia radica en dos factores: el luxemburgués es una lengua de bajos recursos con escasa cobertura en sistemas ASR comerciales, y la conversión a Core ML permite ejecutar el modelo en el Neural Engine de Apple con latencias bajas y sin depender de la nube. Los modelos base originales fueron ajustados por el equipo LuxASR sobre aproximadamente 150 horas de pares audio-texto en luxemburgués; el medium v2 se entrenó sobre el conjunto depurado clean_v2.

El repositorio ocupa 1,9 GB e incluye tres carpetas (`base/`, `small/` y `medium-6bit/`) con los componentes `AudioEncoder.mlmodelc`, `MelSpectrogram.mlmodelc` y `TextDecoder.mlmodelc`, además de los ficheros `config.json`, `generation_config.json` y el tokenizador. La licencia es OpenMDW 1.1 (los modelos base v1 usan OpenMDW 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), convertido a Core ML |
| Parametros totales | no disponible (tres variantes: base, small y medium) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | float16 (base y small); float16 con palettizacion de pesos a 6 bits por tensor (medium-6bit) |
| Idiomas soportados | luxemburgues (lb) |
| Licencia | OpenMDW 1.1 (medium v2); modelos base v1 bajo OpenMDW 1.0 |
| Formato de pesos | Core ML (`.mlmodelc`), float16 y palettizado a 6 bits |
| Tamano de los artefactos | base 152 MB; small 492 MB; medium-6bit 654 MB |
| Libreria de despliegue | WhisperKit (whisperkit) |
| Modelo base | unilux/whisper-base-v1-luxembourgish, unilux/whisper-small-v1-luxembourgish, unilux/whisper-medium-v2-luxembourgish |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con un encoder convolucional más transformer que procesa espectrogramas mel y un decoder autorregresivo que genera tokens de texto. Los pesos originales fueron ajustados por el equipo LuxASR (Universidad de Luxemburgo, Departamento de Humanidades, bajo la dirección del profesor Peter Gilles) sobre aproximadamente 150 horas de pares audio-texto en luxemburgués para base y small; el medium v2 se entrenó sobre el conjunto depurado clean_v2. No se detalla en la información disponible la composición exacta del dataset ni si hubo RLHF o DPO.

La conversión realizada por gerardkieffer no reentrena pesos: únicamente transforma de float32 a float16 (el formato que computa el Apple Neural Engine) y, para el medium, aplica palettización de pesos a 6 bits con coremltools (kmeans, por tensor). El decoder del medium v2 se generó con un script que rebaja el umbral de PSNR de la prueba de whisperkittools (de 35 a unos 17), y el encoder se palettizó por separado porque la variante de 6 bits de whisperkittools producía transcripciones vacías. La validación se hizo sobre audio real: en una grabación de 14 segundos, base difiere del original PyTorch solo en puntuación y mayúsculas, y small y medium-6bit (v1) producen exactamente el mismo texto; el medium v2 difiere del original en una coma sobre una grabación de 10 segundos.

## Capacidades

- Reconocimiento automático de voz (ASR) en luxemburgués, con salida de texto transcrito.
- Transcripción de audio de hasta 30 segundos por ventana, con encadenamiento de ventanas para audios más largos (comportamiento estándar de Whisper).
- Ejecución en dispositivo (on-device) en iPhone, iPad y Mac mediante WhisperKit y el Neural Engine.
- Soporte de decodificación greedy y de opciones de decodificación de WhisperKit (`DecodingOptions` con `task: .transcribe` y `language: "lb"`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al luxemburgués; no se documenta soporte de otros idiomas.

## Casos de uso

- Transcripción de voz en la aplicación LuKey: integración directa en la app de iOS/macOS para dictado y notas de voz en luxemburgués, usando WhisperKit con `modelRepo: "gerardkieffer/lukey-whisper-lb-coreml"`.
- Subtitulado de vídeo y audio en luxemburgués: procesar archivos de audio con la variante small o medium-6bit para generar subtítulos, con la ventaja de ejecutarse sin conexión y sin coste de API.
- Asistentes de voz para personas mayores o con movilidad reducida: el modelo base (152 MB) cabe en dispositivos con recursos limitados y permite dictado local con baja latencia.
- Investigación lingüística y corpus orales: transcripción automática de entrevistas y grabaciones de campo en luxemburgués para su posterior anotación, aprovechando que el modelo está ajustado específicamente a esa lengua de bajos recursos.
- Aplicaciones de accesibilidad en el aula: transcripción en tiempo real de clases o reuniones en luxemburgués en un iPad, sin enviar audio a servidores externos.
- Prototipado de pipelines ASR en Apple Silicon: usar la variante medium-6bit (654 MB) como referencia de calidad en Mac para validar sistemas de reconocimiento antes de desplegar en dispositivos móviles.
- Traducción asistida por voz: combinar la transcripción local con un modelo de traducción posterior para convertir voz en luxemburgués a texto en otro idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comparaciones cualitativas frente a los originales en PyTorch: coincidencia exacta de texto en small y medium-6bit (v1) sobre una grabación de 14 segundos, y una diferencia de una coma en medium v2 sobre una grabación de 10 segundos. No se aportan cifras de WER, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: base 152 MB, small 492 MB y medium-6bit 654 MB de pesos; el consumo real en memoria es algo superior por los buffers de activación y el espectrograma mel.
- GPU/SoC recomendados: Apple Neural Engine en chips A-series (iPhone/iPad) y M-series (Mac); también funciona en CPU.
- ¿Cabe en GPU consumer? Sí, en cualquier Mac con Apple Silicon; en GPUs NVIDIA no aplica directamente porque el formato es Core ML.
- Opciones de despliegue: WhisperKit (librería nativa), con `whisperkit-generate-model` para regenerar conversiones; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no aporta cifras de velocidad, solo confirma ejecución en CPU y Neural Engine con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lukey-whisper-lb-coreml (este) | base/small/medium | ventanas de 30 s | lb | OpenMDW 1.1 | Core ML |
| unilux/whisper-base-v1-luxembourgish | base (~74 M) | ventanas de 30 s | lb | OpenMDW 1.0 | safetensors/PyTorch |
| unilux/whisper-small-v1-luxembourgish | small (~244 M) | ventanas de 30 s | lb | OpenMDW 1.0 | safetensors/PyTorch |
| unilux/whisper-medium-v2-luxembourgish | medium (~769 M) | ventanas de 30 s | lb | OpenMDW 1.1 | safetensors/PyTorch |

La comparación directa es con los modelos originales de LuxASR, de los que este repositorio es una conversión sin reentrenamiento. Frente a Whisper original de OpenAI (multilingüe, licencia MIT), la ventaja aquí es el ajuste específico al luxemburgués y el formato Core ML para despliegue en Apple; la desventaja es que no cubre otros idiomas.

## Limitaciones y advertencias

- No son los modelos originales: cualquier mejora o corrección debe hacerse sobre los pesos de unilux; este repositorio solo cambia el formato.
- El medium v2 escribe el artículo elidido separado de la palabra siguiente (`d' Leit`, `D' Kanner`); hay que unirlo tras la decodificación con la expresión regular indicada en la model card.
- El decoder del medium v2 se generó rebajando el umbral de PSNR de la prueba de whisperkittools, por lo que la validación numérica estándar no se cumple; la verificación se hizo sobre audio real.
- Riesgo de alucinación inherente a Whisper en segmentos de silencio o ruido, especialmente en lenguas de bajos recursos.
- Cobertura limitada al luxemburgués; no se documenta rendimiento en otros idiomas ni en code-switching.
- Licencia OpenMDW 1.1 (y 1.0 para base/small v1): conviene revisar las cláusulas de uso comercial y la cláusula de litigios antes de integrar en producción.
- El modelo insignia de LuxASR, usado en su servicio web y API, no es abierto y no está incluido.
- Dependencia del ecosistema Apple: el formato Core ML no es portable a otras plataformas sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerardkieffer/lukey-whisper-lb-coreml
- Modelo base v1 (base): https://huggingface.co/unilux/whisper-base-v1-luxembourgish
- Modelo base v1 (small): https://huggingface.co/unilux/whisper-small-v1-luxembourgish
- Modelo base v2 (medium): https://huggingface.co/unilux/whisper-medium-v2-luxembourgish
- Proyecto LuxASR: https://luxasr.uni.lu
- WhisperKit: https://github.com/argmaxinc/WhisperKit
- whisperkittools: https://github.com/argmaxinc/whisperkittools
- Licencia OpenMDW 1.0: https://openmdw.ai/license/1-0
- Artículo LUX-ASR (SLT 2022): Gilles, P., Hosseini-Kivanani, N. & Ayité Hillah, L. E. (2023). LUX-ASR: Building an ASR system for the Luxembourgish language. En *2022 IEEE Spoken Language Technology Workshop (SLT 2022)*, 1147–1149. Doha, Qatar.
- Artículo ASRLux (ICPhS 2023): Gilles, P., Ayité Hillah, L. E. & Hosseini-Kivanani, N. (2023). ASRLux: Automatic speech recognition for the low-resource language Luxembourgish. En *International Congress of Phonetic Sciences (ICPhS)*, 3091–3095. Prague.
