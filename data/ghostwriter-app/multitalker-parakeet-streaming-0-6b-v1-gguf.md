# ghostwriter-app/multitalker-parakeet-streaming-0.6b-v1-gguf

## Resumen

multitalker-parakeet-streaming-0.6b-v1 es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado originalmente por NVIDIA y distribuido aqui en formato GGUF por ghostwriter-app para su uso con transcribe.cpp. Se trata de un encoder FastConformer con decodificador RNN-T (transducer), afinado a partir de nvidia/nemotron-speech-streaming-en-0.6b, disenado especificamente para transcripcion en streaming con cache-aware attention y para separar hasta cuatro hablantes solapados mediante un diarizador Sortformer embebido.

El modelo resuelve dos problemas clasicos del ASR en produccion: la latencia en transcripcion en tiempo real (gracias a una mascara de atencion cache-aware con att_context_size=[70, 13], equivalente a 1,12 s de contexto) y la atribucion de hablante en conversaciones multipartitas. Los bundles GGUF incluyen nvidia/diar_streaming_sortformer_4spk-v2.1, de modo que con la opcion `--diarize` se obtiene una transcripcion etiquetada por hablante sin necesidad de un segundo modelo externo.

Con 739.989.513 parametros (aproximadamente 0,6B, de ahi el nombre comercial), el modelo es lo bastante pequeno para ejecutarse en CPU y GPUs de consumo, y mantiene un WER de 2,18-2,20 % en LibriSpeech test-clean incluso en cuantizaciones Q4_K_M. La licencia es la NVIDIA Open Model License, que permite uso comercial con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + RNN-T transducer (decoder), cache-aware streaming |
| Parametros totales | 739.989.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | att_context_size=[70, 13] (1,12 s de contexto cache-aware); ventana de streaming configurable entre cuatro niveles de lookahead |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF (para transcribe.cpp); pesos originales en safetensors en el repo base de NVIDIA |
| Tamano del repo | 7,4 GB |
| Libreria de inferencia | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Timestamps | a nivel de token |
| Traduccion | no soportada |
| Deteccion de idioma | no soportada |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer, variante de Conformer optimizada para reducir coste computacional en secuencias largas, con un decodificador RNN-T (transducer). La innovacion principal es la mascara de atencion cache-aware con att_context_size=[70, 13]: el encoder solo atiende a una ventana limitada de frames pasados y a un pequeno lookahead futuro (1,12 s en total), lo que permite transcripcion incremental con latencia controlada. Se ofrecen cuatro configuraciones de lookahead seleccionables. El modelo se afino desde nvidia/nemotron-speech-streaming-en-0.6b y conserva la mascara de atencion del modelo original.

El decodificado es greedy RNN-T con normalizador tipo whisper (puntuacion y mayusculas incluidas, aunque la evaluacion WER las elimina). Para la version multihablante, los bundles GGUF embeben el diarizador streaming Sortformer de NVIDIA (nvidia/diar_streaming_sortformer_4spk-v2.1), que opera de forma conjunta con el ASR para producir transcripciones etiquetadas por hablante. La conversion se realizo desde el commit upstream 8749fc7 (fijado el 2026-07-12) y se valido contra la referencia NeMo en el commit 3083021 de transcribe.cpp el 2026-08-03. No se detalla en la informacion disponible el volumen de datos de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Transcripcion de voz a texto en ingles, offline y en streaming, con puntuacion y mayusculas.
- Decodificacion RNN-T greedy con timestamps a nivel de token.
- Diarizacion integrada de hasta cuatro hablantes solapados mediante Sortformer embebido (solo en bundles con `--diarize`).
- Modo `single_speaker_mode` para transcripcion monohablante en GGUFs simples.
- Cuatro niveles de lookahead configurables para ajustar latencia frente a precision.
- Ejecucion en CPU y aceleracion por Metal (Apple) y Vulkan (AMD/Intel).
- No soporta traduccion ni deteccion automatica de idioma.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).

## Casos de uso

- Subtitulado en directo: el modo streaming con lookahead de 1,12 s permite generar subtitulos casi en tiempo real en retransmisiones o videoconferencias, con puntuacion y mayusculas incluidas.
- Actas de reuniones multipartitas: usando el bundle con `--diarize`, se transcriben reuniones de hasta cuatro participantes con cada intervencion etiquetada por hablante, lo que simplifica la revision posterior.
- Transcripcion de podcasts y entrevistas: el modo offline con F16 o Q8_0 ofrece WER de 2,18-2,19 % en LibriSpeech test-clean, adecuado para generar transcripciones de calidad publicable.
- Asistentes de voz en local: al caber en CPU (RTF 13,41 en Ryzen 4750U) y en GPU de consumo, permite desplegar dictado por voz en aplicaciones de escritorio sin enviar audio a la nube.
- Analisis de llamadas de atencion al cliente: la diarizacion permite separar agente y cliente en grabaciones, y los timestamps por token facilitan la busqueda de fragmentos concretos.
- Investigacion en ASR: el modelo sirve como referencia reproducible para experimentos de streaming y diarizacion conjunta, con puntos de comparacion publicados frente a NeMo.
- Sistemas de accesibilidad: transcripcion en tiempo real de clases o charlas en ingles ejecutandose en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (offline) | WER F32 | 2,19 % |
| LibriSpeech test-clean (offline) | WER F16 | 2,19 % |
| LibriSpeech test-clean (offline) | WER Q8_0 | 2,18 % |
| LibriSpeech test-clean (offline) | WER Q6_K | 2,20 % |
| LibriSpeech test-clean (offline) | WER Q5_K_M | 2,18 % |
| LibriSpeech test-clean (offline) | WER Q4_K_M | 2,18 % |
| FLEURS en | WER Q8_0 | 6,52 % |
| AMI-IHM test (16 reuniones, bundle F32) | cpWER modo kernel | 19,35 % |
| AMI-IHM test (16 reuniones, bundle F32) | cpWER modo masked | 23,73 % |
| AMI-IHM test, referencia NeMo | cpWER kernel / masked | 21,39 % / 24,00 % |

Rendimiento en tiempo real (RTF, mayor es mejor):

| Plataforma | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 32,72 |
| Apple M4 Max | Metal | 217,47 |
| AMD Ryzen 4750U | CPU | 13,41 |
| AMD Ryzen 4750U | Vulkan | 26,34 |

Las cifras de LibriSpeech corresponden al split completo (2.620 utterances), batch size 1, sin timestamps. La referencia NeMo single_speaker_mode y el dato autodeclarado por NVIDIA coinciden en 2,19 %.

## Requisitos de hardware

- VRAM estimada: aproximadamente 617 MB (Q4_K_M), 681 MB (Q5_K_M), 743 MB (Q6_K), 873 MB (Q8_0), 1,48 GB (F16) y 2,96 GB (F32). Los bundles con diarizador anaden el tamano del Sortformer embebido (F32 en el bundle F32, F16 en F16, Q8_0 en las variantes k-quant).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de memoria libre; A100, H100, RTX 4090 y RTX 3090 sobran ampliamente. En Apple Silicon se recomienda Metal (RTF 217,47 en M4 Max).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en iGPU y CPU gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Despliegue: transcribe.cpp es la libreria oficial de este port (backend CPU, Metal y Vulkan). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: RTF de 13,41 (CPU Ryzen 4750U) a 217,47 (Metal en M4 Max), es decir, entre 13 y 217 veces mas rapido que tiempo real segun plataforma. La latencia de streaming esta acotada por el lookahead de 1,12 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multitalker-parakeet-streaming-0.6b-v1 (este) | 0,74B | Cache-aware, 1,12 s lookahead, 4 niveles | 2,18-2,20 % | NVIDIA Open Model License | GGUF en HF, transcribe.cpp |
| nvidia/nemotron-speech-streaming-en-0.6b | ~0,6B | Streaming | 2,19 % (referencia) | NVIDIA Open Model License | safetensors en HF |
| Whisper large-v3 (OpenAI) | ~1,55B | Offline (ventana de 30 s) | ~1,8-2,0 % (referencia publica) | MIT | Multiples formatos, amplio ecosistema |
| Whisper small (OpenAI) | ~0,24B | Offline | ~3,4 % (referencia publica) | MIT | Multiples formatos |

Nota: los datos de Whisper son referencias publicas habituales y no se han verificado en la informacion proporcionada; los de nemotron provienen de la model card. La ventaja diferencial de este modelo frente a Whisper es el streaming nativo con diarizacion integrada; su limitacion es que solo cubre ingles.

## Limitaciones y advertencias

- Solo soporta ingles; no hay deteccion de idioma ni traduccion.
- El WER sube de forma notable en dominios alejados de lectura limpia: FLEURS en Q8_0 alcanza 6,52 % frente al 2,18 % de LibriSpeech.
- La diarizacion esta limitada a cuatro hablantes solapados como maximo.
- El cpWER en reuniones AMI-IHM (19,35-23,73 %) refleja que la atribucion de hablante en audio real sigue siendo un problema abierto, especialmente en modo masked.
- Riesgo de alucinacion y errores en nombres propios, siglas y terminos tecnicos, comun en modelos transducer con decodificacion greedy.
- La licencia NVIDIA Open Model License impone condiciones al uso comercial; conviene revisar el texto completo antes de desplegar en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validacion comunitaria es practicamente nula.
- La libreria transcribe.cpp es la unica via de inferencia documentada para estos GGUF; no hay soporte declarado en llama.cpp u otros runners.
- El modelo base esta fijado a un commit concreto (8749fc7); futuras actualizaciones upstream no se reflejaran automaticamente en estos GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostwriter-app/multitalker-parakeet-streaming-0.6b-v1-gguf
- Modelo base de NVIDIA: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Commit upstream del modelo base: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1/commit/8749fc7
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/3083021
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper Conformer (arXiv:2005.08100, referenciado indirectamente via tags): no disponible como enlace directo en la informacion proporcionada
- Papers citados en los tags: arXiv:2506.22646, arXiv:2408.13106, arXiv:2409.06656, arXiv:2507.18446, arXiv:1706.03762, arXiv:2310.12371 (disponibles en https://arxiv.org/abs/<id>)
