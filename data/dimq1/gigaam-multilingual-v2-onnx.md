# DimQ1/gigaam-multilingual-v2-onnx

## Resumen

GigaAM-Multilingual v2 en formato ONNX es una conversión del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-Multilingual-v2` desarrollado por ai-sage / SberDevices (familia GigaAM). Se trata de un sistema de reconocimiento de voz en streaming basado en arquitectura RNN-T con encoder ZapFormer, con 776 millones de parámetros y soporte para 21 idiomas, entre ellos el castellano. Esta versión concreta, publicada por el usuario DimQ1, no modifica los pesos originales: solo cambia el formato a ONNX Runtime con cuantización de solo pesos (INT4 e INT8) y añade un runtime en C# orientado a ejecución en CPU.

La relevancia de esta conversión está en que permite desplegar un ASR multilingüe de calidad en hardware sin GPU, con un consumo de memoria de entre 650 MB (INT4) y 1,2 GB (INT8) en streaming. El modelo original está pensado para entornos de producción con requisitos de baja latencia, y la exportación ONNX cachea explícitamente las claves sin rotar y los valores con puerta del encoder, de modo que cada paso procesa solo los frames nuevos en lugar de recomputar 32 frames cacheados como hace la exportación streaming original.

El repositorio incluye dos cabezas de decodificación (una con puntuación, mayúsculas y dígitos, de 4027 clases, y otra en minúsculas sin puntuación, de 2027 clases), un manifiesto `config.json` que lee el reconocedor, y un modelo Silero VAD para implementar una compuerta de pausas. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T con encoder ZapFormer (transducer) |
| Parametros totales | 776 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks de 40 ms; ventana de contexto futuro de 160, 320 o 640 ms) |
| Tipos de cuantizacion | INT4 (MatMulNBits, bloque 32, simetrico) e INT8 (MatMulNBits, bloque 32, accuracy_level 4); decoders y joints en fp32 |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_step.onnx, decoder_e2e.onnx, joint_e2e.onnx, decoder_raw.onnx, joint_raw.onnx) |

## Arquitectura y entrenamiento

El modelo base es un transducer RNN-T cuyo encoder emplea la arquitectura ZapFormer. La conversión a ONNX exporta el encoder como un grafo de un solo paso que procesa 4, 8 o 16 frames por step (40 ms por frame, es decir, 160, 320 o 640 ms de contexto futuro) junto con 104 tensores de caché. A diferencia de la exportación streaming original, que cachea las entradas de cada capa y recomputa claves y valores de 32 frames cacheados en cada paso, este grafo cachea las claves sin rotar y los valores con puerta, de forma que cada paso solo proyecta los frames nuevos. Un único grafo sirve para los tres tamaños de chunk.

La cuantización se aplica sobre las 236 matrices grandes del encoder, todas ellas nodos `MatMul` simples, lo que permite usar directamente `MatMulNBitsQuantizer` de ONNX Runtime sin reescritura de convoluciones puntuales. Se midieron y descartaron otras variantes: INT4 con `accuracy_level` 4, INT4 asimétrico, bloque 128 y feed-forward mixto 8/4 bits. La paridad con el encoder streaming original se sitúa entre 5e-6 y 5e-5 de diferencia absoluta máxima, y el texto generado por ONNX coincide con el stream de PyTorch en los clips comparados (6 en ruso, 6 en inglés). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en streaming con latencia controlada por el tamaño de chunk (160, 320 o 640 ms de contexto futuro).
- Dos cabezas de decodificación: `e2e` con puntuación, mayúsculas y dígitos (4027 clases) y `raw` en minúsculas sin puntuación (2027 clases).
- Decodificación greedy RNN-T implementada en C# en el runtime incluido.
- Soporte multilingüe para 21 idiomas, incluido el castellano.
- Compuerta de pausas basada en Silero VAD con umbral 0,3, pre-roll de 1 s y hangover de 0,6 s, que reinicia el estado del stream tras silencios.
- Control automático de ganancia (AGC) con puerta por sílabas para entradas de bajo nivel (una entrada a -40 dB penaliza 9 puntos de WER en inglés sin AGC).
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Subtitulado en directo: el encoder por pasos con 640 ms de contexto futuro permite generar texto conforme se habla, adecuado para transcripción de reuniones o retransmisiones con latencia de menos de un segundo.
- Transcripción de reuniones multilingües: con 21 idiomas y dos cabezas de salida, se puede elegir la cabeza `e2e` para actas con puntuación y mayúsculas o la `raw` para indexación y búsqueda.
- Asistentes de voz en aplicaciones de escritorio: el runtime en C# y el consumo de 650 MB en INT4 permiten integrar el reconocedor en aplicaciones .NET sin GPU dedicada.
- Dictado por voz en castellano: la compuerta VAD con reinicio de estado evita la degradación del WER cuando el dictado incluye pausas largas, un escenario habitual en herramientas de productividad.
- Transcripción de llamadas y atención al cliente: el procesamiento en CPU abarata el despliegue por instancia y la compuerta de pausas separa turnos de habla, lo que facilita el troceado por intervenciones.
- Indexación de archivos de audio en servidores sin acelerador: con 906 MB en INT8 y ONNX Runtime, se puede procesar lotes de audio en máquinas estándar sin GPU.
- Sistemas de subtitulado para vídeo bajo demanda: la exportación ONNX permite ejecutar el reconocedor en pipelines batch sobre CPU, con la cabeza `e2e` para generar subtítulos con puntuación.

## Benchmarks y rendimiento

Los datos disponibles se limitan a evaluaciones internas del autor de la conversión sobre Common Voice 17 (test, 16 kHz), con el reconocedor detrás de la compuerta VAD y ejecución solo en CPU (.NET 11, ONNX Runtime 1.32, hilos por defecto).

| Metrica | Resultado |
|---|---|
| WER en DEV, clips limpios individuales, INT4, con compuerta | 9,13 % frente a 8,82 % sin compuerta (coste de ~0,3 puntos; sign test p = 0,05) |
| WER en DEV, clips empalmados con pausas de 3 s, INT4, con compuerta | 12,9 % frente a 53,0 % sin compuerta |
| WER en DEV, clips empalmados con pausas de 3 s, INT4, sin compuerta | 53,0 % |
| WER en DEV, clips limpios individuales, INT4, sin compuerta | 8,82 % |
| WER en inglés, 50 clips DEV, C# fp32 frente a PyTorch | 14,82 % en ambos |
| Diferencia maxima absoluta encoder ONNX frente a streaming original | 5e-6 a 5e-5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. Memoria en streaming: aproximadamente 650 MB de working set (565 MB privados) en INT4 y aproximadamente 1,2 GB de working set (1,1 GB privados) en INT8.
- GPU recomendadas: no se especifican; el runtime incluido es CPU-only con ONNX Runtime.
- Cabe en CPU consumer: sí, con 650 MB en INT4 y 906 MB en disco; en INT8, 906 MB en disco y 1,2 GB en memoria.
- Opciones de despliegue: ONNX Runtime (versión 1.32 en las pruebas), con runtime propio en C# (`GatedUtteranceRecognizer`, `IUtteranceStreamingRecognizer`) dentro del repositorio VoiceType / SpeechLib; también se puede usar ONNX Runtime desde Python u otros lenguajes cargando los grafos exportados.
- Latencia y throughput: no se proporcionan cifras de latencia ni de throughput; el tamaño de chunk (160, 320 o 640 ms) determina la latencia mínima de emisión de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM-Multilingual v2 ONNX (esta ficha) | 776 M | Streaming por chunks de 40 ms, contexto futuro 160-640 ms | 21 | MIT | ONNX (INT4/INT8) |
| Whisper large-v3 (referencia de la categoria) | 1550 M | No streaming nativo; ventanas de 30 s | ~99 | MIT | safetensors, GGUF, ONNX |
| Whisper small (referencia de la categoria) | 244 M | No streaming nativo; ventanas de 30 s | ~99 | MIT | safetensors, GGUF, ONNX |
| Vosk / Kaldi (referencia de la categoria) | no disponible | Streaming nativo | variable | Apache 2.0 | varios |

Los datos de Whisper y Vosk se incluyen como referencia de categoría; no se dispone de comparaciones de WER entre estos modelos y GigaAM-Multilingual v2 en la información proporcionada.

## Limitaciones y advertencias

- Degradación ante pausas largas: un único stream que cruza un silencio de varios segundos deja de emitir texto a continuación (53 % de WER frente a 13 % con clips individuales en DEV, INT4). Es imprescindible usar la compuerta VAD con reinicio de estado en aplicaciones en vivo.
- La compuerta VAD introduce un coste de aproximadamente 0,3 puntos de WER en clips limpios individuales (9,13 % frente a 8,82 %).
- Entradas de bajo nivel: sin el AGC con puerta por sílabas, una entrada a -40 dB penaliza 9 puntos de WER en inglés en DEV.
- Concatenación de texto: la compuerta reporta cada pausa como fin de enunciado y un stream nuevo no escribe un espacio inicial, por lo que concatenar el texto directamente pega las frases ("...his house.The municipality..."). Hay que unir con `UtteranceText` o usar el texto de `ProcessAudio`, que sí inserta un espacio.
- Idiomas: aunque soporta 21 idiomas, las pruebas de paridad y WER documentadas se centran en ruso e inglés; no hay cifras de WER publicadas para el castellano en la información disponible.
- Sesgos y alucinaciones: no se documentan sesgos específicos ni tasas de alucinación; como todo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Licencia MIT: permite uso comercial, pero obliga a conservar el aviso de copyright de Giga y de Silero VAD; el `LICENSE` original se copia en cada carpeta y en `licenses/GigaAM-MIT.txt`.
- El modelo base es de 2026 según el aviso de copyright; verificar la vigencia de la versión upstream antes de desplegar en producción.
- Esta conversión solo cambia el formato y añade cuantización; cualquier limitación del modelo original se hereda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DimQ1/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia Silero VAD: https://raw.githubusercontent.com/snakers4/silero-vad/master/LICENSE
- Repositorio VoiceType / SpeechLib (runtime C#): no disponible como URL en la información proporcionada
- Paper de GigaAM: no disponible en la información proporcionada
