# Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX es una cuantización en formato GGUF del modelo de reconocimiento automático del habla (ASR) nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, publicada por el usuario Harsha001. El modelo original, de NVIDIA, combina un codificador de voz con un decodificador de lenguaje Nemotron 3.5 de arquitectura MoE: 30B parámetros totales y aproximadamente 4B activos por token. Está orientado a transcripción de voz a texto multilingüe en 14 idiomas, incluyendo español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, checo, eslovaco, hindi, japonés, coreano y chino.

La relevancia de esta publicación radica en que ofrece pesos cuantizados (8, 6 y 4 bits) para el fork ROCmFPX de llama.cpp, orientado a GPUs AMD y, en particular, al hardware Strix Halo (AMD Ryzen AI Max). El repositorio incluye el codificador de voz en F16 (1,67 GB) y tres variantes del decodificador (34,0 GB en Q8_0, 27,6 GB en Q6_K y 18,7 GB en Q4_0 para Strix Halo), lo que permite ejecutar un modelo ASR de 30B en equipos con memoria unificada o GPUs AMD de gama alta. La licencia del modelo base es OpenMDW 1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de voz + decodificador de lenguaje Nemotron 3.5 MoE (transformer con mezcla de expertos) |
| Parámetros totales | 30B (según el nombre del modelo y la model card) |
| Parámetros activos | ~4B (MoE, A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (ROCmFPX), Q6_K (ROCmFPX, expertos 6 bits y resto 8 bits), Q4_0 (ROCmFP4, expertos 4 bits y resto 8 bits, para Strix Halo); codificador en F16 |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, cs, sk, hi, ja, ko, zh y multilingüe |
| Licencia | OpenMDW 1.1 (modelo base de NVIDIA); runtime ROCmFPX bajo MIT (derivado de llama.cpp) |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla compuesto por dos módulos: un codificador de voz y un decodificador de lenguaje Nemotron 3.5 con arquitectura MoE de 30B parámetros totales y aproximadamente 4B activos. La model card indica que el decodificador conserva la capa de predicción multi-token (multi-token-prediction) en los archivos GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de cuantización descrito por el autor parte de la conversión del decodificador a BF16 con el conversor propio de NVIDIA (NeMo-Speech.cpp, directorio `conversion/`) y posterior cuantización con ROCmFPX usando `LLAMA_ROCMFPX_TENSOR_SCALE=1` y una matriz de importancia. Los embeddings de tokens permanecen en Q8_0 y el codificador es el F16 original de NVIDIA sin modificar. Los archivos del decodificador incluyen tensores de escala por tensor (`.scale`) y requieren ROCmFPX en el commit `367cdf8bf` o posterior. El parche `nemo-speech-cpp-rocmfpx.patch` desactiva la decodificación especulativa (drafter) porque su llamada al código común de llama.cpp difiere en ROCmFPX; la decodificación simple no se ve afectada.

## Capacidades

- Transcripción de voz a texto (ASR) multilingüe en 14 idiomas, con etiquetado de idioma (`-l en`, etc.).
- Generación de texto asociada al decodificador de lenguaje Nemotron 3.5 MoE subyacente.
- Soporte multilingüe amplio: inglés, alemán, francés, español, italiano, portugués, neerlandés, polaco, checo, eslovaco, hindi, japonés, coreano y chino.
- Ejecución mediante NeMo-Speech.cpp (proyecto de NVIDIA) compilado contra el árbol ROCmFPX.
- Predicción multi-token conservada en los archivos GGUF.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa ficheros de audio (por ejemplo `meeting.wav`) mediante el comando `nemo-speech transcribe` de NeMo-Speech.cpp, con soporte de 14 idiomas y decodificación greedy.
- Subtitulado y accesibilidad: generación de transcripciones en español, inglés, francés, alemán y otros idiomas para vídeos y contenidos audiovisuales, aprovechando el codificador de voz F16 y el decodificador MoE de 30B.
- Atención al cliente con voz: integración en pipelines de ASR para convertir llamadas o mensajes de voz en texto antes de pasarlos a un sistema de procesamiento de lenguaje natural.
- Documentación clínica o legal dictada: transcripción de audio en entornos donde se requiere ejecución local sobre hardware AMD (Strix Halo) sin depender de servicios en la nube.
- Investigación en ASR multilingüe: evaluación de cuantizaciones ROCmFPX frente a BF16 usando la métrica WER sobre LibriSpeech y comparación de KLD y coincidencia de token superior.
- Despliegue en equipos con memoria unificada: la variante Q4_0_ROCMFP4_STRIX (18,7 GB) está pensada para Strix Halo, permitiendo ejecutar un modelo de 30B en un equipo de escritorio con GPU integrada AMD.
- Procesamiento por lotes en servidores AMD: uso de Q8_0 (34,0 GB) o Q6_K (27,6 GB) en GPUs AMD con suficiente VRAM para transcripción de alto volumen.

## Benchmarks y rendimiento

La model card proporciona resultados de WER sobre los 73 clips limpios en inglés de LibriSpeech (`hf-internal-testing/librispeech_asr_dummy`), en CPU, decodificación greedy, y métricas de divergencia respecto a BF16 en texto (KLD y coincidencia de token superior):

| Decodificador | WER | KLD vs BF16 | Coincidencia token superior |
|---|---|---|---|
| BF16 (referencia) | 2,09 % | 0 | 100 % |
| stock Q8_0 | 1,91 % | 0,0124 | 95,6 % |
| Expertos IQ4_NL de NVIDIA | 2,17 % | 0,0338 | 92,1 % |
| Q8_0_ROCMFPX | 2,43 % | 0,0175 | 94,4 % |
| Q6_K_ROCMFPX | 2,35 % | 0,0228 | 93,6 % |
| Q4_0_ROCMFP4_STRIX | 2,35 % | 0,0411 | 91,2 % |

El autor señala que, con 73 clips cortos, un error de una palabra mueve el WER aproximadamente 0,07 %, por lo que todos los ficheros transcriben de forma similar a BF16. La muestra de JFK ("ask not what your country can do for you") se reproduce palabra por palabra con Q8_0_ROCMFPX. La velocidad solo se midió en la CPU ARM de un NVIDIA DGX Spark, donde el tipo ROCmFPX de 6 bits es lento por no disponer de kernel ARM; no hay cifras de GPU AMD.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia (según tamaños de fichero publicados):
  - Q8_0_ROCMFPX: 34,0 GB (decodificador) + 1,67 GB (codificador).
  - Q6_K_ROCMFPX: 27,6 GB + 1,67 GB.
  - Q4_0_ROCMFP4_STRIX: 18,7 GB + 1,67 GB.
- GPU recomendadas: el autor orienta la variante Q4_0 a Strix Halo (AMD Ryzen AI Max con memoria unificada). No se especifican modelos concretos de GPU AMD ni NVIDIA en la información disponible.
- Cabe en GPU de consumo: la variante Q4_0 (18,7 GB + 1,67 GB) podría caber en GPUs de consumo con 24 GB de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: NeMo-Speech.cpp de NVIDIA compilado contra el árbol ROCmFPX (con `-DGGML_VULKAN=ON` en el ejemplo de compilación), y llama.cpp en su fork ROCmFPX. El autor remite a AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF para tipos estándar de llama.cpp.
- Latencia y throughput: no disponibles para GPU AMD; solo se menciona que el tipo de 6 bits es lento en CPU ARM del DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (BF16 original) | 30B totales, ~4B activos | No disponible | OpenMDW 1.1 | Hugging Face (nvidia) |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX (esta ficha) | 30B totales, ~4B activos | No disponible | OpenMDW 1.1 | Hugging Face (Harsha001) |
| AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF | 30B totales, ~4B activos | No disponible | OpenMDW 1.1 | Hugging Face (AtomicChat) |

No se dispone de datos de benchmarks comparativos frente a otros modelos ASR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los archivos del decodificador requieren ROCmFPX en el commit `367cdf8bf` o posterior por el uso de tensores de escala por tensor (`.scale`).
- La decodificación especulativa (drafter) está desactivada mediante parche en ROCmFPX; la decodificación simple no se ve afectada.
- El autor solo ha probado la compilación para CPU; no hay validación publicada en GPU AMD.
- El tipo ROCmFPX de 6 bits no tiene kernel ARM y es lento en esa arquitectura.
- Los resultados de WER se basan en 73 clips cortos en inglés; no hay evaluación publicada en el resto de idiomas ni en audio largo.
- El modelo base pertenece a NVIDIA bajo OpenMDW 1.1; los ficheros son versiones cuantizadas (modificadas) de los pesos originales. Es necesario revisar los términos de OpenMDW 1.1 para uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto: no disponible.
- El autor recomienda usar los tipos estándar de llama.cpp (AtomicChat) si se busca máxima calidad, ya que en sus pruebas el Q8_0 estándar fue igual o ligeramente mejor que el ROCmFPX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- NeMo-Speech.cpp de NVIDIA: https://github.com/NVIDIA/NeMo-Speech.cpp
- llama.cpp (base de ROCmFPX): https://github.com/ggml-org/llama.cpp
- GGUF estándar alternativo: https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de evaluación LibriSpeech dummy: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
