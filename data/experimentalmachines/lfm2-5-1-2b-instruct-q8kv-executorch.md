# experimentalmachines/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-q8kv-ExecuTorch es una exportación cuantizada del modelo LiquidAI/LFM2.5-1.2B-Instruct (revisión `0f604ada3f76`) preparada por experimentalmachines para ejecutarse en CPU mediante ExecuTorch con el backend XNNPACK y la caché KV almacenada en int8 en lugar de fp32. Los pesos, embeddings y activaciones siguen la cuantización del export previo del mismo autor (esquema 8da4w con GPTQ), con lo que el modelo completo ocupa en torno a 0,80-0,83 GB según la ventana de contexto elegida.

El modelo resuelve la inferencia en dispositivo (on-device) de un LLM conversacional de 1,2B parámetros en Android o equipos x86 sin acelerador, manteniendo una ventana de contexto configurable en el archivo (2k, 4k, 8k, 16k o 32k tokens). La innovación principal es la caché KV en int8, que reduce el consumo de memoria y acelera la decodificación a contexto largo: en una prueba con un POCO con MediaTek MT6991, el decodificado pasa de 30,9 a 36,5 tok/s a 2k y de 3,7 a 10,8 tok/s a 32k (hasta 2,85x), con un coste de calidad medido (KL medio de 0,119 frente a 0,118 del cache fp32 en 141 prompts).

Es relevante ahora porque permite desplegar un modelo de instrucciones razonablemente capaz en movilidad con menos de 1 GB de memoria de proceso a 32k de contexto (1.236 MB frente a 1.782 MB con cache fp32), aunque la propia model card advierte de que la recuperación a ventana completa a 32k es nula en sus pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LiquidAI LFM2.5), exportada a ExecuTorch con backend XNNPACK para CPU |
| Parametros totales | 1,2B (según nombre del modelo base LFM2.5-1.2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (archivos .pte separados con ventana fija de 2.048, 4.096, 8.192, 16.384 o 32.768 tokens) |
| Tipos de cuantizacion | Pesos/embeddings/activaciones 8da4w con GPTQ; cache KV en int8 (ancho fijo dentro del archivo) |
| Idiomas soportados | no disponible |
| Licencia | other (lfm1.0), derivada de LiquidAI/LFM2.5-1.2B-Instruct |
| Formato de pesos | ExecuTorch `.pte` (archivos XNNPACK) |

Otros datos relevantes: tamaño del repositorio 4,0 GB, librería `executorch`, pipeline `text-generation`, 58 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es un transformer LFM2.5 de 1,2B parámetros de LiquidAI, afinado para instrucciones. Esta ficha no redistribuye el modelo original: lo exporta ejecutable para ExecuTorch, con Kernels XNNPACK y las operaciones custom `llama::custom_quantized_sdpa` y `llama::update_cache`. La cuantización aplicada a pesos, embeddings y activaciones es de tipo 8da4w (activaciones int8, pesos int4) generada con GPTQ, siguiendo el export sin o sin caché int8 del mismo autor.

La diferencia técnica con el export fp32 es la caché KV: en lugar de almacenar las claves y valores en fp32, se guardan en int8, lo que reduce el crecimiento de memoria con la longitud de contexto y acelera la decodificación a contextos largos (1,18x a 2k hasta 2,85x a 32k según las mediciones del autor). El prefill apenas cambia (ratio int8/fp32 entre 0,98x y 1,09x). La ventana de contexto está fijada en tiempo de compilación dentro de cada `.pte`, por lo que existe un archivo por longitud máxima. No se publican detalles de datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO para el modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional e instrucciones en modo chat.
- Decodificación autoregresiva con caché KV en int8 para diálogos multi-turno.
- Operación en CPU sin GPU mediante XNNPACK, orientada a móviles Android y equipos x86.
- Ejecución con ventana seleccionable (2k, 4k, 8k, 16k, 32k) según los requisitos de contexto.
- Integración con apps Android que incorporen el runtime ExecuTorch (por ejemplo, ExecuServe u openweights).
- Razonamiento, código, matemáticas, multilingüismo, tool calling o capacidades agénticas: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en Android: integrar el `.pte` en una app con ExecuServe u openweights para responder en local sin conexión, usando la ventana de 2k (0,80 GB) por su velocidad de decodificación (~30-36 tok/s en el dispositivo de prueba).
- Resumen de notas y chats largos en el propio teléfono: emplear la ventana de 8k o 16k para procesar hilos de mensajes o documentos, aceptando la caída de tok/s a contexto profundo (15,7-23,4 tok/s a 8k, 8,8-16,0 tok/s a 16k).
- Autocompletado y sugerencia de texto en aplicaciones de escritura para x86/CPU: el prefill se mantiene estable (ratio ~1,0x) y la caché int8 reduce la memoria del proceso frente al export fp32.
- Prototipado de agentes locales con presupuesto de memoria reducido: a 32k de contexto, el proceso ocupa 1.236 MB frente a 1.782 MB con cache fp32, útil en dispositivos con RAM ajustada (el dispositivo de referencia tiene 11,3 GB).
- Investigación sobre cuantización de caché KV: la ficha publica métricas de fidelidad (KL medio y tasa de preservación del primer token) que sirven de referencia para comparar técnicas de compresión de caché.
- Despliegue embebido en CPUs ARM/x86 para productos con requisitos de privacidad (datos que no salen del dispositivo) y sin GPU dedicada, con pesos en un solo ejecutable de 0,80-0,83 GB.
- Evaluación de pipelines de control de calidad de cuantización: comparar los archivos q8kv con sus gemelos fp32 para validar el impacto de la caché int8 en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica, en su lugar, métricas de fidelidad y rendimiento en un dispositivo de referencia.

Calidad en el archivo de 2k frente al modelo Hugging Face fp32 (141 prompts held-out, 1.639 tokens de las respuestas del modelo fp32, x86 con ExecuTorch 1.5.1):

| Métrica | Cache int8 | Cache fp32 |
|---|---|---|
| Primer token coincidente (held-out) | 83,0% | 85,1% |
| KL medio (held-out) | 0,119 | 0,118 |
| Token coincidente a lo largo de respuestas | 89,9% | 89,4% |
| KL medio (respuestas) | 0,088 | 0,091 |

Rendimiento en POCO 2602BPC18G (MediaTek MT6991, 11,3 GB RAM, ExecuServe 0.1.2, decodificación greedy):

| Ventana | Decodificado tok/s fp32 → int8 | Prefill int8 / fp32 | Recuperación de 6 fp32 / int8 | Memoria de proceso MB fp32 / int8 |
|---|---|---|---|---|
| 2k | 30,9 → 36,5 (1,18x) | 1,03x | 5 / 5 | 1052 / 1020 |
| 4k | 23,2 → 30,8 (1,33x) | 1,02x | 5 / 5 | 1110 / 1038 |
| 8k | 15,7 → 23,4 (1,49x) | 0,98x | 4 / 4 | 1212 / 1074 |
| 16k | 8,8 → 16,0 (1,82x) | 1,09x | 2 / 1 | 1382 / 1114 |
| 32k | 3,7 → 10,8 (2,85x) | 1,02x | 0 / 0 | 1782 / 1236 |

La gate del autor (primer token fp32 conservado) se supera 12 de 12 en todos los archivos.

## Requisitos de hardware

- VRAM/GPU: no requiere GPU; el export está pensado para CPU con XNNPACK.
- Tamaño de archivo: 0,80 GB (2k, 4k y 8k), 0,81 GB (16k) y 0,83 GB (32k).
- Memoria de proceso medida en un POCO 2602BPC18G con MediaTek MT6991 y 11,3 GB de RAM: entre 1.020 MB (2k) y 1.236 MB (32k) con cache int8; el export fp32 llega a 1.782 MB a 32k.
- GPU recomendadas: no aplica. Encaja en GPU de consumo y edge (ARM, x86) si se dispone de runtime ExecuTorch.
- Opciones de despliegue: ExecuTorch 1.5.1 o superior con las custom ops `llama::custom_quantized_sdpa` y `llama::update_cache`; apps que las incluyan: ExecuServe (version 0.1.4 o superior para evitar estimaciones de memoria incorrectas) y openweights. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el dispositivo de referencia, decodificado de 30,9-36,5 tok/s a 2k y 3,7-10,8 tok/s a 32k; prefill igual o ligeramente superior al export fp32 (ratios 0,98x-1,09x).
- Advertencia de medición: durante la mayoría de llamadas de velocidad a 32k había otra aplicación en primer plano, y el ratio de prefill a 32k proviene de un único par ejecutado con el teléfono inactivo; el autor señala que una única respuesta fallida altera mucho esas celdas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Diferencias clave |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-q8kv-ExecuTorch (este) | 1,2B | 2k-32k (fijo por archivo) | `.pte` / ExecuTorch XNNPACK, cache KV int8 | lfm1.0 (other) | Cache KV int8, solo CPU, proceso de 1.020-1.236 MB |
| experimentalmachines/LFM2.5-1.2B-Instruct-ExecuTorch | 1,2B | no disponible | `.pte` / ExecuTorch, cache KV fp32 | lfm1.0 (other) | Misma cuantización de pesos 8da4w GPTQ; cache fp32 más lenta a contexto largo y mayor memoria (hasta 1.782 MB a 32k) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | Pesos Hugging Face (formato no disponible en la ficha) | lfm1.0 | Modelo base fp32; sirve como referencia de calidad (KL) frente a los exports |

## Limitaciones y advertencias

- La recuperación de información a ventana completa a 32k es nula en las pruebas del autor (0 de 6 prompts en ambos caches); no conviene confiar en la ventana completa para tareas de recall.
- A 16k la recuperación empeora con cache int8 (1 de 6 frente a 2 de 6 con fp32), aunque la muestra es pequeña y un solo fallo mueve el resultado.
- Las métricas de calidad publicadas son de primer token y distribución (KL) sobre 141 prompts held-out y 1.639 tokens; no son medidas de precisión en tareas (MMLU, HumanEval, etc.).
- La ventana de contexto está fijada dentro de cada archivo `.pte`; no se puede ampliar en tiempo de ejecución sin generar o descargar otro archivo.
- El runtime debe incluir las operaciones custom de ExecuTorch (`llama::custom_quantized_sdpa`, `llama::update_cache`) y kernels cuantizados; versiones de ExecuServe anteriores a 0.1.4 calculan mal la memoria y pueden rechazar ventanas largas que cabrían.
- El archivo de 4,0 GB del repositorio incluye los cinco `.pte` y las licencias; para desplegar solo se necesita uno.
- Riesgo de alucinación, sesgos, cobertura idiomática y calidad fuera de los prompts evaluados: no disponibles en la información proporcionada.
- Licencia: lfm1.0 (other), condiciones no reproducidas en la información disponible; es obligatorio revisar el archivo `LICENSE` antes de uso comercial.
- Rendimiento medido en un solo dispositivo Android (MediaTek MT6991) y x86; puede variar en otros SoC y runtimes.
- El modelo tiene 58 descargas y 0 likes en la plataforma, y los archivos se actualizaron por última vez el 23-12-2026; se trata de una publicación reciente con bajo historial de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Export sin cache KV en int8: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-ExecuTorch
- Repositorio openweights: https://github.com/alpharomercoma/openweights
- Licencia (dentro del repo): LICENSE
