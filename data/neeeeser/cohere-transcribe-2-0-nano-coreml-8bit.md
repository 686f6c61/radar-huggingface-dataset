# neeeeser/cohere-transcribe-2.0-nano-coreml-8bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 450 millones de parámetros, desarrollado por Cohere y Cohere Labs. Esta ficha concreta no es el modelo original, sino una conversión a Core ML en cuantización de 8 bits realizada por FluidVoice y redistribuida por el usuario neeeeser como copia idéntica para el proyecto Pipit. El resultado son 508 MB de pesos optimizados para el Neural Engine de Apple, ejecutables en Macs con Apple Silicon y en iPhone.

El modelo resuelve transcripción multilingüe en 14 idiomas con marcas de tiempo a nivel de palabra, detección automática del idioma hablado y la posibilidad de generar transcripciones literales o limpias. También funciona como alineador forzado. Es relevante porque demuestra que un ASR de calidad competitiva puede ejecutarse íntegramente en dispositivo con una precisión prácticamente idéntica a la del modelo original en fp32: la tasa media de error de palabra en inglés es 4,526 frente a 4,531 del original.

La conversión mantiene la licencia Apache 2.0 y conserva el tokenizador, los filtros mel y la plantilla de prompt del modelo base. La velocidad reportada es de 104 veces tiempo real en un M5 Max, lo que lo sitúa como una opción viable para dictado y subtitulado en local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR, convertido a Core ML (encoder en 4 bloques, cabezas de timing, cross-attention KV y paso de decoder con caché) |
| Parametros totales | 450 millones (modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 5, 15 y 35 segundos; soporta grabaciones de 1 a 15 minutos mediante procesamiento por ventanas |
| Tipos de cuantizacion | 8 bits con tablas de búsqueda por cada 16 filas en encoder, cross-attention y decoder; cabezas de timing en fp32 sobre CPU |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc), más JSON de configuración, mel_filters.bin, tokenizer.json y vocabulario CTC |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder orientado a ASR con 450 millones de parámetros. La conversión a Core ML fragmenta el encoder en cuatro piezas que cubren los bloques 0-5, 6-11, 12-17 y 18-23, y separa las cabezas de timing de palabra (ejecutadas en CPU en fp32), el cálculo de claves y valores de cross-attention y un paso de decoder con caché de clave/valor. La cuantización aplica tablas de búsqueda de 8 bits por cada 16 filas en encoder, cross-attention y decoder, lo que reduce el tamaño a aproximadamente la mitad del fp16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo original incorpora detección de idioma, marcas de tiempo a nivel de palabra, salida literal o limpia y funcionalidad de alineador forzado. La innovación técnica destacable de esta ficha es la optimización para el Neural Engine: 970 de 990 clips en inglés producen exactamente los mismos tokens que el original, y el 99,7% de las marcas de tiempo caen dentro de 40 ms de las del modelo fp32.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática del idioma hablado.
- Generación de marcas de tiempo a nivel de palabra, útiles para subtitulado y alineación.
- Producción de transcripciones literales (tal como se habla) o limpias (con puntuación y formato normalizado).
- Función de alineador forzado para sincronizar texto existente con audio.
- Procesamiento de grabaciones largas (1-15 minutos) mediante ventanas de 5, 15 y 35 segundos sin pérdida de frases.
- Ejecución en dispositivo sobre el Neural Engine de Apple, sin necesidad de conexión a red.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la propia transcripción.

## Casos de uso

- Dictado en local en macOS e iOS: el modelo se ejecuta sobre el Neural Engine con 508 MB de pesos, lo que permite integrarlo en aplicaciones de escritura por voz sin enviar audio a servidores externos.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra y el procesamiento de ventanas de 5 a 35 segundos permiten generar ficheros de subtítulos sincronizados para contenido de hasta 15 minutos.
- Transcripción de reuniones y llamadas de ganancias: los resultados en grabaciones largas muestran error igual o inferior al original en 11 ficheros de 1 a 15 minutos, incluido contenido financiero en inglés.
- Atención al cliente con registro de conversaciones: la detección de idioma y el soporte de 14 lenguas facilitan transcribir llamadas multilingües en el propio dispositivo, reduciendo exposición de datos personales.
- Accesibilidad y notas de voz: integración en apps de toma de notas para personas con movilidad reducida, aprovechando la latencia baja de la inferencia en el Neural Engine (104× tiempo real en M5 Max).
- Alineación forzada en pipelines de datos: uso como alineador para sincronizar transcripciones existentes con audio en la construcción de datasets de entrenamiento o evaluación.
- Procesamiento por lotes en Mac: al ser una copia estable con sumas SHA256 publicadas, encaja en pipelines reproducibles que necesitan fijar la revisión exacta del modelo.

## Benchmarks y rendimiento

Resultados de error de palabra (%) en inglés, 990 clips de 8 conjuntos públicos, comparando el original fp32 con esta conversión 8 bits. Menor es mejor.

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
| Media | 4,531 | 4,526 | −0,005 |

Resultados en otros idiomas, 250 clips (FLEURS y clips de paridad de Cohere). CER para japonés y chino.

| Conjunto | Original | 8 bits |
|---|---:|---:|
| FLEURS alemán | 3,383 | 3,383 |
| FLEURS inglés | 5,185 | 5,185 |
| FLEURS francés | 8,415 | 8,415 |
| FLEURS japonés (CER) | 4,140 | 4,140 |
| FLEURS chino (CER) | 9,553 | 9,553 |
| Clips de paridad Cohere | 10,976 | 10,976 |

Grabaciones largas (11 ficheros de 1 a 15 minutos): error igual o inferior al original en los 11, sin frases perdidas. Llamada de ganancias en inglés 13,08 frente a 13,05; chino 7,82 frente a 7,58; francés 9,30 frente a 9,01; japonés 4,60 frente a 3,71; los otros 7 ficheros idénticos.

## Requisitos de hardware

- Tamaño en disco: 508 MB (aproximadamente la mitad del fp16 del original).
- Ejecución prevista sobre el Neural Engine de Apple Silicon (Macs e iPhone); no requiere GPU dedicada.
- En CPU pura (por ejemplo, el simulador de iOS) el encoder de 8 bits produce texto incorrecto; es una limitación documentada por el autor.
- Velocidad reportada: 104× tiempo real en un Mac con M5 Max.
- Opciones de despliegue: Core ML en aplicaciones Swift; el proyecto Pipit descarga el modelo desde este repositorio. Para el modelo original en otros entornos se mencionan 🤗 Transformers y vLLM.
- No se dispone de datos de VRAM ni de latencia absoluta por clip en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (original) | 450 M | 14 | Transformers, vLLM | Apache 2.0 | Referencia fp32; misma precisión que esta conversión |
| Esta conversión Core ML 8 bits | 450 M | 14 | Core ML | Apache 2.0 | 508 MB, Neural Engine, 104× tiempo real en M5 Max |
| Cohere Transcribe 2 | no disponible | 14 | no disponible | no disponible | Versión mayor con las mismas funciones |
| cohere-transcribe-03-2026 | no disponible (superior en parámetros) | 14 | no disponible | no disponible | Versión anterior; el Nano la supera en media con un cuarto de parámetros |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El encoder de 8 bits solo es correcto sobre el Neural Engine; en ejecución exclusiva de CPU (simulador de iOS) genera texto erróneo.
- No se documentan sesgos específicos del modelo; al ser un ASR, puede heredar sesgos de los datos de entrenamiento del modelo base, sobre los que no hay información disponible.
- Riesgo de alucinación y de errores en audio ruidoso: la tasa de error sube a 9,35 en URGENT 2024 y a 9,08 en GigaSpeech, frente a menos del 3% en conjuntos limpios.
- El rendimiento en idiomas distintos del inglés se ha validado con un conjunto reducido de 250 clips; la cobertura por idioma es desigual.
- La ventana máxima de audio es de 35 segundos por fragmento; grabaciones más largas requieren segmentación, aunque el autor reporta resultados correctos en ficheros de hasta 15 minutos.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar los ficheros LICENSE y NOTICE y atribuir el modelo como "Built by Cohere, quantized by FluidVoice".
- Esta ficha es una copia byte a byte de la revisión 50e66994fb31ee6d32d3945ccde0690ecbdcb14f; cualquier cambio en el repositorio de origen no se refleja aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neeeeser/cohere-transcribe-2.0-nano-coreml-8bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de origen de la conversión: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit
- Proyecto Pipit: https://github.com/Neeeser/Pipit
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- FluidVoice: https://fluidvoice.com
- Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
