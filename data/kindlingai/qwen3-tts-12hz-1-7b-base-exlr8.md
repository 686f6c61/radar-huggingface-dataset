# kindlingai/qwen3-tts-12hz-1.7b-base-exlr8

## Resumen

qwen3-tts-12hz-1.7b-base-exlr8 es una cuantizacion del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base de Alibaba Qwen, publicada por kindlingai bajo el formato propietario EXLR8 (trellis quantization densa con rotacion Hadamard y LDLQ hessiano). El modelo original resuelve text-to-speech multilingue con clonacion de voz zero-shot; esta version comprime los pesos del Talker y del Code Predictor para reducir el peso en disco y acelerar la inferencia en el runtime kindlingai/tessera.

El checkpoint base consta de 1.928,7 millones de parametros en BF16 (Talker, Code Predictor y Speaker) mas 170,6 millones en F32 para el tokenizer de habla a 12 Hz. La cuantizacion EXLR8 reduce ese bloque a 1.310 MB (variante k4, recomendada) o 1.134 MB (variante k3), manteniendo el tokenizer de habla en F32 verbatim para preservar la fidelidad acustica RVQ.

Es relevante porque demuestra que es posible cuantizar a 4 y 3 bits el backbone autorregresivo de un TTS de 1.7B sin degradar de forma apreciable la similitud de hablante ni la inteligibilidad medida por ASR, y porque el runtime tessera consigue 8,70x mas throughput y 5,41x menos TTFA que la linea base PyTorch BF16 en una GPU NVIDIA GB10. Soporta diez idiomas, incluido el castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Talker de 28 capas + Code Predictor de 5 capas) con tokenizer de habla RVQ a 12 Hz y encoder de hablante ECAPA-TDNN |
| Parametros totales | 1.928,7 M (Talker + Code Predictor + Speaker) + 170,6 M (tokenizer de habla F32) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 trellis 4 bits (k4) y 3 bits (k3); componentes auxiliares en FP8_ROW, BF16 y F32 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards `dense/` alineados a 64 KiB + `speech_tokenizer/` en F32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS: un Talker autorregresivo de 28 capas transformer que predice tokens de habla, un Code Predictor de 5 capas y un encoder de hablante ECAPA-TDNN para la clonacion de voz. La salida se decodifica mediante un tokenizer de habla RVQ a 12 Hz (80 ms por frame) que genera PCM mono a 24 kHz. La cuantizacion EXLR8 actua sobre las 196 matrices lineales del Talker (1.409,3 M parametros, 73,1% del checkpoint AR/speaker) y las 35 matrices del Code Predictor (78,6 M parametros), con rotacion Hadamard 128x128 y LDLQ hessiano bajo el esquema `exlr8-e4m3-v2`. El redondeo a FP8 E4M3 (round-to-nearest-even, saturante) es obligatorio antes de aplicar los vectores laterales Hadamard.

Los componentes no cuantizados incluyen los embeddings de texto y `codec_head` en FP8_ROW, los embeddings del Code Predictor y el encoder de hablante en BF16, y el tokenizer de habla en F32 verbatim. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica destacable es el propio formato EXLR8 y el runtime tessera, que permite servir audio en streaming PCM via `/v1/audio/speech` con multiples slots concurrentes.

## Capacidades

- Sintesis de voz multilingue en diez idiomas (ingles, chino, japones, coreano, aleman, frances, espanol, ruso, italiano y portugues).
- Clonacion de voz zero-shot mediante prompts x-vector-only (encoder de hablante) o ICL (in-context learning con audio de referencia).
- Generacion de audio en streaming a 12,5 Hz (80 ms por frame) y 24 kHz mono PCM.
- Control de muestreo configurable: `temperature`, `top_k`, `top_p` y `repetition_penalty`.
- Servido concurrente con multiples slots en el runtime tessera.
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo genera voz natural en diez idiomas a 24 kHz, adecuado para convertir texto largo en audio con una sola voz consistente mediante clonacion x-vector-only.
- Doblaje y localizacion: al soportar espanol, aleman, frances, italiano, portugues y otros, permite generar pistas de voz en varios idiomas a partir de un mismo texto y un hablante de referencia.
- Asistentes de voz en produccion: el runtime tessera ofrece streaming PCM con TTFA de 25,2 ms en k4 sobre GB10, lo que permite respuestas de voz de baja latencia en dialogos multi-turno.
- Clonacion de voz personalizada: con prompts ICL o x-vector-only se puede replicar la voz de un hablante concreto para aplicaciones de accesibilidad o contenido personalizado.
- Generacion de voz para videojuegos y contenido interactivo: el throughput de 37,01 audio-s/s a C=8 en k4 permite servir varios personajes simultaneamente desde una sola GPU.
- Prototipado en hardware de consumo: la variante k3 ocupa 1.816 MB totales, lo que facilita desplegar el modelo en equipos con VRAM limitada frente a los 4.540 MB del checkpoint BF16.
- Investigacion en cuantizacion: sirve como referencia reproducible para evaluar el impacto de cuantizacion trellis a 4 y 3 bits en modelos TTS.

## Benchmarks y rendimiento

Metricas teacher-forced sobre 42 clips multilingues retenidos y clonacion end-to-end sobre 20 prompts en diez idiomas:

| Variante | Peso AR+Speaker (+ tokenizer) | Talker KL / Top-1 / dNLL | Code Predictor KL / Top-1 / dNLL | Similitud de hablante (all / xvec / icl) | WER / CER ASR (xvec WER) |
|---|---:|---:|---:|---:|---:|
| Upstream BF16 | 3.857 MB (4.540 MB total) | 0,0000 / 100,00% / +0,0000 | 0,0000 / 100,00% / +0,0000 | 0,9862 (0,9847 / 0,9876) | 32,68% / 28,69% (9,59%) |
| EXLR8 K4 | 1.310 MB (1.992 MB total) | 0,0217 / 92,22% / +0,0203 | 0,0521 / 74,88% / +0,0419 | 0,9854 (0,9848 / 0,9861) | 32,02% / 28,88% (9,72%) |
| EXLR8 K3 | 1.134 MB (1.816 MB total) | 0,0811 / 85,30% / +0,0466 | 0,0915 / 68,25% / +0,0614 | 0,9848 (0,9837 / 0,9860) | 32,02% / 29,51% (9,59%) |

Rendimiento medido en NVIDIA GB10 (CUDA 13.0, `tesserax serve --task speech --slots 8`, streaming PCM):

| Runtime y variante | C=1 throughput / TTFA | C=2 | C=4 / TTFA max | C=8 / TTFA max |
|---|---:|---:|---:|---:|
| PyTorch BF16 baseline | 0,883 aud-s/s / 136,3 ms | - | - | - |
| Tessera Upstream BF16 | 3,18 aud-s/s / 74,7 ms | 5,89 aud-s/s | 10,45 aud-s/s | 17,04 aud-s/s / 213,0 ms |
| Tessera EXLR8 K4 | 7,68 aud-s/s / 25,2 ms | 13,35 aud-s/s | 23,62 aud-s/s / 68,4 ms | 37,01 aud-s/s / 111,1 ms |
| Tessera EXLR8 K3 | 7,85 aud-s/s / 37,5 ms | 13,59 aud-s/s | 24,54 aud-s/s / 84,5 ms | 36,85 aud-s/s |

En C=1, EXLR8 K4 ofrece 8,70x mas throughput y 5,41x menos TTFA que la linea base PyTorch BF16. La model card incluye una seccion de rendimiento en AMD Radeon 8060S (ROCm) que aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.992 MB totales para k4 y 1.816 MB para k3 (incluye 682 MB del tokenizer F32).
- GPU recomendadas: NVIDIA GB10 (medido), A100, H100 y RTX 4090 por capacidad; no se han publicado mediciones en estas ultimas.
- Cabe en GPU de consumo: si, el footprint de 1,8-2,0 GB es compatible con tarjetas de 8 GB o mas; no hay mediciones publicadas en consumer.
- Opciones de despliegue: runtime kindlingai/tessera (`tesserax serve --task speech --slots N`, endpoint `/v1/audio/speech`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 25,2 ms y 7,68 audio-s/s a C=1 en k4 sobre GB10; hasta 37,01 audio-s/s a C=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-tts-12hz-1.7b-base-exlr8 (k4) | 1.928,7 M + 170,6 M | no disponible | apache-2.0 | Hugging Face (kindlingai) | Cuantizado EXLR8, runtime tessera |
| Qwen3-TTS-12Hz-1.7B-Base (upstream BF16) | 1.928,7 M + 170,6 M | no disponible | apache-2.0 | Hugging Face (Qwen) | Referencia de calidad, 4.540 MB totales |
| Alternativas TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos TTS en la informacion disponible |

## Limitaciones y advertencias

- El formato EXLR8 exige redondeo FP8 E4M3 (round-to-nearest-even, saturante) antes de aplicar los vectores Hadamard; un runtime que no lo implemente producira salidas incorrectas.
- La variante k3 degrada el Code Predictor si se cuantiza a 3 bits: la ablacion muestra un WER del 91,06% y colapso de inteligibilidad, por lo que el release mantiene el Code Predictor en K4 en ambas variantes.
- La cuantizacion introduce perdida medible: el Top-1 del Talker baja del 100% (BF16) al 92,22% (k4) y al 85,30% (k3).
- Riesgo de alucinacion y artefactos acusticos en entradas fuera de dominio o voces de referencia ruidosas; no se documentan sesgos especificos.
- El WER global medido (32,02-32,68%) es alto y depende del prompt; el WER x-vector-only (9,59-9,72%) es la metrica mas representativa.
- Solo se han publicado mediciones de rendimiento en NVIDIA GB10 y parcialmente en AMD Radeon 8060S; no hay datos en otras GPU.
- No se dispone de informacion sobre el dataset de entrenamiento original ni sobre restricciones adicionales de uso comercial mas alla de la licencia apache-2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un release muy reciente (9 de diciembre de 2026) sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/qwen3-tts-12hz-1.7b-base-exlr8
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Runtime tessera: https://github.com/kindlingai/tessera
- Formato EXLR8 (FORMAT.md): https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
