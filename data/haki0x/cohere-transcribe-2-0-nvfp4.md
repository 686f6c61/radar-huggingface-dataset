# Haki0x/cohere-transcribe-2.0-NVFP4

## Resumen

Cohere Transcribe 2.0 NVFP4 es una cuantización de precisión ultrabaja del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario Haki0x. Se trata de un modelo de 2.147 millones de parámetros (2.15B) construido sobre la arquitectura CohereAsrV2ForConditionalGeneration, que combina un encoder Conformer de 48 capas con un decoder autorregresivo de 8 capas con cross-attention. El modelo base lo desarrolla Cohere Labs y cubre 14 idiomas con licencia Apache 2.0.

La aportación de esta ficha concreta es la receta de cuantización NVIDIA ModelOpt NVFP4: pesos en FP4 E2M1 con micro-escalas FP8 E4M3 por bloque de 16 y escala tensorial FP32, calibrada con 156 clips de voz multilingües reales. El resultado ocupa 2.21 GiB frente a los 4.01 GiB del checkpoint BF16, es decir, un 1.82x más pequeño, con una degradación de WER inferior a 0.2 puntos porcentuales en los conjuntos evaluados.

Es relevante ahora porque permite servir un ASR multilingüe de calidad en GPUs Blackwell (sm_100, sm_120, sm_121) mediante vLLM, manteniendo las marcas de tiempo a nivel de palabra con resolución de 10 ms, algo poco habitual en cuantizaciones tan agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration: encoder Conformer de 48 capas + decoder autorregresivo de 8 capas con cross-attention |
| Parametros totales | 2.147.268.983 (2.15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con micro-escalas FP8 E4M3 por bloque de 16 y escala tensorial FP32); módulos protegidos en BF16/F32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado FP4 + hf_quant_config.json) |

## Arquitectura y entrenamiento

El modelo base emplea un encoder Conformer de 48 capas con un subsampler convolucional 8x (Conv2d) como frontend de audio, seguido de un decoder autorregresivo de 8 capas con cross-attention. Incluye cabeceras de alineamiento (CTC y de fronteras de palabra) que permiten generar marcas de tiempo a nivel de palabra con resolución de 10 ms. El checkpoint original se distribuye en BF16 con un tamaño de 4.01 GiB.

La cuantización aplica la receta mtq.NVFP4_DEFAULT_CFG de NVIDIA ModelOpt y se exporta mediante export_hf_checkpoint. La calibración se realizó con 156 clips de voz multilingües reales (conjunto oficial de 14 idiomas, LibriSpeech y FLEURS italiano) emparejados con tokens de transcripción forzados por el profesor, de modo que tanto el encoder como el decoder se calibran con datos representativos. Se mantienen en BF16/F32 varios módulos sensibles: el subsampler del encoder, las convoluciones del Conformer, las down_proj de las capas feed-forward 1 y 2 (que protegen 14 capas con picos de activación de hasta 2.954x documentados en transcribe.cpp#323), las cabeceras de alineamiento y los embeddings de entrada y proyección de salida del decoder.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra con resolución de 10 ms gracias a las cabeceras de alineamiento preservadas en BF16.
- Transcripción de audio con calidad cercana al modelo BF16 (degradación de WER inferior a 0.2 pp en los conjuntos evaluados).
- Despliegue en producción mediante vLLM con soporte de cohere_asr_v2.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de reuniones y actas: el modelo genera marcas de tiempo por palabra con resolución de 10 ms, lo que permite alinear la transcripción con el audio y construir subtítulos sincronizados sin post-procesado adicional.
- Subtitulado multilingüe: al cubrir 14 idiomas con un único checkpoint, se puede usar en pipelines de generación de subtítulos para vídeo en varios idiomas sin cambiar de modelo.
- Atención al cliente y análisis de llamadas: la transcripción con timestamps facilita la búsqueda y el análisis de conversaciones grabadas, y el tamaño reducido (2.21 GiB) permite desplegarlo en GPUs de gama media.
- Servicio de dictado o notas de voz: integrado vía vLLM con API compatible con OpenAI, se puede exponer como endpoint de transcripción para aplicaciones de dictado en movilidad.
- Indexación y búsqueda de archivos de audio: la transcripción con alineamiento temporal permite indexar grandes volúmenes de audio para búsqueda por palabra clave con salto al instante exacto.
- Investigación en ASR multilingüe: al ser una cuantización NVFP4 reproducible (script quantize_modelopt_nvfp4.py incluido), sirve como referencia para estudiar el impacto de la cuantización FP4 en modelos de voz.
- Despliegue en hardware Blackwell de borde: el formato NVFP4 está pensado para sm_100, sm_120 y sm_121, lo que permite servir el modelo en estaciones como DGX Spark GB10 con requisitos de memoria reducidos.

## Benchmarks y rendimiento

Evaluación en NVIDIA RTX PRO 6000 Blackwell frente al checkpoint BF16 de referencia, con WER normalizado por espacios en clips idénticos:

| Variante (2.15B) | Tamano de pesos | Official 14-lang (28 clips) | LibriSpeech test-other (100) | FLEURS Italian (100) |
|---|---:|---:|---:|---:|
| 2.0-BF16 (referencia) | 4.106 MiB (4.01 GiB) | 18,68 % (156/835) | 4,64 % (73/1574) | 1,79 % (45/2513) |
| ModelOpt NVFP4 (este repo) | 2.262 MiB (2.21 GiB) | 18,80 % (157/835, +0,12 pp) | 4,70 % (74/1574, +0,06 pp) | 1,95 % (49/2513, +0,16 pp) |
| EXL3 3.0 bpw | 988,6 MiB (0.965 GiB) | 18,92 % (158/835, +0,24 pp) | 4,76 % (75/1574, +0,12 pp) | 1,95 % (49/2513, +0,16 pp) |

La diferencia en número de palabras es de +1 palabra en Official 14-lang, +1 en LibriSpeech test-other y +4 en FLEURS italiano respecto a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.21 GiB solo de pesos; hay que sumar la memoria de activaciones y del runtime de vLLM, por lo que en la práctica se recomienda al menos 6-8 GiB de VRAM.
- GPU recomendadas: NVIDIA Blackwell con soporte de FP4 nativo (sm_100, sm_120, sm_121), como RTX PRO 6000 Blackwell o DGX Spark GB10 (sm_121).
- En DGX Spark GB10 se debe configurar VLLM_NVFP4_GEMM_BACKEND=marlin si el backend nativo cutlass_fp4 supera los límites de SMEM en sm_121.
- Cabe en GPUs de consumo de la generación Blackwell; en GPUs anteriores (Ampere, Hopper) el formato NVFP4 no está soportado de forma nativa y habría que recurrir a otras cuantizaciones del modelo base.
- Despliegue: vLLM con soporte cohere_asr_v2 (PR vllm-project/vllm#73094 o imagen vllm/vllm-openai:cohere-asr-v2). Para CPU, Metal o CUDA sin FP4 existen alternativas GGUF (transcribe.cpp) y EXL3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Idiomas | Formato | Licencia |
|---|---:|---:|---:|---|---|
| Cohere Transcribe 2.0 NVFP4 (este repo) | 2.15B | 2.21 GiB | 14 | safetensors NVFP4 (vLLM) | Apache 2.0 |
| Cohere Transcribe 2.0 BF16 (base) | 2.15B | 4.01 GiB | 14 | safetensors BF16 | Apache 2.0 |
| Cohere Transcribe 2.0 EXL3 3.0 bpw | 2.15B | 0.965 GiB | 14 | EXL3 | Apache 2.0 |
| Cohere Transcribe 2.0 GGUF | 2.15B | 1.53 GiB | 14 | GGUF (transcribe.cpp) | Apache 2.0 |

Las tres alternativas comparten el mismo modelo base y una calidad de transcripción muy similar; la elección depende del hardware: NVFP4 para GPUs Blackwell con vLLM, EXL3 para el menor tamaño posible y GGUF para CPU, Metal o CUDA sin soporte FP4.

## Limitaciones y advertencias

- El WER absoluto en el conjunto oficial de 14 idiomas es elevado (18,80 %), por lo que la calidad varía notablemente entre idiomas y dominios; conviene evaluar por idioma antes de usarlo en producción.
- La cuantización NVFP4 solo está soportada en GPUs Blackwell (sm_100, sm_120, sm_121); en otras arquitecturas no es desplegable con este formato.
- Requiere una versión de vLLM con soporte cohere_asr_v2; versiones anteriores no cargarán el modelo.
- En sm_121 puede ser necesario cambiar el backend GEMM a marlin, lo que afecta al rendimiento.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, habitual en modelos ASR; no se documentan evaluaciones específicas en estas condiciones.
- No se documentan sesgos concretos ni evaluaciones de robustez en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de calibración utilizados por el autor de la cuantización.
- El repositorio tiene pocas descargas (42) y ningún like en el momento de la consulta, por lo que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Haki0x/cohere-transcribe-2.0-NVFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base para vLLM: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm
- PR de vLLM con soporte cohere_asr_v2: https://github.com/vllm-project/vllm/pull/73094
- GGUF para transcribe.cpp: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-GGUF
- EXL3 3.0 bpw: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-EXL3-3.0bpw
- Receta DGX Spark / OpenWhispr: https://github.com/devopsfortunato/Cohere-Transcribe-2-OpenWhispr-DGX-Spark
- Script de reproducción: quantize_modelopt_nvfp4.py (incluido en el repositorio)
