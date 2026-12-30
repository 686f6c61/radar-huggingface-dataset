# mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit

## Resumen

mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit es una cuantizacion en 8 bits del modelo de reconocimiento automatico del habla (ASR) cohere-transcribe-2.0-nano-az v3, especializado en azerbaiyano (codigo de idioma `az`), y distribuida en formato MLX para su ejecucion local en chips Apple Silicon (M1, M2, M3 y M4) mediante la libreria mlx-audio. El modelo base sobre el que se ha afinado es CohereLabs/cohere-transcribe-2.0-nano, con un ajuste adicional en turco (ekremcet/cohere-transcribe-2.0-nano-tr) y una version v3 en azerbaiyano del propio autor.

Resuelve la transcripcion de voz a texto en azerbaiyano en entornos sin GPU dedicada y sin conexion, con un checkpoint de aproximadamente 539 MB en disco, un tiempo de carga de alrededor de 0,3 s y una velocidad de 40 a 80 veces el tiempo real en Apple Silicon. Segun el autor, la cuantizacion a 8 bits no degrada la precision respecto a la version de precision completa en un benchmark propio de 360 clips (27,4 minutos de audio ruidoso, reverberante y conversacional), con un 20,14 % de WER y un 9,38 % de CER.

El modelo se publica bajo licencia Apache 2.0 y utiliza la arquitectura FastConformer del ecosistema Cohere ASR v2. Es relevante para desarrolladores que necesitan ASR de bajo recurso en lenguas de baja representacion como el azerbaiyano, ejecutable en portatiles Mac con un consumo de memoria muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (familia Cohere ASR v2, codigo `cohere_asr_v2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; el presupuesto de tokens del decodificador es configurable, por defecto 512 en el ejemplo del autor) |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el modelo base tiene version BF16 de 927 MB y una version ONNX offline con variantes `q4f16` (399 MB) y `q4` (544 MB) |
| Idiomas soportados | azerbaiyano (`az`); admite seleccion explicita de idioma (`az`) y modo automatico (`auto`, con token `unklang` en el entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits); el repo ocupa 1,7 GB en total |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia Cohere ASR v2, basada en FastConformer, con un codificador convolucional-attention y un decodificador de tipo seq2seq transformado. El frontend recibe audio en formato mono a 16 kHz, emite caracteristicas y las subsamplea antes de pasar al codificador. El decodificador utiliza un prefijo de contexto con etiquetas especiales entre las que se incluyen `startofcontext`, `startoftranscript`, `pnc`, `clean` o `verbatim` y el identificador de idioma `az` (id 35); el autor recomienda forzar el token `az` explicito para produccion y activar un guardia de bucles por n-gramas repetidos.

El afinamiento en azerbaiyano se ha realizado con una mezcla de datasets publicos que incluyen corpus de ASR en azerbaiyano (LocalDoc, tahmaz, asmarhajizada, disco-eth/WorldSpeech, FLEURS), audio de audiolibros y multiples conjuntos de texto-a-voz de ughurabbasov y Vaqif0000, ademas de Common Voice 22.0 (fsicoli). El autor indica que el entrenamiento cubre un 70 % de ejemplos con etiqueta `<|az|>` y un 30 % con `<|unklang|>` (modo `auto`), lo que permite disponer de ambos modos con una precision equivalente (12,54 % frente a 12,57 % de WER greedy en FLEURS-az test). No se informa del numero exacto de tokens de entrenamiento ni de si se aplicaron fases de RLHF o DPO; no disponible.

## Capacidades

- Transcripcion de voz a texto en azerbaiyano en modo explicito (`az`) o automatico (`auto`).
- Dos modos de transcripcion: `clean` (texto limpio, con normalizacion) y `verbatim` (transcripcion literal).
- Control del prefijo de contexto mediante etiquetas de modo (`pnc`, `clean`, `verbatim`).
- No es un modelo de generacion de texto general; es un modelo especifico de ASR.
- No dispone de capacidades de vision, tool calling, agentes ni razonamiento multietapa.
- Capacidad multilingue limitada al azerbaiyano en esta version; el modelo base CohereLabs cubre mas idiomas pero no se documenta en esta ficha.
- Ejecucion local en Apple Silicon con mlx-audio, sin dependencia de red.

## Casos de uso

- Transcripcion offline de reuniones y entrevistas en azerbaiyano desde un Mac: el modelo procesa audio a velocidades de 40 a 80 veces el tiempo real con 539 MB en disco, lo que permite transcribir horas de grabacion en minutos sin conexion.
- Subtitulado de videos y podcasts en azerbaiyano: se puede integrar en un pipeline de extraccion de audio (ffmpeg) y transcripcion por lotes, con modo `clean` para subtitulos legibles y modo `verbatim` para transcripcion literal.
- Atencion al cliente en azerbaiyano: transcripcion de llamadas grabadas con el modo `auto` (idioma detectado) para analisis de calidad, siempre que se combine con un guardia de bucles para evitar repeticiones en turnos cortos conversacionales.
- Investigacion linguistica y creacion de corpus: el modelo permite generar transcripciones etiquetadas para construir corpus en una lengua de bajos recursos, con un WER de 11,78 % en FLEURS-az con beam=4.
- Accesibilidad y dictado en escritorio: transcripcion en tiempo real desde el microfono en un Mac con latencia baja, util para personas con dificultades motoras o para redaccion rapida en azerbaiyano.
- Integracion en aplicaciones web sin servidor: gracias a la version ONNX offline (q4f16 de 399 MB) y a que la cuantizacion MLX 8-bit comparte la misma arquitectura, se puede desplegar en el navegador o en un backend ligero para dictado web.
- Evaluacion comparativa de ASR en azerbaiyano: usar la version BF16 completa (927 MB) como referencia y la version MLX 8-bit como alternativa computacionalmente barata para estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset / escenario | Metrica | Valor |
|---|---|---|
| FLEURS Azerbaijani (test, 921 clips), modelo BF16, greedy | WER | 12,57 % |
| FLEURS Azerbaijani (test), modelo BF16, greedy | CER | 3,91 % |
| FLEURS Azerbaijani (test), modelo BF16, beam=4 | WER | 11,78 % |
| FLEURS Azerbaijani (test), modelo BF16, beam=4 | CER | 3,53 % |
| FLEURS Azerbaijani (test), modo `auto` vs `az` explicito, greedy | WER | 12,54 % vs 12,57 % |
| WorldSpeech-dev (URL-disjoint, 524 clips) | WER | 11,11 % / 11,27 % |
| Benchmark propio de 360 clips (27,4 min, audio real, v3 MLX 8-bit) | WER / CER | 20,14 % / 9,38 % (0 bucles) |
| Benchmark propio de 360 clips (v2 MLX 8-bit, referencia) | WER / CER | 28,28 % / 14,35 % |
| Subconjunto `noisy_reverb_fast` (v3 MLX 8-bit vs v2 MLX 8-bit) | WER | 37,83 % vs 63,76 % (-25,93 pp) |

No se han publicado otros benchmarks comparativos con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM (o memoria unificada en Apple Silicon) estimada: 539 MB en disco para los pesos en 8 bits; el consumo real en memoria unificada no esta cuantificado en la informacion disponible, pero es inferior al del checkpoint BF16 de 927 MB.
- GPU recomendadas: modelos Apple Silicon M1, M2, M3 y M4 (requisito de MLX). No se documenta soporte para GPUs NVIDIA o AMD en esta version MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; el autor reporta 40 a 80 veces el tiempo real y aproximadamente 0,3 s de carga.
- Opciones de despliegue: `mlx-audio>=0.6.12` (via `load` y `generate`), con version alternativa ONNX en navegador (WebGPU/WASM) para el modelo ONNX del mismo autor.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia; el unico dato es el factor de tiempo real (40-80x) en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en azerbaiyano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit | no disponible | no disponible | 20,14 % WER en benchmark propio; 12,57 % WER en FLEURS | Apache 2.0 | Hugging Face (MLX) |
| mammadsh/cohere-transcribe-2.0-nano-az (BF16) | no disponible (927 MB) | no disponible | 11,78 % WER en FLEURS (beam=4) | Apache 2.0 | Hugging Face (Transformers/PyTorch) |
| mammadsh/cohere-transcribe-2.0-nano-az-ONNX | no disponible (399 MB q4f16 / 544 MB q4) | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible para azerbaiyano | no disponible | Hugging Face |

No se conocen modelos comparables publicados con evaluacion especifica en azerbaiyano en la informacion disponible.

## Limitaciones y advertencias

- El benchmark propio del autor (360 clips) muestra un WER del 20,14 % en condiciones reales (ruido, reverberacion, habla rapida), significativamente peor que el 12,57 % de FLEURS; en produccion debe esperarse esa degradacion.
- El decodificador puede entrar en bucles de repeticion en audio corto o ruidoso; el propio autor recomienda usar un guardia de bucles por n-gramas repetidos y un presupuesto de tokens proporcional a la duracion del audio.
- Solo esta entrenado para azerbaiyano; no debe usarse como ASR multilingue generico.
- Los datos de parametros y contexto no estan disponibles en la model card; no se debe inferir el tamano del modelo a partir del recuento de parametros del repositorio.
- La cuantizacion 8-bit puede degradar la precision en dominios no cubiertos por el benchmark del autor (por ejemplo, acentos regionales no representados o audio telefonicamente comprimido extremo).
- Licencia Apache 2.0 permite uso comercial e integracion en productos, siempre que se respeten las condiciones de atribucion y redistribucion.
- Requiere Apple Silicon para la version MLX; en otros entornos debe usarse el checkpoint BF16 (Transformers) o el ONNX (navegador).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Modelo base v3 BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Modelo base CohereLabs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base turco: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Version ONNX offline: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- Dataset FLEURS azerbaiyano: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
- Datasets de ASR azerbaiyano (tahmaz): https://huggingface.co/datasets/tahmaz/azerbaijani_asr_th_clean1
- Dataset de audiolibros en azerbaiyano: https://huggingface.co/datasets/asmarhajizada/azerbaijani-audiobooks
- Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Datasets de TTS en azerbaiyano: https://huggingface.co/datasets/ughurabbasov/azerbaijani-tts-dataset
