# JoaoZaokk/Cohere-Transcribe-2.0-INT8-INT4-NVFP4-Cassandra

## Resumen

Cohere-Transcribe-2.0-INT8-INT4-NVFP4-Cassandra es un conjunto de checkpoints cuantizados del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0, de 2.15B parametros, publicado por el usuario JoaoZaokk. El objetivo es reducir el peso del modelo de 4.3 GB en BF16 a aproximadamente 1.28 GB en INT4/NVFP4 sin degradar de forma apreciable la calidad de transcripcion, manteniendo una cota estricta de 4 bits minimos (sin pesos por debajo de INT4).

La cuantizacion aplica INT8 por fila a `embed_tokens` y `proj_out`, y reparte 664 modulos lineales y convoluciones 1x1 del Conformer y del decoder entre INT8, INT4 (grupo de 32) y NVFP4 (formato E2M1, grupo de 16), con rotacion Hadamard por bloques de 128. Las convoluciones del frontend acustico y del Conformer, junto con las normalizaciones, permanecen en BF16. El autor incluye ademas un loader autonomo de dequantizacion en tiempo de ejecucion (`cohere_2b_loader.py`) y un informe completo de benchmarks con evaluacion limpia y ruidosa.

Es relevante porque demuestra una via practica para desplegar un modelo ASR de 2B parametros en GPUs de consumo (probado en una RTX 3090) con una perdida de calidad marginal: la CER limpia pasa de 2.950% en BF16 a 2.938% en INT4 con SIGReg y Cassandra, y el modelo mantiene velocidades de 180x-187x tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + decoder, modelo base CohereLabs/cohere-transcribe-2.0 |
| Parametros totales | 2.15B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (frontend y normalizaciones), INT8 por fila, INT4 g=32, NVFP4 E2M1 g=16; rotacion Hadamard H_128 |
| Idiomas soportados | Evaluado en de, en-US, ja, ko, pt-BR y zh-CN; lista oficial de idiomas no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados (`packed_int8.safetensors`, `packed_int4_sigreg_cassandra.safetensors`, `packed_nvfp4_cassandra.safetensors`) + loader Python |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo Conformer con encoder y decoder, de 2.15B parametros. La cuantizacion se ha realizado con un enfoque de quantizacion consciente del entrenamiento (QAT) guiado por divergencia KL ("Pure-KL QAT"), con calibracion sobre 96 muestras. Los pesos se empaquetan con rotacion Hadamard por bloques de 128 (`H_128`) para reducir valores atipicos antes de la cuantizacion, y se aplican dos tecnicas adicionales denominadas SIGReg y Cassandra en las variantes INT4.

Los modulos cuantizados son 664 capas lineales y convoluciones 1x1 del Conformer y del decoder. El frontend acustico convolucional, las convoluciones depthwise del Conformer y las normalizaciones se mantienen en BF16. `embed_tokens` y `proj_out` se cuantizan a INT8 por fila. El repo incluye un loader autonomo (`cohere_2b_loader.py`) que descomprime los pesos al vuelo en CPU o CUDA sin dependencias de entrenamiento, y verificaciones de ida y vuelta con error maximo absoluto de 0.0.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en al menos seis idiomas: aleman, ingles (en-US), japones, coreano, portugues de Brasil y chino mandarino.
- Transcripcion robusta en condiciones de ruido: evaluado con ruido rosa a 10 dB, ruido blanco a 5 dB, filtro bandpass a 8 kHz, speed warp y bajo volumen (-24 dB).
- Salida con marcas de tiempo o segmentacion: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible (no es un modelo de proposito general).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: si, limitadas a los idiomas evaluados y a los del modelo base.
- Modo de pensamiento (thinking): no aplica.
- Vision o audio adicional: no disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo procesa audio en tiempo real con velocidades de 180x-187x tiempo real en una RTX 3090, lo que permite transcribir horas de audio en minutos con un consumo de VRAM reducido (aproximadamente 1.3 GB de pesos en INT4).
- Subtitulado y transcripcion de contenido audiovisual: la baja CER en ingles (1.6%) y aleman (1.6%) lo hace adecuado para generar subtitulos automaticos en plataformas de video, con la ventaja de caber en GPUs de consumo.
- Atencion al cliente con transcripcion de llamadas: integrado en un pipeline de telefonia, el modelo puede transcribir conversaciones en portugues de Brasil, ingles o chino para su posterior analisis o indexacion.
- Sistemas de accesibilidad: transcripcion en vivo de voz a texto para personas con discapacidad auditiva, desplegable en estaciones de trabajo con una unica GPU RTX 3090 o similar.
- Analisis de audio ruidoso en entornos industriales o de campo: el modelo mantiene CER por debajo del 3% en regimenes de ruido adversos (ruido blanco a 5 dB, bandpass 8 kHz), lo que lo hace util para grabaciones de baja calidad.
- Procesamiento por lotes de archivos de audio en servidores: con el loader autonomo y los checkpoints empaquetados, se puede desplegar en un servidor con una GPU de 8-12 GB de VRAM para transcribir grandes volumenes de audio en varios idiomas.
- Investigacion en cuantizacion de modelos ASR: el repo incluye informes JSON con ablaciones 2x2 y resultados por idioma, util como referencia para estudiar el impacto de INT4/NVFP4 en modelos de voz.

## Benchmarks y rendimiento

Evaluacion limpia (N=300, 6 idiomas, 50 clips por idioma) y ruidosa (N=120, 4 idiomas, 5 regimenes), sobre NVIDIA GeForce RTX 3090:

| Arm | Tamano (MB) | Decoder KLD | Top-1 Agree | Enc Cos | Clean CER | Clean WER | Noisy CER | Noisy WER | Velocidad (xRT) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bf16 | 4328.32 | 0.000000 | 100.000% | 1.000000 | 2.950% | 7.328% | 2.153% | 4.027% | 190.2x |
| int8 | 2197.42 | 0.000068 | 99.889% | 0.998419 | 2.892% | 7.311% | n/a | n/a | 186.9x |
| int4_purekl | 1275.74 | 0.001320 | 99.499% | 0.983090 | 2.951% | 7.173% | n/a | n/a | 181.2x |
| int4_purekl_sigreg | 1275.74 | 0.001338 | 99.555% | 0.982723 | 2.917% | 7.125% | n/a | n/a | 182.6x |
| int4_purekl_cass | 1275.74 | 0.001379 | 99.499% | 0.981917 | 2.960% | 7.211% | 2.220% | 3.987% | 183.1x |
| int4_purekl_sigreg_cass | 1275.74 | 0.001390 | 99.610% | 0.982609 | 2.938% | 7.168% | n/a | n/a | 180.1x |
| nvfp4_purekl_cass | 1275.82 | 0.001619 | 99.499% | 0.982095 | 2.902% | 6.875% | 2.325% | 3.961% | 147.8x |

Resultados limpios por idioma (CER % / WER %):

| Idioma | bf16 | int8 | int4_purekl_sigreg_cass | nvfp4_purekl_cass |
|---|---:|---:|---:|---:|
| de | 1.619 / 4.728 | 1.619 / 4.728 | 1.595 / 4.509 | 1.550 / 4.219 |
| en-US | 1.596 / 4.225 | 1.596 / 4.225 | 1.625 / 4.071 | 1.625 / 4.071 |
| ja | 3.962 / 46.176 | 3.962 / 46.176 | 3.962 / 50.843 | 3.945 / 46.176 |
| ko | 3.781 / 15.632 | 3.670 / 15.565 | 3.832 / 15.431 | 3.660 / 14.514 |
| pt-BR | 2.602 / 4.726 | 2.522 / 4.726 | 2.532 / 4.663 | 2.615 / 4.698 |
| zh-CN | 4.141 / 47.650 | 3.981 / 48.183 | 4.085 / 49.794 | 4.018 / 48.639 |

Prueba de ruido adverso por regimen (N=120, CER % / WER %):

| Regimen (n=24) | bf16 | int4_purekl_cass | nvfp4_purekl_cass |
|---|---:|---:|---:|
| pink_10db | 2.049 / 4.544 | 1.653 / 4.544 | 2.112 / 4.871 |
| white_5db | 2.259 / 4.726 | 2.427 / 5.189 | 2.284 / 4.762 |
| bandpass_8k | 1.725 / 3.038 | 1.835 / 2.297 | 1.725 / 2.297 |
| speed_warp | 2.247 / 4.080 | 2.703 / 4.160 | 2.702 / 3.733 |
| low_vol_24db | 2.483 / 3.744 | 2.483 / 3.744 | 2.800 / 4.141 |

Nota: en japones y chino el WER con espacios no es representativo; la metrica principal es la CER.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.3 GB para los checkpoints INT4/NVFP4, 2.2 GB para INT8 y 4.3 GB para el BF16 de referencia (tamano de pesos; el overhead de activaciones y del loader es adicional).
- GPU recomendadas: NVIDIA GeForce RTX 3090 (probada por el autor); cualquier GPU con al menos 4-6 GB de VRAM para INT4/NVFP4.
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas de VRAM para INT4/NVFP4; para INT8 se recomienda 8 GB o mas.
- Opciones de despliegue: loader autonomo incluido (`cohere_2b_loader.py`, CPU/CUDA, sin dependencias de entrenamiento); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 180x-187x tiempo real en INT4/INT8 y 147.8x en NVFP4, medidos en RTX 3090 con el arm correspondiente (BF16: 190.2x).
- Nota: NVFP4 requiere soporte de ese formato en la GPU/software; en RTX 3090 el rendimiento es inferior al de INT4 (147.8x frente a 180-183x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0 (BF16, upstream) | 2.15B | no disponible | apache-2.0 | Hugging Face | Referencia de calidad; 4.3 GB |
| Cohere-Transcribe-2.0-INT8-INT4-NVFP4-Cassandra (este) | 2.15B | no disponible | apache-2.0 | Hugging Face | 1.28 GB en INT4/NVFP4; CER limpia 2.9% |
| Cohere-Transcribe-2.0-Nano-INT4-NVFP4-Cassandra | no disponible | no disponible | no disponible | Hugging Face | Version mas pequena del mismo autor |
| Whisper large-v3 (referencia de categoria) | 1.55B | 30 s de audio | MIT | OpenAI / Hugging Face | ASR multilingue; no cuantizado en este repo |

No se dispone de comparativas directas con otros modelos ASR cuantizados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantizacion de un modelo base de terceros; la calidad final depende del checkpoint upstream `CohereLabs/cohere-transcribe-2.0` y de su licencia (apache-2.0).
- El WER en japones y chino es elevado (46-50% en WER con espacios); la CER es la metrica fiable en esos idiomas. No se debe usar WER con espacios para evaluar estos idiomas.
- En regimenes de ruido adverso (speed_warp, low_vol_24db) la CER empeora ligeramente respecto a BF16 (por ejemplo, speed_warp pasa de 2.247% a 2.703% en INT4).
- NVFP4 requiere hardware y software con soporte de ese formato; en GPUs sin soporte nativo puede no ser desplegable o ser mas lento.
- El loader incluido es autonomo pero no se documentan integraciones con frameworks de inferencia estandar (vLLM, TGI, llama.cpp); el despliegue en produccion requiere trabajo adicional.
- No se dispone de informacion sobre sesgos, alucinaciones, longitud maxima de audio o contexto, ni sobre el rendimiento en idiomas distintos de los seis evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria.
- La fecha de creacion indicada (2026-12-21) es posterior a la fecha de consulta habitual; verificar la integridad y procedencia de los archivos antes de usarlos en produccion.
- Los checkpoints INT4/NVFP4 no incluyen el modelo BF16 de referencia; para comparar o hacer fine-tuning hay que descargar el modelo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JoaoZaokk/Cohere-Transcribe-2.0-INT8-INT4-NVFP4-Cassandra
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Version Nano del mismo autor: https://huggingface.co/JoaoZaokk/Cohere-Transcribe-2.0-Nano-INT4-NVFP4-Cassandra
- Archivos incluidos en el repo: `packed_int8.safetensors`, `packed_int4_sigreg_cassandra.safetensors`, `packed_nvfp4_cassandra.safetensors`, `cohere_2b_loader.py`, `pack_release_report.json`, `cohere_transcribe_2b_full_rigor_report.json`, `cohere_transcribe_2b_full_rigor_swiss.png`
