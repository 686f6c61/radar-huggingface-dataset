# Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, publicada por el usuario Harsha001. El modelo original combina un codificador de voz con un decodificador de lenguaje Nemotron 3.5 de arquitectura MoE (30B parametros totales, aproximadamente 4B activos), y esta pensado para transcripcion multilingue de audio a texto.

La relevancia de esta publicacion concreta es que ofrece pesos cuantizados especificamente para el fork ROCmFPX de llama.cpp, orientado a hardware AMD (incluida la plataforma Strix Halo). Incluye tres variantes de decodificador (Q8, Q6 retirada y Q4 para Strix Halo) mas un codificador F16 que es obligatorio para todas ellas. La licencia es OpenMDW 1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz + decodificador de lenguaje Nemotron 3.5 MoE |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | Aproximadamente 4B (segun nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX, Q6_K ROCmFPX (retirada), Q4_0 ROCmFP4 Strix; codificador F16 |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, cs, sk, hi, ja, ko, zh, multilingue |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR compuesto por dos piezas: un codificador de voz y un decodificador de lenguaje Nemotron 3.5 con arquitectura Mixture-of-Experts (30B parametros totales, alrededor de 4B activos). Esta publicacion no entrena ningun modelo nuevo: convierte el decodificador a BF16 con el conversor propio de NVIDIA (NeMo-Speech.cpp, directorio `conversion/`) y despues lo cuantiza con ROCmFPX usando `LLAMA_ROCMFPX_TENSOR_SCALE=1` y una importance matrix. Los embeddings de tokens se mantienen en Q8_0 y el codificador es el F16 original de NVIDIA sin modificar. Los archivos conservan la capa de prediccion multi-token (MTP) del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Como innovacion tecnica del formato, los decodificadores incluyen tensores de escala por tensor (`.scale`) y requieren ROCmFPX en el commit `367cdf8bf` o posterior. El parche `nemo-speech-cpp-rocmfpx.patch` desactiva la decodificacion especulativa (drafter) porque su llamada al codigo comun de llama.cpp difiere en ROCmFPX; la decodificacion normal no se ve afectada.

## Capacidades

- Transcripcion de audio a texto (ASR) en 14 idiomas: ingles, aleman, frances, espanol, italiano, portugues, neerlandes, polaco, checo, eslovaco, hindi, japones, coreano y chino, ademas de soporte multilingue.
- Decodificacion de lenguaje autoregresiva con arquitectura MoE de 30B parametros y aproximadamente 4B activos.
- Prediccion multi-token (capa MTP conservada en los archivos GGUF).
- Ejecucion mediante NeMo-Speech.cpp de NVIDIA, compilado contra el arbol ROCmFPX.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones: el modelo procesa archivos de audio completos con `nemo-speech transcribe meeting.wav -m <decoder>.gguf -l <idioma>`, tal como muestra el ejemplo de la model card, y su naturaleza multilingue permite transcribir reuniones con participantes de distintos idiomas.
- Subtitulado y transcripcion de contenido audiovisual: la ventana de 14 idiomas cubre los principales mercados europeos y asiaticos, lo que permite generar subtitulos en el idioma original y traducirlos despues con un modelo de texto.
- Despliegue en hardware AMD con ROCmFPX: las variantes Q8 y Q4 estan pensadas para GPUs AMD, incluida Strix Halo, donde el fork ROCmFPX aporta tipos de peso optimizados que no existen en llama.cpp estandar.
- Ejecucion en equipos con memoria limitada: la variante Q4_0 ROCmFP4 Strix ocupa 18,7 GB y mantiene un WER de 2,35 % en LibriSpeech, lo que la hace viable en estaciones de trabajo con 32 GB de memoria unificada.
- Integracion en pipelines de transcripcion por lotes: NeMo-Speech.cpp permite compilar con Vulkan (`-DGGML_VULKAN=ON`) y procesar audio desde linea de comandos, lo que facilita su inclusion en scripts de procesamiento masivo.
- Evaluacion comparativa de cuantizaciones: los datos de WER, KLD y coincidencia de top-1 frente a BF16 permiten a un equipo decidir que variante usar segun su presupuesto de memoria y su tolerancia a degradacion.

## Benchmarks y rendimiento

Word error rate (WER) sobre los 73 clips limpios en ingles de LibriSpeech (`hf-internal-testing/librispeech_asr_dummy`), en CPU, decodificacion greedy; menor es mejor. KLD y "same top" comparan las predicciones del decodificador con BF16 sobre texto.

| Decodificador | WER | KLD vs BF16 | Same top token |
|---|---|---|---|
| BF16 (referencia) | 2,09 % | 0 | 100 % |
| stock Q8_0 | 1,91 % | 0,0124 | 95,6 % |
| IQ4_NL experts de NVIDIA | 2,17 % | 0,0338 | 92,1 % |
| Q8_0_ROCMFPX | 2,43 % | 0,0175 | 94,4 % |
| Q6_K_ROCMFPX (retirada) | 2,35 % | 0,0228 | 93,6 % |
| Q4_0_ROCMFP4_STRIX | 2,35 % | 0,0411 | 91,2 % |

En 73 clips cortos, una palabra erronea mueve el WER aproximadamente 0,07 %, por lo que todos los archivos transcriben de forma similar a BF16. La muestra de JFK ("ask not what your country can do for you") sale palabra por palabra con Q8_0_ROCMFPX. La velocidad solo se midio en la CPU ARM de un NVIDIA DGX Spark, donde el tipo de 6 bits de ROCmFPX resulta lento por no tener kernel para ARM; no hay cifras de GPU AMD publicadas.

## Requisitos de hardware

- Tamano de los archivos: decodificador Q8_0 ROCmFPX 34,0 GB; decodificador Q4_0 ROCmFP4 Strix 18,7 GB; codificador F16 1,67 GB (obligatorio junto a cualquier decodificador). Tamano total del repositorio: 81,9 GB.
- La VRAM necesaria no esta publicada de forma explicita; como referencia, el archivo Q4 de 18,7 GB mas el codificador de 1,67 GB exige al menos unos 21 GB de memoria para cargar los pesos, y el Q8 de 34 GB exige al menos unos 36 GB.
- GPU objetivo: hardware AMD compatible con ROCmFPX, con mencion explicita a Strix Halo; la model card invita a aportar mediciones de GPU AMD de la comunidad.
- La medicion de velocidad disponible se hizo en la CPU ARM de un DGX Spark.
- Opciones de despliegue: NeMo-Speech.cpp de NVIDIA compilado contra ROCmFPX (probado en commit `d8a1abf`), con soporte opcional de Vulkan. Para tipos estandar de llama.cpp, la model card remite a AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF.
- Latencia y throughput: no disponibles (solo se indica que el tipo de 6 bits de ROCmFPX es lento en ARM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (BF16) | 30B (4B activos) | No disponible | 2,09 % | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF (stock Q8_0) | 30B (4B activos) | No disponible | 1,91 % | OpenMDW 1.1 | Hugging Face |
| Este modelo (Q8_0 ROCmFPX) | 30B (4B activos) | No disponible | 2,43 % | OpenMDW 1.1 | Hugging Face (Harsha001) |
| Este modelo (Q4_0 ROCmFP4 Strix) | 30B (4B activos) | No disponible | 2,35 % | OpenMDW 1.1 | Hugging Face (Harsha001) |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos requieren el fork ROCmFPX de llama.cpp en el commit `367cdf8bf` o posterior; no funcionan con llama.cpp estandar ni con Ollama sin adaptacion.
- El parche de NeMo-Speech.cpp desactiva la decodificacion especulativa; solo se ha probado la compilacion para CPU.
- El WER de las variantes ROCmFPX es ligeramente peor que el de BF16 y que el stock Q8_0 (2,43 % frente a 2,09 % y 1,91 %), aunque la diferencia es pequena en la muestra de 73 clips.
- El tipo de 6 bits de ROCmFPX es lento en CPU ARM por falta de kernel; no hay mediciones publicadas en GPU AMD.
- El archivo Q6_K fue retirado del repositorio por falta de espacio; solo quedan Q8 y Q4.
- La licencia OpenMDW 1.1 es "other": conviene revisar sus terminos antes de uso comercial. Los archivos `LICENSE`, `THIRD_PARTY_NOTICES.md` y `licenses/` se copian sin cambios del repositorio original.
- Los archivos son versiones modificadas (cuantizadas) de los pesos originales de NVIDIA.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o de idioma; la evaluacion se limita a 73 clips en ingles.
- La model card incluye una mencion promocional a otro modelo (DeepSeek-V4.1-Flash-1214 para Strix Halo) ajena a este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF estandar alternativo: https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
