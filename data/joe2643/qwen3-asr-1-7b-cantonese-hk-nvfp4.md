# joe2643/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 es una version cuantizada a 4 bits (esquema NVFP4A16) del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino del modelo base Qwen3-ASR de 1.700 millones de parametros orientado a cantones coloquial de Hong Kong con alternancia de codigo con el ingles. Lo publica el desarrollador independiente joe2643 (proyecto Koelony), y la cuantizacion se ha realizado con `llm-compressor` 0.11.0 y `compressed-tensors` 0.16.0 en modo data-free, cuantizando unicamente las capas `Linear` del decodificador de texto y manteniendo en BF16 el encoder de audio, los embeddings y el `lm_head`.

El modelo resuelve un problema concreto: transcribir audio en canton de Hong Kong (yue-HK) con salida en chino tradicional de Hong Kong, incluyendo mezcla de palabras en ingles, algo que los modelos ASR multilingues genericos suelen resolver mal. Al reducir los pesos de 4,08 GB (BF16) a 2,05 GB, permite desplegar el modelo en GPUs de consumo con menor huella de memoria y con mayor velocidad de inferencia, a costa de una ligera perdida de precision (del orden de medio punto de CER en FLEURS y algo mas de un punto en conversacional).

Es relevante ahora porque el ecosistema de inferencia (vLLM 0.14.0 con el paquete `qwen-asr`) ya soporta el formato FP4 mediante el kernel Marlin en GPUs Ampere y Ada, y de forma nativa en Blackwell. El modelo se usa en Munia, un teclado de voz de codigo abierto para macOS y Windows, lo que demuestra su viabilidad en produccion de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (familia Qwen3-ASR; encoder de audio + decodificador de texto) |
| Parametros totales | 2.038.052.480 (2,04 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_model_len` configurable; el ejemplo de uso fija 4096 tokens |
| Tipos de cuantizacion | NVFP4A16 (pesos FP4 E2M1 con escala FP8 por cada 16 valores y escala global FP32; activaciones en 16 bits). Repo etiquetado como 8-bit en metadatos, pero el esquema real es weight-only 4-bit |
| Idiomas soportados | yue (canton de Hong Kong), zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM); existe repo GGUF separado para llama.cpp |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-ASR-1.7B base sobre datos de canton de Hong Kong, con enfasis en registro coloquial y alternancia de codigo canton-ingles, y con salida normalizada a chino tradicional de Hong Kong. La arquitectura sigue el patron encoder-decoder de Qwen3-ASR: una torre de audio (`thinker.audio_tower.*`) que procesa la senal acustica y un decodificador de texto (`thinker.model.layers.*`) que genera la transcripcion. En esta version cuantizada, el encoder de audio, los embeddings y el `lm_head` permanecen en BF16, mientras que las capas lineales del decodificador se comprimen a FP4.

La cuantizacion se hizo con `llm-compressor` en modo data-free (sin calibracion con datos), usando el mismo recetario que `UrocyonF/Qwen3-ASR-1.7B-NVFP4` para el modelo base. El repositorio incluye el fichero `recipe.yaml`. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO en el ajuste fino original.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en canton de Hong Kong, con salida en chino tradicional de Hong Kong.
- Manejo de alternancia de codigo canton-ingles dentro de la misma locucion.
- Transcripcion en chino mandarin (zh) e ingles (en), segun los idiomas declarados.
- Parametro de idioma forzable en la API (`language="Cantonese"`), lo que permite fijar la variante y mejorar la consistencia.
- Procesamiento por lotes de audio (batch) en vLLM, con `max_model_len` y `max_new_tokens` configurables.
- Integracion en pipelines de transformers y vLLM; compatible con endpoints (`endpoints_compatible` en metadatos).
- Uso como motor de dictado en aplicaciones de escritorio (integrado en Munia).

## Casos de uso

- Subtitulado automatico de contenido en canton: transcripcion por lotes de videos de YouTube o podcasts en yue-HK, aprovechando el modo batch de vLLM (2,65 h de audio procesadas en 8,4 s en una RTX 4090 segun el autor).
- Teclado de voz o dictado en escritorio: integracion en aplicaciones tipo Munia para dictar en canton con salida en caracteres tradicionales de Hong Kong, con latencia p50 de 0,13 s por clip en RTX 4090.
- Atencion al cliente en centros de llamadas de Hong Kong: transcripcion de conversaciones telefonicas con mezcla de canton e ingles para generar registros y analitica, gracias al soporte de alternancia de codigo.
- Generacion de actas y notas de reunion: procesamiento de audio de reuniones bilingues (canton/ingles) con salida en chino tradicional, adecuado para entornos corporativos de Hong Kong.
- Investigacion linguistica y creacion de corpus: transcripcion masiva de grabaciones en canton coloquial para construir datasets anotados, con la ventaja de un modelo pequeno (2 GB) que se puede ejecutar en una sola GPU.
- Despliegue en hardware de consumo o edge: al ocupar 2,05 GB de pesos, cabe en GPUs de gama media y en estaciones de trabajo modestas, lo que facilita prototipos y demos sin infraestructura de datacenter.
- Accesibilidad: conversion de voz a texto en tiempo real para usuarios con dificultades de escritura en canton, integrable en herramientas de escritorio.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4090, vLLM 0.14.0 via `qwen-asr[vllm]` 0.0.6, decodificacion greedy, idioma forzado a canton, CER tras normalizacion OpenCC t2s, numeros y eliminacion de espacios.

| Modelo | FLEURS `yue_hant_hk` (819 clips) | Test conversacional YouTube HK (279 clips, 1,75 h) | Tiempo batch FLEURS (2,65 h audio) | p50 por clip |
|---|---:|---:|---:|---:|
| BF16 | 3,96% | 11,40% | 11,6 s | 0,22 s |
| FP8 | 4,05% | 11,23% | 41,8 s | 0,50 s |
| NVFP4A16 (este repo) | 4,49% | 12,52% | 8,4 s | 0,13 s |

El autor indica que esta version es la opcion de velocidad y tamano, no la de maxima precision: la perdida es de +0,5 puntos de CER en FLEURS y +1,1 puntos en conversacional (aproximadamente 10-13% relativo). En RTX 4090 es unas 1,4 veces mas rapida que BF16 en batch y 1,7 veces mas rapida en clips individuales, con la mitad de memoria de pesos.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 2,05 GB; con overhead de runtime y buffers de audio, un despliegue tipico requiere del orden de 4-6 GB de VRAM (el ejemplo del autor usa `gpu_memory_utilization=0.5`).
- GPUs recomendadas: RTX 4090 (mediciones publicadas), GPUs Ampere y Ada en general mediante el kernel Marlin (weight-only FP4), y GPUs Blackwell (RTX 50 series, RTX PRO 6000, B200, DGX Spark) para computo FP4 nativo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; en Ampere/Ada se ejecuta como FP4 weight-only.
- Opciones de despliegue: vLLM 0.14.0 con el paquete `qwen-asr[vllm]` 0.0.6; transformers; para llama.cpp o Munia existe el repo GGUF `koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF`.
- Latencia y throughput: en RTX 4090, p50 de 0,13 s por clip y 8,4 s para 2,65 h de audio en batch (FLEURS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS yue_hant_hk | CER conversacional HK | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 (este) | 2,04 B | configurable (ej. 4096) | 4,49% | 12,52% | Apache 2.0 | HF (safetensors), GGUF aparte |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 2,04 B | configurable | 3,96% | 11,40% | Apache 2.0 | HF |
| Qwen3-ASR-1.7B-Cantonese-HK (FP8) | 2,04 B | configurable | 4,05% | 11,23% | Apache 2.0 | HF |
| Qwen3-ASR-1.7B base (sin ajuste a canton) | 1,7 B aprox. | no disponible | no disponible | no disponible | no disponible | HF |

La comparativa directa con otros ASR especializados en canton (por ejemplo, variantes de Whisper ajustadas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision respecto a BF16: +0,5 puntos de CER en FLEURS y +1,1 puntos en conversacional de Hong Kong; si la precision es prioritaria, usar BF16 o FP8.
- La cuantizacion es data-free, sin calibracion; el autor sugiere que podria publicar una version calibrada que reduzca la brecha de precision.
- En GPUs Ampere y Ada no hay tensor cores FP4: vLLM ejecuta el modelo como weight-only FP4 mediante Marlin y emite un aviso; el rendimiento maximo requiere Blackwell.
- Ambito linguistico limitado: optimizado para canton de Hong Kong con salida en chino tradicional; no esta pensado para otras variantes de canton ni para un uso multilingue general.
- Riesgo de alucinacion y errores en audio ruidoso, con acentos no nativos o con jerga muy especifica; el CER conversacional del 12,52% indica margen de error apreciable en habla espontanea.
- El ajuste fino y la receta de cuantizacion son de un desarrollador independiente, no del equipo oficial de Qwen; conviene validar en el dominio propio antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-ASR del que deriva.
- No se han documentado evaluaciones de sesgo demografico ni de robustez acustica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Version GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Receta de cuantizacion de referencia: https://huggingface.co/UrocyonF/Qwen3-ASR-1.7B-NVFP4
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Aplicacion Munia: https://koelony.com/munia/
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Apoyo al autor: https://buymeacoffee.com/joe2643
