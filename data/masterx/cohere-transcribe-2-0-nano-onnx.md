# Masterx/cohere-transcribe-2.0-nano-ONNX

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs y exportado por el usuario Masterx para el proyecto WinSTT. El modelo resuelve la tarea de transcripción de audio a texto en 14 idiomas y está pensado para ejecutarse en entornos de inferencia ligeros mediante onnxruntime, incluyendo aceleración por DirectML en Windows.

El modelo base cuenta con 450 millones de parámetros y emplea una arquitectura `cohere_asr_v2` compuesta por un encoder Conformer de 24 capas con posiciones rotatorias y QK-norm, junto con un decoder Transformer de 4 capas con grouped-query attention. La exportación es un trabajo nuevo desde los pesos de referencia en PyTorch, no una conversión de un grafo anterior, e incluye tres niveles de precisión (fp32, fp16 e int8) con optimizaciones específicas como la elevación de las claves y valores de cross-attention al encoder.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo ASR multilingüe de tamano medio en hardware de consumo y en plataformas Windows, con licencia Apache 2.0 y grafos preparados para el execution provider de DirectML. El repositorio ocupa 3,2 GB e incluye los scripts de exportación, cuantización y verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer de 24 capas (posiciones rotatorias + QK-norm) + decoder Transformer de 4 capas con grouped-query attention (`cohere_asr_v2`) |
| Parametros totales | 450 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio; el ejemplo de verificacion usa 2800 frames de features log-mel) |
| Tipos de cuantizacion | fp32, fp16 (solo encoder), int8 dinamica (pesos MatMul; convoluciones en fp32) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con sidecar `.onnx_data`); tokenizer y config sin cambios respecto al upstream |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `cohere_asr_v2`: un encoder Conformer de 24 capas que incorpora posiciones rotatorias y QK-norm, y un decoder Transformer autorregresivo de 4 capas con grouped-query attention. La exportación ONNX introduce varias optimizaciones de despliegue: las claves y valores de cross-attention se calculan una sola vez por utterance en el encoder (`cross_attn.{i}.encoder.{key,value}`) en lugar de una vez por token; el encoder aplica máscara de longitud mediante `input_lengths`, de modo que se pueden rellenar con ceros las features hasta una longitud fija sin alterar la transcripción; y el decoder usa únicamente operaciones MatMul/Softmax (sin operadores contrib `MultiHeadAttention` ni `GroupQueryAttention`), lo que permite cargarlo en el execution provider de DirectML además de CPU y CUDA.

En cuanto a la cuantización, la variante fp16 afecta solo al encoder (pesos y activaciones en fp16, subgrafo de ángulos rotatorios en fp32 y RMSNorm a prueba de desbordamiento, con entradas y salidas en fp32), mientras que el decoder fp16 es en realidad el decoder fp32 bajo el nombre del tier, porque un decoder fp16 resulta varias veces más lento en CPU. La variante int8 es cuantización dinámica de 8 bits de los pesos MatMul, con convoluciones en fp32; su encoder, al ver los rangos de cuantización dinámica afectados por el padding, debe alimentarse con features sin relleno. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `<|unklang|>` en el prompt.
- Control de puntuación y mayúsculas mediante el token `<|pnc|>`.
- Modo verbatim (transcripción literal) o modo clean (elimina disfluencias) mediante `<|verbatim|>` o `<|clean|>`.
- Decodificación greedy hasta `<|endoftext|>`.
- Procesamiento de audio con features log-mel de 128 dimensiones en formato time-first `(1, T, 128)`.
- Soporte de relleno con ceros hasta longitud fija con enmascaramiento de longitud exacto.
- Ejecución en CPU, CUDA y DirectML a través de onnxruntime.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en Windows: el grafo está optimizado para DirectML y permite rellenar las features hasta una longitud fija sin re-optimizar el grafo en cada nueva forma de entrada, lo que encaja con el flujo de trabajo de WinSTT.
- Subtitulado multilingüe de contenido audiovisual: con 14 idiomas y detección automática mediante `<|unklang|>`, se puede procesar audio en varios idiomas sin indicar el idioma de antemano.
- Generación de actas limpias: el modo `<|clean|>` elimina disfluencias, adecuado para producir transcripciones legibles de entrevistas o clases.
- Transcripción literal para investigación lingüística: el modo `<|verbatim|>` conserva las disfluencias, útil para análisis del habla natural.
- Despliegue en hardware de consumo: la variante int8 reduce el encoder a 498 MB y el decoder a 143 MB, lo que permite ejecutar el modelo en equipos sin GPU dedicada mediante onnxruntime en CPU.
- Integración en aplicaciones de escritorio: los grafos con operaciones MatMul/Softmax estándar se cargan en el execution provider de DirectML, facilitando su inclusión en aplicaciones Windows nativas.
- Procesamiento por lotes con longitud fija: el enmascaramiento por `input_lengths` permite agrupar utterances de distinta duración en un mismo tensor rellenado con ceros sin cambiar la transcripción.
- Servicio de transcripción en servidor con CUDA: la variante fp32 o fp16 del encoder ofrece un equilibrio entre precisión y uso de memoria para despliegues con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta una verificación cualitativa: los tres tiers reproducen la transcripción de referencia en los clips de árabe, alemán e inglés de 10 segundos, y en el clip de inglés de 25,7 segundos difieren solo en la última palabra o el punto final. Los encoders fp32 y fp16 producen salidas idénticas token a token con y sin relleno.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,84 GB en fp32 (encoder 1.469 MB + decoder 369 MB), unos 1,10 GB en fp16 (encoder 735 MB + decoder 369 MB) y unos 641 MB en int8 (encoder 498 MB + decoder 143 MB), sin contar el overhead de onnxruntime.
- GPU recomendadas: no se especifican modelos concretos; el decoder está preparado para CPU, CUDA y DirectML, y el encoder fp16 está pensado para ejecución en GPU.
- Cabe en GPU de consumo: sí, dado el reducido tamano de los grafos; la variante int8 es la más adecuada para equipos con poca memoria.
- Opciones de despliegue: onnxruntime con execution providers de CPU, CUDA y DirectML; el repositorio incluye `export.py`, `quantize.py` y `verify.py`, que requieren `transformers` de la rama principal, `torch`, `onnx`, `onnxruntime` y `soundfile`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX (este) | 450 M | No disponible | 14 | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450 M | No disponible | 14 | Apache 2.0 | PyTorch (safetensors, presumiblemente) |
| Otras alternativas ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El encoder int8 debe alimentarse con features sin relleno, ya que los rangos de cuantización dinámica ven el padding; el resto de tiers admiten relleno con ceros.
- El decoder fp16 incluido es en realidad el decoder fp32 bajo el nombre del tier; no existe un decoder fp16 real, porque resulta más lento en CPU.
- La verificación documentada es limitada: tres clips cortos y uno de 25,7 segundos, con diferencias menores en la última palabra o el punto final en el clip largo.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en dominios específicos (audio con ruido, acentos, jerga técnica).
- No se especifica la longitud máxima de audio soportada ni el contexto temporal exacto del encoder.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano para confirmar que la exportación derivada mantiene los mismos términos.
- El modelo está pensado para transcripción; no se documentan capacidades de traducción, diarización de hablantes ni marcas de tiempo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Masterx/cohere-transcribe-2.0-nano-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Proyecto WinSTT: https://github.com/dahshury/WinSTT
