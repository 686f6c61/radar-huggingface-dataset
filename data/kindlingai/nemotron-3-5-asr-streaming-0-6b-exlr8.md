# kindlingai/nemotron-3.5-asr-streaming-0.6b-exlr8

## Resumen

`kindlingai/nemotron-3.5-asr-streaming-0.6b-exlr8` es una cuantizacion del modelo de reconocimiento automatico del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicada por el usuario kindlingai. El modelo base es un RNN-T (Recurrent Neural Network Transducer) con encoder FastConformer de 24 capas y 638 millones de parametros en FP32, disenado por NVIDIA para ASR offline y streaming con cache. Esta version aplica la tecnica propietaria EXLR8 ("dense trellis quantization"), que comprime el encoder a 4 o 3 bits por peso manteniendo la calidad del modelo original.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible reducir un encoder FastConformer de 604 millones de parametros (94,7% del modelo) a 373 MB (variante K4) o 297 MB (variante K3) con una degradacion de WER inferior a 0,1 puntos porcentuales en la mayoria de conjuntos de evaluacion; por otro, introduce un formato de cuantizacion poco habitual (trellis con rotacion Hadamard y round-to-nearest a FP8 E4M3) que requiere un runtime especifico (`kindlingai/tessera`) y no es compatible con herramientas estandar como llama.cpp, vLLM o transformers.

El modelo cubre 34 idiomas, soporta decodificacion streaming con lookahead configurable (0 ms y 320 ms) y esta pensado para despliegues de baja latencia en GPU. La licencia es OpenMDW 1.1, que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T con encoder FastConformer (24 capas) + predictor LSTM de 2 capas + joint network |
| Parametros totales | 638,0 M (FP32); 604,0 M en el encoder cuantizado (94,7%) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventana de streaming por chunks: 80 ms con lookahead 0, 320 ms con lookahead 3) |
| Tipos de cuantizacion | EXLR8 trellis: K4 (4 bits, 373 MB activos) y K3 (3 bits, 297 MB activos); cola no cuantizada en BF16/FP32 (~68 MB) |
| Idiomas soportados | 34: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW 1.1 (en Hugging Face figura como `other`) |
| Formato de pesos | pack multi-width EXLR8 (759,8 MB / 724,6 MiB en disco, alineado a 64 KiB) con manifiestos `k4` y `k3`; runtime `kindlingai/tessera` |
| Tamano del repo | 0,8 GB |
| Libreria | exlr8 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo base es un transductor RNN-T compuesto por cuatro grafos: un subsampling `Conv2d`, un encoder FastConformer de 24 capas (con 11 matrices lineales y 1 convolucion pointwise 1x1 por capa), un predictor LSTM de 2 capas y una joint network RNN-T. La cuantizacion EXLR8 actua exclusivamente sobre las 24 capas del encoder (604,0 M parametros), aplicando rotacion Hadamard 128x128 y cuantizacion vectorial por trellis con LDLQ basado en Hessiano. El resto del modelo (subsampling, convoluciones depthwise k=9, layer norms, biases, proyectores de prompt y encoder, predictor LSTM, embedding del decoder y joint head) se mantiene en BF16/FP32, lo que suma unos 68 MB sin empaquetar.

Una particularidad tecnica del formato es que cada salida del codebook trellis debe redondearse a FP8 E4M3 (round-to-nearest-even, saturante) antes de aplicar los vectores laterales Hadamard; el identificador de formato es `exlr8-e4m3-v2` con `mul1` `0x83DCD12D`. El pack incluye dos manifiestos seleccionables en carga (`--manifest k4` o `--manifest k3`). La variante K2 (2 bits, 222 MB) fue descartada por cruzar el umbral de calidad: +2,92 pp de WER offline space-delimited y +6,62 pp en WER `la=0` sobre los 23 idiomas soportados, respecto a FP32. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO; esos datos corresponden a la model card de NVIDIA, no incluida en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla offline sobre audio de 16 kHz.
- Reconocimiento streaming con cache-aware decoding y dos modos de lookahead: `la=3` (chunks de 320 ms) y `la=0` (chunks de 80 ms).
- Decodificacion greedy RNN-T determinista (TF32 desactivado, repetibilidad verificada con zero-floor 0.0).
- Soporte de 34 idiomas, con subconjuntos evaluados de 23 idiomas "upstream-supported".
- Prompt de language-ID explicito (`lid`) que mejora el WER en el subconjunto Sup-23 (FP32: 12,20%; K4: 11,36%).
- Ejecucion nativa en GPU de los cuatro grafos (subsampling, encoder, predictor y joint) sin fallback a CPU.
- No se menciona soporte de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Subtitulado en tiempo real: con `la=0` y chunks de 80 ms, el modelo puede alimentar un pipeline de subtitulos con latencia baja en emisiones multilingues, usando el modo streaming del runtime tessera.
- Transcripcion de reuniones y actas: el modo offline sobre audio de 16 kHz permite procesar grabaciones completas con WER de referencia del 5,56% en ingles (conjunto EN-44) y del 12,50% en el subconjunto Sup-23.
- Asistentes de voz embebidos: la variante K3 ocupa 297 MB de pesos activos, lo que la hace viable en GPUs de gama consumer y en dispositivos con memoria limitada, manteniendo un WER dentro de +0,10 pp del FP32 en All-142.
- Atencion al cliente por voz: el soporte de 34 idiomas y el prompt de language-ID permiten enrutar llamadas multilingues sin un clasificador de idioma separado, con WER de 11,36% (K4) en Sup-23 con `lid`.
- Transcripcion de contenido audiovisual multilingue: el modelo cubre idiomas como arabe, japones, coreano, hindi, hebreo, tailandes o vietnamita, lo que permite un unico modelo para catalogos internacionales.
- Despliegue en edge con GB10 o GPUs de una sola tarjeta: el runtime tessera ejecuta los cuatro grafos en GPU; en una NVIDIA GB10, un clip de 5,940 s de LibriSpeech se procesa en 104,55 ms en modo offline (56,81x RT) con la linea base PyTorch F32.
- Investigacion en cuantizacion: el par K4/K3 con evaluacion WER/CER detallada por subconjunto sirve como referencia reproducible para estudiar el impacto de la cuantizacion trellis en ASR.

## Benchmarks y rendimiento

Resultados de WER/CER con decodificacion greedy RNN-T determinista, tal como los publica el autor:

| Variante | Pesos activos | Offline All-142 WER / CER | Offline Sup-23 WER / CER | Offline Space WER | Offline EN-44 WER | Stream la=3 (all / sup23) | Stream la=0 (all / sup23) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Upstream FP32 | 2.552 MB | 17,91% / 13,54% | 12,50% / 8,37% | 10,18% | 5,56% | 31,45% / 19,89% | 25,81% / 15,34% |
| Upstream BF16 | 1.276 MB | 17,79% / 13,62% | 12,43% / 8,48% | 10,08% | 5,56% | 31,29% / 20,33% | 29,68% / 19,42% |
| EXLR8 K4 | 373 MB | 17,76% / 13,11% | 12,60% / 7,78% | 10,12% | 5,73% | 31,13% / 20,51% | 27,26% / 15,97% |
| EXLR8 K3 | 297 MB | 18,01% / 13,68% | 12,90% / 7,94% | 10,59% | 5,90% | 30,97% / 20,33% | 27,74% / 16,70% |
| EXLR8 K2 (descartada) | 222 MB | 19,06% / 14,59% | 14,48% / 8,56% | 13,10% | 7,50% | 29,03% / 19,96% | 31,13% / 21,96% |

Slices adicionales medidos:

- Ablacion con cola no-encoder en FP32 (offline, `auto`): K4 obtiene 17,50% All-142, 12,37% Sup-23 y 5,64% EN-44 (67/1.187 ediciones de palabra frente a 66/1.187 de FP32 y 68/1.187 de la cola BF16 enviada).
- Language-ID prompt explicito (offline Sup-23, cola FP32): FP32 12,20%, K4 11,36%, K3 13,20%, K2 14,41%.
- Streaming `la=3` en ingles: FP32 5,31% WER (63/1.187) sobre los 44 clips; en los clips ingleses del subconjunto estratificado de 32, K4 iguala a FP32 y BF16 con 1,47% WER (1/68) y K3 obtiene 0,00% WER (0/68).

Rendimiento medido en `tessera` sobre 1x NVIDIA GB10 (CUDA 13.0), clip LibriSpeech de 5,940 s a 16 kHz (76 frames de encoder, 45 tokens):

| Runtime y variante | Pesos activos | Offline (5,940 s) | Stream la=3 (320 ms) | Stream la=0 (80 ms) |
|---|---:|---:|---:|---:|
| PyTorch F32 baseline | 2.552 MB | 104,55 ms (56,81x RT) | 23,20 ms (presupuesto 320 ms) | no disponible |

## Requisitos de hardware

- VRAM estimada: 373 MB de pesos activos para K4 y 297 MB para K3; el pack completo en disco ocupa 759,8 MB. Hay que sumar la cola no cuantizada (~68 MB) y los buffers de activaciones del runtime.
- GPU recomendadas: NVIDIA GB10 (usada en las mediciones del autor), A100, H100 y RTX 4090 son candidatas razonables por capacidad de memoria, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU consumer: si, con amplio margen en terminos de memoria de pesos, dado que K4 ocupa 373 MB y K3 297 MB.
- Opciones de despliegue: exclusivamente `kindlingai/tessera` (runner `NemotronAsrStreamRunner`), con `--manifest k4` o `--manifest k3`. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: en GB10, 104,55 ms para un clip de 5,940 s en offline (56,81x RT); 23,20 ms en streaming `la=3` con presupuesto de 320 ms. No se publican cifras de throughput agregado ni de `la=0` en la tabla de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b-exlr8 K4 | 638 M (604 M encoder cuantizado) | Streaming la=0 / la=3 | 17,76% All-142; 5,73% EN-44 | OpenMDW 1.1 | Hugging Face, runtime tessera |
| nemotron-3.5-asr-streaming-0.6b-exlr8 K3 | 638 M (604 M encoder cuantizado) | Streaming la=0 / la=3 | 18,01% All-142; 5,90% EN-44 | OpenMDW 1.1 | Hugging Face, runtime tessera |
| nvidia/nemotron-3.5-asr-streaming-0.6b (FP32) | 638 M | Streaming la=0 / la=3 | 17,91% All-142; 5,56% EN-44 | no disponible en la informacion proporcionada | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b (BF16) | 638 M | Streaming la=0 / la=3 | 17,79% All-142; 5,56% EN-44 | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de otros modelos ASR comparables (por ejemplo Whisper o Canary) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion EXLR8 requiere un runtime especifico (`kindlingai/tessera`) y no es compatible con el ecosistema estandar de inferencia (transformers, vLLM, llama.cpp, Ollama, TGI). Esto limita la portabilidad y obliga a integrar una dependencia adicional.
- El formato exige redondear cada salida del codebook trellis a FP8 E4M3 antes de aplicar los vectores Hadamard; una implementacion incorrecta degrada la calidad sin aviso.
- La variante K2 se descarta por perdida de calidad; no debe usarse en produccion.
- El WER en streaming `la=0` es notablemente peor que en offline (27,26% frente a 17,76% en All-142 para K4), por lo que en produccion conviene evaluar el equilibrio latencia/calidad.
- El WER en el conjunto All-142 (26 idiomas) es del 17,76% para K4, muy superior al 5,73% en ingles; el rendimiento en idiomas de bajos recursos del conjunto es claramente inferior.
- Riesgo de alucinacion y errores en audio con ruido, acentos o dominios alejados del entrenamiento: no se han publicado evaluaciones especificas en la informacion disponible.
- La licencia OpenMDW 1.1 debe revisarse antes de un uso comercial; en Hugging Face el campo `license` figura como `other`, lo que puede generar ambiguedad en la automatizacion de cumplimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; se trata de una publicacion muy reciente y sin validacion comunitaria.
- No se dispone de informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/nemotron-3.5-asr-streaming-0.6b-exlr8
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Runtime tessera: https://github.com/kindlingai/tessera
- Especificacion del formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
