# jsaigou/Qwen4-35B-A3B-W4NL64-experts-radiance

## Resumen

Qwen4-35B-A3B-W4NL64-experts-radiance es una conversión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada en el formato de contenedor propietario Radiance 2.x (`.rad`) por el desarrollador jsaigou. No se trata de un modelo nuevo ni de un fine-tuning, sino de una redistribución del release bf16 original (33 shards de safetensors, 106 GiB) comprimida en un único fichero de 39,15 GiB con esquemas de cuantización diferenciados por clase de tensor.

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos enrutados y 8 activos por token, con una ventana de contexto nativa de 1.048.576 tokens. La conversión aplica 4 bits con rotación Hadamard a los expertos enrutados, int8 al tronco de atención, SSM, experto compartido y `lm_head`, y fp8 E4M3 a las matrices de mezcla de hiper-conexiones y a una tabla n-gram por capa de 19,07 GiB.

Su relevancia es acotada: el artefacto solo es utilizable con una build concreta de Radiance 2.x (la integración `port/int` con soporte para la banda de atención gqa-8/block-4 y el fix de hiper-conexiones lowrank-256), por lo que no es portable a llama.cpp, vLLM ni Ollama. Está pensado para entornos con mucha memoria unificada, como el nodo Tohil con Ryzen AI Max+ 395 y 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 capas, 256 expertos enrutados, 8 activos, 16/2 heads, head_dim 256 |
| Parametros totales | no disponible (el nombre indica 35B; no confirmado en la informacion) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos; no confirmado) |
| Longitud de contexto | 1.048.576 tokens nativos (rope theta 1e7, mRoPE 11/11/10, rotary parcial 0.25) |
| Tipos de cuantizacion | 4-bit codebook rotado (`w4nl64`, u4, Hadamard 128, escala E4M3 por 64), int8 con escala bf16 por 128 en tronco, fp8 E4M3 en tabla n-gram e hiper-conexiones, u2 en cabeza MTP, bf16 exacto en router, norms, embedding y indexador QSA |
| Idiomas soportados | no disponible (el set de evaluación usa EN y JA) |
| Licencia | Apache 2.0 (heredada del modelo base Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Contenedor propietario Radiance 2.x (`.rad`), fichero único de 42.136.600.576 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados y 8 activos por token, atención con 16 cabezas de query y 2 de key/value, dimensión de cabeza 256, y contexto nativo de 1.048.576 tokens mediante mRoPE con rotary parcial del 25 %. La nomenclatura `qwen4exp` y la presencia de componentes SSM, experto compartido e hiper-conexiones sugieren una arquitectura híbrida con estados espaciales y mecanismos de conexión residual avanzados, aunque la model card no detalla la composición exacta de capas.

Esta ficha describe la conversión, no el entrenamiento del modelo base. La model card no aporta información sobre volumen de tokens, composición del dataset ni fases de RLHF/DPO del Qwen4-35B-A3B original. La innovación técnica destacable del artefacto es el esquema de cuantización por clase: los expertos enrutados (20.992 tensores) usan un codebook de 4 bits con rotación Hadamard de anchura 128 y escala E4M3 cada 64 valores, mientras que el tronco crítico se mantiene en int8 y los componentes sensibles (router, normas, embedding) se preservan en bf16 exacto. Adicionalmente incorpora una cabeza de decodificación especulativa MTP (multi-token prediction) cuantizada a u2 y una tabla n-gram por capa de 19,07 GiB en fp8 para decodificación especulativa basada en n-gramas.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1.048.576 tokens.
- Decodificación especulativa mediante cabeza MTP (profundidad 2 configurable) y tabla n-gram por capa, que según el autor duplica el throughput en el hardware de referencia.
- Soporte de atención con banda gqa-8/block-4 e hiper-conexiones lowrank-256, exclusivo de la build Radiance 2.x indicada.
- Capacidades multilingües: el set de evaluación cubre inglés (835 prompts) y japonés (570 prompts), pero la model card no enumera idiomas oficiales.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Inferencia local de contexto largo en un único nodo: con 1.048.576 tokens de contexto y KV cache en i8, el autor reporta que caben 4 secuencias simultáneas de 1M tokens en 69,7 GB residentes sobre un Ryzen AI Max+ 395 con 128 GB. Adecuado para análisis de repositorios completos o corpus documentales extensos en una sola máquina.
- Servicio multi-stream con decodificación especulativa: la configuración de referencia entrega ~144 tok/s agregados con 4 streams concurrentes a 32K de contexto, útil para servir a un pequeño equipo de desarrolladores con un nodo de memoria unificada.
- Evaluación de técnicas de cuantización: el contenedor incluye métricas comparativas frente a llama.cpp Q4_K_M, Q8_0 y Unsloth UD-Q4_K_XL sobre un set de 1.405 prompts, lo que lo convierte en un artefacto útil para investigación sobre esquemas de compresión mixta por clase de tensor.
- Prototipado de decodificación especulativa MTP: la cabeza MTP en u2 y la tabla n-gram en fp8 permiten experimentar con speculative decoding en producción sin reentrenar el modelo.
- Procesamiento de documentación jurídica o técnica en japonés e inglés: el set de evaluación reporta 91,7 % en inglés y 81,2 % en japonés con decodificación greedy, lo que da una referencia de calidad para tareas de comprensión en ambos idiomas.
- Reproducción de benchmarks de cuantización: el fichero incluye sha256 y métricas por brazo, lo que facilita la verificación independiente de resultados en publicaciones o auditorías internas.

## Benchmarks y rendimiento

Calidad sobre set de 1.405 prompts (835 EN + 570 JA), decodificación greedy, mismo harness:

| Brazo | EN | JA |
|---|---:|---:|
| Este contenedor (Radiance 2.x) | 91,7 % | 81,2 % |
| llama.cpp Q4_K_M (ggml-org) | 91,4 % | 80,7 % |
| llama.cpp Q8_0 (ggml-org) | 91,1 % | 80,0 % |
| Unsloth UD-Q4_K_XL (llama.cpp) | 90,9 % | 78,9 % |

Rendimiento en Tohil (Ryzen AI Max+ 395 / gfx1151, 128 GB unificados):

| Escenario | Throughput |
|---|---|
| Single stream, prompt matemático, 256 tokens, sin especulación | 44,6 tok/s |
| Single stream, mismo escenario, MTP profundidad 2 | 91,4 tok/s |
| 4 streams concurrentes de 128 tokens, contexto 32K | ~144 tok/s agregados (~41 tok/s por stream) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 42,1 GB para el fichero `.rad`; la tabla n-gram de 19,07 GiB puede servirse desde disco o RAM (`ngram-placement: disk`).
- Memoria: el autor reporta 69,7 GB residentes para 4 secuencias de 1M tokens con KV cache en i8 (47,6 GiB de KV más pesos). Para uso single-stream el requisito baja sustancialmente, pero no se detalla en la model card.
- GPU: validado en Ryzen AI Max+ 395 / gfx1151 con 128 GB de memoria unificada. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 ni otras consumer; el formato `.rad` requiere la build Radiance 2.x con kernels `libhalo` y `libref`.
- Despliegue: exclusivamente mediante el servidor Radiance 2.x (integración `port/int`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Configuración de referencia: `tp: 1`, `max-num-seqs: 4`, `max-model-len: 1048576`, `kv-cache-dtype: i8`, `num-speculative-tokens: 2`.
- Latencia y throughput: 44,6 tok/s single-stream sin especulación, 91,4 tok/s con MTP profundidad 2, ~144 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Contexto | Calidad EN/JA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este contenedor (Radiance 2.x) | `.rad` propietario | 35B MoE (A3B nominal) | 1.048.576 | 91,7 % / 81,2 % | Apache 2.0 | Solo build Radiance 2.x |
| llama.cpp Q4_K_M (ggml-org) | GGUF | 35B MoE (A3B nominal) | según build | 91,4 % / 80,7 % | Apache 2.0 | llama.cpp |
| llama.cpp Q8_0 (ggml-org) | GGUF | 35B MoE (A3B nominal) | según build | 91,1 % / 80,0 % | Apache 2.0 | llama.cpp |
| Unsloth UD-Q4_K_XL | GGUF | 35B MoE (A3B nominal) | según build | 90,9 % / 78,9 % | Apache 2.0 | llama.cpp |

Los tres comparables son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que la comparación mide el esquema de compresión, no la arquitectura. El contenedor Radiance 2.x obtiene la mejor puntuación del set, con una ventaja de 0,3 puntos en EN y 0,5 en JA sobre llama.cpp Q4_K_M, a costa de un formato no portable.

## Limitaciones y advertencias

- Portabilidad nula: el formato `.rad` solo se carga con una build específica de Radiance 2.x (integración `port/int` con banda gqa-8/block-4 y fix lowrank-256). No funciona en llama.cpp, vLLM, Ollama ni TGI.
- Dependencia de kernels propietarios (`libhalo`, `libref`) y de una versión concreta del runtime; cualquier actualización de Radiance puede romper la compatibilidad.
- La tabla n-gram de 19,07 GiB añade complejidad operativa: hay que decidir entre servirla desde disco (latencia) o RAM (consumo).
- Sin datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K); la única métrica de calidad es un set propio de 1.405 prompts con decodificación greedy, no reproducible externamente sin el harness.
- Riesgo de alucinación inherente al modelo base; no se documenta ningún ajuste adicional de alineación en esta conversión.
- Idiomas oficiales no declarados; la evaluación solo cubre EN y JA.
- Sesgos del modelo base no auditados en la model card; la cuantización puede amplificar degradaciones en dominios minoritarios.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial está permitido, pero conviene verificar los términos del Qwen4-35B-A3B original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsaigou/Qwen4-35B-A3B-W4NL64-experts-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Radiance Strix: https://github.com/jsaigou/radiance-strix
