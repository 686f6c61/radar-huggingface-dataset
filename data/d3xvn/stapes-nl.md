# d3xvn/stapes-nl

## Resumen

stapes-nl es un modelo de reconocimiento automático del habla (ASR) para neerlandés, desarrollado por el usuario d3xvn y publicado en Hugging Face. Se trata de un encoder Conformer con cabeza CTC sobre caracteres, con tan solo 9,3 millones de parámetros, entrenado desde cero en un MacBook con chip M4 Pro en 7 horas y 17 minutos sobre 2.302 horas de audio en neerlandés.

Su relevancia radica en la eficiencia: con un modelo acústico de 18,6 MB en float16 más un modelo de lenguaje KenLM de 3-gramas de 24,9 MB, alcanza un 18,3 % de WER promedio en el track neerlandés del Open ASR Leaderboard, superando a Vosk small (29,9 %), Whisper base (34,4 %) y Whisper tiny (49,4 %), y quedando cerca de Whisper small (16,3 %) pese a ser 26 veces más pequeño. Está pensado para inferencia local en Apple Silicon mediante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabeza CTC sobre caracteres |
| Parametros totales | 9,3 M (modelo acústico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16 (pesos del modelo acústico); el LM se distribuye en formato binario KenLM y safetensors |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | MIT (pesos del modelo); el LM bajo CC BY-SA 4.0 |
| Formato de pesos | safetensors (modelo acústico y LM para web), KenLM binario (.bin) para el LM |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer-style con salida CTC. La entrada es log-mel de 80 bins, seguida de un stem convolucional de dos capas que reduce la secuencia a 33 frames por segundo. El cuerpo consta de 10 bloques de anchura 240 con atención RoPE y QK-norm, un módulo de convolución depthwise y SwiGLU. La cabeza lineal predice sobre blank, espacio y 44 letras, produciendo texto normalizado según el normalizador del leaderboard: minúsculas, sin puntuación y números escritos con letras.

El entrenamiento se realizó desde cero sobre 2.302 horas de voz en neerlandés, combinando los datasets facebook/multilingual_librispeech, espnet/yodas-granary, facebook/voxpopuli y google/fleurs. No se menciona uso de RLHF ni DPO. El modelo se acompaña de un LM de palabras KenLM de 3-gramas con vocabulario de 100.000 palabras para decodificación beam search, que reduce el WER promedio de 26,72 % a 18,30 %. El repositorio incluye también una versión del LM reempaquetada para la demo en navegador.

## Capacidades

- Reconocimiento automático del habla en neerlandés a partir de audio (log-mel de 80 bins).
- Decodificación CTC con normalización de texto: minúsculas, sin puntuación, números escritos con letras.
- Decodificación beam search con LM de palabras KenLM de 3-gramas (opcional, mejora sustancial del WER).
- Inferencia local en Apple Silicon mediante MLX.
- Demo en navegador con el LM reempaquetado en safetensors.
- No soporta tool calling, agentes, visión, audio generation ni capacidades multilingües más allá del neerlandés.

## Casos de uso

- Transcripción local en macOS: el modelo se ejecuta íntegramente en Apple Silicon con MLX, lo que permite transcribir audio en neerlandés sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Subtitulado y actas de reuniones en neerlandés: con 18,3 % de WER promedio usando el LM, es viable para generar transcripciones automáticas de reuniones o entrevistas que luego se revisan manualmente.
- Aplicaciones web de dictado: la demo en navegador con el LM en safetensors permite integrar dictado en neerlandés en una página web sin backend pesado.
- Procesamiento por lotes de archivos de audio: el reducido tamaño (18,6 MB el modelo acústico) facilita empaquetar el modelo en aplicaciones de escritorio o pipelines locales que procesen horas de audio.
- Investigación en ASR de bajo coste: sirve como línea base reproducible (código y entrenamiento en GitHub) para experimentar con arquitecturas Conformer CTC pequeñas y decodificación con LM.
- Transcripción en dispositivos con recursos limitados: al caber en memoria muy reducida, es adecuado para prototipos en hardware embebido o portátil donde Whisper small no es viable.
- Evaluación comparativa de ASR neerlandés: útil como referencia en benchmarks internos frente a Vosk o Whisper en el track neerlandés.

## Benchmarks y rendimiento

Word error rate con el normalizador del leaderboard, media igualada sobre los tres conjuntos (FLEURS, MCV, MLS):

| Modelo | Tamano | FLEURS | MCV | MLS | Avg |
|---|---|---|---|---|---|
| whisper-small | 242M | 16,27 | 16,09 | 16,44 | 16,27 |
| stapes-nl + LM | 9,3M + 25 MB LM | 21,98 | 18,46 | 14,46 | 18,30 |
| stapes-nl | 9,3M | 33,58 | 27,52 | 19,06 | 26,72 |
| vosk-model-small-nl-0.22 | 66 MB | 37,37 | 24,88 | 27,54 | 29,93 |
| whisper-base | 73M | 37,51 | 37,13 | 28,40 | 34,35 |
| whisper-tiny | 38M | 52,26 | 54,43 | 41,60 | 49,43 |

El README de GitHub incluye la tabla completa, con modelos grandes, y detalla cómo se excluyeron los conjuntos de test del entrenamiento.

## Requisitos de hardware

- Modelo acústico en float16: 18,6 MB; LM KenLM: 24,9 MB (25,8 MB en la versión web). La huella de memoria es muy reducida.
- Requiere macOS sobre Apple Silicon (MLX) para la inferencia según la documentación del modelo.
- Cabe holgadamente en cualquier Mac con chip Apple Silicon, incluido el M4 Pro usado para el entrenamiento.
- Despliegue mediante MLX y el script `transcribe.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER avg (nl) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stapes-nl + LM | 9,3M + 25 MB LM | No disponible | 18,30 | MIT (LM CC BY-SA 4.0) | Hugging Face, MLX |
| whisper-small | 242M | No disponible | 16,27 | MIT | Hugging Face, múltiples runtimes |
| vosk-model-small-nl-0.22 | 66 MB | No disponible | 29,93 | No disponible | Vosk |
| whisper-base | 73M | No disponible | 34,35 | MIT | Hugging Face, múltiples runtimes |

## Limitaciones y advertencias

- Solo soporta neerlandés; no es multilingüe.
- La salida está normalizada (minúsculas, sin puntuación, números escritos con letras), lo que limita su uso directo cuando se necesita texto con formato original.
- Sin el LM, el WER sube a 26,72 %; el rendimiento depende en gran medida del decodificador KenLM.
- El LM se comparte bajo CC BY-SA 4.0 (construido parcialmente con texto de Wikipedia), con implicaciones de atribución y share-alike distintas de las del modelo (MIT).
- Requiere macOS en Apple Silicon (MLX); no hay soporte documentado para otros entornos.
- Riesgo de alucinación y errores en audio con ruido, acentos o vocabulario fuera del dominio de entrenamiento; no se documentan sesgos específicos.
- Los conjuntos de test se excluyeron del entrenamiento según el autor, pero no se detalla la metodología en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/d3xvn/stapes-nl
- Código, entrenamiento y evaluación: https://github.com/d3xvn/stapes
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Datasets: facebook/multilingual_librispeech, espnet/yodas-granary, facebook/voxpopuli, google/fleurs
