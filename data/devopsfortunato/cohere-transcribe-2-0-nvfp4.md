# devopsfortunato/cohere-transcribe-2.0-NVFP4

## Resumen

Cohere Transcribe 2.0 NVFP4 es una cuantización de precisión FP4 del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario devopsfortunato. El modelo original lo desarrolla Cohere Labs y emplea la arquitectura CohereAsrV2ForConditionalGeneration, un encoder Conformer de 48 capas con un decoder autorregresivo de 8 capas con atención cruzada, con 2.147 millones de parámetros y soporte para 14 idiomas. Esta versión reduce el peso de los safetensors de 4,01 GiB en BF16 a 2,21 GiB manteniendo una degradación de WER de apenas unas centésimas de punto porcentual.

La relevancia de esta publicación es la receta de cuantización: NVIDIA ModelOpt NVFP4 con micro-escalas FP8 por bloques de 16 y calibración sobre 156 clips reales multilingües, protegiendo en BF16/F32 los módulos sensibles (subsampler convolucional, convoluciones del Conformer, capas con picos de activación y las cabezas de alineamiento que generan marcas temporales a nivel de palabra con resolución de 10 ms). El resultado se exporta para GPUs Blackwell (sm_100, sm_120, sm_121) y se sirve con vLLM.

Es relevante ahora porque demuestra que es posible servir ASR multilingüe de 2,15B con marcas temporales de palabra en hardware Blackwell con la mitad de memoria y sin pérdida práctica de precisión, lo que abarata el despliegue en producción y facilita la inferencia en dispositivos como DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration: encoder Conformer de 48 capas + decoder autorregresivo de 8 capas con cross-attention |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con micro-escalas FP8 E4M3 por bloque de 16 y escala tensorial FP32); módulos protegidos en BF16/F32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors de 2.262 MiB / 2,21 GiB) + hf_quant_config.json |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento del habla encoder-decoder. El encoder es un Conformer de 48 capas con un subsampler convolucional de 8x Conv2d en la entrada y convoluciones internas en cada capa; el decoder es un transformer autorregresivo de 8 capas con atención cruzada sobre la salida del encoder. El modelo incorpora cabezas de alineamiento (CTC y de frontera de palabra) que permiten emitir marcas temporales de palabra con resolución de 10 ms. Los detalles del entrenamiento original (número de tokens, composición del corpus, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación de esta ficha es la receta de cuantización. Se aplica NVIDIA ModelOpt con la configuración mtq.NVFP4_DEFAULT_CFG, calibrada sobre 156 clips reales multilingües (conjunto oficial de 14 idiomas, LibriSpeech y FLEURS italiano) emparejados con transcripciones forzadas por el teacher, de modo que tanto el encoder como el decoder se calibran con datos representativos. Se mantienen en BF16/F32 el subsampler, las convoluciones del Conformer, las proyecciones down_proj de las capas con picos de activación documentados (hasta 2.954x), las cabezas de alineamiento y los embeddings de entrada y salida del decoder. La exportación se realiza con export_hf_checkpoint, generando un checkpoint compatible con vLLM.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Generación de marcas temporales a nivel de palabra con resolución de 10 ms gracias a las cabezas de alineamiento preservadas en BF16/F32.
- Reconocimiento automático del habla en modo batch y en streaming mediante el servidor de vLLM.
- Manejo de audio de entrada mediante un frontend convolucional de 8x Conv2d.
- Capacidad de servir mediante API compatible con OpenAI a través de vLLM.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar audio multilingüe y devolver texto con marcas temporales por palabra, lo que permite alinear la transcripción con el audio y generar resúmenes con referencias temporales precisas.
- Subtitulado automático: las marcas temporales de 10 ms permiten generar subtítulos SRT/VTT con sincronización fina, adecuados para vídeo bajo demanda y emisión.
- Atención al cliente con voz: integrado en un pipeline de vLLM, transcribe llamadas en tiempo real en los 14 idiomas soportados y alimenta sistemas de análisis de sentimiento o resumen posterior.
- Indexación y búsqueda de archivos de audio: transcripción masiva de podcasts, grabaciones de clase o archivos de archivo para construir índices de texto buscables con marcas temporales.
- Cumplimiento y auditoría: transcripción de grabaciones con marcas temporales verificables para revisiones regulatorias o legales, con despliegue en GPUs Blackwell en infraestructura propia.
- Asistentes de voz en dispositivos: el tamaño reducido (2,21 GiB en NVFP4) permite desplegar el modelo en estaciones de trabajo con GPU Blackwell, incluida la DGX Spark GB10, para dictado o asistentes locales sin enviar audio a la nube.
- Investigación lingüística: evaluación comparativa de ASR en 14 idiomas con marcas temporales para estudios de fonética o análisis de discurso.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en PyTorch contra el modelo BF16 de referencia en una NVIDIA RTX PRO 6000 Blackwell. La métrica es WER normalizado en espacios.

| Variante (2,15B) | Tamano de pesos | Official 14-lang (28 clips) | LibriSpeech test-other (100) | FLEURS italiano (100) |
|---|---:|---:|---:|---:|
| 2.0-BF16 (referencia) | 4.106 MiB (4,01 GiB) | 18,68% (156/835) | 4,64% (73/1574) | 1,79% (45/2513) |
| ModelOpt NVFP4 (este repo) | 2.262 MiB (2,21 GiB) | 18,80% (+0,12 pp) | 4,70% (+0,06 pp) | 1,95% (+0,16 pp) |
| EXL3 3.0 bpw | 988,6 MiB (0,965 GiB) | 18,92% (+0,24 pp) | 4,76% (+0,12 pp) | 1,95% (+0,16 pp) |

La diferencia en palabras es de +1 palabra en el conjunto oficial de 14 idiomas, +1 palabra en LibriSpeech test-other y +4 palabras en FLEURS italiano. No se han publicado resultados de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,21 GiB solo para pesos en NVFP4; añadir overhead de activaciones, caché KV y buffers de vLLM (no cuantificado en la información disponible).
- GPUs compatibles: NVIDIA Blackwell con sm_100, sm_120 o sm_121 (por ejemplo, RTX PRO 6000 Blackwell, DGX Spark GB10). No es compatible con GPUs Ampere o Ada sin soporte FP4 nativo.
- En DGX Spark GB10 (sm_121) puede requerirse VLLM_NVFP4_GEMM_BACKEND=marlin si el backend cutlass_fp4 nativo encuentra límites de SMEM.
- Opciones de despliegue: vLLM con soporte cohere_asr_v2 (PR vllm-project/vllm#73094 o imagen vllm/vllm-openai:cohere-asr-v2). Para otras plataformas existe la variante GGUF para transcribe.cpp (CUDA/Metal/CPU) y la variante EXL3 de 3,0 bpw.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 NVFP4 (este repo) | 2,15B | no disponible | 14 | apache-2.0 | safetensors NVFP4, vLLM, GPUs Blackwell |
| Cohere Transcribe 2.0 BF16 (base) | 2,15B | no disponible | 14 | apache-2.0 | safetensors BF16, vLLM/PyTorch |
| Cohere Transcribe 2.0 EXL3 3.0 bpw | 2,15B | no disponible | 14 | apache-2.0 | EXL3, 988,6 MiB |
| Cohere Transcribe 2.0 GGUF | 2,15B | no disponible | 14 | apache-2.0 | GGUF, transcribe.cpp (CUDA/Metal/CPU) |

No se dispone en la información proporcionada de comparativas con modelos ASR de otros fabricantes (Whisper, Parakeet, etc.) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA Blackwell (sm_100, sm_120, sm_121); no es portable a Ampere, Ada ni hardware no NVIDIA.
- Requiere una versión de vLLM con soporte cohere_asr_v2; versiones anteriores no cargarán el modelo.
- La cuantización NVFP4 introduce una degradación pequeña pero medible del WER (+0,12 pp en el conjunto oficial, +0,16 pp en FLEURS italiano); en dominios muy alejados de la calibración el impacto podría ser mayor.
- La calibración se realizó con 156 clips; una distribución de audio muy distinta (ruido, acentos no representados, jerga técnica) podría degradar la precisión más de lo reportado.
- Riesgo de alucinación en pasajes de audio con ruido o silencio: como todo modelo generativo, puede producir texto no presente en el audio.
- No se documentan sesgos específicos ni evaluaciones de equidad en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0 y de las dependencias (vLLM, ModelOpt).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-NVFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base para vLLM: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm
- Variante GGUF: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-GGUF
- Variante EXL3 3.0 bpw: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-EXL3-3.0bpw
- Receta DGX Spark / OpenWhispr: https://github.com/devopsfortunato/Cohere-Transcribe-2-OpenWhispr-DGX-Spark
- PR de vLLM con soporte cohere_asr_v2: https://github.com/vllm-project/vllm/pull/73094
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Script de reproducción: quantize_modelopt_nvfp4.py (incluido en el repo de Hugging Face)
