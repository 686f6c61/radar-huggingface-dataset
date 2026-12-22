# marcelolx/bemtevi

## Resumen

Bem-te-vi (`marcelolx/bemtevi`) es un modelo de reconocimiento automático del habla (ASR) para portugués de Brasil, desarrollado por el usuario marcelolx desde cero. Se trata de un modelo de 81,1 millones de parámetros con arquitectura híbrida FastConformer RNN-T + CTC, pensado para inferencia en dispositivo (on-device) y en CPU sin necesidad de PyTorch. El modelo fue entrenado con 600 horas de audio en portugués con licencias seguras para uso comercial, utilizando una única GPU NVIDIA GTX 1650 de 4 GB.

Su relevancia radica en la combinación de un tamaño muy reducido (exportación ONNX Runtime W4A8 de 46,11 MiB más un modelo de lenguaje de 4-gramas de 3,23 MiB, total 49,34 MiB) con una precisión competitiva en portugués de Brasil: 12,10 % de WER en FLEURS pt_br y 13,01 % en Common Voice 17 pt usando Beam4 con LM e ILM. En CPU (Intel i7-7700K, 4 hilos) alcanza 29,5× tiempo real con Beam4+LM y 39,1× con decodificación greedy, lo que lo hace adecuado para aplicaciones de borde y despliegues con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T + CTC (encoder con RoPE dinámico, k=63 plegado) |
| Parámetros totales | 81,1 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por segmentos de 8-16 s con alineación por pausas) |
| Tipos de cuantización | W4A8 (MatMulNBits, block_size=128, accuracy_level=4), FP16 en embeddings, checkpoint FP32/QAT |
| Idiomas soportados | Portugués (pt, pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_w4a8.onnx, decoder_step_w4a8.onnx, joint_out_w4a8.onnx), checkpoint PyTorch (.pt), tokenizer SentencePiece Unigram (.model), LM binario comprimido (.bin.gz) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida FastConformer con decodificación RNN-T y CTC. El encoder es un FastConformer plegado con k=63 y RoPE dinámico, exportado a ONNX con cuantización W4A8 mediante MatMulNBits (block_size=128, accuracy_level=4). La red de predicción RNN-T es un LSTM de un paso desplegado (`decoder_step`) y la proyección conjunta (`joint_out`) también está cuantizada en W4A8. El tokenizador es un SentencePiece Unigram de 1.024 tokens para portugués de Brasil con `<blk>=0`.

El entrenamiento se realizó sobre 600,35 horas de audio en portugués (conjunto `train_v5_clean`) procedente de FLEURS, YODAS-Granary, BRSpeech, Common Voice 17 y 22, Multilingual LibriSpeech y CETUC. Aproximadamente 220.000 clips de YODAS fueron reetiquetados mediante destilación de secuencias con `faster-whisper large-v3-turbo`. Se aplicó cuantización consciente del entrenamiento (QAT) con EMA en la etapa 2. El modelo se entrenó con una única semilla en una GTX 1650 de 4 GB. La verificación de fugas de datos reporta 0 solapamiento de rutas y 0 duplicados MD5 de audio entre entrenamiento y evaluación; en texto hay 3 frases conversacionales genéricas de `cv_test` presentes una vez en entrenamiento.

## Capacidades

- Transcripción de voz a texto en portugués de Brasil (pt-BR) en modo offline.
- Decodificación greedy (W4A8) y Beam4 con modelo de lenguaje de 4-gramas subword e ILM (interpolated language model).
- Segmentación automática de audio largo en fragmentos de 8-16 s alineados por pausas.
- Inferencia en CPU sin PyTorch (solo ONNX Runtime).
- Ejecución en dispositivo (edge AI) con huella compacta de 49,34 MiB.
- Salida en texto en minúsculas y sin puntuación (entrenado con `BasicTextNormalizer`).
- No soporta streaming en tiempo real (arquitectura offline/chunked).
- No dispone de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo cabe en 49,34 MiB y funciona en CPU, por lo que puede integrarse en apps Android/iOS sin conexión a la nube para convertir grabaciones de voz en texto en portugués de Brasil.
- Subtitulado offline de contenido en portugués: con 29,5× tiempo real en CPU, permite generar subtítulos de vídeos o pódcasts en lotes sin GPU, segmentando automáticamente audios largos en fragmentos alineados por pausas.
- Atención al cliente con reconocimiento de voz local: en centralitas o dispositivos de borde, el modelo transcribe llamadas en pt-BR sin enviar audio a servidores externos, reduciendo latencia y cumpliendo requisitos de privacidad.
- Sistemas de dictado para entornos con recursos limitados: su tamaño reducido y la ausencia de dependencia de PyTorch facilitan el despliegue en equipos industriales, kioscos o dispositivos embebidos x86-64 con AVX2.
- Procesamiento de archivos de audio en pipelines de datos: la API `BemTeVi().transcribe()` permite transcribir corpus en portugués para minería de datos, indexación de archivos o generación de datasets etiquetados.
- Prototipado rápido de ASR en portugués: la instalación vía `pip install git+https://github.com/marcelolx/bemtevi.git` y la descarga automática del bundle permiten evaluar el modelo en minutos sin configurar infraestructura de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Decodificador | Tamaño (MiB) | FLEURS Clean (909) | CV17 Clean (300) | FLEURS-Spk (909) | CV17-Spk (300) | Media 4 benchmarks |
|---|---:|---:|---:|---:|---:|---:|
| `faster-whisper-base-int8` | 138,5 | 18,30 % | 24,80 % | 25,80 % | 36,34 % | 26,31 % |
| `whistle-ptbr v10.0` (55 M) | 28,1 | 16,26 % | 20,67 % | 20,92 % | 27,64 % | 21,37 % |
| Bem-te-vi Greedy W4A8 | 46,1 | 12,78 % (5,87 % CER) | 14,68 % (5,36 % CER) | 16,02 % | 20,35 % | 15,96 % |
| Bem-te-vi Beam4 (sin LM) | 46,1 | 12,28 % (5,69 % CER) | 14,21 % (5,31 % CER) | 15,38 % | 18,95 % | 15,21 % |
| Bem-te-vi Beam4 + LM + ILM | 49,3 | 12,10 % (5,81 % CER) | 13,01 % (5,00 % CER) | 14,92 % | 17,75 % | 14,45 % |

Métricas declaradas en el model-index para FLEURS pt_br (test, 909 clips): WER 12,1 % y CER 5,81 % con Beam4 + LM 4-gramas pt-BR + ILM; WER 12,78 % con Greedy W4A8. Para Common Voice 17 pt (test, 300 clips): WER 13,01 %, CER 5,00 % con Beam4 + LM + ILM; WER 14,68 % con Greedy W4A8.

El autor reporta que las 12 comparaciones emparejadas con bootstrap contra `v10.0` alcanzan p < 2e-4, reproducidas de forma bit-exacta en 2.418/2.418 clips. La ganancia del LM de 3,23 MiB sobre Beam4 sin LM es significativa en CV17 (-1,20 pp) y FLEURS-Spk (-0,46 pp), y estadísticamente neutra en FLEURS Clean (-0,19 pp). La comparación con `v10.0` no está emparejada por tamaño ni cómputo (55 M / 28,1 MiB, 1 época).

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el modelo está diseñado para ejecución en CPU sin GPU (entrenado en una GTX 1650 de 4 GB).
- GPU recomendadas: no disponible; el foco es inferencia en CPU x86-64 con AVX2.
- Cabe en GPU de consumo: sí, por tamaño (49,34 MiB de pesos), aunque no se publican requisitos de VRAM específicos.
- Opciones de despliegue: ONNX Runtime (encoder + decoder_step + joint_out), paquete Python `bemtevi` (instalación desde GitHub), checkpoint PyTorch para fine-tuning o exportación personalizada.
- Latencia y throughput: 29,5× tiempo real con Beam4+LM y 39,1× con Greedy en Intel i7-7700K con 4 hilos (CPU nativa).
- Portabilidad: verificado en x86-64 AVX2; el autor advierte de verificar los kernels `accuracy_level=4` en ARM64 antes de desplegar en móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño desplegado | FLEURS pt_br WER | CV17 pt WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bem-te-vi (Beam4+LM) | 81,1 M | 49,3 MiB | 12,10 % | 13,01 % | Apache 2.0 | Hugging Face + GitHub |
| `faster-whisper-base-int8` | No disponible | 138,5 MiB | 18,30 % | 24,80 % | No disponible en la información | No disponible en la información |
| `whistle-ptbr v10.0` | 55 M | 28,1 MiB | 16,26 % | 20,67 % | No disponible en la información | No disponible en la información |

La comparación con `v10.0` no está emparejada por tamaño ni cómputo, según indica el propio autor.

## Limitaciones y advertencias

- Salida en minúsculas y sin puntuación: entrenado con `BasicTextNormalizer`, no genera mayúsculas ni signos de puntuación.
- Sin streaming: arquitectura offline/chunked; el modelo segmenta audios largos en fragmentos de 8-16 s alineados por pausas, lo que añade latencia en tiempo real.
- Solo portugués de Brasil: no soporta otros idiomas ni variantes del portugués.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; al ser un modelo ASR, los errores se manifiestan como sustituciones, inserciones o borrados en la transcripción.
- Fugas de datos: 3 frases conversacionales genéricas de `cv_test` aparecen una vez en entrenamiento; el resto de evaluaciones reporta 0 solapamiento de audio y texto.
- Entrenado con una única semilla: la variabilidad entre semillas no está caracterizada.
- Portabilidad: RTF y paridad verificados solo en x86-64 AVX2; los kernels `accuracy_level=4` deben validarse en ARM64 antes de desplegar en móvil.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de origen (FLEURS, YODAS, Common Voice, etc.) si se redistribuyen datos derivados.
- Benchmark no verificado: los resultados del model-index están marcados como `verified: false` y son declarados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/marcelolx/bemtevi
- GitHub (código, CLI, demo web y scripts de entrenamiento): https://github.com/marcelolx/bemtevi
