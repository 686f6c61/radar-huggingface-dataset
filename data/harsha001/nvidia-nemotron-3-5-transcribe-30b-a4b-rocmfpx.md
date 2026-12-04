# Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX

## Resumen

NVIDIA Nemotron 3.5 Transcribe 30B-A4B ROCmFPX es una cuantizacion GGUF del modelo de reconocimiento automatico del habla (ASR) nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, publicada por el usuario Harsha001. El modelo original combina un codificador de voz con un decodificador de lenguaje Nemotron 3.5 de arquitectura MoE (Mixture of Experts) de 30B parametros totales y aproximadamente 4B activos. Esta version concreta redistribuye los pesos en formatos de cuantizacion orientados a GPUs AMD mediante el fork ROCmFPX de llama.cpp.

El interes de esta ficha radica en que ofrece alternativas de cuantizacion (Q8_0, Q6_K y Q4_0 con expertos en FP4) que reducen el peso del decodificador desde 34,0 GB hasta 18,7 GB, manteniendo una calidad de transcripcion practicamente identica al BF16 de referencia segun las mediciones del autor. Esta pensado para entornos con GPUs AMD (incluida la APU Strix Halo) y para despliegues locales de transcripcion multilingue.

El modelo cubre 14 idiomas (entre ellos espanol, ingles, aleman, frances, italiano, portugues, neerlandes, polaco, checo, eslovaco, hindi, japones, coreano y chino) y se ejecuta mediante NVIDIA NeMo-Speech.cpp compilado contra el arbol ROCmFPX. La licencia del modelo original es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz + decodificador de lenguaje Nemotron 3.5 MoE (transformer disperso) |
| Parametros totales | 30B (modelo base); el repo safetensors reporta 783.857.231 parametros en el checkpoint publicado |
| Parametros activos | Aproximadamente 4B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8 bits), Q6_K ROCmFPX (expertos 6 bits, resto 8 bits), Q4_0 ROCMFP4_STRIX (expertos 4 bits, resto 8 bits); codificador en F16 |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, cs, sk, hi, ja, ko, zh, multilingual |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (decodificador + codificador separados) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR compuesto por dos modulos: un codificador de voz que procesa la senal de audio y un decodificador de lenguaje Nemotron 3.5 con arquitectura MoE de 30B parametros totales y unos 4B activos por token. El decodificador incorpora una capa de prediccion multi-token (multi-token prediction) que se conserva en los ficheros GGUF publicados. La parte de voz se distribuye como codificador F16 independiente (1,67 GB) y es obligatoria para cualquier decodificador.

El proceso de cuantizacion descrito por el autor parte de la conversion a BF16 con el conversor propio de NVIDIA incluido en NeMo-Speech.cpp, seguida de la cuantizacion con ROCmFPX usando `LLAMA_ROCMFPX_TENSOR_SCALE=1` y una importance matrix. Los embeddings de tokens se mantienen en Q8_0 y los ficheros del decodificador incluyen tensores de escala por tensor (`.scale`), lo que exige ROCmFPX en el commit `367cdf8bf` o posterior. No se detallan en la informacion disponible los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Transcripcion de voz a texto (ASR) en 14 idiomas, incluido espanol.
- Procesamiento de audio multilingue con un unico modelo y seleccion de idioma mediante el parametro `-l`.
- Generacion de transcripciones palabra por palabra en muestras de referencia (el autor cita el ejemplo JFK reproducido literalmente con Q8_0 ROCmFPX).
- Decodificacion greedy y decodificacion especulativa (esta ultima desactivada en el parche de ROCmFPX por incompatibilidad con el codigo comun de llama.cpp).
- Prediccion multi-token en el decodificador (capa conservada en los ficheros).
- Ejecucion en CPU y en GPUs AMD mediante ROCmFPX; el autor solo ha probado compilaciones de CPU.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision o audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar ficheros de audio completos (`meeting.wav`) y generar la transcripcion con el binario `nemo-speech transcribe`, adecuado para generar actas automaticas en entornos corporativos.
- Subtitulado multilingue: al soportar 14 idiomas con un solo modelo, permite generar subtitulos para contenido en espanol, ingles, aleman o japones sin cambiar de pipeline.
- Despliegue local en estaciones AMD: la cuantizacion Q4_0 ROCMFP4_STRIX (18,7 GB) esta pensada para APUs Strix Halo, lo que permite transcripcion local sin GPU NVIDIA.
- Investigacion en ASR comparativo: los distintos niveles de cuantizacion (Q8_0, Q6_K, Q4_0) permiten estudiar el impacto de la cuantizacion en WER y en divergencia KL frente a BF16.
- Procesamiento por lotes en CPU: el autor midio velocidad solo en la CPU ARM de un DGX Spark, por lo que es viable para transcripcion por lotes en servidores sin GPU dedicada.
- Archivado y busqueda de audio: transcripcion de grabaciones historicas o archivos de audio para indexacion y busqueda textual, aprovechando el soporte multilingue.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para ROCmFPX y NeMo-Speech.cpp frente a llama.cpp estandar (comparando con los GGUF de AtomicChat).

## Benchmarks y rendimiento

El autor publica WER sobre 73 clips limpios en ingles de LibriSpeech (`hf-internal-testing/librispeech_asr_dummy`), en CPU, decodificacion greedy, junto con KLD y coincidencia de top-1 frente a BF16 en texto.

| Decodificador | WER | KLD vs BF16 | Mismo token top-1 |
|---|---|---|---|
| BF16 (referencia) | 2,09 % | 0 | 100 % |
| Q8_0 estandar | 1,91 % | 0,0124 | 95,6 % |
| Expertos IQ4_NL de NVIDIA | 2,17 % | 0,0338 | 92,1 % |
| Q8_0_ROCMFPX | 2,43 % | 0,0175 | 94,4 % |
| Q6_K_ROCMFPX | 2,35 % | 0,0228 | 93,6 % |
| Q4_0_ROCMFP4_STRIX | 2,35 % | 0,0411 | 91,2 % |

El autor senala que en 73 clips cortos un error de una palabra mueve el WER en torno a 0,07 %, por lo que todos los ficheros transcriben de forma comparable al BF16. No se publican datos de latencia o throughput en GPU AMD; la velocidad solo se midio en la CPU ARM de un DGX Spark, donde el tipo de 6 bits de ROCmFPX resulta lento por falta de kernel para ARM.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: decodificador Q8_0 ROCmFPX 34,0 GB; Q6_K ROCmFPX 27,6 GB; Q4_0 ROCMFP4_STRIX 18,7 GB; mas codificador F16 de 1,67 GB en todos los casos.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo probo CPU (ARM de DGX Spark). Los formatos estan orientados a GPUs AMD con ROCm y a APUs Strix Halo.
- Cabe en GPU de consumo: el fichero Q4_0 (18,7 GB) podria ajustarse en GPUs con 24 GB de VRAM, pero no hay confirmacion del autor.
- Opciones de despliegue: NVIDIA NeMo-Speech.cpp compilado contra ROCmFPX (commit `367cdf8bf` o posterior), con soporte Vulkan opcional (`-DGGML_VULKAN=ON`). Para llama.cpp estandar existen los GGUF de AtomicChat.
- Latencia y throughput: no disponibles; solo se menciona que el tipo de 6 bits ROCmFPX es lento en CPU ARM por ausencia de kernel especifico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech dummy) | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron 3.5 Transcribe 30B-A4B ROCmFPX (esta ficha) | 30B totales / ~4B activos | no disponible | 2,35-2,43 % (Q6_K/Q8_0) | OpenMDW 1.1 | GGUF ROCmFPX |
| Nemotron 3.5 Transcribe 30B-A4B GGUF (AtomicChat) | 30B totales / ~4B activos | no disponible | 1,91 % (Q8_0 estandar) | OpenMDW 1.1 | GGUF llama.cpp |
| Nemotron 3.5 Transcribe 30B-A4B (BF16 original, NVIDIA) | 30B totales / ~4B activos | no disponible | 2,09 % (referencia) | OpenMDW 1.1 | safetensors/BF16 |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros requieren ROCmFPX en el commit `367cdf8bf` o posterior; no funcionan con llama.cpp estandar.
- El parche incluido desactiva la decodificacion especulativa (drafter) por incompatibilidad con el codigo comun de llama.cpp en ROCmFPX; la decodificacion simple no se ve afectada.
- Solo se ha probado la compilacion de CPU; no hay validacion publicada en GPU AMD ni cifras de rendimiento en GPU.
- El tipo de 6 bits ROCmFPX es lento en CPU ARM por falta de kernel especifico.
- Los resultados de WER se basan en 73 clips cortos de LibriSpeech, una muestra pequena con alta varianza (un error de palabra equivale a ~0,07 % de WER).
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto en la informacion disponible.
- La licencia OpenMDW 1.1 es la del modelo original; los ficheros son versiones cuantizadas (modificadas) y deben respetar los terminos de dicha licencia para uso comercial.
- El checkpoint safetensors reporta 783.857.231 parametros, muy inferior a los 30B del modelo base; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- GGUF estandar de AtomicChat: https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- NVIDIA NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
