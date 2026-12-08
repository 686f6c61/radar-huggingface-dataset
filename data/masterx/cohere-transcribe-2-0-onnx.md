# Masterx/cohere-transcribe-2.0-ONNX

## Resumen

Cohere Transcribe 2.0 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs y exportado de forma manual por el usuario Masterx para el proyecto WinSTT. El modelo resuelve la transcripción de audio a texto en 14 idiomas y emplea la arquitectura `cohere_asr_v2`, compuesta por un encoder Conformer de 48 capas con posiciones rotatorias y QK-norm, y un decoder Transformer de 8 capas con grouped-query attention. Cuenta con 2.000 millones de parámetros y licencia Apache 2.0.

La relevancia de esta versión radica en su empaquetado para inferencia sin PyTorch: ofrece tres niveles de precisión (fp32, fp16 e int8) con grafos separados de encoder y decoder, atención cruzada con las claves y valores extraídos al encoder, y un decoder con operadores estándar (MatMul/Softmax) compatible con el execution provider DirectML además de CPU y CUDA. Esto permite desplegar el modelo en Windows y en entornos sin GPU dedicada.

El repositorio ocupa 15,5 GB e incluye los scripts de exportación, cuantización y verificación. La verificación reportada reproduce la transcripción de referencia token a token en fp32 y fp16 sobre cuatro clips de prueba, mientras que int8 difiere en una o dos palabras en los clips más largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2`: encoder Conformer de 48 capas (posiciones rotatorias, QK-norm) + decoder Transformer de 8 capas con grouped-query attention |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada con features log-mel de 128 bandas, `(1, T, 128)`; en verificación se usan hasta 2800 frames) |
| Tipos de cuantizacion | fp32, fp16 (solo encoder), int8 (cuantización dinámica de pesos MatMul; convoluciones en fp32) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `encoder_model*.onnx` y `decoder_model_merged*.onnx` con sidecar `.onnx_data`) |

Tamaños por nivel de precisión:

| Nivel | Encoder | Decoder |
|---|---:|---:|
| fp32 | 7.968 MB | 604 MB |
| fp16 | 3.985 MB | 604 MB |
| int8 | 2.709 MB | 202 MB |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla con arquitectura encoder-decoder. El encoder es un Conformer de 48 capas que incorpora posiciones rotatorias y normalización QK, y recibe features log-mel de 128 bandas en formato time-first `(1, T, 128)` junto con `input_lengths`. El decoder es un Transformer autorregresivo de 8 capas con grouped-query attention que genera tokens de forma greedy hasta la etiqueta de fin de texto.

La exportación introduce dos optimizaciones relevantes. Primero, las claves y valores de atención cruzada se calculan una sola vez por utterance en el encoder y se exponen como tensores `cross_attn.{i}.encoder.{key,value}`, en lugar de recalcularse por token. Segundo, el encoder aplica máscara de longitud sobre los frames que exceden `input_lengths`, de modo que las features pueden rellenarse con ceros hasta una longitud fija sin alterar la transcripción; la longitud válida del encoder se obtiene aplicando tres veces la fórmula `(L - 1) // 2 + 1`. El decoder emplea únicamente operadores MatMul/Softmax, sin operadores contrib `MultiHeadAttention` ni `GroupQueryAttention`, lo que permite cargarlo en DirectML. La cuantización int8 es dinámica sobre los pesos MatMul y, a diferencia del resto, ve el padding, por lo que requiere features sin rellenar.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de audio a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante la etiqueta `<|unklang|>`.
- Control de puntuación y mayúsculas mediante la etiqueta `<|pnc|>`.
- Modo verbatim o modo limpio: `<|verbatim|>` conserva las disfluencias y `<|clean|>` las elimina.
- Decodificación greedy determinista hasta `<|endoftext|>`.
- Entrada con padding de longitud fija y enmascaramiento por longitud, útil para execution providers que reoptimizan el grafo con cada forma nueva.
- Inferencia en CPU, CUDA y DirectML.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático de vídeo: el modelo transcribe audio en 14 idiomas con control de puntuación y modo limpio, adecuado para generar subtítulos en lotes con padding de longitud fija.
- Actas de reuniones y notas de voz: la decodificación greedy y el modo verbatim permiten conservar el contenido literal de una reunión, mientras que el modo limpio produce texto más legible para resúmenes posteriores.
- Transcripción multilingüe con detección automática: usando `<|unklang|>` se puede procesar audio de origen desconocido sin seleccionar el idioma manualmente, útil en plataformas de contenido internacional.
- Despliegue en Windows sin GPU dedicada: la variante int8 (2,7 GB de encoder y 202 MB de decoder) y el decoder con operadores estándar permiten ejecutar el modelo sobre DirectML o CPU en equipos de escritorio.
- Servicio de transcripción en servidor con CUDA: la variante fp16 reduce el encoder a 3,9 GB y mantiene la transcripción idéntica a la referencia en fp32, lo que abarata el coste por hora de audio.
- Integración en pipelines de accesibilidad: la salida determinista y la licencia Apache 2.0 facilitan incorporar la transcripción a herramientas de accesibilidad sin restricciones de uso comercial.
- Investigación en ASR: los scripts `export.py`, `quantize.py` y `verify.py` permiten reproducir la exportación y comparar cada nivel de precisión contra la referencia PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una verificación cualitativa: fp32 y fp16 reproducen la transcripción de referencia token a token en cuatro clips (árabe, alemán, inglés de 10 s e inglés de 25,7 s), con y sin padding a 2800 frames; int8 coincide en alemán e inglés corto y difiere en una o dos palabras en árabe e inglés largo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,6 GB en fp32 (encoder 7,97 GB + decoder 0,60 GB), unos 4,6 GB en fp16 (encoder 3,99 GB + decoder 0,60 GB) y unos 2,9 GB en int8 (encoder 2,71 GB + decoder 0,20 GB), sin contar activaciones ni caché.
- GPU recomendadas: A100 o H100 para fp32 y cargas concurrentes; RTX 4090 o similar para fp16; GPUs consumer con 8 GB o más para int8.
- Cabe en GPU consumer: sí, la variante int8 en GPUs de 8 GB y la fp16 en GPUs de 12-16 GB.
- Opciones de despliegue: onnxruntime con execution providers CPU, CUDA y DirectML; el decoder no requiere operadores contrib, por lo que es portable a DirectML.
- Latencia y throughput estimados: no disponibles. La model card señala que un decoder en fp16 es varias veces más lento en CPU, por lo que se distribuye el decoder fp32 bajo el nombre del nivel fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ONNX (este) | 2B | 14 | no disponible | Apache 2.0 | ONNX (fp32/fp16/int8) |
| CohereLabs/cohere-transcribe-2.0 | 2B | 14 | no disponible | Apache 2.0 | PyTorch |
| Whisper large-v3 | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El decoder distribuido como `decoder_model_merged_fp16.onnx` es en realidad el decoder fp32; no existe un decoder fp16 real en el repositorio.
- La cuantización int8 no admite padding: es necesario alimentar features sin rellenar, a diferencia de fp32 y fp16.
- En int8 se observan diferencias de una o dos palabras frente a la referencia en clips de árabe e inglés largo.
- La decodificación es exclusivamente greedy; no se documentan beam search ni estrategias de muestreo.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en audio con ruido o acentos no representados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de una exportación de terceros no oficial, sin el respaldo directo de Cohere Labs.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud de la exportación recae en el autor del repositorio.
- Requiere `transformers` desde la rama main para reproducir la exportación, lo que implica dependencias no fijadas.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Masterx/cohere-transcribe-2.0-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Proyecto WinSTT: https://github.com/dahshury/WinSTT
