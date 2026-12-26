# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark es un repositorio del usuario momokokong que no contiene pesos de un modelo, sino un binario CUDA precompilado para arquitectura `aarch64` (SM 12.1a, CUDA 13.1.115) junto con un parche de código que modifica el motor de inferencia `andginja/spark.cu` en su versión v9.0 (commit `8957915333`). El objetivo es servir el modelo multimodal NemoChonk-Nano-95B-A7B-Heretic (basado en la familia Mistral 5, con 95.000 millones de parámetros totales y 7.000 millones activos) sobre una única NVIDIA DGX Spark con 128 GB de memoria unificada LPDDR5X, aplicando tres mejoras locales centradas en OCR de visión, manejo de errores HTTP en inferencia multimodal y una lista corta de tokens para escritura CJK, símbolos y emojis.

Las mejoras declaradas por el autor incluyen una ganancia del 34,7 % en generación de prosa en chino tradicional (de 76,64 a 103,21 tok/s), un 17,3 % en OpenClaw en chino tradicional con emojis, un 14,8 % en la métrica Tech2Wild C1 (de 100,72 a 115,63 tok/s), una mejora de 3,26 veces en la caché de prefijo templada de 8K (de 184,0 ms a 56,4 ms) y unos 14 GiB adicionales de memoria disponible en el sistema (pasando de unos 33,5–34,3 GiB a 47,4–49,0 GiB de `MemAvailable`).

Este repositorio es relevante ahora porque demuestra que un modelo de 95B con decodificación especulativa EAGLE3 puede ejecutarse en hardware de escritorio con memoria unificada si se combina con cuantización agresiva del trunk y un drafter específico, y porque el autor publica un binario ya compilado y verificado con suma SHA-256 para evitar compilaciones locales en ARM64. El propio autor indica que la versión v9.0 está superada por `spark.cu v10.0.2`, disponible en otro repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Mistral 5, Mixture of Experts) con decodificación especulativa EAGLE3 de 3 taps |
| Parámetros totales | 95B (según el nombre del modelo base) |
| Parámetros activos | 7B (según el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (configuración `max_seq=262144` en el benchmark); caché KV configurada con 2.097.152 tokens |
| Tipos de cuantización | FP8 para el encoder de visión Pixtral (1,67 GiB); cuantización del trunk no detallada en la model card |
| Idiomas soportados | Chino tradicional (optimizado), inglés, japonés (fallback a 262K), coreano, cirílico y árabe (fallback automático a ventana completa de 262K) |
| Licencia | MIT para el código del motor y parches; los pesos no se redistribuyen aquí y se descargan por separado bajo la Licencia Open-Weight del Ecosistema Mistral 5 |
| Formato de pesos | No se redistribuyen pesos; el repositorio contiene un binario `aarch64` (`bin/spark-cu-v9-visfix-cjk-aarch64-sm121a-cu131`) y un archivo `spectral_w1_hw1_v9.bin` de 63 MiB |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: empaqueta un binario CUDA compilado para `sm_121a` (arquitectura NVIDIA GB10) que ejecuta el modelo NemoChonk-Nano-95B-A7B-Heretic sobre el motor `spark.cu`. La arquitectura subyacente es un transformer Mixture of Experts de Mistral 5 con 95B de parámetros totales y 7B activos, extendido con un encoder de visión Pixtral para tareas multimodales y con un drafter EAGLE3 de 3 taps que acelera la decodificación especulativa.

Los tres parches locales portados sobre `spark.cu` v9.0 son: primero, una corrección de OCR en visión Pixtral basada en remuestreo `cv2 INTER_CUBIC` con `a = -0.75` y propagación del campo `PrefillResult::effective_prompt_tokens`; segundo, la ampliación de `d_img_positions_` de 8.192 a 65.536 posiciones para admitir múltiples imágenes, junto con el envío de un mensaje JSON de error HTTP 500 o de fragmento SSE limpio cuando falla el planificador o el prefill; y tercero, una lista corta de tokens Band 0 con cuatro segmentos para CJK, símbolos y emojis (`Band 0 = 156.546`, `MTP hot = 80.939`, con KL de trunk 0,000) y caída automática a la ventana completa de 262K en japonés, coreano, cirílico y árabe.

El entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO) no está documentado en la información proporcionada. El autor menciona que el estado no censurado ("uncensored") y el soporte de *tool calling* se mantienen con paridad respecto a versiones anteriores, sin detallar el proceso de ajuste.

## Capacidades

- Generación de texto y prosa en chino tradicional, inglés y japonés con rendimiento medido en tok/s.
- Razonamiento de múltiples pasos y soporte de *tool calling* / *function calling* (verificado como PASS en el benchmark A/B).
- Capacidad de visión mediante encoder Pixtral, con soporte de OCR validado en capturas de pantalla (`4/4` PASS con `fp8=1`, y `misses=[]` en la prueba de captura en vivo).
- Capacidad multimodal con múltiples imágenes: la ventana ampliada a 65.536 posiciones de imagen permite adjuntar varias imágenes en una misma petición.
- Decodificación especulativa EAGLE3 de 3 taps con drafter específico para chino tradicional y *tool calling*.
- Caché de prefijo para reutilización de prompts largos (mejora de 3,26 veces en prefijo templado de 8K).
- Atención de ventana larga de hasta 262.144 tokens con caché KV de 2.097.152 tokens, activable como fallback para idiomas no cubiertos por la lista corta Band 0.
- Ejecución en una sola GPU con memoria unificada de 128 GB, sin redistribución de pesos en este repositorio.
- Salida sin censura ("uncensored") según el autor.

## Casos de uso

- Servicio de chat multimodal en chino tradicional con OCR: el modelo puede procesar capturas de pantalla de aplicaciones y responder sobre el contenido extraído, ya que el parche de visión corrige el remuestreo y propaga las posiciones efectivas de tokens de imagen.
- Automatización con OpenClaw en chino tradicional con emojis: el benchmark `openclaw_zh_emoji_t1` mide 78,70 tok/s medianos y 83,30 tok/s de pico, lo que lo hace adecuado para agentes que responden en chats con escritura mixta CJK y emojis.
- Asistente de código en inglés y chino: las pruebas `zh_code_t1` (85,58 tok/s) y `en_code_t0` (93,60 tok/s) muestran rendimiento suficiente para autocompletado o generación en pipelines de CI/CD con *tool calling*.
- Procesamiento por lotes de documentos con múltiples imágenes en una petición: la ampliación de `d_img_positions_` a 65.536 permite adjuntar varias páginas o capturas en una sola inferencia sin reiniciar el proceso.
- Servicio multilingüe con fallback automático: para consultas en japonés, coreano, cirílico o árabe el motor cae a la ventana completa de 262K, de modo que un servicio público puede atender esos idiomas con degradación de latencia controlada (japonés medido a 69,94 tok/s).
- Despliegue de ventana larga con caché de prefijo: con 262.144 tokens de contexto y 2.097.152 de caché KV, es apto para resumir o consultar documentos extensos con reutilización de prefijos compartidos, que rinde a 141.123 tok/s en prefijo templado de 8K.
- Evaluación y benchmarking de cuantización: la métrica Tech2Wild C1 (115,63 tok/s medianos en 10 categorías) y las pruebas unitarias bit-exactas facilitan validar regresiones al cambiar cuantización o drafter.
- Atención concurrente de baja latencia: el benchmark `conc_4_zh` mide 131,51 tok/s agregados con cuatro flujos simultáneos, lo que permite atender varias conversaciones a la vez en un único DGX Spark.

## Benchmarks y rendimiento

Benchmark A/B realizado por el autor en una DGX Spark (GB10, sm_121a, 128 GB UMA) con los mismos pesos y el mismo drafter `eagle3_v7_heretic_zhtw_oc.safetensors`, `max_seq=262144`, `kv_tokens=2097152`, `max_batch=8`:

| Métrica | v7-lossless (Run 3) | v9-lossless (Run 4) | Delta |
|---|---:|---:|---:|
| `zh_prose_low_t0` (mediana / pico) | 76,64 / 77,95 tok/s | 103,21 / 104,32 tok/s | +34,7 % |
| `zh_prose_high_t0` | 65,97 tok/s | 79,13 tok/s | +19,9 % |
| `openclaw_zh_emoji_t1` (mediana / pico) | 67,08 / 72,26 tok/s | 78,70 / 83,30 tok/s | +17,3 % |
| `zh_code_t1` | 74,39 tok/s | 85,58 tok/s | +15,0 % |
| `en_code_t0` | 80,02 tok/s | 93,60 tok/s | +17,0 % |
| `ja_fallback_t0` | 62,09 tok/s | 69,94 tok/s | +12,6 % |
| `conc_4_zh` (4 flujos agregados) | 118,31 tok/s | 131,51 tok/s | +11,2 % |
| Tech2Wild C1 mediana (10 categorías) | 100,72 tok/s | 115,63 tok/s | +14,8 % |
| Prefill en frío 8K (7.957 tokens) | 1.709,6 ms (4.654 tok/s) | 1.398,1 ms (5.691 tok/s) | +22,3 % |
| Caché de prefijo templada 8K | 184,0 ms (43.252 tok/s) | 56,4 ms (141.123 tok/s) | 3,26× |
| `MemAvailable` (128 GB UMA) | 33,5–34,3 GiB | 47,4–49,0 GiB | +13,8 a +14,7 GiB |
| RSS del proceso | 1.031 MiB | 702 MiB | -32 % |
| OCR de visión Pixtral (`fp8=1`, 1,67 GiB) | 4/4 PASS | Single/Adjacent/OC PASS (`oc +30 %`); captura en vivo `misses=[]` | — |
| Tool calling y uncensored | PASS | PASS | Paridad |

Pruebas unitarias declaradas: `test_spec_tree` pasó 4/4 (idéntico bit a bit); la prueba ascendente `test_suffix_automaton` tiene una discrepancia preexistente en la línea 79 (`d4.match_len == 4 && d4.len == 5`).

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos en la información disponible. La versión `v10.0.2`, que el autor declara superadora, reporta +17,4 % en Tech2Wild C1 (115,6 → 135,7 tok/s), +13,2 % en OpenClaw `zh-TW+Emoji`, 4/4 OCR de visión (+27,1 % en decodificación posterior a visión) y una caché de prefijo de imagen de 397/505 tokens (PR #6), con 0 archivos de cuantización adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio documenta `MemAvailable` de 47,4–49,0 GiB sobre 128 GB de memoria unificada LPDDR5X en la DGX Spark, con el encoder de visión Pixtral FP8 ocupando 1,67 GiB y un RSS de proceso de 702 MiB.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (`sm_121a`, CUDA 13.1.115); el binario es `aarch64` y no es portable a GPUs x86 sin recompilar.
- Cabe en GPU de consumo: no; el hardware objetivo es una estación con 128 GB de memoria unificada. No se documenta encapsulamiento en RTX 4090 ni similares.
- Opciones de despliegue: ejecución del binario `spark-cu-v9-visfix-cjk-aarch64-sm121a-cu131` mediante `scripts/launch_heretic_v9.sh` con las variables `MODEL_DIR`, `SPECTRAL_HFILE` y `EAGLE3_FILE`; el binario se verifica con `sha256sum -c SHA256SUMS.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill en frío de 7.957 tokens en 1.398,1 ms (5.691 tok/s); caché de prefijo templada de 8K en 56,4 ms (141.123 tok/s); decodificación de 69,94 a 104,32 tok/s según tarea e idioma; 131,51 tok/s agregados con 4 flujos concurrentes.
- Limitaciones de cuantización: se documenta FP8 para visión; el resto de cuantizaciones del trunk no está detallado.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Heretic-spark-cu-v9 | 95B / 7B | 262.144 | Tech2Wild C1 115,63 tok/s; `zh_prose_low` 103,21 tok/s | MIT (motor) y licencia del ecosistema Mistral 5 (pesos) | Repositorio de binarios; pesos descargados aparte |
| NemoChonk-Nano-95B-Heretic-spark-cu-v7 | 95B / 7B | 262.144 | Tech2Wild C1 100,72 tok/s; `zh_prose_low` 76,64 tok/s | Igual que v9 | Repositorio previo del autor |
| NemoChonk-Nano-95B-Heretic-spark-cu-v10 | 95B / 7B | no disponible | Tech2Wild C1 135,7 tok/s; OpenClaw +13,2 % | Igual que v9 | Repositorio del autor; versión superadora |
| NemoChonk-Nano-95B-A7B-Heretic (modelo base) | 95B / 7B | no disponible | no disponible | Licencia Mistral 5 Ecosystem Open-Weight | Repositorio de pesos separado |

La comparativa con modelos de terceros de la misma categoría no está disponible en la información proporcionada; los únicos términos de comparación son las versiones v7, v9 y v10 del mismo autor.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo (tamaño 0,0 GB); sin el directorio del modelo base `NemoChonk-Nano-95B-A7B-Heretic`, el drafter EAGLE3 y el archivo `spectral_w1_hw1_v9.bin`, el binario no puede ejecutarse.
- El binario está compilado únicamente para `aarch64` con `sm_121a` y CUDA 13.1.115; no es compatible con GPUs x86 ni con arquitecturas NVIDIA anteriores sin recompilación.
- El autor declara que la versión v9.0 está superada por `spark.cu v10.0.2`; recomienda usar v10 si se prioriza rendimiento y quedarse en v9 si se necesita `MemAvailable` de unos 47,5 GiB frente a unos 25,5 GiB.
- El soporte de la lista corta Band 0 se limita a chino tradicional, símbolos y emojis; en japonés, coreano, cirílico y árabe se activa automáticamente la ventana completa de 262K, con mayor coste de memoria y latencia.
- La prueba unitaria ascendente `test_suffix_automaton` presenta una discrepancia preexistente en la línea 79 no resuelta en este paquete.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad; la etiqueta "Heretic" y la afirmación de "uncensored" implican ausencia de filtros de contenido, lo que es un riesgo en despliegues de producción expuestos al usuario.
- El rendimiento reportado proviene de un único benchmark A/B del propio autor, sin validación externa ni mediciones de terceros.
- La licencia MIT cubre el motor y los parches; el uso comercial de los pesos requiere cumplir la licencia de Mistral 5 Ecosystem Open-Weight, cuyos términos no se detallan en la información disponible.
- No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) que permitan comparaciones objetivas con otras familias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark
- Versión superadora v10: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark
- Versión anterior v7: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark
- Drafter EAGLE3 recomendado: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Base espectral W1: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
- Motor upstream spark.cu: https://github.com/andginja/spark.cu
- Repositorio de parches del autor: https://github.com/momokokong/spark.cu (ramas `v9-heretic-visfix-cjk` / `main`)
