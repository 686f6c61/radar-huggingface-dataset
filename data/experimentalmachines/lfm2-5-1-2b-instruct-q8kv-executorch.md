# experimentalmachines/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-q8kv-ExecuTorch es una exportación cuantizada del modelo LiquidAI/LFM2.5-1.2B-Instruct (revisión `0f604ada3f76`) realizada por experimentalmachines para ejecutarse en CPU mediante ExecuTorch y el backend XNNPACK, con la caché KV almacenada en int8 en lugar de fp32. Está pensado para inferencia on-device en Android, con pesos, embeddings y activaciones cuantizados en formato 8da4w-gptq (8 bits con grupo de 4 y GPTQ).

La particularidad de esta variante es la compresión de la caché KV a int8, lo que reduce el consumo de memoria y acelera la decodificación en contextos largos manteniendo una calidad muy cercana a la versión con caché fp32. Se distribuyen cuatro ficheros `.pte` con ventanas de contexto fijas de 2k, 4k, 8k y 16k tokens, todos alrededor de 0,80-0,81 GB.

Es relevante porque demuestra una ruta práctica para llevar un modelo de 1.200 millones de parámetros a teléfonos móviles con decodificación de hasta 36,5 tok/s en ventanas cortas y 16 tok/s a 16k tokens, con métricas de calidad medidas frente al modelo original en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base: LiquidAI/LFM2.5-1.2B-Instruct); exportación ExecuTorch con backend XNNPACK |
| Parámetros totales | 1.200 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192 y 16.384 tokens (ventana fija por fichero `.pte`) |
| Tipos de cuantización | Pesos/embeddings/activaciones 8da4w-GPTQ; caché KV en int8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.pte` (ExecuTorch) para XNNPACK; repo de 3,2 GB |

## Arquitectura y entrenamiento

Esta ficha describe una exportación, no un entrenamiento nuevo. El modelo subyacente es LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1.200 millones de parámetros. Sobre él, experimentalmachines aplica cuantización 8da4w-GPTQ a pesos, embeddings y activaciones (idéntica a la usada en su exportación previa sin compresión de caché), y añade una caché KV almacenada en int8 en lugar de fp32. La anchura de la caché queda fijada dentro de cada fichero `.pte`, por lo que cada ventana de contexto requiere su propio artefacto.

La exportación se ejecuta con ExecuTorch 1.5.1 sobre CPU (XNNPACK) y requiere un runtime con los operadores personalizados de LLM (`llama::custom_quantized_sdpa`, `llama::update_cache`) y los kernels cuantizados. No se proporcionan datos sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (idiomas no detallados en la información disponible).
- Inferencia on-device en Android sobre CPU, sin GPU ni NPU.
- Decodificación con caché KV en int8, con ventanas de contexto configurables de 2k a 16k tokens.
- Ejecución mediante el runtime ExecuTorch con kernels cuantizados XNNPACK.
- Compatible con las apps openweights y ExecuServe para Android.
- Recuperación de información en contexto (retrieval) evaluada en 6 prompts por ventana.
- No se documentan tool calling, function calling, modo de razonamiento explícito, visión ni audio en la información disponible.

## Casos de uso

- Asistentes conversacionales en móvil sin conexión: el modelo cabe en ~1 GB de memoria de proceso y decodifica a 30-36 tok/s en ventanas de 2k-4k, adecuado para chats cortos en un teléfono de gama media-alta.
- Resumen de documentos locales en el dispositivo: con la ventana de 16k tokens se pueden procesar artículos o correos largos sin enviar datos a la nube, manteniendo 16 tok/s de decodificación.
- Búsqueda y respuesta sobre notas personales: la ventana de 8k con caché int8 reduce la memoria a ~1.074 MB frente a 1.212 MB en fp32, útil para apps de notas con recuperación de contexto.
- Autocompletado y redacción en teclados Android: la baja latencia en ventanas cortas (36,5 tok/s a 2k) permite sugerencias en tiempo real sin salir del dispositivo.
- Clasificación y extracción de entidades en local: modelos de 1.200 millones cuantizados a 8 bits son suficientes para tareas de etiquetado y extracción estructurada en pipelines móviles.
- Prototipado de agentes ligeros en Android: la exportación ExecuTorch se integra en apps Kotlin/Java mediante ExecuServe, útil para demos de asistentes con memoria de conversación acotada.
- Evaluación de cuantización en dispositivos reales: el repo incluye métricas de KL y de coincidencia de primer token frente al modelo fp32, útil para validar pipelines de compresión antes de desplegar.

## Benchmarks y rendimiento

Rendimiento medido en un POCO 2602BPC18G (MediaTek MT6991, 11,3 GB de RAM), ExecuServe 0.1.2, solo CPU, decodificación greedy, diciembre de 2026. Cada fichero fp32 se construyó con los mismos códigos de pesos.

| Ventana | Decode tok/s (fp32 → int8) | Prefill int8/fp32 | Retrieval (6) fp32/int8 | Memoria proceso MB (fp32/int8) |
|---|---|---|---|---|
| 2k | 30,9 → 36,5 (1,18x) | 1,03x | 5 / 5 | 1052 / 1020 |
| 4k | 23,2 → 30,8 (1,33x) | 1,02x | 5 / 5 | 1110 / 1038 |
| 8k | 15,7 → 23,4 (1,49x) | 0,98x | 4 / 4 | 1212 / 1074 |
| 16k | 8,8 → 16,0 (1,82x) | 1,09x | 2 / 1 | 1382 / 1114 |

Calidad medida en x86 con ExecuTorch 1.5.1 sobre el fichero de 2k y su gemelo con caché fp32, frente al modelo Hugging Face en fp32 (141 prompts held-out para el primer token y 1.639 tokens a lo largo de las respuestas del modelo fp32):

| Métrica | Caché int8 | Caché fp32 |
|---|---|---|
| Held-out: primer token de fp32 conservado | 83,0% | 85,1% |
| Held-out: KL media | 0,119 | 0,118 |
| A lo largo de respuestas: token de fp32 conservado | 89,9% | 89,4% |
| A lo largo de respuestas: KL media | 0,088 | 0,091 |

Las ventanas más largas comparten pesos y no se evaluaron por separado. Estas métricas son de primera elección y distribución sobre un conjunto pequeño, no de precisión en tareas.

## Requisitos de hardware

- Tamaño de cada fichero `.pte`: 0,80 GB (2k, 4k, 8k) y 0,81 GB (16k).
- Memoria de proceso en móvil: entre ~1.020 MB (2k) y ~1.114 MB (16k) con caché int8.
- Cabe en teléfonos Android de gama media-alta con ~8 GB de RAM o más; el dispositivo de referencia tiene 11,3 GB.
- GPU recomendadas: no aplica, la exportación es para CPU con XNNPACK; no se documenta soporte GPU/NPU.
- Despliegue: runtime ExecuTorch 1.5.1 o superior con `llama::custom_quantized_sdpa`, `llama::update_cache` y kernels cuantizados; apps openweights y ExecuServe para Android.
- ExecuServe anterior a 0.1.4 estima la memoria como si la caché fuese fp32 y puede rechazar ventanas largas que sí caben.
- Throughput medido: hasta 36,5 tok/s en 2k y 16,0 tok/s en 16k en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| experimentalmachines/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch | 1,2B | 2k-16k (fijo por fichero) | `.pte` ExecuTorch, 8da4w-GPTQ, KV int8 | lfm1.0 | On-device Android, CPU XNNPACK |
| experimentalmachines/LFM2.5-1.2B-Instruct-ExecuTorch | 1,2B | no disponible | `.pte` ExecuTorch, 8da4w-GPTQ, KV fp32 | lfm1.0 | Misma base sin compresión de caché; ~1,18x-1,82x más lento en decodificación |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | safetensors (Hugging Face) | lfm1.0 | Modelo original en fp32; referencia de calidad |
| Otros modelos on-device de ~1B en ExecuTorch | ~1B | variable | `.pte` | variable | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Licencia lfm1.0 ("other"): es una derivada cuantizada del modelo base y se distribuye bajo los mismos términos; conviene revisar `LICENSE` antes de uso comercial.
- La ventana de contexto está fijada en el fichero: no se puede ampliar en tiempo de ejecución sin cambiar de artefacto `.pte`.
- La calidad se evaluó solo sobre el fichero de 2k; las ventanas de 4k, 8k y 16k no tienen evaluación de calidad separada.
- El retrieval a 16k cae a 1 acierto de 6 en int8 frente a 2 de 6 en fp32, con solo 6 prompts por ventana, por lo que la varianza es alta.
- Riesgo de alucinación propio de un modelo de 1.200 millones de parámetros; no se han publicado evaluaciones de tareas (MMLU, HumanEval, etc.).
- Idiomas soportados no disponibles en la información proporcionada.
- Requiere un runtime ExecuTorch con operadores personalizados de LLM; versiones antiguas de ExecuServe pueden rechazar ventanas largas por sobrestimar la memoria.
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Exportación previa con caché fp32: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-ExecuTorch
- App openweights: https://github.com/alpharomercoma/openweights
- Ficheros `.pte`: `xnnpack/LFM2.5-1.2B-Instruct-q8kv-8da4w-gptq-2k.pte`, `-4k.pte`, `-8k.pte`, `-16k.pte`
- Licencia: `LICENSE` en el repositorio
