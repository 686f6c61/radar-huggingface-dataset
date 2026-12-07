# FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit

## Resumen

Cohere Transcribe 2.0 Core ML 8-bit es una compilación cuantizada a 8 bits del modelo de reconocimiento automático del habla Cohere Transcribe 2, desarrollado originalmente por Cohere y Cohere Labs, y adaptado para Apple Silicon por FluidVoice-Labs. El modelo original es un sistema ASR de 2.000 millones de parámetros, sucesor de `cohere-transcribe-03-2026`, que cubre 14 idiomas y añade marcas de tiempo a nivel de palabra, detección del idioma hablado y la posibilidad de generar transcripciones literales o limpias. Esta versión Core ML está pensada para ejecutarse en la GPU de los Macs con Apple Silicon, sin depender de frameworks de servidor.

La relevancia de esta ficha radica en que traslada un modelo ASR de gama alta al entorno local de Apple: reduce el peso de 4,1 GB en fp16 a 2,1 GB en 8 bits manteniendo una precisión prácticamente idéntica (WER medio de 3,839 frente a 3,825 en ocho conjuntos de prueba en inglés). Es, por tanto, una opción interesante para transcripción on-device con privacidad de datos y sin coste de inferencia en la nube.

La arquitectura subyacente es un encoder-decoder de tipo Conformer, con un encoder FastConformer (rotary position embeddings, normalización QK, SwiGLU y RMSNorm) y un decoder Transformer ligero con grouped-query attention. La compilación Core ML divide el pipeline en cuatro submodelos (`CohereEncoder`, `CohereCrossKV`, `CohereDecoderStep` y `CohereTimingHeads`) y mantiene las cabezas de temporización en fp32 sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder-decoder (FastConformer + decoder Transformer con GQA) |
| Parametros totales | 2B (modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 35 s por fragmento en el encoder |
| Tipos de cuantizacion | 8 bits (lookup tables por cada 16 filas en encoder, cross-attention y decoder); cabezas de timing en fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), tokenizer en JSON, `mel_filters.bin` |

## Arquitectura y entrenamiento

El modelo original emplea un encoder FastConformer que procesa espectrogramas log-Mel de audio remuestreado a 16 kHz y mono, con rotary position embeddings, normalización QK, activaciones SwiGLU y RMSNorm. Sobre las representaciones acústicas, un decoder Transformer ligero con grouped-query attention genera los tokens de texto. Dos cabezas pequeñas sobre el encoder producen las marcas de tiempo a nivel de palabra, y el modelo también funciona como alineador forzado. La compilación Core ML separa el encoder, el cálculo de claves/valores de cross-attention, un paso de decoder con caché KV y las cabezas de timing, de modo que la inferencia se reparte entre GPU (partes cuantizadas) y CPU (timing en fp32).

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica únicamente que es el sucesor de `cohere-transcribe-03-2026` y que mantiene las mismas características que su versión Nano de 450M parámetros. La cuantización realizada por FluidVoice usa lookup tables de 8 bits por cada 16 filas, un esquema que preserva la precisión del original (982 de 990 clips en inglés generan exactamente los mismos tokens).

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática del idioma hablado.
- Generación de marcas de tiempo a nivel de palabra (word timestamps), con el 99,5 % de las marcas dentro de 40 ms del original en la versión 8-bit.
- Modo de transcripción literal (verbatim, tal como se habla) o limpia (clean), seleccionable mediante prompt.
- Función de alineador forzado (forced aligner) para sincronizar texto con audio.
- Procesamiento de grabaciones largas: la model card reporta resultados en 11 archivos de entre 1 y 15 minutos.
- Ejecución on-device en la GPU de Apple Silicon, sin envío de audio a servidores externos.
- No se documenta soporte de tool calling, agentes ni multi-step reasoning; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa ventanas de 35 s y grabaciones de hasta 15 minutos con marcas de tiempo por palabra, lo que permite generar actas sincronizadas en Macs de sobremesa y portátiles.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra facilitan la creación de subtítulos SRT alineados con precisión, útil para creadores de contenido que trabajan en local.
- Notas de voz y dictado en aplicaciones macOS: al ejecutarse en la GPU de Apple Silicon, puede integrarse en apps de productividad que requieran transcripción privada sin conexión.
- Análisis de llamadas de atención al cliente: la detección de idioma y el modo limpio permiten transcribir conversaciones multilingües y extraer texto listo para análisis posterior.
- Investigación lingüística y corpus: el modo literal y el alineador forzado sirven para construir corpus anotados con tiempos por palabra en 14 idiomas.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos macOS, con datos que no salen del dispositivo.
- Transcripción de entrevistas y periodismo: la combinación de privacidad on-device y soporte de grabaciones largas encaja con flujos de trabajo que manejan material sensible.

## Benchmarks y rendimiento

Resultados de la compilación 8-bit frente al original en fp32 (menor es mejor; WER en %):

| Conjunto | Original | 8-bit | Diferencia |
|---|---:|---:|---:|
| AMI | 7,40 | 7,40 | 0,00 |
| GigaSpeech | 8,46 | 8,54 | +0,08 |
| LibriSpeech clean | 0,98 | 0,98 | 0,00 |
| LibriSpeech other | 1,50 | 1,50 | 0,00 |
| Monsoon (ingles indio) | 2,08 | 2,08 | 0,00 |
| SPGISpeech | 2,90 | 2,90 | 0,00 |
| URGENT 2024 (ruidoso) | 5,85 | 5,85 | 0,00 |
| VoxPopuli | 1,43 | 1,46 | +0,03 |
| **Media** | **3,825** | **3,839** | **+0,014** |

Otros idiomas (250 clips, FLEURS y clips de paridad de Cohere):

| Conjunto | Original | 8-bit |
|---|---:|---:|
| FLEURS aleman | 3,383 | 3,383 |
| FLEURS ingles | 4,074 | 4,074 |
| FLEURS frances | 6,452 | 6,592 |
| FLEURS japones (CER) | 2,597 | 2,597 |
| FLEURS chino (CER) | 7,013 | 7,013 |
| Clips de paridad de Cohere | 10,061 | 10,061 |

Grabaciones largas (11 archivos, 1-15 minutos): error igual o inferior al original en los 11; por ejemplo, llamada de resultados en inglés 12,53 frente a 12,50, y japonés 3,05 frente a 2,87. No se han publicado resultados de benchmarks del modelo original en la información disponible más allá de estos datos de paridad.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 2,3 GB; el modelo cuantizado pesa 2,1 GB frente a los 4,1 GB del fp16.
- Hardware objetivo: GPU de Macs con Apple Silicon (M1 y posteriores); las cabezas de timing se ejecutan en CPU en fp32.
- No está diseñado para GPU NVIDIA ni para despliegue en servidores x86; para esos entornos debe usarse el modelo original en Transformers o vLLM.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada, al ocupar unos 2,1 GB de pesos.
- Opciones de despliegue: Core ML en apps macOS/iOS; el modelo original admite Transformers y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps | Licencia | Despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML 8-bit | 2B | 14 | Si (palabra) | Apache 2.0 | Core ML / Apple Silicon |
| Cohere Transcribe 2.0 (original) | 2B | 14 | Si (palabra) | Apache 2.0 | Transformers, vLLM |
| Cohere Transcribe 2.0 Nano | 450M | 14 | Si (palabra) | Apache 2.0 | Transformers, vLLM |

La comparación con alternativas de otros fabricantes (Whisper, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon mediante Core ML; no es portable a GPU NVIDIA ni a servidores Linux convencionales.
- El rendimiento en grabaciones ruidosas o con acentos no ingleses puede degradarse; la model card solo reporta datos de paridad, no evaluaciones exhaustivas por idioma.
- Riesgo de alucinación en pasajes de audio ininteligible o con silencios largos, inherente a los modelos ASR generativos.
- La cuantización 8-bit introduce diferencias menores: 8 de 990 clips en inglés y 6 de 250 en otros idiomas difieren del original en una palabra o coma.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; su uso está limitado a transcripción y alineación.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los archivos `LICENSE` y `NOTICE`.
- La atribución requerida es "Built by Cohere, quantized by FluidVoice".
- No se documentan sesgos específicos ni evaluaciones de robustez por idioma en la información disponible.

## Enlaces

- Hugging Face (esta compilación): https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- FluidVoice: https://fluidvoice.com
