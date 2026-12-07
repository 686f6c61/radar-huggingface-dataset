# FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit

## Resumen

Cohere Transcribe 2.0 Nano Core ML 8-bit es una compilación cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano, desarrollado originalmente por Cohere y Cohere Labs y convertido a Core ML de 8 bits por FluidVoice Labs para su ejecución en el Apple Neural Engine. El modelo base cuenta con 450 millones de parámetros y una arquitectura encoder-decoder basada en Conformer, y está diseñado para transcripción multilingüe en 14 idiomas con marcas de tiempo a nivel de palabra.

La relevancia de esta versión concreta reside en su despliegue on-device: al estar cuantizada a 8 bits mediante tablas de búsqueda cada 16 filas en el encoder, la atención cruzada y el decoder, el tamaño se reduce a 508 MB, aproximadamente la mitad del peso en fp16, manteniendo una precisión prácticamente idéntica al original (WER medio de 4,526 frente a 4,531 en 8 conjuntos de prueba en inglés). Alcanza 104 veces el tiempo real en el Neural Engine de un Mac con chip M5 Max.

El modelo resuelve la necesidad de transcripción de voz local, sin conexión y con baja latencia en dispositivos Apple, incluyendo Macs con Apple Silicon e iPhones. A diferencia de las implementaciones en Transformers o vLLM del modelo original, esta build está optimizada exclusivamente para el Neural Engine, lo que condiciona su uso a hardware Apple específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basada en Conformer |
| Parametros totales | 450M (modelo base); build Core ML de 508 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio de 5, 15 y 35 s según los ficheros del encoder) |
| Tipos de cuantizacion | 8 bits con tablas de búsqueda cada 16 filas; cabezas de timing en fp32 sobre CPU |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc), más ficheros auxiliares (mel_filters.bin, tokenizer.json, ctc_vocab.json) |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder basado en Conformer, una arquitectura que combina convoluciones y mecanismos de auto-atención para procesar secuencias de audio. La entrada es una forma de onda de audio convertida a espectrograma log-Mel, con remuestreo a 16 kHz y conversión a mono cuando es necesario. El modelo incorpora cabezas de timing para producir marcas de tiempo a nivel de palabra, detección del idioma hablado y la capacidad de generar transcripciones verbatim o limpias, además de funcionar como alineador forzado.

La build Core ML divide el encoder en cuatro piezas (bloques 0-5, 6-11, 12-17 y 18-23) y separa las cabezas de timing, las claves y valores de atención cruzada y un paso de decoder con caché de clave/valor. La cuantización a 8 bits se aplica mediante tablas de búsqueda cada 16 filas en el encoder, la atención cruzada y el decoder, mientras que las cabezas de timing permanecen en fp32 sobre CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra, con el 99,7 % de las marcas dentro de 40 ms respecto al modelo original.
- Detección automática del idioma hablado.
- Transcripción en modo verbatim (tal como se habla) o en modo limpio.
- Función de alineador forzado para audio y texto dados.
- Procesamiento de grabaciones largas: se han validado ficheros de 1 a 15 minutos con error igual o inferior al original en los 11 ficheros probados.
- Ejecución on-device en el Apple Neural Engine, sin necesidad de conexión a red.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso, al tratarse de un modelo ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio de hasta 15 minutos con marcas de tiempo por palabra, lo que permite generar actas sincronizadas sin enviar datos a la nube.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra y el soporte de 14 idiomas facilitan la generación de subtítulos alineados en herramientas de edición en Mac.
- Dictado por voz en aplicaciones iOS y macOS: al ejecutarse en el Neural Engine con 104× tiempo real, permite transcripción en tiempo real dentro de apps nativas sin latencia de red.
- Análisis de llamadas de atención al cliente: la transcripción verbatim con timestamps permite auditar conversaciones y extraer métricas por turno en pipelines internos.
- Investigación lingüística y corpus multilingües: la función de alineador forzado y la detección de idioma facilitan la anotación automática de grabaciones en 14 lenguas.
- Accesibilidad: generación de transcripciones en vivo para personas con discapacidad auditiva en dispositivos Apple, con procesamiento local que preserva la privacidad.
- Archivado y búsqueda de audio corporativo: la transcripción local de grandes volúmenes de audio evita costes de API y cumple requisitos de soberanía del dato.

## Benchmarks y rendimiento

Resultados de error de palabra (WER, menor es mejor) en inglés, 990 clips de 8 conjuntos públicos, comparando el original en fp32 con esta build de 8 bits:

| Conjunto | Original | 8 bits | Diferencia |
|---|---:|---:|---:|
| AMI | 7,72 | 7,72 | 0,00 |
| GigaSpeech | 9,08 | 9,08 | 0,00 |
| LibriSpeech clean | 0,98 | 0,89 | −0,09 |
| LibriSpeech other | 2,51 | 2,51 | 0,00 |
| Monsoon (inglés indio) | 2,23 | 2,27 | +0,04 |
| SPGISpeech | 2,53 | 2,60 | +0,07 |
| URGENT 2024 (ruidoso) | 9,41 | 9,35 | −0,06 |
| VoxPopuli | 1,79 | 1,79 | 0,00 |
| **Media** | **4,531** | **4,526** | **−0,005** |

Otros idiomas, 250 clips (FLEURS y clips de paridad de Cohere):

| Conjunto | Original | 8 bits |
|---|---:|---:|
| FLEURS alemán | 3,383 | 3,383 |
| FLEURS inglés | 5,185 | 5,185 |
| FLEURS francés | 8,415 | 8,415 |
| FLEURS japonés (CER) | 4,140 | 4,140 |
| FLEURS chino (CER) | 9,553 | 9,553 |
| Clips de paridad de Cohere | 10,976 | 10,976 |

Grabaciones largas (11 ficheros, 1-15 minutos): error igual o inferior al original en los 11, sin frases perdidas. Ejemplos: llamada de resultados en inglés 13,08 frente a 13,05; chino 7,82 frente a 7,58; francés 9,30 frente a 9,01; japonés 4,60 frente a 3,71. Los otros 7 ficheros (de, en, fr, ja, zh) resultaron idénticos.

En cuanto a velocidad, la model card indica 104× tiempo real en el Neural Engine de un Mac con M5 Max.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine en Macs con Apple Silicon e iPhones.
- Tamaño en disco: 508 MB, aproximadamente la mitad del peso en fp16.
- VRAM: no aplica; el modelo se ejecuta en el Neural Engine con memoria unificada en Apple Silicon.
- GPU recomendadas: no aplica; no está pensado para GPU NVIDIA ni AMD.
- Cabe en hardware de consumo Apple: sí, en Macs con chip M5 Max y en iPhone según la model card.
- Opciones de despliegue: Core ML con los ficheros .mlmodelc; el modelo original se ejecuta en Transformers y vLLM, pero esta build no.
- Latencia y throughput: 104× tiempo real en el Neural Engine de un M5 Max según la model card.
- Advertencia: en ejecución solo CPU (por ejemplo, el simulador de iOS) el encoder de 8 bits produce texto incorrecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Core ML 8-bit (este) | 450M | 14 | Ventanas de 5, 15 y 35 s | Apache 2.0 | Core ML / Neural Engine |
| Cohere Transcribe 2.0 Nano (original) | 450M | 14 | Ventanas de 5, 15 y 35 s | Apache 2.0 | Transformers, vLLM |
| Cohere Transcribe 2 | No disponible | 14 | No disponible | No disponible | No disponible |
| cohere-transcribe-03-2026 | Mayor que 450M (el nano lo supera con un cuarto de sus parámetros) | 14 | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La build está diseñada para el Apple Neural Engine; en ejecución solo CPU (por ejemplo, el simulador de iOS) el encoder de 8 bits genera texto incorrecto.
- No es compatible con Transformers ni vLLM, a diferencia del modelo original; el código de la model card de Cohere no ejecuta estos ficheros Core ML.
- Dependencia exclusiva del ecosistema Apple: no puede desplegarse en GPU NVIDIA, AMD ni en servidores Linux convencionales.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR, especialmente en audio ruidoso (WER de 9,41 en URGENT 2024 y 13,08 en la llamada de resultados en inglés).
- Cobertura limitada a 14 idiomas; no se mencionan otros.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar los ficheros LICENSE y NOTICE.
- Se debe atribuir como "Built by Cohere, quantized by FluidVoice" al usar o compartir el modelo.
- No se dispone de información sobre sesgos específicos ni sobre el dataset de entrenamiento en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- FluidVoice: https://fluidvoice.com
