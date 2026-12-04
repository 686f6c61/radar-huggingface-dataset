# mikwiseman/openramble-voice-v3-gguf

## Resumen

OpenRamble Voice v3 es un modelo de reconocimiento automatico del habla (ASR) de 627 millones de parametros, desarrollado por el autor independiente mikwiseman y publicado bajo licencia CC BY 4.0. Se trata de un ajuste fino de nvidia/parakeet-tdt-0.6b-v3 orientado a un problema muy concreto: la transcripcion robusta en entornos ruidosos, con hablantes de fondo en las pausas y con habla bilingue, en lugar de la transcripcion de audio limpio de estudio. La version aqui documentada es la distribucion en formato GGUF, pensada para ejecutarse directamente en aplicaciones de escritorio y moviles.

El modelo emplea la arquitectura Parakeet TDT (token-and-duration transducer), una variante de transducer que predice conjuntamente tokens y duraciones, lo que le permite transcribir sin necesidad de un modelo de alineamiento externo. Incorpora deteccion automatica de idioma y una cabeza de actividad de voz (VAD) integrada que segmenta grabaciones largas sin requerir un modelo VAD adicional.

Su relevancia actual radica en que cubre 25 idiomas europeos con un tamano muy reducido (486 MB en cuantizacion Q4_K_M) y en que los benchmarks publicados por el autor muestran una reduccion drastica de las alucinaciones en pausas y silencios frente a Parakeet Ultra, Whisper Large-v3 Turbo y Apple Speech. Es, por tanto, una opcion interesante para dictado y transcripcion local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (token-and-duration transducer) |
| Parametros totales | 627.265.543 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio segmentado por la cabeza VAD integrada) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16, F32 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Parakeet TDT de NVIDIA, un transducer que combina un encoder acustico con un predictor y un joint network que emite simultaneamente el token y su duracion. Esta formulacion evita los problemas de alineamiento de los modelos CTC puros y permite una decodificacion mas estable en audio con ruido. El ajuste fino parte de nvidia/parakeet-tdt-0.6b-v3 y de moondream/parakeet-ultra, segun declara el autor en la model card.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. Lo que si se documenta es el objetivo del ajuste: reducir las inserciones espurias en pausas y silencios (el denominado "pause hallucination") y mejorar el comportamiento con hablantes de fondo. La innovacion tecnica mas destacable es la cabeza de actividad de voz integrada en el propio modelo, que segmenta audio largo de forma automatica y elimina la dependencia de un VAD externo. Los ficheros GGUF Q4_K_M y Q8_0 contienen 703 tensores de pesos identicos bit a bit a los assets de la release 0.52 de OpenRamble; solo cambian los campos de identidad `general.*` de la cabecera GGUF.

## Capacidades

- Transcripcion de voz a texto multilingue en 25 idiomas europeos, con deteccion automatica de idioma.
- Manejo de habla bilingue dentro de una misma grabacion.
- Robustez frente a ruido de fondo y hablantes secundarios durante las pausas.
- Supresion de alucinaciones en silencios y audio no vocal (0,0 palabras por minuto en 2.000 clips de no-habla segun los benchmarks del autor).
- Segmentacion automatica de grabaciones largas mediante la cabeza VAD integrada.
- Formato GGUF compatible con transcribe.cpp, Handy y OpenRamble.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado por voz en escritorio: la aplicacion Handy carga el fichero Q8_0 (740 MB) o Q4_K_M (486 MB) y transcribe en local con deteccion automatica de idioma, sin enviar audio a la nube. Es adecuado por su baja latencia de carga y su tolerancia al ruido de una habitacion normal.
- Notas de reunion con varios participantes: la cabeza VAD integrada segmenta la grabacion y el modelo ignora en gran medida las voces de fondo en las pausas, lo que reduce las inserciones fantasma que otros ASR generan cuando alguien habla mientras el orador principal calla.
- Transcripcion de entrevistas y podcasts en entornos no tratados acusticamente: el ajuste contra ruido a -15 dB y la baja tasa de palabras por minuto en silencio lo hacen util para material grabado con microfonos modestos.
- Subtitulado de contenido multilingue europeo: al cubrir 25 idiomas con deteccion automatica, un mismo pipeline puede procesar videos en polaco, griego o estonio sin cambiar de modelo.
- Aplicaciones moviles de transcripcion offline: el fichero Q4_K_M es el que OpenRamble distribuye en Mac e iPhone, lo que demuestra su viabilidad en hardware movil con el motor `ore` en C y Metal.
- Preprocesado de audio para pipelines de datos: integrado via transcribe.cpp (`transcribe-cli -m modelo.gguf audio.wav`), puede generar transcripciones por lotes en servidores sin GPU dedicada.
- Accesibilidad y subtitulado en directo: su tamano reducido permite ejecucion en CPU y su VAD integrado simplifica la gestion de flujos de audio continuos.

## Benchmarks y rendimiento

Medidos localmente por el autor en Apple Silicon con el fichero Q4_K_M a traves del motor `ore`, sobre 42 suites de prueba y con acceso a red bloqueado. Menos es mejor, salvo en la tasa de no-edicion de Dictation Bench.

| Benchmark | Parakeet Ultra (base) | OpenRamble Voice v3 | FluidVoice Pro | Whisper Large-v3 Turbo | Apple Speech |
|---|---:|---:|---:|---:|---:|
| Pausas tras habla, -15 dB, EN tomas malas | 78,0% | 3,0% | 9,0% | 14,0% | 76,0% |
| Pausas tras habla, -15 dB, RU tomas malas | 93,0% | 4,0% | 9,0% | 25,0% | n/a |
| Pausas antes de habla, -15 dB, EN / RU | 69% / 89% | 2% / 4% | 10% / 7% | 6% / 12% | 93% / n/a |
| Silencio en charla de 4 hablantes, EN / RU (palabras/min) | 53,5 / 67,8 | 1,0 / 2,5 | 30,5 / 48,9 | 33,6 / 27,9 | 22,6 / n/a |
| Audio no vocal grabado, 2.000 clips (palabras/min) | 1,7 | 0,0 | n/a | n/a | n/a |
| Habla de fondo Google SVQ, EN / RU WER | 14,39% / 20,57% | 11,72% / 13,88% | 10,93% / 16,60% | n/a | 27,91% / n/a |
| FLEURS limpio completo, EN / RU WER | 4,86% / 4,84% | no disponible (dato truncado en la model card) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; el fichero Q4_K_M ocupa 486 MB y el Q8_0 740 MB, por lo que cabe holgadamente en cualquier GPU de consumo e incluso en memoria unificada de moviles.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En Apple Silicon se ejecuta con el motor `ore` sobre Metal. Cualquier GPU con mas de 2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en todas las RTX y en GPUs integradas modernas.
- Opciones de despliegue: transcribe.cpp (`transcribe-cli`), Handy (v0.10.0 o superior), OpenRamble en Mac, iPhone, Windows y Linux. No se documenta soporte para vLLM, llama.cpp ni TGI, dado que es un modelo ASR y no un LLM.
- Latencia y throughput: no se publican cifras explicitas de latencia o throughput; los benchmarks se midieron en Apple Silicon con Q4_K_M, pero sin detallar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER FLEURS EN/RU | Licencia | Formato |
|---|---|---|---|---|---|
| OpenRamble Voice v3 | 627 M | 25 europeos | 4,86% / 4,84% (limpio, dato parcial) | CC BY 4.0 | GGUF, safetensors |
| Parakeet Ultra (base) | no disponible | no disponible | 4,86% / 4,84% | no disponible | no disponible |
| Whisper Large-v3 Turbo | no disponible | multilingue amplio | no disponible | no disponible | no disponible |
| Apple Speech | propietario | multilingue | no disponible | propietario | integrado en el sistema |

Frente a Parakeet Ultra, del que deriva, OpenRamble Voice v3 mejora de forma notable la supresion de alucinaciones en pausas (de 78% a 3% en ingles) y el WER con habla de fondo. Frente a Whisper Large-v3 Turbo y Apple Speech, los datos publicados lo situan como mas robusto en ruido y silencios, aunque las cifras de FLEURS limpio no estan completas en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre 25 idiomas europeos; no soporta arabe, chino, japones, coreano ni idiomas africanos o indigenas.
- Los benchmarks publicados los ha medido el propio autor, en Apple Silicon y con su motor `ore`; no hay validacion independiente.
- El dato de WER en FLEURS limpio aparece truncado en la model card, por lo que no se puede confirmar el rendimiento en audio limpio frente a la competencia.
- No se documentan sesgos acusticos especificos, pero al ser un ajuste sobre Parakeet hereda los sesgos del corpus original, no detallado.
- Riesgo de alucinacion reducido pero no nulo: la model card reporta 0,0 palabras por minuto en audio no vocal, pero no se especifica el comportamiento en dominios muy alejados del entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribucion al autor; conviene revisar los terminos del modelo base NVIDIA por si imponen condiciones adicionales.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo ni tool calling; su unico uso es ASR.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad aun no ha validado su calidad de forma independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mikwiseman/openramble-voice-v3-gguf
- Modelo base en safetensors: https://huggingface.co/mikwiseman/openramble-voice-v3
- Codigo, scripts de entrenamiento y benchmarks: https://github.com/mikwiseman/openramble
- Articulo tecnico: https://waiwai.is/ramble/voice-v3
- Aplicacion OpenRamble: https://waiwai.is/ramble
- Handy: https://github.com/cjpais/Handy
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Release de assets de modelos: https://github.com/mikwiseman/openramble/releases/tag/models-08b53237
