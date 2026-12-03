# mojealterego/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una compilación cuantizada y "sin censura" del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `mojealterego` (con material y utilidades procedentes de AtomicChat). Se distribuye en formato GGUF para llama.cpp, con variantes ya fusionadas (LoRA incorporada) y un adaptador LoRA independiente que puede aplicarse sobre cualquier GGUF del modelo base. El objetivo es ofrecer una versión con los filtros de rechazo suavizados, manteniendo la arquitectura original.

El modelo base es un Mixture of Experts (MoE) de aproximadamente 26.4B parámetros totales y 3.4B activos, con un núcleo "looped" (arquitectura de bucle Inkling 2), entrada de texto e imagen y licencia Apache-2.0. Esta build conserva esa arquitectura y añade el adaptador de desbloqueo, empaquetado en cuantizaciones de 2 a 4 bits más el proyector visual (mmproj) sin modificar.

Es relevante para quienes quieren ejecutar localmente un MoE multimodal de tamaño medio con contexto de 32k en GPU de consumo o en una sola A100, y para quienes necesitan un modelo con menor tasa de rechazos en tareas creativas o de rol. Los datos de cuantización incluyen métricas de divergencia (KLD) frente al BF16 original, lo que permite elegir el equilibrio tamaño/calidad con criterio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo "looped" (Inkling 2 loop architecture) |
| Parametros totales | 26.070.385.152 (~26,4B) |
| Parametros activos | ~3,4B (MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de llama-server; valor máximo no disponible) |
| Tipos de cuantizacion | AD-Q4_K (16,53 GB), AD-IQ3_S (13,34 GB), AD-IQ2_M (8,67 GB); LoRA en GGUF (0,04 GB); mmproj F16/BF16 (0,64 GB); drafter DSpark Q8_0 (481 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), adaptador LoRA en GGUF, proyector visual mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con un "núcleo looped": un bloque central que se reutiliza iterativamente, lo que reduce el coste de parámetros manteniendo capacidad efectiva. Cuenta con ~26,4B parámetros totales y ~3,4B activos por token, y acepta tanto texto como imágenes (pipeline `image-text-to-text`) mediante un proyector visual separado (`mmproj`). La build GGUF requiere llama.cpp b12600 o superior con soporte de la arquitectura Inkling 2 loop (PR #32694); la implementación antigua de PR #32695 ya no es necesaria.

Sobre el entrenamiento original no se aportan datos en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). Esta publicación concreta consiste en un ajuste LoRA "uncensored" fusionado en las cuantizaciones; el adaptador puede aplicarse a cualquier GGUF del modelo base, desde BF16 hasta 1-bit. Se incluyen métricas de fidelidad de cuantización frente al BF16 original sobre un corpus neutro de 87 fragmentos de 4096 tokens: KLD 0,0115 y top-1 95,6% para AD-Q4_K; KLD 0,0235 y top-1 93,8% para AD-IQ3_S; KLD 0,132 y top-1 85,7% para AD-IQ2_M. También se ofrece decodificación especulativa con un drafter DSpark Q8_0 (PR #32218 de llama.cpp).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32k tokens.
- Entrada multimodal de imagen y texto (image-text-to-text) mediante el proyector visual incluido.
- Razonamiento de varios pasos y tareas de explicación, código y JSON (los prompts de prueba del autor cubren estos tres casos).
- Ajuste "uncensored": menor tendencia a rechazar peticiones, orientado a escritura creativa y rol.
- Compatibilidad con llama.cpp y `llama-server`, incluyendo plantilla Jinja (`--jinja`).
- Decodificación especulativa opcional con drafter DSpark (hasta 3 tokens de borrador).
- Tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente local de escritorio: ejecutar el GGUF AD-Q4_K con `llama-server` en una GPU de 24 GB para un chatbot offline con contexto de 32k, sin dependencia de la nube.
- Análisis de imágenes y documentos escaneados: usar el `mmproj` para describir o extraer información de capturas y fotos en un flujo local.
- Generación creativa sin filtros: el ajuste uncensored reduce los rechazos en ficción, guiones y role-play, donde un modelo alineado estándar bloquearía contenido legítimo.
- Prototipado de agentes con razonamiento multi-paso: el tamaño activo de 3,4B permite iteraciones rápidas en un solo equipo antes de escalar a modelos mayores.
- Servicio de inferencia con throughput mejorado: activar el drafter DSpark Q8_0 para aumentar la velocidad de decodificación (medido en A100: de 46,5 a 59,9 tok/s, +29%).
- Evaluación de cuantizaciones: comparar AD-Q4_K, AD-IQ3_S y AD-IQ2_M con sus métricas KLD/top-1 para elegir el punto de equilibrio en despliegues con VRAM limitada.
- Generación de código y JSON estructurado en pipelines locales: los prompts de prueba del autor incluyen código y JSON, lo que respalda su uso en tareas de extracción y formateo.

## Benchmarks y rendimiento

El autor publica métricas de cuantización y de decodificación especulativa, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Metrica | AD-Q4_K | AD-IQ3_S | AD-IQ2_M |
|---|---:|---:|---:|
| Tamano en disco (GB) | 16,53 | 13,34 | 8,67 |
| KLD vs BF16 original | 0,0115 | 0,0235 | 0,132 |
| Top-1 vs BF16 original | 95,6% | 93,8% | 85,7% |

| Decodificacion en A100 SXM4 40 GB (AD-Q4_K, contexto 4096) | tok/s | VRAM pico | Borradores aceptados |
|---|---:|---:|---:|
| DSpark desactivado | 46,5 | 16,42 GiB | — |
| DSpark Q8_0 | 59,9 (+29,0%) | 17,79 GiB | 42,7% (321/751) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~16,5 GB para AD-Q4_K, ~13,3 GB para AD-IQ3_S y ~8,7 GB para AD-IQ2_M, más ~0,6 GB del proyector visual.
- GPU recomendadas: A100 SXM4 40 GB (medición del autor, 16,42 GiB pico con AD-Q4_K); cualquier GPU con 24 GB o más para AD-Q4_K con margen.
- GPU de consumo: AD-Q4_K cabe en RTX 3090/4090 (24 GB); AD-IQ3_S e IQ2_M caben en tarjetas de 16 GB y, con menos margen, en 12 GB para IQ2_M.
- Despliegue: llama.cpp (`llama-server`) b12600 o superior; el drafter DSpark requiere un build de PR #32218 (probado con commit `e4b1cb5`). vLLM, TGI u Ollama: no disponible en la información proporcionada.
- Latencia/throughput: 46,5 tok/s con AD-Q4_K en A100 a contexto 4096 sin drafter; 59,9 tok/s con DSpark Q8_0. Cifras para otras GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (esta build) | ~26,4B | ~3,4B | 32k (config. ejemplo) | Apache-2.0 | GGUF + LoRA |
| Inkling-2-Mini (base, thinkingmachines) | ~26,4B | ~3,4B | no disponible | Apache-2.0 | safetensors/GGUF |
| AtomicChat/Inkling-2-Mini-GGUF | ~26,4B | ~3,4B | no disponible | Apache-2.0 | GGUF |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | ~26,4B | ~3,4B | no disponible | Apache-2.0 | GGUF |

La diferencia frente a las builds de AtomicChat es que esta publicación de `mojealterego` incluye las cuantizaciones fusionadas y el LoRA en un único repositorio; las métricas KLD/top-1 son comparables a las del repositorio base (AD-Q4_K: 0,0080/96,3% en base frente a 0,0115/95,6% aquí). No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos y puede producir contenido inapropiado o dañino; no se han publicado evaluaciones de seguridad.
- Riesgo de alucinación: no se aportan datos de evaluación de veracidad; el modelo base tampoco los incluye en esta ficha.
- Las cuantizaciones de 2-3 bits pierden fidelidad: AD-IQ2_M baja a 85,7% de top-1 y KLD 0,132 frente a BF16, lo que puede degradar tareas sensibles.
- Idiomas soportados no disponibles; el rendimiento multilingüe no está documentado.
- Requiere llama.cpp b12600 o superior; el drafter DSpark necesita un build concreto de PR #32218, lo que complica el despliegue en producción.
- El repositorio ocupa 222,2 GB y contiene múltiples variantes; hay que descargar solo los archivos necesarios.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del ajuste uncensored.
- El modelo base es de `thinkingmachines`; conviene revisar su model card original para restricciones adicionales no reflejadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/mojealterego/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF base de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- GGUF uncensored de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- llama.cpp PR #32694 (arquitectura Inkling 2 loop): https://github.com/ggml-org/llama.cpp/pull/32694
- llama.cpp PR #32695 (implementación antigua): https://github.com/ggml-org/llama.cpp/pull/32695
- llama.cpp PR #32218 (DSpark): https://github.com/ggml-org/llama.cpp/pull/32218
- Commit probado para DSpark: https://github.com/ggml-org/llama.cpp/commit/e4b1cb5318f1ac55d148be228c6347c6a94cc4c6
- Drafter DSpark Q8_0: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/resolve/main/dspark-Inkling-2-Mini-Q8_0.gguf
