# joe2643/Qwen3-ASR-1.7B-Cantonese-HK-FP8

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-FP8 es una version cuantizada en FP8 del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, afinado especificamente para cantonés coloquial de Hong Kong con cambio de codigo a ingles. Lo publica el desarrollador independiente joe2643 bajo licencia Apache 2.0, y deriva del fine-tune en BF16 de koelony (koelony/Qwen3-ASR-1.7B-Cantonese-HK), que a su vez parte de la familia Qwen3-ASR de Alibaba.

El modelo resuelve un problema concreto: la transcripcion fiable de habla cantonesa conversacional, un dominio poco cubierto por los sistemas ASR genericos, que suelen mostrar tasas de error elevadas con jerga, code-switching y registro informal. La salida se genera en chino tradicional de Hong Kong, lo que lo hace directamente util para flujos de trabajo locales sin postprocesado de conversion de escritura.

La version FP8 reduce el peso de los pesos de 4,08 GB a 2,67 GB (aproximadamente un 35 % menos) manteniendo una precision practicamente identica al BF16 original. Esta pensada para despliegue en vLLM con `qwen-asr`, y su principal ventaja es liberar memoria para cache KV y peticiones concurrentes, no acelerar la inferencia en GPUs consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ASR (Qwen3-ASR, con torre de audio y decoder de texto) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa max_model_len=4096) |
| Tipos de cuantizacion | FP8 W8A8 (FP8_DYNAMIC: pesos E4M3 por canal, activaciones FP8 por token dinamicas); existe version BF16 y GGUF en repos separados |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, compuesta por una torre de audio (audio encoder) que procesa la señal acustica y un decoder de texto basado en transformer que genera la transcripcion. En esta version cuantizada, solo se han cuantizado a FP8 las capas `Linear` del decoder de texto (`thinker.model.layers.*`); la torre de audio (`thinker.audio_tower.*`), los embeddings y el `lm_head` se mantienen en BF16. La cuantizacion se realizo con `llm-compressor` 0.11.0 y `compressed-tensors` 0.16.0, en modo data-free, con el esquema `FP8_DYNAMIC`.

El fine-tune original esta orientado a cantonés coloquial de Hong Kong y a code-switching cantones-ingles, con salida en chino tradicional de Hong Kong. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El repositorio incluye el fichero `recipe.yaml` con la receta de cuantizacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en cantonés de Hong Kong, con salida en chino tradicional.
- Manejo de cambio de codigo (code-switching) entre cantonés e ingles dentro de una misma locucion.
- Transcripcion de habla conversacional informal (entrevistas, videos de YouTube, conversaciones espontaneas).
- Soporte de idiomas adicionales: chino (zh) e ingles (en), ademas de yue.
- Forzado de idioma en la inferencia (por ejemplo, `language="Cantonese"`) para mejorar la precision.
- Integracion con vLLM mediante el paquete `qwen-asr[vllm]`.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Transcripcion de contenido audiovisual en cantonés: el modelo puede procesar videos de YouTube o podcasts en cantonés coloquial y generar subtitulos en chino tradicional de Hong Kong, gracias a su entrenamiento especifico en registro conversacional (CER del 11,23 % en su test conversacional).
- Teclado de voz para escritorio: es el motor del proyecto Munia, un teclado de voz gratuito y de codigo abierto para macOS y Windows, donde el modelo transcribe dictado en tiempo real con la ventana de contexto suficiente para frases largas.
- Atencion al cliente en Hong Kong: transcripcion de llamadas o mensajes de voz de clientes en cantonés e ingles mezclado, apto para sistemas de analitica de conversaciones o generacion de actas.
- Generacion de actas y notas de reunion: al soportar habla multi-turno y code-switching, puede transcribir reuniones donde los participantes alternan cantonés e ingles.
- Subtitulado y localizacion: integracion en pipelines de postproduccion para generar subtitulos en chino tradicional directamente, sin conversion posterior de simplificado a tradicional.
- Investigacion linguistica y sociolinguistica: analisis de corpus de habla cantonesa con un modelo afinado especificamente para el dominio, reduciendo el sesgo de transcripcion de modelos genericos.
- Despliegue en produccion con vLLM: la version FP8 libera memoria de GPU para cache KV, permitiendo mayor concurrencia en servidores de transcripcion por lotes.

## Benchmarks y rendimiento

Resultados publicados por el autor (RTX 4090, vLLM 0.14.0 via `qwen-asr[vllm]` 0.0.6, decodificacion greedy, idioma forzado a cantonés; CER tras normalizacion OpenCC t2s, numeros y eliminacion de espacios):

| Modelo | FLEURS `yue_hant_hk` (819 clips) | Test conversacional YouTube HK (279 clips, 1,75 h) | Tiempo por lotes FLEURS (2,65 h audio) | p50 por clip |
|---|---:|---:|---:|---:|
| BF16 | 3,96 % | 11,40 % | 11,6 s | 0,22 s |
| FP8 (este repo) | 4,05 % | 11,23 % | 41,8 s | 0,50 s |
| NVFP4A16 | 4,49 % | 12,52 % | 8,4 s | 0,13 s |

La precision del FP8 es practicamente identica al BF16 (+0,09 puntos en FLEURS, -0,17 puntos en habla conversacional). En velocidad, en una RTX 4090 el checkpoint FP8 resulto aproximadamente 3,6 veces mas lento que BF16, ya que los tensor cores FP8 requieren compute capability 8.9 o superior (Ada, Hopper, Blackwell). El autor no ha medido el comportamiento en Hopper o Blackwell.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 2,67 GB; con cache KV y overhead de vLLM se recomienda al menos 8 GB de VRAM para uso individual y 16 GB o mas para concurrencia.
- GPU recomendadas: RTX 4090 (Ada, compute capability 8.9) para FP8; H100, A100 (Hopper/Ampere) para despliegue en servidor. En GPUs con compute capability inferior a 8.9 los tensor cores FP8 no estan disponibles y el rendimiento puede degradarse.
- Cabe en GPU consumer: si, en RTX 4090, RTX 4080 y tarjetas Ada de gama alta; tambien en GPUs con 8 GB o mas si se usa BF16 o GGUF.
- Opciones de despliegue: vLLM 0.14.0 con `qwen-asr[vllm]` 0.0.6 (recomendado para FP8); llama.cpp o Munia con la version GGUF (koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF); Transformers con los pesos BF16.
- Latencia y throughput: en RTX 4090 con vLLM, p50 de 0,50 s por clip en FP8 frente a 0,22 s en BF16; 41,8 s para procesar 2,65 h de audio en lote (FP8) frente a 11,6 s (BF16). En Hopper/Blackwell no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS yue_hant_hk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-FP8 (este) | 2,04 B | no disponible | 4,05 % | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 2,04 B | no disponible | 3,96 % | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-NVFP4 (UrocyonF) | 2,04 B | no disponible | 4,49 % | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-fp8 (vrfai) | 2,04 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una degradacion minima pero real de la precision (hasta +0,09 puntos de CER frente a BF16 en FLEURS).
- En GPUs con compute capability inferior a 8.9 (por ejemplo, RTX 3090 o anteriores) el rendimiento FP8 puede ser notablemente peor que BF16; el autor recomienda BF16 o NVFP4 en esos casos.
- El modelo esta especializado en cantonés de Hong Kong; su rendimiento en otras variantes de cantonés (Guangdong, Macao) o en chino mandarin no esta documentado.
- El CER en habla conversacional (11,23 %) es sustancialmente mayor que en habla leida (4,05 %), lo que refleja la dificultad del dominio informal y el riesgo de errores en produccion.
- No se documentan sesgos especificos, pero al ser un modelo afinado con datos de YouTube y conversacionales puede heredar sesgos de registro, genero o tematica de esas fuentes.
- Riesgo de alucinacion en pasajes de audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- No se dispone de informacion sobre la longitud maxima de audio por peticion ni sobre el manejo de audio de larga duracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Version GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Proyecto Munia (teclado de voz): https://koelony.com/munia/
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Apoyo al autor: https://buymeacoffee.com/joe2643
