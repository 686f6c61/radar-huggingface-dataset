# kingjones777/Ling-3.0-flash-VL-MTP-ROCmFP4-GGUF

## Resumen

Ling-3.0-flash-VL es un modelo multimodal nativo de la familia Ling-3.0 desarrollada por inclusionAI, con 124.414.211.552 parámetros totales y 5,5B activos, lo que indica una arquitectura de mezcla de expertos (MoE). Esta ficha describe una cuantización comunitaria publicada por kingjones777 en formato GGUF y optimizada con el formato ROCmFP4 para GPUs AMD con arquitectura gfx1151 (Strix Halo), en concreto el Ryzen AI Max+ 395 con Radeon 8060S y 128 GiB de memoria unificada.

La aportación principal de esta versión es doble. Por un lado, aplica una cuantización de 4 bits específica para AMD (ROCmFP4, entre 4,25 y 4,5 bits por peso, con routers mantenidos en FP32), reduciendo los pesos a unos 66-72 GB según el nivel de fidelidad. Por otro, injerta una cabeza de predicción multi-token (MTP) procedente del modelo hermano de solo texto, junto con una corrección en el servidor que permite usar MTP e imágenes simultáneamente, combinación que no funciona en llama.cpp estándar.

El modelo es relevante para quienes despliegan modelos multimodales grandes en hardware AMD de memoria unificada: permite ejecutar un MoE de 124B en una única SoC con decodificación especulativa y mediciones reales de rendimiento (prefill y decode por backend) sobre los archivos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con capas recurrentes y cabeza de predicción multi-token (MTP) injertada; cuantización GGUF para llama.cpp |
| Parámetros totales | 124.414.211.552 |
| Parámetros activos | 5,5B (según la model card) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de servidor usan `-c 8192`) |
| Tipos de cuantización | ROCmFP4 de 4 bits: 4,25 bpw (una escala por 32 pesos) y 4,5 bpw (dos escalas por 32 pesos); routers en FP32; proyección multimodal en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (variantes con y sin MTP, más archivo `mmproj` BF16 para imágenes) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-flash-VL, un modelo multimodal nativo (pipeline `image-text-to-text`) con 124B parámetros totales y 5,5B activos, lo que corresponde a una arquitectura MoE con capas recurrentes y expertos compartidos. La model card de esta cuantización menciona explícitamente "experts", "attention", "recurrent layers", "shared experts" y "feed-forward layers" como componentes cuantizados.

Sobre el modelo base, el autor de la cuantización injerta una cabeza de predicción multi-token (MTP) tomada del modelo hermano de solo texto `inclusionAI/Ling-3.0-flash`, que sí la incluye. Además, aplica una corrección en el servidor que permite que MTP y el procesamiento de imágenes funcionen a la vez. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información proporcionada; la innovación técnica documentada es la cuantización ROCmFP4 para AMD y la integración de decodificación especulativa vía MTP.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno en formato chat.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text) mediante el archivo `mmproj`, que es obligatorio para entradas de imagen.
- Decodificación especulativa mediante la cabeza MTP injertada, con aceptación medida de 0,722 en la primera posición cuando se usa `--spec-draft-n-max 1`.
- Compatibilidad con el formato Jinja para plantillas de chat (`--jinja` en llama-server).
- Ejecución en GPUs AMD gfx1151 (Ryzen AI Max 395 / Radeon 8060S) con backends ROCm y Vulkan.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo gestiona diálogos con imágenes usando `llama-server` con `--mmproj` y plantilla Jinja, con un rendimiento de decodificación de en torno a 35-40 tokens/s en una SoC Strix Halo.
- Análisis de capturas y documentos en un escritorio AMD: al combinarse MTP con visión mediante la corrección del servidor, se pueden procesar imágenes y generar respuestas en la misma sesión sin perder la aceleración de decodificación.
- Agentes de larga conversación: las capas recurrentes y los 5,5B parámetros activos reducen el coste de decodificación por token frente a un modelo denso de tamaño similar, lo que favorece turnos encadenados.
- Procesamiento por lotes de prompts largos: usando el backend ROCm0, con mejor prefill (560,5 tok/s en STRIX_LEAN) y sin MTP si no se necesita decodificación especulativa, se pueden tramitar documentos extensos con mayor rapidez.
- Despliegue optimizado para memoria unificada: las variantes FAST y STRIX_LEAN (66-68 GB) caben en 128 GiB de memoria unificada del Ryzen AI Max+ 395, permitiendo inferencia local de un MoE de 124B.
- Selección de rendimiento según carga: en cargas de chat dominadas por decodificación se recomienda el backend Vulkan0 (hasta 40,43 tok/s en FAST), y en cargas dominadas por prefill el backend ROCm0.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor corresponden a perplexity (wikitext-2, `wiki.test.raw`, 20 chunks, `-c 2048 -b 2048`, backend ROCm0) y velocidad de servidor (659 tokens de prompt, 128 generados, MTP con `n-max 1`), realizadas en un Ryzen AI Max+ 395.

| Archivo | Tamaño (bytes) | PPL ↓ (ROCm0) | ROCm0 PP / TG (tok/s) | Vulkan0 PP / TG (tok/s) |
|---|---:|---:|---:|---:|
| MTP-Q4_0-ROCmFP4-STRIX_LEAN.gguf | 68.136.568.224 | 9,2579 ±0,208 | 560,5 / 35,03 | 413,4 / 38,04 |
| MTP-Q4_0-ROCmFP4-FAST.gguf | 67.934.440.864 | 9,4640 ±0,213 | 541,8 / 36,33 | 402,7 / 40,43 |
| MTP-Q4_0-ROCmFP4-COHERENT.gguf | 72.123.718.560 | 10,0590 ±0,233 | 506,1 / 34,46 | 404,6 / 38,14 |
| Q4_0-ROCmFP4-STRIX_LEAN.gguf (sin MTP) | 66.492.905.984 | — | — | — |
| mmproj-Ling-3.0-flash-VL-BF16.gguf | 878.174.144 | — | — | — |

Efecto de la configuración MTP sobre STRIX_LEAN en ROCm0 (prompt de 337 tokens, 160 generados):

| Ajuste MTP | Decode (tok/s) | Variación | Aceptación del borrador |
|---|---:|---:|---:|
| Desactivado | 33,29 | — | — |
| `--spec-draft-n-max 1` | 37,58 | +12,9% | 0,722 |
| `--spec-draft-n-max 2` | 31,92 | −4,1% | 0,475 |
| `--spec-draft-n-max 3` | 30,62 | −8,0% | 0,369 |

El MTP también penaliza el prefill (de 576,7 a 534,3 tok/s, −7,4%). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM (o memoria unificada) estimada: entre 66,5 y 72,1 GB para los archivos principales, más 0,88 GB del `mmproj` BF16 si se usan imágenes; el repositorio completo ocupa 275,6 GB.
- Hardware de referencia: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GiB de memoria unificada, que es la plataforma para la que se creó esta cuantización.
- No es viable en GPUs de consumo con menos de 24-32 GB de VRAM; las cuantizaciones publicadas no caben en tarjetas como RTX 4090.
- Despliegue: llama.cpp / llama-server con backend ROCm (ROCm0) o Vulkan (Vulkan0). No se documentan otras opciones (vLLM, Ollama, TGI) para esta cuantización.
- Latencia y throughput medidos: prefill 560,5 tok/s (ROCm0) y decodificación entre 35,03 y 40,43 tok/s según tier y backend, con MTP `n-max 1`.
- Nota de la model card: una sola hebra de CPU ocupada altera de forma medible las mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-VL (esta cuantización) | 124B totales / 5,5B activos | No disponible | PPL 9,2579 en STRIX_LEAN; ~35-40 tok/s decode en Strix Halo | MIT | GGUF community en Hugging Face |
| inclusionAI/Ling-3.0-flash (base de solo texto) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| inclusionAI/Ling-3.0-flash-VL (base multimodal) | 124B (metadatos del Hub) | No disponible | No disponible | Esta cuantización declara MIT; licencia del base no confirmada | Hugging Face |

No se dispone en la información proporcionada de modelos alternativos comparables de la misma familia con datos suficientes para una comparativa de rendimiento más detallada.

## Limitaciones y advertencias

- La cuantización está optimizada específicamente para AMD gfx1151 (Strix Halo); ROCmFP4 es un formato nuevo que Hugging Face aún no reconoce, por lo que la etiqueta de precisión del repositorio puede mostrar un número distinto al real.
- El tier COHERENT, pese a ser el más grande (4,53 bpw), obtiene peor PPL (10,0590) y es más lento que STRIX_LEAN: no debe asumirse como el de mayor calidad.
- MTP con `--spec-draft-n-max` superior a 1 degrada el rendimiento por debajo de ejecutar sin MTP en este modelo.
- El uso de MTP reduce el prefill un 7,4%, lo que penaliza trabajos de prompts largos.
- El repo completo ocupa 275,6 GB; es necesario descargar solo los archivos relevantes.
- No se dispone de datos sobre sesgos, idiomas soportados, longitud de contexto real ni calidad en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede verificar el rendimiento general del modelo base desde esta ficha.
- Uso comercial permitido según la licencia MIT declarada en el repositorio de la cuantización, pero la licencia del modelo base inclusionAI/Ling-3.0-flash-VL no se confirma en la información disponible y conviene verificarla antes de producción.
- Mayor riesgo de alucinación derivado de una cuantización de 4 bits y de la naturaleza multimodal; no se han publicado evaluaciones específicas de fidelidad en esta cuantización.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/kingjones777/Ling-3.0-flash-VL-MTP-ROCmFP4-GGUF
- Modelo base multimodal: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Modelo hermano de texto (fuente del injerto MTP): https://huggingface.co/inclusionAI/Ling-3.0-flash
