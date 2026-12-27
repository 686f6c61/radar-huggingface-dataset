# litert-community/parakeet-redux

## Resumen

parakeet-redux para LiteRT es una conversión optimizada del modelo de reconocimiento automático del habla (ASR) `moondream/parakeet-redux`, a su vez derivado de `nvidia/parakeet-tdt-0.6b-v3` con un codificador ternario. El paquete lo publica la comunidad `litert-community` en formato TFLite y está diseñado para ejecutarse en dispositivos Android, aprovechando el NPU, la GPU o la CPU del terminal mediante LiteRT 2.3.0.

El modelo transcribe audio de 16 kHz mono en 25 idiomas europeos (inglés, alemán, francés, español, italiano, portugués, ruso, ucraniano y varios idiomas eslavos, bálticos y nórdicos, entre otros) usando decodificación TDT (Token-and-Duration Transducer) codiciosa. Su relevancia radica en que consigue reconocimiento del habla multilingüe de calidad casi float32 directamente en un teléfono: en un Galaxy S26 transcribe 99 veces más rápido que el tiempo real en NPU, 52 veces en GPU y 29 veces en CPU, con un WER de 1,977 % en LibriSpeech test-clean en NPU frente al 1,968 % de la ejecución float32 de referencia.

El repositorio ocupa 4,8 GB y contiene grafos TFLite separados para front-end mel, codificador (en variantes i4, f16 y ventanas de 10, 20 y 30 s) y decodificador int8, además de un runner de línea de comandos para Android en C++ y el tokenizador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con codificador ternario; grafo TFLite con front-end mel, codificador y decodificador predict/joint |
| Parametros totales | 0,6 B (modelo base parakeet-tdt-0.6b-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s (479.840 muestras a 16 kHz); buckets de 10, 20 y 30 s |
| Tipos de cuantizacion | i4 (enteros de 4 bits con valores -1, 0, +1 y una escala por cada 128 pesos) para CPU; f16 para GPU/NPU; decodificador int8 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (.tflite) para LiteRT; tokenizer.json aparte |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA parakeet-tdt-0.6b-v3 (0,6 B de parámetros) adaptada por `moondream` con un codificador ternario. La conversión a LiteRT se realizó con litert-torch 0.9.4 y ai-edge-quantizer 0.10.0. El pipeline completo encadena audio 16 kHz mono, segmentación en ventanas de 30 s, front-end log-mel (STFT de 512 puntos, ventana Hann de 400 muestras, hop 160, 128 bins mel Slaney, normalización por ventana), codificador que produce salidas de dimensión [1, T/8, 640] y decodificación TDT codiciosa en host con redes `predict` (estado h/c de 640) y `joint` (8.198 logits: 8.193 tokens + 5 duraciones de 0 a 4 tramas).

En los grafos i4, 240 de las 264 capas lineales ternarias se almacenan como enteros de 4 bits y las 24 proyecciones de posición relativa se pliegan en constantes float32 con la tabla de posiciones. Los grafos f16 usan pesos float16 en capas lineales y convolucionales con entradas de LayerNorm reescaladas para evitar desbordamientos en aritmética float16. La cuantización es considerablemente más agresiva que la habitual en TFLite: la representación ternaria implica que los pesos solo toman valores -1, 0 y +1. No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 25 idiomas europeos.
- Decodificación TDT con duraciones explícitas de 0 a 4 tramas por token, lo que permite emitir varios tokens en una misma trama y acelerar la inferencia.
- Procesamiento por ventanas de hasta 30 s con buckets de 10, 20 y 30 s que reducen el cómputo sobre padding en audios cortos.
- Ejecución en NPU, GPU y CPU de Android mediante LiteRT 2.3.0 (API C).
- Runner de línea de comandos incluido (`redux_asr_runner_b.cc`) con script de compilación para Android.
- Salida de ids de token que se convierten a texto con `tokenizer.json` y `tdt_text.py`.
- No incluye la cabeza de detección de actividad de voz (voice activity) del modelo base.

## Casos de uso

- Transcripción offline en aplicaciones Android: integrar los grafos `f16` con el backend NPU permite transcribir dictados o notas de voz en el propio dispositivo sin enviar audio a la nube, con velocidades de 99× tiempo real.
- Subtitulado de vídeo y audio grabado: dividir la pista en ventanas de 30 s y transcribir cada una; el modelo cubre 25 idiomas europeos, útil para contenido multilingüe.
- Asistentes de voz locales: el WER de 1,977 % en LibriSpeech test-clean con cuantización i4/f16 es competitivo con modelos en la nube para comandos y dictado en inglés y otros idiomas europeos.
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de grabaciones por lotes en CPU (29× tiempo real con el set i4 de 1,14 GB) y almacenar el texto para búsqueda posterior.
- Accesibilidad: transcripción de conversaciones en tiempo real en dispositivos móviles de gama alta equipados con NPU, con latencia reducida gracias a las ventanas de 10 s y 20 s cuando el audio es corto.
- Pipelines de datos para entrenamiento ASR: generar transcripciones automáticas de corpus de audio en 25 idiomas usando el runner de línea de comandos en servidores o granjas de dispositivos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LibriSpeech test-clean (655 utterances, WER, NPU, i4) | 1,977 % |
| LibriSpeech test-clean (float32 PyTorch de referencia) | 1,968 % |
| Velocidad en Galaxy S26, NPU | 99× tiempo real |
| Velocidad en Galaxy S26, GPU | 52× tiempo real |
| Velocidad en Galaxy S26, CPU | 29× tiempo real |

Mediciones realizadas el 2026-10-21 con LiteRT 2.3.0 (API C). No se han publicado resultados de benchmarks para otros conjuntos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las velocidades indicadas corresponden a la API C de LiteRT 2.3.0 y no a LiteRT-LM ni a otras conversiones de esta arquitectura.

## Requisitos de hardware

- VRAM/RAM para inferencia: set i4 completo 1,14 GB (mel + decodificador + encoder de 10 s), hasta ~1,17 GB con el encoder de 30 s; set f16 completo 3,68 GB (encoder de 10 s de 1,19 GB; encoder de 30 s de 1,24 GB; más mel y decodificador).
- GPU recomendadas: NPU o GPU de Android en teléfonos modernos (medido en Samsung Galaxy S26); el set i4 está pensado para CPU; el set f16 para GPU y NPU.
- No cabe en GPU de consumo convencional con f16 completo si se busca un despliegue mínimo, aunque el encoder de 10 s f16 (~1,19 GB) podría cargarse en GPUs con 4 GB o más; no hay datos oficiales de despliegue fuera de Android.
- Opciones de despliegue: LiteRT 2.3.0 (API C) con el runner incluido `redux_asr_runner_b.cc` y `build_android.sh`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es TFLite y el dominio es ASR.
- Latencia y throughput: 99× tiempo real en NPU, 52× en GPU y 29× en CPU en Galaxy S26; no se proporcionan latencias absolutas ni throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-redux (LiteRT) | 0,6 B | 30 s | 25 | CC-BY-4.0 | TFLite, Android NPU/GPU/CPU |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | 25 (según el modelo base) | no disponible | Hugging Face (formato PyTorch) |
| moondream/parakeet-redux | no disponible | no disponible | no disponible en la información | no disponible | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es interna: 1,977 % WER en NPU frente a 1,968 % en float32 PyTorch, con una degradación mínima por la cuantización.

## Limitaciones y advertencias

- Las ventanas se cortan a 30 s fijos porque la cabeza de detección de actividad de voz del modelo base no se ha convertido; una palabra que cruce un corte puede partirse o perderse.
- Los resultados de benchmarks y velocidad solo se han medido con LiteRT 2.3.0 y en un Galaxy S26; no hay garantías de rendimiento en otros dispositivos.
- El id 3 (`<|endoftext|>`) no está marcado como especial en `tokenizer.json`, por lo que una ventana que termine en ese id imprimiría el token literal; el autor indica que no ocurrió en sus pruebas.
- Los grafos f16 usan LayerNorm reescalado para evitar desbordamiento; no se documenta la precisión numérica en todos los backends más allá del test-clean reportado.
- Riesgo de alucinación e imprecisión no cuantificado para los 24 idiomas distintos del inglés; solo se publica WER en LibriSpeech test-clean (inglés).
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se detallan restricciones adicionales.
- No se dispone de información sobre sesgos del modelo en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/parakeet-redux
- Modelo base: https://huggingface.co/moondream/parakeet-redux
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
