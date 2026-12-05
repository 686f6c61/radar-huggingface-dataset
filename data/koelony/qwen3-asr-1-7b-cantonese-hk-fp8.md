# koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-FP8 es una version cuantizada en FP8 del ajuste fino de Qwen3-ASR-1.7B realizado por el desarrollador independiente koelony para reconocimiento automatico de habla en cantonés de Hong Kong. El modelo parte de la arquitectura Qwen3-ASR, un sistema multimodal audio-texto, y ha sido especializado para transcribir cantonés coloquial de Hong Kong con cambio de codigo a ingles, generando la salida en chino tradicional de Hong Kong. Resuelve un nicho concreto: la mayoria de sistemas ASR genericos tienen un rendimiento deficiente en cantonés hablado coloquial, por lo que un ajuste fino especifico con cuantizacion FP8 resulta relevante para despliegues en produccion con restricciones de memoria.

La version FP8 utiliza el esquema `FP8_DYNAMIC` aplicado exclusivamente a las capas lineales del decodificador de texto, manteniendo el encoder de audio, los embeddings y el `lm_head` en BF16. El resultado es un checkpoint de 2,67 GB frente a los 4,08 GB del original, con una degradacion de precision minima (4,05 % CER frente a 3,96 % del BF16 en FLEURS `yue_hant_hk`). Esta pensado para servir con vLLM y la libreria `qwen-asr`.

Con 2.038.052.480 parametros totales, licencia Apache 2.0 y soporte para tres idiomas (cantonés, chino e ingles), el modelo se posiciona como una opcion especializada para transcripcion de audio en contextos de Hong Kong, integrable en herramientas de dictado por voz como Munia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + decodificador de texto tipo transformer) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `max_model_len=4096`) |
| Tipos de cuantizacion | FP8 (W8A8, esquema `FP8_DYNAMIC`); existe version GGUF y NVFP4A16 del modelo base |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, compuesta por un encoder de audio (`thinker.audio_tower.*`) y un decodificador de texto (`thinker.model.layers.*`). La cuantizacion FP8 se aplica solo a las capas lineales del decodificador, con pesos en FP8 E4M3 por canal y activaciones FP8 por token de forma dinamica, mientras que el encoder de audio, los embeddings y el `lm_head` permanecen en BF16. El proceso de cuantizacion se realizo con `llm-compressor` 0.11.0 (`compressed-tensors` 0.16.0) en modo data-free, es decir, sin calibracion con datos.

El ajuste fino original esta orientado a cantonés coloquial de Hong Kong con cambio de codigo a ingles, y produce salida en chino tradicional de Hong Kong. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card incluye el archivo `recipe.yaml` con la receta de cuantizacion.

## Capacidades

- Reconocimiento automatico de habla (ASR) en cantonés de Hong Kong, incluyendo registro coloquial.
- Manejo de cambio de codigo (code-switching) entre cantonés e ingles dentro de la misma locucion.
- Salida en chino tradicional de Hong Kong.
- Soporte de los idiomas yue, zh y en segun los metadatos del modelo.
- Integracion con vLLM mediante la libreria `qwen-asr` (version 0.0.6) para servir el modelo.
- Parametro de forzado de idioma (`language="Cantonese"`) en la API de transcripcion.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado por voz en macOS y Windows: el modelo es la base del teclado de voz Munia, donde transcribe audio del microfono a texto en chino tradicional de Hong Kong en tiempo real, aprovechando su tamano reducido para ejecucion local.
- Transcripcion de contenido de YouTube y podcasts en cantonés coloquial: el modelo fue evaluado sobre un conjunto de prueba conversacional de YouTube de Hong Kong (279 clips, 1,75 h) con un CER del 11,23 %, lo que lo hace adecuado para subtitulado automatico de contenido informal.
- Atencion al cliente en centros de llamadas de Hong Kong: permite transcribir conversaciones telefonicas en cantonés y mezcla con ingles para su posterior analisis, con la ventaja de la cuantizacion FP8 que libera memoria para atender peticiones concurrentes.
- Generacion de actas y notas de reunion: transcripcion de reuniones donde los participantes alternan cantonés e ingles, con salida en chino tradicional lista para su revision.
- Subtitulado y accesibilidad de medios audiovisuales: integracion en pipelines de postproduccion para generar subtitulos en cantonés de contenido rodado en Hong Kong.
- Investigacion linguistica y sociolinguistica: analisis de corpus de habla coloquial cantonesa con cambio de codigo, donde el CER de ~11 % en habla conversacional es aceptable para estudios a gran escala.
- Despliegue en produccion con vLLM: servir el modelo en GPUs con soporte de tensor cores FP8 (Ada, Hopper, Blackwell) para reducir el uso de memoria en un ~35 % y alojar mas peticiones concurrentes gracias al mayor espacio de cache KV.

## Benchmarks y rendimiento

Resultados medidos en RTX 4090 con vLLM 0.14.0 via `qwen-asr[vllm]` 0.0.6, decodificacion greedy y lenguaje forzado a cantonés. CER tras normalizacion OpenCC t2s, numeros y eliminacion de espacios.

| Modelo | FLEURS `yue_hant_hk` (819 clips) | YouTube conversacional HK (279 clips, 1,75 h) | Tiempo por lote, FLEURS (2,65 h audio) | p50 por clip |
|---|---:|---:|---:|---:|
| BF16 | 3,96 % | 11,40 % | 11,6 s | 0,22 s |
| FP8 (este repo) | 4,05 % | 11,23 % | 41,8 s | 0,50 s |
| NVFP4A16 | 4,49 % | 12,52 % | 8,4 s | 0,13 s |

Observaciones: la precision del FP8 es practicamente identica a la del BF16 (+0,09 pt en FLEURS, −0,17 pt en habla conversacional). El beneficio principal es un ~35 % menos de peso y mas espacio de cache KV. En cuanto a velocidad, en una RTX 4090 el checkpoint FP8 resulto unas 3,6 veces mas lento que el BF16; el autor espera que la brecha se cierre en Hopper, Blackwell o versiones mas recientes de vLLM, aunque no lo ha medido.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 2,67 GB; con overhead de cache KV y activaciones, la configuracion de ejemplo usa `gpu_memory_utilization=0.5`, lo que sugiere que cabe comodamente en GPUs de 8-12 GB.
- GPUs recomendadas: RTX 4090 (medido), A100, H100 y GPUs Blackwell, que disponen de tensor cores FP8 (compute capability ≥ 8,9).
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en tarjetas con 8 GB o mas; para maxima velocidad en 4090 el autor recomienda BF16 o la version NVFP4.
- Opciones de despliegue: vLLM con `qwen-asr[vllm]` 0.0.6; llama.cpp u Ollama mediante el repo GGUF (`koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF`); Transformers con los pesos BF16 originales.
- Latencia y throughput: en RTX 4090 con vLLM, p50 de 0,50 s por clip (FP8) y 0,22 s (BF16); lote completo de FLEURS (2,65 h de audio) en 41,8 s (FP8) frente a 11,6 s (BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS yue_hant_hk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-FP8 (este) | 2,04 B | no disponible | 4,05 % | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 2,04 B | no disponible | 3,96 % | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-NVFP4 | 2,04 B | no disponible | 4,49 % | no disponible | Hugging Face |
| Qwen3-ASR-1.7B base (via `vrfai/Qwen3-ASR-1.7B-fp8`) | 2,04 B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong; su rendimiento en otros dialectos del chino o en mandarin no esta documentado y probablemente sea inferior.
- El CER en habla conversacional real (YouTube HK) es del 11,23 %, notablemente superior al 4,05 % en FLEURS, lo que refleja la dificultad del habla espontanea con ruido y cambio de codigo.
- La cuantizacion FP8 en una RTX 4090 resulto unas 3,6 veces mas lenta que BF16; el beneficio de velocidad solo se espera en hardware con tensor cores FP8 (Hopper, Blackwell) o versiones mas recientes de vLLM, sin mediciones publicadas.
- Riesgo de alucinacion y errores en nombres propios, jerga local o audio con ruido de fondo no cuantificado en la model card.
- Sesgos linguisticos no evaluados: no se documentan analisis de sesgo por genero, edad o variante dialectal.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR puede tener condiciones adicionales que conviene revisar antes de desplegar en produccion.
- No se dispone de informacion sobre la longitud de contexto nativa del modelo; la configuracion de ejemplo limita `max_model_len` a 4096.
- La cuantizacion se realizo sin calibracion con datos (data-free), lo que puede afectar a dominios acusticos alejados del entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Version GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Munia (teclado de voz): https://koelony.com/munia/
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Apoyo al autor: https://buymeacoffee.com/joe2643
