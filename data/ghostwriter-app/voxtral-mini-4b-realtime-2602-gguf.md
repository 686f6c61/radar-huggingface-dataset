# ghostwriter-app/Voxtral-Mini-4B-Realtime-2602-gguf

## Resumen

Voxtral-Mini-4B-Realtime-2602 es un modelo de reconocimiento automatico del habla (ASR) en tiempo real desarrollado originalmente por Mistral AI. Esta ficha concreta corresponde a la conversion a formato GGUF realizada por ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo combina un codificador de audio causal de aproximadamente 970 millones de parametros con un decodificador de lenguaje Ministral de unos 3.400 millones de parametros, sumando 4.429.707.024 parametros totales. Su rasgo distintivo es la capacidad de transcribir audio en streaming con una latencia inferior a 500 ms, manteniendo una precision comparable a sistemas offline.

La relevancia actual del modelo radica en que es una de las primeras soluciones de codigo abierto que logra esta combinacion de baja latencia y alta precision en un unico modelo multilingue (13 idiomas con deteccion automatica). La arquitectura es distinta a la familia Voxtral 2507 offline: cuenta con su propia arquitectura, frontend de streaming, encoder causal y fusion aditiva de audio. Esta version GGUF permite desplegar el modelo en hardware de consumo y en CPU, con una escalera de cuantizacion que se mantiene practicamente neutral en WER hasta Q4_K_M.

La licencia Apache-2.0 heredada del modelo base facilita su adopcion comercial. El modelo emite un token de texto por cada slot de audio de 80 ms (12,5 Hz) y acepta audio WAV mono a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: encoder de audio causal (~970M) + decodificador Ministral (~3,4B), fusion aditiva |
| Parametros totales | 4.429.707.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, es, de, ru, zh, ja, it, pt, nl, ar, hi, ko (13 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se compone de un codificador de audio causal de aproximadamente 970 millones de parametros con un stem convolucional causal con left-pad y un transformer de 32 capas con RoPE de ventana deslizante. La salida del codificador pasa por un proyector de grupos de 4 frames cuyas embeddings de audio se suman (fusion aditiva) sobre un decodificador Ministral de aproximadamente 3.400 millones de parametros con 26 capas, GQA 32/8 y RoPE NEOX. El decodificador incorpora condicionamiento de latencia mediante tokens de retardo (delay-token), emitiendo un token de texto por cada slot de audio de 80 ms, lo que equivale a 12,5 Hz.

El modelo soporta tanto transcripcion incremental en streaming (latencia y calidad configurables mediante `--stream-chunk-ms` y `--stream-voxtral-delay`) como transcripcion offline con un retardo de 2400 ms orientado a maxima precision. La conversion GGUF fue portada desde el commit upstream 2769294 (fijado el 2026-06-06) y validada contra la referencia de Transformers en el commit 483c122 de transcribe.cpp el 2026-06-06. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en tiempo real (streaming) con latencia inferior a 500 ms.
- Transcripcion offline con ruta de maxima precision (retardo de 2400 ms).
- Reconocimiento multilingue en 13 idiomas: ingles, frances, espanol, aleman, ruso, chino, japones, italiano, portugues, neerlandes, arabe, hindi y coreano.
- Deteccion automatica de idioma (`lang_detect: true`).
- Soporte de audio WAV mono a 16 kHz como entrada.
- Emision de un token de texto por cada 80 ms de audio (12,5 Hz).
- No soporta traduccion (`translate: false`).
- No genera timestamps (`timestamps: none`).
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Subtitulado en directo de reuniones y videoconferencias: el modelo puede transcribir audio en streaming con latencia inferior a 500 ms, lo que permite mostrar subtitulos casi sincronizados con el hablante en herramientas de videollamada.
- Transcripcion de atencion al cliente: integrado en un pipeline de telefonia o VoIP, el modelo convierte el audio de las llamadas en texto en tiempo real para alimentar sistemas de analisis, busqueda o asistencia al agente.
- Generacion de actas y notas de voz: la ruta offline con retardo de 2400 ms prioriza la precision, adecuada para transcribir grabaciones de reuniones o notas de voz donde la latencia no es critica.
- Accesibilidad para personas con discapacidad auditiva: el streaming de baja latencia permite generar subtitulos en vivo en eventos, clases o retransmisiones.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de podcasts, entrevistas o archivos de audio para hacerlos buscables, aprovechando el soporte multilingue y la deteccion automatica de idioma.
- Despliegue en hardware de consumo o en el borde: las cuantizaciones Q4_K_M (2,83 GB) y Q5_K_M (3,28 GB) permiten ejecutar el modelo en CPU y en GPUs de gama de consumo, habilitando transcripcion local sin dependencia de la nube.
- Analisis de contenido en 13 idiomas: la deteccion automatica de idioma y el soporte multilingue permiten procesar contenido de plataformas internacionales sin configurar el idioma manualmente.

## Benchmarks y rendimiento

Resultados de WER/CER sobre FLEURS con cuantizacion Q8_0:

| Idioma | Metrica | Q8_0 |
|---|---|---|
| Espanol | WER | 2,67 |
| Italiano | WER | 2,25 |
| Portugues | WER | 3,87 |
| Aleman | WER | 4,24 |
| Ruso | WER | 5,41 |
| Neerlandes | WER | 6,09 |
| Ingles | WER | 6,27 |
| Frances | WER | 6,29 |
| Hindi | WER | 14,44 |
| Arabe | WER | 14,53 |
| Japones | CER | 5,44 |
| Coreano | CER | 5,27 |
| Chino | CER | 10,41 |

Resultados de WER sobre LibriSpeech test-clean (2.620 utterances, batch size 8, sin timestamps):

| Cuantizacion | WER |
|---|---|
| BF16 | 2,08 |
| F16 | 2,09 |
| Q8_0 | 2,07 |
| Q6_K | 2,08 |
| Q5_K_M | 2,08 |
| Q4_K_M | 2,08 |

La referencia de HuggingFace Transformers (VoxtralRealtimeForConditionalGeneration, BF16, greedy) en la misma maquina obtiene 2,08%, por lo que el GGUF BF16 coincide. Todas las cuantizaciones se mantienen dentro del ruido bootstrap (2,07-2,09%), lo que indica que la escalera de cuantizacion es neutral en WER hasta Q4_K_M. Las metricas FLEURS se publican solo para Q8_0 y el WER publicado en LibriSpeech es unicamente en ingles.

Metricas de factor de tiempo real (RTF):

| Hardware | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 2,41 |
| Apple M4 Max | Metal | 6,63 |
| AMD Ryzen 4750U | CPU | 0,58 |
| AMD Ryzen 4750U | Vulkan | 0,76 |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: BF16 8,87 GB, F16 8,88 GB, Q8_0 4,73 GB, Q6_K 3,66 GB, Q5_K_M 3,28 GB, Q4_K_M 2,83 GB.
- GPU recomendadas: NVIDIA L40S (usada para las mediciones de WER), y en general GPUs con soporte de Metal (Apple Silicon) o Vulkan.
- Cabe en GPU de consumo: la cuantizacion Q4_K_M (2,83 GB) y Q5_K_M (3,28 GB) son adecuadas para GPUs de gama media y alta de consumo; Q8_0 (4,73 GB) requiere al menos 6 GB de VRAM.
- Despliegue: transcribe.cpp (runtime oficial de esta conversion GGUF), con backend CPU, Metal y Vulkan.
- Latencia y throughput: RTF de 2,41 (CPU) y 6,63 (Metal) en Apple M4 Max; RTF de 0,58 (CPU) y 0,76 (Vulkan) en AMD Ryzen 4750U. Un RTF superior a 1 indica procesamiento mas rapido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Voxtral-Mini-4B-Realtime-2602 (este) | 4,43B | no disponible | 13 | Apache-2.0 | GGUF |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Voxtral 2507 (familia offline) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada. La model card senala que el modelo es arquitectonicamente distinto de la familia Voxtral 2507 offline, pero no ofrece cifras comparativas frente a ella ni frente a Whisper.

## Limitaciones y advertencias

- El WER publicado en LibriSpeech es unicamente en ingles; el rendimiento en otros idiomas no esta medido en esa prueba.
- El WER en arabe (14,53) e hindi (14,44) en FLEURS es notablemente superior al de los idiomas europeos, lo que limita su uso en produccion para esos idiomas sin evaluacion adicional.
- El CER en chino (10,41) es el mas alto de los idiomas evaluados con metrica de caracteres.
- No soporta traduccion (`translate: false`): solo transcribe, no traduce entre idiomas.
- No genera timestamps (`timestamps: none`), lo que limita su uso en subtitulado que requiera marcas temporales por segmento.
- La entrada debe ser WAV mono a 16 kHz; es necesario convertir el audio previamente con ffmpeg u otra herramienta.
- El modelo es una conversion GGUF de terceros (ghostwriter-app); la model card upstream es la fuente autoritativa y esta version se valido contra un commit concreto de transcribe.cpp.
- La latencia inferior a 500 ms se logra en modo streaming; la ruta offline usa un retardo de 2400 ms, por lo que no es adecuada para aplicaciones de baja latencia.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base upstream.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/Voxtral-Mini-4B-Realtime-2602-gguf
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Commit upstream de referencia: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602/commit/2769294
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/483c122
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/voxtral-realtime.md
- Paper (arXiv): https://arxiv.org/abs/2602.11298
