# jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4

## Resumen

Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 es una cuantización derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jnjn y orientada específicamente al servido nativo en hardware NVIDIA DGX Spark (GB10, arquitectura SM121a). Se trata de un modelo de lenguaje y visión de arquitectura MoE (mezcla de expertos) con capacidades de razonamiento, tool calling y procesamiento de imagen, vídeo y texto, cuantizado en formatos NVFP4 y MXFP8 para reducir el peso en memoria y acelerar la inferencia en GPUs Blackwell.

El modelo parte de la versión sin censura publicada por DealignAI (`dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`), sobre la que jnjn aplica una receta de cuantización propia (v0.1 a v0.41) que incluye la re-cuantización de los módulos MTP de decodificación especulativa, la conversión de `lm_head` a NVFP4, la cuantización MXFP8 de las capas de atención QSA y de las proyecciones de entrada GDN, y la habilitación de caché KV en NVFP4. El resultado es un checkpoint de 61,1 GB en safetensors, pensado para servirse con vLLM y SGLang en una única DGX Spark.

La relevancia actual del modelo radica en su optimización para hardware de escritorio de gama alta (DGX Spark) con decodificación especulativa DFlash2 y MTP, alcanzando ~102 tok/s en generación de prosa a un solo flujo. Su licencia es por capas (layered-dealignai-v0.3-apache-2.0-jnjn-additions), lo que exige revisar los términos antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención QSA (sparse) y GDN (linear attention), más torre de visión |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible (MoE, pero no se especifica el número de expertos activos) |
| Longitud de contexto | 1M tokens (según tag `1m-context`) |
| Tipos de cuantización | NVFP4 (W4A4 y W4A16), MXFP8 (E4M3, group_size 32), BF16 en módulos seleccionados; GPTQ, ModelOpt, FP8 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions |
| Formato de pesos | safetensors (packed uint8 para NVFP4, FP8 para MXFP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida: capas de atención QSA (sparse self-attention) en los índices 3, 7, 11, ..., 39 (10 capas) y capas GDN (linear attention) en 30 capas. La torre de visión procesa imágenes y vídeo, y el modelo incorpora módulos MTP (multi-token prediction) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

La contribución de jnjn se centra en la cuantización y el servido, no en el entrenamiento. En v0.3 se cuantizaron las proyecciones de atención QSA a MXFP8 (E4M3, group_size 32, escalas de bloque e8m0), las proyecciones de entrada GDN (`in_proj_qkv`, `in_proj_z`) a MXFP8, y `out_proj` a NVFP4 (W4A16). En v0.4 se re-cuantizó `lm_head` de FP8 a NVFP4 (W4A16, group_size 16, escalas FP8-E4M3 y escala global FP32), reduciendo su huella de 500,2 MiB a 272,8 MiB. En v0.41 se restauraron los módulos MTP no-expertos a BF16 y se re-cuantizaron los 3072 tensores de expertos enrutados MTP a NVFP4 W4A4, corrigiendo un fallo que dejaba la aceptación de decodificación especulativa en 0%.

## Capacidades

- Generación de texto, razonamiento y matemáticas, con modo de razonamiento (reasoning) y etiquetas think.
- Generación de código y soporte de tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso.
- Procesamiento de imagen y vídeo (pipeline image-text-to-text, visión-lenguaje).
- Capacidades multilingües en en, zh, ja, ko, de, fr y es.
- Decodificación especulativa mediante MTP y DFlash2 (modelo draft complementario).
- Contexto largo de hasta 1M tokens.
- Versión sin censura (uncensored) según el modelo base de DealignAI.

## Casos de uso

- Servido local en DGX Spark: el modelo está optimizado para vLLM nativo en GB10/SM121a con caché KV en NVFP4, lo que permite desplegar un MoE de gran tamaño en un único dispositivo de escritorio con ~102 tok/s en prosa a un solo flujo.
- Asistente de código en producción: soporta tool calling y razonamiento multi-paso, adecuado para integrarse en pipelines de CI/CD y agentes de revisión de código.
- Análisis de documentos con imagen y texto: la torre de visión y el contexto de 1M tokens permiten procesar informes, capturas y vídeos junto con texto extenso en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de 1M tokens y soporte multilingüe en siete idiomas.
- Investigación en IA open source: la licencia por capas y la disponibilidad de pesos cuantizados permiten experimentar con decodificación especulativa (DFlash2, MTP) y comparar recetas de cuantización NVFP4/MXFP8.
- Generación de contenido multilingüe: traducción y redacción en en, zh, ja, ko, de, fr y es con un único modelo.
- Razonamiento matemático y científico: modo de razonamiento con límite de 32K tokens y recomendación de `repetition_penalty=1.1` para suprimir bucles de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K | 95,68% | 1319 muestras, temperatura 0, 16-way paralelo |
| BoolQ | 93,09% | 3270 muestras, temperatura 0, 16-way paralelo |
| GPQA-Diamond | 76,8% → 82,8% | Con `repetition_penalty=1.1`, límite de razonamiento 32K |

Rendimiento de servido medido el 2026-12-13 en DGX Spark con vLLM 0.35.0rc1 (`--perf-only`, pp=2048/tg=128, 3 ejecuciones):

| Configuración | c1 (tok/s) | c2 (tok/s) | c4 (tok/s) |
|---|---|---|---|
| DFlash2 (num_spec=3) | 102,4 | 141,0 | 205,0 |
| MTP=2 | 90,6 | 127,4 | 149,3 |
| Sin decodificación especulativa | 62,6 | 95,0 | 122,0 |

A profundidad 8192 (c1): DFlash2 91,6 tok/s, MTP=2 87,8 tok/s, sin spec 61,9 tok/s. Aceptación del draft con DFlash2 tras el fix de v0.41: 94,9% (longitud media de aceptación 2,90).

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo ocupa 61,1 GB en safetensors y el modelo está pensado para DGX Spark (GB10), por lo que se asume que cabe en la memoria unificada de ese dispositivo.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121a) validada; arquitecturas Blackwell en general por el uso de NVFP4.
- Cabe en GPU consumer: no confirmado; el tamaño del repo (61,1 GB) supera la VRAM de la mayoría de GPUs consumer, aunque podría caber en configuraciones con memoria unificada o múltiples GPUs.
- Opciones de despliegue: vLLM 0.35.0rc1.dev438 (build nativo `sunshinejnjn/qwen4-sm121a-native`), SGLang (librería declarada), plugin `qwen4-dflash-plugin` para la variante DFlash2.
- Latencia y throughput: ~102,4 tok/s en decodificación single-stream con DFlash2; 62,6 tok/s sin decodificación especulativa (c1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 | no disponible (MoE) | 1M | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face, 366 descargas |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | no disponible (MoE) | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | no disponible (MoE) | no disponible | no disponible | Hugging Face (modelo base original) |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia es por capas (`layered-dealignai-v0.3-apache-2.0-jnjn-additions`), con términos adicionales de jnjn; es obligatorio revisar el archivo LICENSE del modelo base de DealignAI antes de cualquier uso comercial.
- El modelo es una versión sin censura (uncensored): puede generar contenido que los modelos alineados rechazarían; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- El modelo está optimizado para DGX Spark (GB10/SM121a) y vLLM 0.35.0rc1; en otro hardware o versiones puede requerir ajustes o no funcionar.
- La decodificación especulativa con DFlash2 requiere el plugin `qwen4-dflash-plugin`; sin él, vLLM falla.
- Se recomienda `repetition_penalty=1.1` para evitar bucles de razonamiento; sin este ajuste, la precisión en GPQA-Diamond cae de 82,8% a 76,8%.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4
- Modelo base sin censura: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio GitHub (scripts y recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
