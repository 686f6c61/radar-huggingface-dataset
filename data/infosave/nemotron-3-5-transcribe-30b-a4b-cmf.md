# infosave/Nemotron-3.5-Transcribe-30B-A4B-cmf

## Resumen

Nemotron 3.5 Transcribe 30B-A4B es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA, publicado originalmente como `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B`. Combina un codificador ASR de tipo transformer y un codificador de hablantes Sortformer con un modelo de lenguaje híbrido Mamba-2 / atención / MoE, lo que le permite transcribir audio, detectar múltiples hablantes y generar marcas de tiempo a nivel de palabra.

La ficha que nos ocupa, `infosave/Nemotron-3.5-Transcribe-30B-A4B-cmf`, es una versión cuantizada y empaquetada en el formato CMF del proyecto `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de aprendizaje automático. Se ofrecen dos variantes: una de 19,86 GB (expertos enrutados en 4 bits GPTQ, resto del decodificador en 8 bits) pensada para GPU de 24 GB, y otra de 34,59 GB (decodificador en 8 bits) para mayor fidelidad.

Su relevancia actual radica en que demuestra que un modelo ASR de 34 B parámetros totales con 4,3 B activos puede ejecutarse en una GPU de consumo (RTX 3090) con factores de tiempo real del orden de 0,06-0,10, manteniendo un WER de 1,44 % en LibriSpeech test-clean con la variante q4tp, frente al 1,09 % que NVIDIA reporta para el modelo bf16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador ASR transformer + codificador de hablantes Sortformer + LM Mamba-2 / atencion / MoE |
| Parametros totales | 34 B (30 B en el nombre del repositorio) |
| Parametros activos | 4,3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp (expertos enrutados 4 bits GPTQ, resto del decodificador q8_2f, torres de audio bf16) y q8_2f (decodificador 8 bits, torres de audio bf16) |
| Idiomas soportados | 40 idiomas segun la model card; etiquetados explicitamente: multilingue, en, ru, zh |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | CMF (ficheros unicos para el motor cortiq) |
| Tamano del repositorio | 108,7 GB |
| Libreria | cortiq |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida poco habitual en ASR. La parte de entrada consta de dos torres de audio: un codificador ASR de tipo transformer y un codificador de hablantes Sortformer, que produce actividades de hablante (diarizacion). Ambas alimentan un modelo de lenguaje que combina capas Mamba-2 (atención lineal con estado recurrente), capas de atención clásica y capas MoE con 128 expertos enrutados por capa. El modelo incluye además capas de predicción multi-token y una cabeza de marcas de tiempo de palabra con su vocabulario de alineamiento.

La variante q4tp cuantiza los expertos enrutados con GPTQ calibrado sobre las entradas de experto de 11 000 tokens (73 grabaciones y sus transcripciones); 79 de los 2 944 expertos que reciben menos de 32 filas de calibración conservan cuantizacion round-to-nearest. El resto del decodificador usa q8_2f y las torres de audio permanecen en bf16. La model card reporta paridad con la implementación de referencia en Transformers: error relativo de la salida del codificador ASR entre 5e-7 y 7e-6, actividades de hablante identicas, ids de tokens de prompt identicos y concordancia del argmax del siguiente token del 96-100 %. La cabeza de marcas de tiempo concuerda con Transformers en el 99,8-100 % de las tramas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto (ASR) en 40 idiomas, con etiquetas explicitas para ingles, ruso y chino.
- Diarizacion de hablantes mediante el codificador Sortformer integrado (la model card muestra ejemplos con 4 hablantes).
- Marcas de tiempo a nivel de palabra (`--timestamps`), con alineamiento verificado frente a Transformers.
- Modos de transcripcion: transcripcion literal (instruccion por defecto) y transcripcion escrita limpia.
- Procesamiento por lotes: varios ficheros en una sola llamada comparten una carga del modelo.
- Entrada de audio WAV (PCM de 8/16/24/32 bits o float, cualquier frecuencia de muestreo, mono o estereo).
- Decodificacion especulativa en la variante q4tp.
- Inferencia en GPU via Vulkan/DX12/Metal (wgpu) o en CPU.
- No se mencionan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones multiparticipante: el codificador Sortformer permite separar hablantes y las marcas de tiempo por palabra facilitan la generacion de actas con atribucion de intervenciones; en una grabacion de 97,6 s con 4 hablantes el modelo q4tp tarda 6,87 s en una RTX 3090.
- Subtitulado y transcripcion de contenido audiovisual: las marcas de tiempo por palabra permiten generar subtitulos SRT sincronizados sin un alineador externo.
- Analisis de llamadas de atencion al cliente: la transcripcion literal con diarizacion permite auditar conversaciones y alimentar sistemas de calidad o cumplimiento.
- Pipelines de datos para entrenamiento de modelos de voz: la transcripcion por lotes con una sola carga del modelo y el soporte de cualquier frecuencia de muestreo simplifican el procesado masivo de corpus de audio.
- Despliegue en equipos sin Python: al ejecutarse con `cortiq` (binario Rust), el modelo puede integrarse en entornos de produccion donde no se permite un stack de Python ni frameworks de ML.
- Procesado en portatiles Apple Silicon: en un Mac mini M4 con 24 GB, la variante q4tp transcribe una grabacion de 29,4 s en 25,2 s (RTF 0,86), lo que permite uso interactivo en local.
- Servicios multilingues de transcripcion (ingles, ruso, chino): el modelo cubre los tres idiomas etiquetados explicitamente y 40 en total, adecuado para plataformas con usuarios en esos mercados.

## Benchmarks y rendimiento

Resultados de calidad (WER):

| Conjunto | Variante | WER |
|---|---|---|
| LibriSpeech test-clean (2620 grabaciones, 52 576 palabras, normalizador del leaderboard) | q4tp | 1,44 % |
| LibriSpeech test-clean (referencia NVIDIA, bf16) | bf16 | 1,09 % |
| librispeech_asr_dummy (73 grabaciones, 1150 palabras, normalizador Whisper del Open ASR Leaderboard) | q8_2f | 1,71 % |
| librispeech_asr_dummy (mismo conjunto y normalizador) | q4tp | 1,88 % |
| librispeech_asr_dummy (prompt por defecto, greedy, minusculas y sin puntuacion) | q4tp | 2,26 % |
| librispeech_asr_dummy (mismo criterio) | q8_2f | 2,09 % |

Rendimiento de inferencia (`cortiq transcribe --stats`, una grabacion cada vez):

| Hardware | Fichero | Grabacion | Total | Codificador de audio | Prompt | Decodificacion |
|---|---|---|---:|---:|---:|---:|
| RTX 3090 (24 GB), Vulkan | q4tp | 9,3 s, 34 tokens | 0,96 s (RTF 0,104) | 0,37 s | 167 tokens, 0,41 s | 184 tok/s |
| RTX 3090 (24 GB), Vulkan | q4tp | 29,4 s, 87 tokens | 1,82 s (RTF 0,062) | 0,51 s | 419 tokens, 0,83 s | 182 tok/s |
| RTX 3090 (24 GB), Vulkan | q4tp | 97,6 s, 4 hablantes, 432 tokens | 6,87 s (RTF 0,070) | 1,94 s | 1271 tokens, 2,35 s | 168 tok/s |
| RTX 3090 (24 GB), Vulkan | q8_2f | 29,4 s, 87 tokens | 5,62 s (RTF 0,191) | 0,54 s | 419 tokens, 3,04 s | 43 tok/s |
| RTX 3090 (24 GB), Vulkan | q8_2f | 97,6 s, 4 hablantes, 394 tokens | 24,1 s (RTF 0,247) | 1,99 s | 1271 tokens, 11,2 s | 36 tok/s |
| Mac mini M4 (24 GB), Metal | q4tp | 29,4 s, 87 tokens | 25,2 s (RTF 0,86) | 1,2 s | 419 tokens, 14,1 s | 8,9 tok/s |
| CPU AMD EPYC 7H12 (31 nucleos) | q8_2f | 29,4 s | 24,5 s (RTF 0,83) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 19,86 GB para la variante q4tp (recomendada para GPU de 24 GB); 34,59 GB para la variante q8_2f (GPU de 40 GB o mas, o CPU).
- GPU recomendadas segun los datos disponibles: RTX 3090 (24 GB) con Vulkan para q4tp; para q8_2f en 24 GB el modelo mantiene en la tarjeta los expertos mas usados (75 de 128 en una 3090) y calcula el resto en CPU desde el fichero mapeado en memoria, con reubicacion dinamica de expertos populares. La variable `CMF_NEMO_EXPERT_GB=<GB>` fija el presupuesto de expertos en la tarjeta.
- En consumer GPU: si cabe en tarjetas de 24 GB con la variante q4tp; la q8_2f solo con descarga parcial de expertos a CPU/RAM.
- Opciones de despliegue: motor `cortiq` (Rust, sin Python ni frameworks de ML) con backends Vulkan, DX12 y Metal (wgpu), o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,062-0,104 y 168-184 tok/s de decodificacion en RTX 3090 con q4tp; RTF 0,191-0,247 y 36-43 tok/s con q8_2f; RTF 0,86 en Mac mini M4 y RTF 0,83 en CPU EPYC 7H12 con q8_2f.
- En GPU discreta el decodificador se ejecuta como marco residente (token completo en una pasada de kernels fusionados) y el prompt se prellena a 64 posiciones por pasada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos ASR alternativos en la informacion proporcionada, por lo que la comparativa numerica no esta disponible. A nivel de arquitectura y empaquetado, la unica referencia directa es el modelo base:

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infosave/Nemotron-3.5-Transcribe-30B-A4B-cmf (q4tp) | 34 B totales, 4,3 B activos | no disponible | 1,44 % | openmdw-1.1 | Hugging Face, formato CMF |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (bf16) | 34 B totales, 4,3 B activos | no disponible | 1,09 % (reportado por NVIDIA) | openmdw-1.1 | Hugging Face, pesos bf16 |
| Otros modelos ASR de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion q4tp introduce una perdida medible de calidad: 1,44 % frente a 1,09 % de WER en LibriSpeech test-clean respecto al bf16 de NVIDIA.
- La calibracion GPTQ de los expertos se hizo con solo 11 000 tokens (73 grabaciones); 79 de 2 944 expertos usan cuantizacion round-to-nearest por falta de filas de calibracion, lo que puede afectar a dominios poco representados.
- Los datos de benchmarks publicados se limitan a ingles (LibriSpeech y librispeech_asr_dummy); no hay cifras de WER para ruso, chino ni el resto de los 40 idiomas.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento con audio ruidoso o acentos no ingleses.
- La licencia openmdw-1.1 (etiquetada como "other" en Hugging Face) debe revisarse antes de uso comercial; no se detallan restricciones en la informacion disponible.
- El modelo solo es ejecutable con el motor `cortiq` (version 0.8.47 o posterior) y el formato CMF; no hay pesos en safetensors ni GGUF para otros motores.
- En la variante q8_2f sobre GPU de 24 GB, parte de los expertos se calcula en CPU leyendo del fichero mapeado, lo que degrada el rendimiento (RTF 0,191-0,247 frente a 0,062-0,104 de q4tp) y depende del ancho de banda de disco y RAM.
- La longitud de contexto no esta documentada; los ejemplos de la model card llegan a prompts de 1271 tokens para grabaciones de 97,6 s, pero no se especifica el maximo.
- La primera grabacion de un proceso en macOS paga una configuracion inicial de GPU no recurrente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Nemotron-3.5-Transcribe-30B-A4B-cmf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Proyecto CMF: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Perfil del autor: https://huggingface.co/infosave
