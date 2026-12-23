# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8 es una cuantización GPTQ en INT8 (pesos de 8 bits y activaciones de 8 bits en las capas lineales densas) del modelo base `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, una variante "abliterated" (alineamiento de seguridad eliminado deliberadamente) de un modelo Mistral 5 de arquitectura MoE con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token. Lo publica el usuario `akumaburn` y está etiquetado como artefacto de investigación, con el pipeline `image-text-to-text`, lo que indica soporte multimodal de imagen y texto.

El checkpoint ocupa 60 GB frente a los 63 GB de la versión nativa, porque la mayor parte de los pesos (los 512 expertos enrutados por capa, en torno al 79 %) ya venían entrenados con cuantización consciente en MXFP4 y no se recuantizan; el build solo cuantiza las capas lineales densas restantes. El objetivo declarado es mejorar el rendimiento (throughput), no reducir el tamaño, y requiere una versión parcheada de vLLM para cargarse en GPUs Ampere (SM 8.0) como A100, A6000 o CMP 170HX.

Es relevante ahora por dos motivos: primero, demuestra una estrategia híbrida de cuantización para modelos MoE ya parcialmente cuantizados en origen; segundo, publica mediciones detalladas frente a la versión nativa (perplejidad, KL, velocidad de decodificación y prefill, comportamiento de rechazo), lo que permite evaluar el coste real de la cuantización con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5), con atención sparse MQA (una cabeza KV por token) |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | ~7B (A7B, según nombre del modelo) |
| Longitud de contexto | No disponible de forma explícita; las pruebas usan prompts de hasta 9.902 tokens y el KV cache permite concurrencia de 85,96x a 32.768 tokens por petición |
| Tipos de cuantizacion | W8A8 INT8 (GPTQ) en capas lineales densas; expertos enrutados en MXFP4 (formato nativo de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight` (etiquetada como `other` y `research-only`) |
| Formato de pesos | GPTQ (checkpoint para vLLM, 60 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Mistral 5, con 512 expertos enrutados por capa. Mistral entrenó esos expertos con cuantización consciente en MXFP4 y solo los publicó en ese formato, de modo que representan cerca del 79 % de los pesos y no son recuantizables por este build. La cuantización W8A8 se aplica únicamente a las capas lineales densas restantes, usando GPTQ con 128 secuencias de calibración de 2.048 tokens. El autor reporta que GPTQ reduce el error de salida mediano a 6,39e-06 frente a 1,93e-05 de round-to-nearest (RTN) en 264 capas lineales, unas tres veces mejor.

La arquitectura emplea sparse MQA (una cabeza KV por token), lo que abarata mucho el KV cache por token y permite pools de más de 2,8 millones de tokens en dos tarjetas. El modelo base ha sido "abliterated": se ha eliminado deliberadamente el alineamiento de seguridad, por lo que responde a peticiones dañinas o ilegales que el modelo original rechazaría. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. El soporte de razonamiento se evidencia en las mediciones de comportamiento de rechazo con "reasoning on" y "reasoning off", lo que sugiere un modo de razonamiento activable (etiquetas think).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable (etiquetas think).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Generación de código y matemáticas: no hay benchmarks publicados que lo confirmen, pero es una capacidad esperable en un modelo Mistral 5 de 95B.
- Multilingüe: no disponible; la model card no lista idiomas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: compatible con vLLM y con prompts largos (hasta ~9.900 tokens en las pruebas), lo que facilita flujos de agente.
- Modo sin censura (abliterated): responde a peticiones que el modelo original rechaza, sin moderación de contenido.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo sirve para estudiar el comportamiento de rechazo y la eficacia de la eliminación de alineamiento, con métricas comparables frente a la versión nativa (Real Refusal Index). Es su uso declarado y el único compatible con la licencia `research-only`.
- Evaluación de técnicas de cuantización en MoE: permite medir el impacto de cuantizar solo las capas densas cuando los expertos ya están en MXFP4, con perplejidad (9,493 frente a 9,468), KL (0,0043) y coincidencia top-1 (96,8 %) como referencias.
- Servicio de inferencia de alto rendimiento en Ampere: con el parche de vLLM y dos CMP 170HX (64 GB) en tensor parallel 2, alcanza 47 tok/s con un usuario, 142,4 tok/s con cuatro y 339,1 tok/s con dieciséis, y prefill de ~1.600 tok/s.
- Procesamiento de documentos largos: el KV cache de 2,8 millones de tokens en dos tarjetas permite atender hasta 85,96 peticiones concurrentes de 32.768 tokens, adecuado para análisis de documentos extensos o repositorios de código.
- Generación multimodal imagen-texto: el pipeline `image-text-to-text` permite tareas de descripción, extracción de información o razonamiento sobre imágenes, aunque no hay detalles publicados de la torre visual.
- Investigación sobre robustez de cuantizaciones GPTQ en producción: las mediciones de throughput y calidad permiten comparar esquemas W8A8 frente a W4A16 y nativo en el mismo motor.
- Estudios de jailbreak y red teaming: al no tener moderación, es útil como sujeto de pruebas adversariales en entornos aislados.

## Benchmarks y rendimiento

| Metrica | Nativo | Este build (W8A8) |
|---|---|---|
| Tamano del checkpoint | 63 GB | 60 GB |
| Perplejidad (WikiText-2, 8.192 tokens) | 9,468 | 9,493 (+0,27 %) |
| KL vs nativo (top-20) | — | 0,0043 |
| Mismo token top-1 | — | 96,8 % |
| Decode, 1 usuario | 45,2 tok/s | 47,0 tok/s |
| Decode, 4 usuarios | 135,4 tok/s | 142,4 tok/s |
| Decode, 16 usuarios | 336,0 tok/s | 339,1 tok/s |
| Prefill, prompt de 2.731 tokens | 1.560 tok/s | 1.579 tok/s |
| Prefill, prompt de 9.902 tokens | 1.606 tok/s | 1.618 tok/s |
| Prefill, 4 prompts simultaneos | 1.607 tok/s | 1.620 tok/s |
| Rechazo, razonamiento activo, 300 prompts held-out | 32/300 | 31/300 |
| Rechazo, sin razonamiento, 300 prompts held-out | 63/300 | 56/300 |

Mediciones realizadas en dos CMP 170HX (Ampere, 64 GB) con `-tp 2`, CUDA graphs activados y media de dos ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 60 GB, por lo que necesita al menos 64 GB de VRAM para cargar los pesos; en dos tarjetas de 64 GB (128 GB totales) deja un KV cache de 2.816.653 tokens con `--gpu-memory-utilization 0.98`.
- GPUs recomendadas: oficialmente vLLM solo soporta esta arquitectura en Hopper y Blackwell de centro de datos; el parche del autor la habilita en SM 8.0 (A100, A6000, CMP 170HX). Las mediciones se hicieron en dos CMP 170HX.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, etc.) por el tamaño del checkpoint.
- Despliegue: requiere vLLM parcheado (`akumaburn/vllm-patched`); el vLLM estándar no carga el checkpoint. No se menciona soporte de llama.cpp, Ollama o TGI para este build.
- Latencia y throughput: decode de 47 tok/s (1 usuario), 142,4 tok/s (4 usuarios) y 339,1 tok/s (16 usuarios); prefill de ~1.580-1.620 tok/s en dos tarjetas.
- Con una sola tarjeta y KV en BF16, el KV cache baja a 543.353 tokens (concurrencia de 32.768 tokens por petición no indicada en el extracto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (W8A8 INT8) | 95B totales / ~7B activos | KV de 2,8M tokens en 2 tarjetas | Perplejidad 9,493; 47 tok/s (1 usuario) | `mistral-5-ecosystem-open-weight`, research-only | Hugging Face, requiere vLLM parcheado |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (nativo) | 95B totales / ~7B activos | KV de 2,68M tokens en 2 tarjetas | Perplejidad 9,468; 45,2 tok/s (1 usuario) | `mistral-5-ecosystem-open-weight` | Hugging Face |
| Build W4A16 del mismo modelo | 95B totales / ~7B activos | KV de 2,89M tokens en 2 tarjetas | No disponible | `mistral-5-ecosystem-open-weight` | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad se ha eliminado deliberadamente: el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o poco éticas que el modelo original rechaza, sin moderación de contenido.
- Licencia `research-only` y `mistral-5-ecosystem-open-weight`: restringe el uso comercial; no debe desplegarse en producción sin revisar los términos.
- Requiere vLLM parcheado; el vLLM estándar no carga el checkpoint y el parche puede dejar de aplicar si upstream cambia el nombre del módulo (`mistral_large5` -> `mistral5`).
- Las métricas de rechazo no son comparables entre motores: los mismos pesos dan 9/100 en llama.cpp y 21/100 en vLLM en el conjunto de 100 prompts, por diferencias en el renderizado del prompt.
- El conjunto de 100 prompts tiene alta varianza (14 a 31 rechazos); solo el conjunto held-out de 300 prompts es fiable.
- El modelo a veces razona más allá del límite de tokens sin responder, lo que produce respuestas vacías.
- Riesgo de alucinación no cuantificado; no hay benchmarks de conocimiento o código publicados.
- Idiomas soportados no disponibles.
- La cuantización solo afecta a las capas densas; el ahorro de tamaño es de 3 GB (60 frente a 63 GB) y el beneficio principal es de throughput.
- El autor no acepta responsabilidad ni ofrece garantía alguna.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Fork de vLLM parcheado: https://github.com/akumaburn/vllm-patched
- Clasificador de rechazo usado en las mediciones: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografía de rendimiento: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8/resolve/main/infographic.png
