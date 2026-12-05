# koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 es una version cuantizada en NVFP4A16 del modelo de reconocimiento automatico del habla koelony/Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino del Qwen3-ASR-1.7B orientado a cantonés coloquial de Hong Kong con alternancia de codigo ingles (code-switching) y salida en chino tradicional de Hong Kong. Lo desarrolla el autor independiente koelony (@joe2643) y se distribuye con licencia Apache 2.0.

El modelo resuelve el problema de transcribir habla cantonesa conversacional real, un dominio poco cubierto por los sistemas ASR genericos, que suelen rendir mal ante el cantonés coloquial y la mezcla de ingles. Esta variante NVFP4 aplica cuantizacion solo a los pesos (weight-only 4-bit) del decodificador de texto, manteniendo el encoder de audio en BF16, con el objetivo de reducir el tamano y acelerar la inferencia en GPUs de consumo.

Es relevante ahora porque ofrece un compromiso medido entre velocidad y precision: en una RTX 4090 resulta aproximadamente 1,4 veces mas rapido en lote y 1,7 veces mas rapido en clips individuales que la version BF16, con la mitad de memoria de pesos, a costa de un incremento de CER de unos 0,5 puntos en FLEURS y 1,1 puntos en cantonés conversacional. El modelo tiene 2.038.052.480 parametros y un repositorio de 2,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (qwen3_asr), con torre de audio y decodificador de texto |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de texto; `max_model_len` configurable en vLLM (ejemplo de la model card: 4096) |
| Tipos de cuantizacion | NVFP4A16 (pesos FP4 E2M1 con escala FP8 por cada 16 valores y escala global FP32; activaciones en 16 bits); versiones BF16, FP8 y GGUF disponibles en otros repos |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, con una torre de audio (`thinker.audio_tower.*`) que procesa la senal acustica y un decodificador de texto (`thinker.model.layers.*`) que genera la transcripcion. En esta variante NVFP4A16 solo se cuantizan las capas `Linear` del decodificador de texto; el encoder de audio, los embeddings y el `lm_head` se mantienen en BF16. La cuantizacion se realizo con `llm-compressor` 0.11.0 y `compressed-tensors` 0.16.0 en modo data-free, siguiendo la misma receta que `UrocyonF/Qwen3-ASR-1.7B-NVFP4` para el modelo base; el `recipe.yaml` se incluye en el repositorio.

El ajuste fino del modelo base se orienta a cantonés coloquial de Hong Kong con alternancia de codigo ingles y salida en chino tradicional de Hong Kong. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. El resultado de la cuantizacion reduce el tamano de pesos de 4,08 GB (BF16) a 2,05 GB.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en cantonés de Hong Kong, chino e ingles.
- Manejo de cantonés coloquial y de alternancia de codigo cantones-ingles dentro de una misma frase.
- Salida en chino tradicional de Hong Kong.
- Seleccion de idioma forzada en la inferencia (por ejemplo, `language="Cantonese"`).
- Procesamiento por lotes de audio mediante vLLM con la libreria `qwen-asr`.
- Integracion como motor ASR en aplicaciones de dictado por voz (es el motor de Munia, un teclado de voz para macOS y Windows).
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo especializado en ASR.

## Casos de uso

- Dictado por voz en escritorio: el modelo es el motor de Munia, un teclado de voz libre para macOS y Windows, adecuado por su baja latencia en clips individuales (p50 de 0,13 s en RTX 4090 con esta variante).
- Transcripcion de reuniones y conversaciones en cantonés: su entrenamiento en cantonés coloquial de Hong Kong lo hace apto para habla espontanea con mezcla de ingles, donde los ASR genericos fallan.
- Subtitulado de contenido audiovisual de YouTube en cantonés: la model card reporta evaluacion sobre un conjunto de prueba conversacional de YouTube (279 clips, 1,75 h).
- Procesamiento por lotes de archivos de audio: con vLLM procesa 2,65 h de audio FLEURS en 8,4 s en una RTX 4090, lo que permite transcribir volumenes grandes en pipelines.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de voz a texto para usuarios cantoneses, con despliegue local en GPU de consumo.
- Archivado y busqueda de audio: convertir grabaciones historicas o corporativas en texto indexable en chino tradicional de Hong Kong.
- Integracion en herramientas de atencion al cliente en Hong Kong: transcripcion de llamadas con mezcla cantones-ingles para su posterior analisis.

## Benchmarks y rendimiento

Resultados reportados en la model card (RTX 4090, vLLM 0.14.0 mediante `qwen-asr[vllm]` 0.0.6, decodificacion greedy, idioma forzado a cantonés, CER tras normalizacion OpenCC t2s, numeros y espacios):

| Modelo | FLEURS `yue_hant_hk` (819 clips) | YouTube conversacional HK (279 clips, 1,75 h) | Tiempo lote FLEURS (2,65 h audio) | p50 clip individual |
|---|---:|---:|---:|---:|
| BF16 | 3,96% | 11,40% | 11,6 s | 0,22 s |
| FP8 | 4,05% | 11,23% | 41,8 s | 0,50 s |
| NVFP4A16 (este repo) | 4,49% | 12,52% | 8,4 s | 0,13 s |

## Requisitos de hardware

- Memoria de pesos: 2,05 GB en NVFP4A16 (frente a 4,08 GB en BF16).
- VRAM estimada para inferencia: no se publica una cifra exacta; con `gpu_memory_utilization=0.5` en vLLM cabe holgadamente en GPUs de consumo, dado el tamano de pesos.
- GPU con nucleos tensor FP4 nativos (Blackwell: RTX 50 series, RTX PRO 6000, B200, DGX Spark) para computo FP4 nativo.
- En RTX 4090 (Ada) y Ampere, que no tienen nucleos tensor FP4, vLLM ejecuta el modelo como FP4 weight-only mediante el kernel Marlin y emite un aviso; los numeros de la tabla corresponden a esa ruta.
- Despliegue: vLLM mediante la libreria `qwen-asr` (`pip install "qwen-asr[vllm]==0.0.6"`); para `llama.cpp` o Munia existe el repo GGUF `koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF`.
- Latencia y throughput medidos en RTX 4090: p50 de 0,13 s por clip individual y 8,4 s para 2,65 h de audio en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS yue_hant_hk | CER YouTube HK | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 (este) | 2,04 B | no disponible | 4,49% | 12,52% | Apache 2.0 | HF (safetensors) |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 2,04 B | no disponible | 3,96% | 11,40% | Apache 2.0 | HF (safetensors) |
| Qwen3-ASR-1.7B-Cantonese-HK (FP8) | 2,04 B | no disponible | 4,05% | 11,23% | Apache 2.0 | HF |
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF | 2,04 B | no disponible | no disponible | no disponible | Apache 2.0 | HF (GGUF) |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Esta variante prioriza velocidad y tamano sobre precision: pierde aproximadamente 0,5 puntos de CER en FLEURS y 1,1 puntos en cantonés conversacional (10-13% relativo) frente a BF16. Si prima la precision, usar BF16 o FP8.
- En GPUs sin nucleos tensor FP4 (RTX 4090, Ampere) el modelo no aprovecha computo FP4 nativo; vLLM lo ejecuta como weight-only mediante Marlin, con el aviso correspondiente.
- La cuantizacion es data-free, sin calibracion; la model card indica que podria publicarse una version calibrada para reducir la brecha de precision.
- El modelo esta especializado en cantonés de Hong Kong, chino e ingles; su rendimiento en otros idiomas o variantes del chino no esta documentado.
- No se documentan sesgos especificos, tasas de alucinacion ni limitaciones de contexto mas alla de las configuraciones de vLLM; esa informacion no esta disponible.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones del modelo base Qwen3-ASR subyacente.
- El CER reportado se calcula tras normalizaciones (OpenCC t2s, numeros, espacios); las cifras no son directamente comparables con evaluaciones sin normalizar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Version GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Receta NVFP4 del modelo base: https://huggingface.co/UrocyonF/Qwen3-ASR-1.7B-NVFP4
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Munia (teclado de voz): https://koelony.com/munia/
- Perfil del autor: https://huggingface.co/joe2643
