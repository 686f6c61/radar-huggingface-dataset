# debdut/parakeet-tdt-0.6b-v3-coreml-q4

## Resumen

`debdut/parakeet-tdt-0.6b-v3-coreml-q4` es una conversion a formato CoreML optimizada para la Neural Engine (ANE) de Apple del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`. Lo publica el usuario debdut en Hugging Face y su proposito es permitir la inferencia local de transcripcion de audio en hardware Apple Silicon, aprovechando la aceleracion de la ANE y de Metal en lugar de requerir GPU NVIDIA.

El modelo base emplea la arquitectura FastConformer-TDT (Token-and-Duration Transducer) de NVIDIA, con aproximadamente 0,6 mil millones de parametros y una cabeza de decodificacion TDT con duraciones discretas `[0,1,2,3,4]`. Esta version cuantiza el encoder a int4 para ejecutarse en la ANE, mientras que el decoder TDT se mantiene en un binario Metal. El repositorio ocupa 0,4 GB en disco.

Es relevante porque cubre 25 idiomas europeos (incluido el espanol), preserva puntuacion, mayusculas y timestamps, y ofrece un rendimiento de 75,1x RTFx con un WER global del 16,00 % en el benchmark publicado por el autor, lo que lo hace viable para transcripcion en tiempo real en portatiles y equipos de escritorio Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en el encoder (ANE); decoder TDT en binario Metal |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | no disponible |
| Formato de pesos | CoreML (`pre_encode.mlmodelc`, `encoder_ane_0..2.mlmodelc`) y binario Metal (`decoder_metal.bin`) |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v3` es un sistema ASR end-to-end basado en FastConformer, una variante del Conformer con atencion de ventana limitada que reduce el coste computacional en secuencias largas. Sobre el encoder se anade una cabeza TDT (Token-and-Duration Transducer), que predice conjuntamente el token y su duracion entre los valores `[0,1,2,3,4]`, lo que permite emitir varios tokens por paso y acelerar la decodificacion frente a un CTC o un transducer clasico.

Esta conversion concreta no reentrena el modelo: transforma los pesos del checkpoint original a CoreML para ejecutar el encoder en la Neural Engine en int4 y el decoder en Metal. Se preservan las capacidades del original: puntuacion, capitalizacion, marcas de tiempo (`--timestamps`) y evaluacion por lotes o manifiesto (`--manifest`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio procesados ni si hubo etapas de ajuste fino o RLHF en el modelo base.

## Capacidades

- Reconocimiento automatico del habla end-to-end en 25 idiomas europeos, incluido el espanol.
- Salida con puntuacion y mayusculas preservadas.
- Generacion de timestamps por segmento mediante la opcion `--timestamps`.
- Decodificacion TDT con duraciones discretas `[0,1,2,3,4]`, que permite emitir multiples tokens por paso.
- Evaluacion por lotes mediante ficheros de manifiesto (`--manifest`).
- Ejecucion hibrida: encoder en Neural Engine (ANE) y decoder en Metal.
- No soporta tool calling, agentes, vision ni audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion local en Mac con Apple Silicon: al estar compilado para CoreML y ANE, permite transcribir audio sin GPU NVIDIA ni conexion a la nube, con un consumo reducido y una carga de 2,30 s segun el benchmark del autor.
- Subtitulado y generacion de actas de reuniones: la preservacion de puntuacion, mayusculas y timestamps facilita la alineacion de texto con audio en herramientas de postproduccion.
- Procesamiento por lotes de archivos de audio: la opcion `--manifest` permite procesar directorios completos de grabaciones en un pipeline automatizado.
- Transcripcion multilingue en entornos europeos: al cubrir 25 idiomas, es adecuado para organismos o empresas que gestionan contenido en varias lenguas sin desplegar un modelo distinto por idioma.
- Integracion en aplicaciones de escritorio macOS: el formato CoreML se integra de forma nativa con frameworks de Apple, lo que simplifica su inclusion en apps Swift o Python con coremltools.
- Prototipado de asistentes de voz offline: con 75,1x RTFx en el benchmark publicado, el modelo puede alimentar dictado o comandos de voz en tiempo real sin salida a red.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor |
|---|---:|
| Tamano en disco (MB) | 372,9 |
| Tiempo de carga (s) | 2,30 |
| RTFx | 75,1 |
| WER global (%) | 16,00 |
| CER global (%) | 8,44 |

WER / CER por idioma (segun el autor):

| Idioma | WER % | CER % |
|---|---:|---:|
| it | 2,8 | 0,9 |
| de | 6,5 | 2,0 |
| en | 8,3 | 3,6 |
| pt | 17,4 | 8,8 |
| es | 23,9 | 11,1 |
| fr | 34,3 | 22,6 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas contra otros modelos ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el modelo se ejecuta en Neural Engine y Metal, no en VRAM de GPU dedicada. El repositorio ocupa 0,4 GB en disco.
- GPU recomendadas: hardware Apple Silicon con Neural Engine (series M1, M2, M3, M4 y posteriores). No esta pensado para GPU NVIDIA, AMD ni CPU x86.
- Cabe en equipos de consumo: si, en cualquier Mac con chip de la serie M, dado el tamano de 0,6B parametros cuantizados a int4.
- Opciones de despliegue: coremltools para cargar los `.mlmodelc` con `ComputeUnit.ALL`; el decoder se ejecuta en Metal. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos CoreML.
- Latencia y throughput: RTFx de 75,1 y tiempo de carga de 2,30 s segun el autor; no se detallan latencias por token ni por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| debdut/parakeet-tdt-0.6b-v3-coreml-q4 | 0,6B | 25 europeos | CoreML + Metal | no disponible | Version int4 para ANE de Apple |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | 25 europeos | PyTorch (NeMo) | no disponible | Modelo base original, requiere GPU NVIDIA |
| Whisper large-v3 (referencia) | ~1,55B | ~99 | PyTorch / GGUF / CoreML | MIT | Alternativa multilingue mas amplia pero mayor tamano |

La comparativa con Whisper se ofrece como referencia de categoria; no se dispone de numeros de benchmark comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El WER publicado para espanol (23,9 %) y frances (34,3 %) es notablemente alto frente a italiano (2,8 %) o aleman (6,5 %), lo que sugiere un rendimiento desigual entre idiomas.
- La cuantizacion int4 del encoder puede degradar la precision respecto al modelo base en PyTorch; no se ofrecen comparativas directas con el original.
- La licencia no esta indicada en la informacion disponible, por lo que el uso comercial debe verificarse contra la licencia del modelo base `nvidia/parakeet-tdt-0.6b-v3`.
- El modelo esta restringido a hardware Apple Silicon con Neural Engine; no es portable a GPU NVIDIA ni a CPU x86 sin reconversion.
- Es un modelo exclusivamente ASR: no realiza traduccion, diarizacion de hablantes ni generacion de texto.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion en audio ruidoso o con acentos marcados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento reportado.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/parakeet-tdt-0.6b-v3-coreml-q4
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- coremltools: https://github.com/apple/coremltools
