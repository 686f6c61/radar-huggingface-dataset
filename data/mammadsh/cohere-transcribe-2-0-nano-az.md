# mammadsh/cohere-transcribe-2.0-nano-az

## Resumen

`mammadsh/cohere-transcribe-2.0-nano-az` es un modelo de reconocimiento automático del habla (ASR) para azerbaiyano, un ajuste fino de `CohereLabs/cohere-transcribe-2.0-nano` realizado por el usuario de Hugging Face `mammadsh`. Con 472,7 millones de parámetros de pesos (descrito en la model card como 456M), está especializado en transcripción de voz en azerbaiyano con alfabeto latino, incluyendo mayúsculas, signos diacríticos propios del idioma (Ə, Ğ, I, İ, Ö, Ş, Ü, Ç) y puntuación natural.

El modelo se entrenó sobre aproximadamente 706 horas brutas de audio azerbaiyano (665,5 horas tras limpieza NLL), procedentes de múltiples corpus como FLEURS, WorldSpeech, Common Voice 22.0, YODAS2 y varios conjuntos de TTS. La versión v2 reduce el WER en FLEURS-az test de 14,71 % a 13,21 % en decodificación greedy y de 14,19 % a 12,68 % con beam=4, superando a Whisper Large-v3-Turbo y a `hasan0v/whisper-turbo-az` en azerbaiyano de radiodifusión con menos de la mitad de parámetros.

Su relevancia radica en ofrecer una alternativa ligera, rápida (hasta 178× tiempo real en A100) y con licencia Apache 2.0 para un idioma con escasa cobertura en modelos ASR comerciales, con builds adicionales en MLX 8-bit para Apple Silicon y ONNX para navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (cohere_asr_v2, transformer encoder ASR) |
| Parametros totales | 472.762.743 (metadatos Hub); 456M segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | BF16, FP32 (entrenamiento); builds externos MLX 8-bit y ONNX q4/q4f16 |
| Idiomas soportados | azerbaiyano (az); modo auto para deteccion de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer dentro de la familia `cohere_asr_v2`, un encoder de tipo transformer optimizado para reconocimiento de voz. Se trata de un ajuste fino en dos etapas: primero desde `CohereLabs/cohere-transcribe-2.0-nano` y después desde `ekremcet/cohere-transcribe-2.0-nano-tr` (un ajuste intermedio en turco), lo que sugiere una transferencia entre idiomas túrquicos.

El entrenamiento de la v2 partió de los pesos maestros FP32 de la v1 con autocast BF16, e incorporó perturbación de velocidad (0,90×–1,10×, p=0,65), empaquetado dinámico de múltiples enunciados por buckets (el 40 % de los clips cortos se agrupan 2–4 veces hasta 24 s sin relleno), SpecAugment reforzado (p=0,65), EMA en FP32 (0,999) y un "checkpoint soup" de tres modelos FP32 (`ema_ep1_end + ema_ep2_end + ep3_end`). El corpus ampliado añadió unas 84 horas netas limpias procedentes de `espnet/yodas2`, `Vaqif0000/sara-az-tts`, los conjuntos de `ughurabbasov` (femenino y masculino), `fsicoli/common_voice_22_0` y clips de radiodifusión de `WorldSpeech` recuperados mediante teacher. El modelo se entrenó con un 65 % de etiquetas `<|az|>` y un 35 % de `<|unklang|>` (modo auto), y con una proporción 50/50 entre los modos de prompt `clean` y `verbatim`.

## Capacidades

- Transcripcion de voz a texto en azerbaiyano con alfabeto latino completo (incluye Ə, Ğ, I, İ, Ö, Ş, Ü, Ç).
- Salida con mayusculas y puntuacion natural.
- Modo de idioma `az` explicito y modo `auto` (deteccion automatica), con precision practicamente identica (13,21 % vs 13,24 % WER).
- Dos modos de prompt: `clean` (texto normalizado) y `verbatim` (transcripcion literal), ambos con rendimiento similar (13,21 % vs 13,18 % WER).
- Decodificacion greedy y beam search (beam=4 evaluado).
- Procesamiento de audio de larga duracion con `max_new_tokens=512` para evitar truncamientos en enunciados largos.
- Compatible con la libreria `transformers` y con endpoints de inferencia del Hub.
- No soporta tool calling, agentes, vision ni audio generativo: es un modelo ASR puro.

## Casos de uso

- Transcripcion de radiodifusion y archivos audiovisuales en azerbaiyano: el modelo alcanza 11,02 % WER en WorldSpeech-dev (clips de difusion real), por lo que es adecuado para digitalizar noticiarios, entrevistas y programas de television con un pipeline de transcripcion por lotes.
- Subtitulado automatico de video en azerbaiyano: con 60–178× tiempo real en A100, un servidor puede generar subtitulos de horas de contenido en minutos, manteniendo puntuacion y mayusculas para legibilidad.
- Atencion al cliente por voz en azerbaiyano: integrado en un pipeline ASR + LLM, el modelo transcribe llamadas o mensajes de voz de usuarios con licencia Apache 2.0, sin costes de API ni restricciones comerciales.
- Transcripcion en el navegador sin servidor: la build ONNX (399 MB q4f16 / 544 MB q4, WebGPU/WASM) permite dictado o transcripcion local en aplicaciones web para usuarios azerbaiyanos, sin enviar audio a la nube.
- Dictado y notas de voz en Mac: la build MLX 8-bit (539 MB, ~75–85× tiempo real en Apple Silicon) permite transcripcion offline en portatiles con chip Apple, util para periodistas o estudiantes que trabajan en azerbaiyano.
- Generacion de datos de entrenamiento para TTS o LLM: el modelo puede transcribir grandes volumenes de audio azerbaiyano para construir corpus etiquetados, aprovechando su velocidad y su modo `verbatim` para transcripcion literal.
- Investigacion linguistica y sociolinguistica: la salida con mayusculas, diacriticos y puntuacion facilita el analisis de corpus orales en azerbaiyano, un idioma con recursos limitados en ASR.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en FLEURS Azerbaijani test (921 clips) y WorldSpeech Azerbaijani dev (524 clips, URL-disjoint):

| Dataset | Decodificacion | WER | CER |
|---|---|---|---|
| FLEURS-az test | beam=4 | 12,68 % | 3,84 % |
| FLEURS-az test | greedy | 13,21 % | 4,07 % |
| WorldSpeech-az dev | beam=4 | 11,02 % | 5,12 % |
| WorldSpeech-az dev | greedy | 11,34 % | 5,26 % |

Comparaciones reportadas en la model card (FLEURS-az test, todas con la misma normalizacion y `max_new_tokens=512` en A100 SXM4 80 GB):

| Modelo | Parametros | Decodificacion | WER | CER | Velocidad (A100) |
|---|---:|---|---:|---:|---:|
| Base `CohereLabs/cohere-transcribe-2.0-nano` (zero-shot) | 456M | Greedy | 110,84 % | 86,57 % | ~150× RT |
| `ekremcet/cohere-transcribe-2.0-nano-tr` (zero-shot) | 456M | Greedy | 89,67 % | 38,43 % | ~150× RT |
| `mammadsh/cohere-transcribe-2.0-nano-az` v1 | 456M | Greedy | 14,71 % | 4,56 % | 142,2× RT |
| `mammadsh/cohere-transcribe-2.0-nano-az` v1 | 456M | Beam=4 | 14,19 % | 4,53 % | 64,4× RT |
| `mammadsh/cohere-transcribe-2.0-nano-az` v2 | 456M | Greedy | 13,21 % | 4,07 % | 178× RT (greedy) |
| `mammadsh/cohere-transcribe-2.0-nano-az` v2 | 456M | Beam=4 | 12,68 % | 3,84 % | 60–65× RT |

En WorldSpeech-dev, la model card declara que el modelo v2 supera a `hasan0v/whisper-turbo-az-ct2` (809M, beam=5, 27,4× RT) en 3,70 puntos porcentuales de WER (11,02 % vs 14,72 %) y en CER (5,12 % vs 6,56 %). Tambien se afirma una velocidad 5,3× superior a Whisper Large-v3-Turbo CTranslate2 con casi la mitad de parametros.

## Requisitos de hardware

- VRAM estimada en BF16: ~927 MB de pesos mas overhead de activaciones; en FP32, ~1,9 GB (tamano del repo). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA A100 80 GB (referencia de las mediciones, 60–178× tiempo real), H100, L40S, RTX 4090, RTX 3090, y GPUs de gama media como RTX 3060 (12 GB) o incluso 8 GB.
- Cabe en GPU consumer: si, desde GPUs de 4–6 GB en BF16 o cuantizado.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; builds especificas MLX 8-bit para Apple Silicon y ONNX (WebGPU/WASM) para navegador.
- Latencia y throughput: 155–178× tiempo real en greedy y 60–65× en beam=4 sobre A100 80 GB; ~75–85× tiempo real en MLX 8-bit sobre Apple Silicon; `hasan0v/whisper-turbo-az-ct2` como referencia comparativa a 27,4× RT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | WER (FLEURS-az) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `mammadsh/cohere-transcribe-2.0-nano-az` v2 | 456M | ASR azerbaiyano | 12,68 % (beam=4) | Apache 2.0 | Hugging Face (transformers, MLX, ONNX) |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | 456M | ASR multilingue | 110,84 % zero-shot en az | Apache 2.0 | Hugging Face |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | 456M | ASR turco (transfer) | 89,67 % zero-shot en az | no disponible | Hugging Face |
| `hasan0v/whisper-turbo-az` / `-ct2` | 809M | ASR azerbaiyano | 14,72 % (WorldSpeech-dev, beam=5) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- Es un modelo especializado exclusivamente en azerbaiyano; no debe usarse para otros idiomas sin reentrenamiento, aunque el modo `auto` existe.
- El WER de ~11–13 % implica errores frecuentes en nombres propios, terminologia tecnica y audio con ruido o acentos marcados; no es adecuado para transcripcion legal o medica sin revision humana.
- La model card no documenta sesgos concretos (de genero, dialectales o de edad) ni evaluaciones de robustez ante ruido, musica o habla solapada.
- El modelo base zero-shot obtiene WER muy alto en azerbaiyano (110,84 %), lo que indica que el rendimiento depende criticamente del ajuste fino y no de capacidades emergentes del modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, las builds derivadas (MLX, ONNX) y los datasets de entrenamiento tienen sus propias condiciones que conviene revisar antes de redistribuir.
- No hay informacion sobre latencia en GPUs consumer ni sobre consumo de memoria en produccion con lotes grandes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo intermedio en turco: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Build MLX 8-bit para Apple Silicon: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Build ONNX para navegador: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
