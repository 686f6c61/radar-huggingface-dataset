# ideaplexa/cohere-transcribe-2.0-coreml-voicetypr

## Resumen

`ideaplexa/cohere-transcribe-2.0-coreml-voicetypr` es una cuantizacion a 8 bits en formato Core ML (`q8`, receta `XFold`) del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0, de 2B de parametros y desarrollado originalmente por Cohere Labs. Lo publica IdeaPlexa (Voicetypr) como parte de su coleccion de modelos ASR optimizados, partiendo de la conversion Core ML de FluidInference, y esta pensado para ejecutarse en Apple Silicon a traves de FluidAudio.

El problema que resuelve es concreto: la cuantizacion INT8 ingenua del encoder Conformer de 2B degrada la transcripcion porque las activaciones de las capas FFN, de alto rango dinamico, desbordan los rangos intermedios de FP16/INT8; a la vez, mantener demasiados pesos en FP16 supera el limite de unos 2 GiB que Core ML exige para colocar el encoder en el Neural Engine (ANE) y lo empuja entero a CPU. Esta build aplica cuantizacion con proteccion de plegado para dejar los pesos del encoder en 1,99 GB, dentro del limite del ANE, y protege las proyecciones propensas al desbordamiento.

El resultado es un paquete de 2,26 GB (un 48 % menos que los 4,34 GB en FP16) que mantiene exactamente el mismo WER que el modelo FP16 de referencia en una evaluacion held-out de 120 clips FLEURS en 8 idiomas, pero reduce la latencia total p50 de 719,5 ms a 373,4 ms y la memoria residente del host de 4,50 GB a 0,46 GB. Es relevante ahora porque permite ASR multilingue de alta calidad en portatiles Apple sin GPU dedicada y con un consumo de memoria reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder autorregresivo con cache KV externa (base: Cohere Transcribe 2.0) |
| Parametros totales | 2B (modelo base); pesos cuantizados a 8 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`q8`, receta `XFold`), decoder `v5Int8` |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), 22 archivos de runtime en `q8/` |

Otros datos del paquete: tamano total de 2.262.420.058 bytes (2,26 GB); encoder `cohere_encoder_v3.mlmodelc` con 1.987.398.272 B de pesos, decoder `cohere_decoder_cache_external_v5_int8.mlmodelc` con 151.537.728 B, `cohere_cross_kv.mlmodelc` con 33.560.192 B y `cohere_alignment_head.mlmodelc` con 84.969.024 B. Libreria: `coreml`. Pipeline: `automatic-speech-recognition`.

## Arquitectura y entrenamiento

El modelo base, CohereLabs/cohere-transcribe-2.0, es un sistema ASR de 2B de parametros con un encoder Conformer y un decoder autorregresivo con cache KV externa. En esta build Core ML, el runtime se divide en cuatro submodelos: encoder, decoder con cache KV externa (`v5Int8`), cross-KV y cabecera de alineacion para timestamps de palabra. El decoder autorregresivo se ejecuta con cache externa, lo que permite mantener el modelo fuera de un grafo unico y separar la inferencia del encoder (paralelizable en ANE) de la decodificacion paso a paso (en CPU).

La innovacion tecnica clave de esta conversion no esta en el entrenamiento sino en la cuantizacion: se aplica `XFold`, una cuantizacion con plegado que protege las proyecciones del encoder donde las activaciones FFN de alto rango dinamico desbordarian FP16/INT8, y se ajusta el reparto de computo a `.cpuAndNeuralEngine` para el encoder y `.cpuOnly` para el decoder. El autor advierte explicitamente de que usar `.cpuAndGPU` o `.all` en Core ML empeora tanto latencia (4-7 s por clip) como precision en sus experimentos con Metal en M4 Pro. No se dispone de datos sobre el numero de tokens, composicion del dataset o tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion verbatim en modo conocido de idioma, con timestamps desactivados en el benchmark reportado.
- Timestamps de palabra opcionales mediante la cabecera de alineacion (`cohere_alignment_head.mlmodelc`) y `alignment_tokenizer.json`.
- Decodificacion autorregresiva con cache KV externa (`v5Int8`) para reducir el coste por paso.
- Ejecucion en Apple Silicon aprovechando el Neural Engine para el encoder y CPU para el decoder.
- Integracion con FluidAudio 0.18.8+ mediante `CoherePipeline.loadModels` y con la aplicacion Voicetypr.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en portatil Apple: con 373,4 ms de p50 por clip y 0,46 GB de RSS, el modelo permite transcripcion casi en tiempo real en un M4 Pro sin GPU dedicada, usando el encoder en Neural Engine.
- Subtitulado y transcripcion de contenido en 14 idiomas: la cobertura de arabe, japones, coreano, vietnamita y las principales lenguas europeas permite un unico modelo para catalogos multilinguales, con WER reportado entre 1,67 % (espanol) y 14,33 % (arabe) en FLEURS held-out.
- Generacion de transcripciones con marcas de tiempo por palabra: la cabecera de alineacion y su tokenizer permiten alinear texto y audio para edicion, busqueda o sincronizacion de subtitulos.
- Aplicaciones de dictado y entrada de voz en macOS: el paquete de 2,26 GB y la carga con cache caliente de 0,63 s encajan en flujos de escritorio, y la API de FluidAudio esta orientada a apps Swift.
- Procesado por lotes de archivos de audio en un Mac de desarrollo: el bajo RSS (0,46 GB) y la latencia de ~0,37 s p50 por clip permiten procesar volumenes moderados sin servidor GPU.
- Prototipado local de pipelines ASR antes de llevarlos a produccion: al mantener el mismo WER que la referencia FP16 (5,11 % en 7 idiomas, 1,97 % CER en japones), sirve para validar productos y conjuntos de datos sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

Evaluacion held-out sobre 120 clips FLEURS (15 por idioma en en, es, de, pl, ar, vi, ja y ko), en Apple M4 Pro (48 GB), macOS 27.2.1 y FluidAudio 0.18.8, con idioma conocido, modo verbatim y timestamps desactivados:

| Modelo y unidades (`Enc / Dec`) | Tamano | WER 7 idiomas | CER JA | Texto exacto vs FP16 | Enc media | Dec media | p50 / p95 total | RSS host |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2B FP16 (`CPU / CPU`, ref. FluidInference) | 4,34 GB | 5,11 % | 1,97 % | 120 / 120 | 515,6 ms | 210,5 ms | 719,5 / 861,8 ms | 4,50 GB |
| 2B `q8` XFold (`NE / CPU`, recomendado) | 2,26 GB | 5,11 % | 1,97 % | 118 / 120 | 179,7 ms | 203,1 ms | 373,4 / 496,7 ms | 0,46 GB |
| 2B `q8` XFold (`NE / NE`) | 2,26 GB | 5,11 % | 1,97 % | 118 / 120 | 180,4 ms | 344,9 ms | 499,2 / 738,2 ms | 0,23 GB |
| Nano Q8 (`NE / NE`, base 450M) | 0,51 GB | 6,44 % | 2,76 % | 88 / 120 | 48,8 ms | 174,4 ms | 212,5 / 344,5 ms | 0,29 GB |

WER por idioma (japones en CER), 15 clips held-out por idioma:

| Idioma | 2B FP16 (`CPU / CPU`) | 2B `q8` XFold (`NE / CPU`) | Nano Q8 (`NE / NE`) | Diferencia 2B q8 vs Nano Q8 |
|---|---:|---:|---:|---:|
| en | 3,77 % | 3,77 % | 5,35 % | -1,57 pp |
| es | 1,67 % | 1,67 % | 2,51 % | -0,84 pp |
| de | 1,93 % | 1,93 % | 2,21 % | -0,28 pp |
| pl | 3,07 % | 3,07 % | 5,75 % | -2,68 pp |
| ar | 14,02 % | 14,33 % | 15,85 % | -1,52 pp |
| vi | 4,33 % | 4,09 % | 6,01 % | -1,92 pp |
| ja (CER) | 1,97 % | 1,97 % | 2,76 % | -0,79 pp |
| ko | 8,74 % | 8,74 % | 9,22 % | -0,49 pp |

## Requisitos de hardware

- Memoria: el paquete pesa 2,26 GB en disco; el RSS medido en inferencia es de 0,46 GB con encoder en Neural Engine y decoder en CPU, y de 0,23 GB con ambos en Neural Engine.
- Hardware recomendado: Apple Silicon. Las mediciones publicadas son en un Apple M4 Pro con 48 GB de RAM y macOS 27.2.1. No se han medido rendimiento ni memoria en Macs de 8 GB o 16 GB ni en versiones antiguas de macOS.
- Neural Engine: el encoder (1,99 GB de pesos) cabe en el limite de ~2 GiB del ANE; superarlo forzaria el encoder a CPU.
- GPU: no aplica en esta build; el autor desaconseja `.cpuAndGPU` y `.all` en Core ML por inestabilidad de Metal, mayor latencia (4-7 s por clip) y peor precision.
- Despliegue: FluidAudio 0.18.8+ (llamada `CoherePipeline.loadModels` con `decoderVariant: .v5Int8`, `encoderComputeUnits: .cpuAndNeuralEngine`, `decoderComputeUnits: .cpuOnly`) y la aplicacion Voicetypr. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: 373,4 ms p50 y 496,7 ms p95 por clip con la configuracion recomendada (encoder 179,7 ms de media, decoder 203,1 ms de media).
- Carga: 0,63 s con cache caliente tras la primera compilacion del plan ANE; la primera ejecucion en frio tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER 7 idiomas | CER JA | Licencia | Formato / disponibilidad |
|---|---|---:|---:|---:|---|---|
| Esta build 2B `q8` XFold | 2B cuantizado a 8 bits | No disponible | 5,11 % | 1,97 % | Apache-2.0 | Core ML, 2,26 GB |
| Cohere Transcribe 2.0 FP16 (FluidInference) | 2B | No disponible | 5,11 % | 1,97 % | Apache-2.0 | Core ML, 4,34 GB |
| Cohere Transcribe 2.0 original (Cohere Labs) | 2B | No disponible | No disponible | No disponible | Apache-2.0 | Pesos originales, disponibilidad en Hugging Face |
| Nano Q8 (base 450M) | 450M cuantizado a 8 bits | No disponible | 6,44 % | 2,76 % | No disponible en la informacion proporcionada | Core ML, 0,51 GB |

## Limitaciones y advertencias

- No usar `.cpuAndGPU` ni `.all` en Core ML: en los experimentos del autor con M4 Pro empeora la precision y aumenta la latencia a 4-7 s por clip.
- El decoder por defecto de FluidAudio en `.transcribe2` es `.v5` (FP16); hay que pasar explicitamente `decoderVariant: .v5Int8` al cargar `q8/` para no usar el decoder equivocado.
- Las mediciones se limitaron a un unico M4 Pro de 48 GB, macOS 27.2.1 y 120 clips FLEURS de 8 de los 14 idiomas; no hay datos para los 6 idiomas restantes ni para Macs de 8/16 GB.
- El rendimiento en arabe es claramente inferior al del resto (14,33 % de WER frente a 1,67 % en espanol), lo que supone un riesgo en produccion para ese idioma.
- Ligeras diferencias frente a FP16: solo 118 de 120 transcripciones coinciden literalmente con el resultado FP16; el WER agregado coincide salvo en arabe (14,33 % vs 14,02 %) y vietnamita (4,09 % vs 4,33 %).
- La primera ejecucion en frio compila el plan del ANE y tarda mas que la carga en cache caliente (0,63 s).
- No se documenta la longitud de contexto ni el comportamiento en audios largos; se recomienda segmentar.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card proporcionada.
- Licencia Apache-2.0 con atribuciones a Cohere Labs y FluidInference que deben conservarse en copias y redistribuciones.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/ideaplexa/cohere-transcribe-2.0-coreml-voicetypr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion Core ML de referencia: https://huggingface.co/FluidInference/cohere-transcribe-2.0-coreml
- Coleccion Voicetypr Optimized ASR Models: https://huggingface.co/collections/ideaplexa/voicetypr-optimized-asr-models-6b36e867852378cf860418fd
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Voicetypr: https://github.com/ideaplexa/voicetypr
- Sitio del autor: https://voicetypr.com
