# 0xWhiteMage/Qwen3.8-27B-Kearuga

## Resumen

Qwen3.8 27B Kearuga es un checkpoint cuantizado de forma híbrida y por capas del modelo Qwen/Qwen3.8-27B, publicado por el usuario 0xWhiteMage bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino una redistribución optimizada para servir inferencia con decodificación especulativa sobre una única NVIDIA DGX Spark (GB10 / Grace-Blackwell, 128 GB de memoria unificada). El objetivo declarado es reducir la huella de pesos manteniendo la fidelidad de salida respecto al base en BF16.

La receta combina GPTQ con escalas de grupo Four-Over-Six (4o6), NVFP4 AWQ, FP8 E4M3 y capas protegidas en BF16, seleccionadas según la sensibilidad de cada tensor. El resultado son 19.759.821.552 parámetros reales (el nombre comercial "27B" no coincide con el recuento de safetensors) y un repositorio de 24,9 GB, aproximadamente la mitad de los 51,8 GiB del base sin cuantizar. La arquitectura subyacente es de tipo qwen3_5, multimodal image-text-to-text, con ventana de contexto gestionada mediante un pool de KV compartido.

Su relevancia es acotada pero concreta: demuestra una metodología de cuantización por sensibilidad con métricas de fidelidad publicadas (KL, JS, acuerdo top-1) y un stack de serving específico para hardware Grace-Blackwell. Con 45 descargas y 6 likes en el momento de la consulta, es un artefacto de nicho orientado a despliegues en DGX Spark, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo qwen3_5 (image-text-to-text) |
| Parametros totales | 19.759.821.552 (según safetensors) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | Pool de KV de 932.355 tokens; 4 asientos de 262K ventana cada uno (configuración de producción) |
| Tipos de cuantizacion | GPTQ con escalas de grupo 4o6, NVFP4 AWQ, FP8 E4M3, capas protegidas en BF16 |
| Idiomas soportados | en, zh, de, fr, ja, ko, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards + cabeza MTP de draft) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.8-27B, identificada en la model card como qwen3_5 y con pipeline multimodal image-text-to-text, aunque la ficha de Hugging Face lo expone como text-generation. No se documenta ningún entrenamiento adicional: Kearuga es exclusivamente un proceso de cuantización post-entrenamiento. La innovación técnica reside en la asignación diferenciada de precisión por tensor según su sensibilidad, combinando cuatro esquemas (GPTQ 4o6, NVFP4 AWQ, FP8 E4M3 y BF16 protegido) en lugar de aplicar una única receta homogénea.

El autor reporta métricas de fidelidad frente al base en BF16 medidas con SGLang, caché KV en BF16, thinking desactivado y temperatura 0: divergencia KL media de 0,0165 en el conjunto Fidelity-40 (frente a 0,0334 de una línea base NVFP4 convencional), JS de 0,0034, acuerdo top-1 del 100% (40/40) y continuación exacta de 32 tokens en 20 de 40 prompts. En el conjunto held-out de 72.082 tokens, la KL a vocabulario completo es 0,0208 con un acuerdo top-1 del 95%. No se especifican tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque no las hay: el checkpoint no se reentrena.

El ecosistema incluye un drafter específico (Kearuga DFlash 2, K=12, NVFP4, cabeza de draft de 64K) y un stack de serving propio (v0.6.6/v0.6.7) sobre imágenes Docker oficiales de SGLang, con un overlay Python de cinco ficheros verificado por hash en el arranque. La decodificación especulativa es, por tanto, parte central del diseño y no un añadido opcional.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo thinking desactivable (las pruebas publicadas se ejecutan con thinking off).
- Procesamiento image-text-to-text heredado del base, según el pipeline declarado en los tags.
- Generación de código: la batería Quality-200 reporta 39/40 en HumanEval.
- Razonamiento matemático: 66/80 en GSM8K dentro de la misma batería.
- Seguimiento de instrucciones: 34/40 en IFEval.
- Comportamiento agéntico y tool calling: 18/20 en la categoría Agentic, con medianas de decodificación de 114,6 tok/s en tool calls.
- Multilingüismo en ocho idiomas: inglés, chino, alemán, francés, japonés, coreano, español y ruso.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers.
- Decodificación especulativa con drafter dedicado, con ganancias medidas de 3,46× en concurrencia 1 y 2,75× en concurrencia 4 frente a servir sin especulación.

## Casos de uso

- Serving interactivo en DGX Spark: el caso de diseño principal. Un único GB10 con 128 GB de memoria unificada aloja los 24,9 GB de pesos, 56,9 GB de caché KV BF16 del target, 8,9 GB de KV FP8 del drafter y 5,8 GB de estado GDN, dejando margen dentro de los ~100,6 GB estáticos medidos con mem-fraction-static 0.85.
- Asistentes de código de baja latencia: con medianas de 57,6 tok/s en decodificación neta para código y 39/40 en HumanEval, es adecuado para autocompletado y revisión en entornos donde el hardware es una estación Grace-Blackwell y no un clúster.
- Automatización de tool calls: la mediana de 114,6 tok/s en tool calls y el 18/20 en la categoría Agentic lo sitúan como opción para orquestadores que emiten llamadas a funciones en bucles multi-paso.
- Razonamiento matemático asistido: 66/80 en GSM8K permite usarlo en tutores o verificadores de problemas aritméticos de complejidad media, aceptando que no es un modelo de competición.
- Procesamiento de documentos con imagen: al conservar la entrada image-text-to-text del base, sirve para extracción y descripción sobre capturas, formularios o diagramas en pipelines batch.
- Despliegue multilingüe en ocho idiomas: útil para atención al cliente o documentación en inglés, chino, alemán, francés, japonés, coreano, español y ruso sin cambiar de checkpoint.
- Investigación en cuantización: la publicación de métricas KL, JS y acuerdo top-1 por conjunto lo convierte en referencia reproducible para comparar recetas híbridas frente a NVFP4 homogéneo.

## Benchmarks y rendimiento

| Metrica | Base BF16 | Kearuga | Notas |
|---|---|---|---|
| Huella de pesos | 51,8 GiB | 24,85 GB | −52,0% |
| KL media (Fidelity-40) | 0,0000 | 0,0165 | Frente a 0,0334 de NVFP4 legacy |
| Jensen-Shannon (Fidelity-40) | 0,0000 | 0,0034 | — |
| Acuerdo top-1 (Fidelity-40) | 40/40 | 40/40 (100%) | — |
| Continuación exacta 32 tokens | 40/40 | 20/40 (50,0%) | Divergencias en logits casi empatados |
| KL held-out (72.082 tokens) | 0,0000 | 0,0208 | — |
| Acuerdo top-1 held-out | 100,0% | 95,0% | — |
| Quality-200 (puntuación objetiva) | — | 157/180 | GSM8K 66/80 · HumanEval 39/40 · IFEval 34/40 · Agentic 18/20 |
| Throughput con drafter Kearuga | — | C1 44,7 · C2 78–94 · C4 131 tok/s | T=0, thinking off, 512 tokens forzados, incluye TTFT 0,23–0,34 s |
| Throughput sin especulación | — | C1 10,30 · C4 39,56 tok/s | Batería de 50 prompts, stack v0.6.7 |
| Throughput con drafter (batería 50 prompts) | — | C1 35,66 · C4 108,83 tok/s | Ganancia 3,46× C1 / 2,75× C4 |
| Mediana neta por dominio (C1) | — | código 57,6 · matemáticas 62,2 · tool calls 114,6 · prosa 21,6 tok/s | — |
| Huella de serving (mem-fraction 0.85) | — | ~100,6 GB estáticos | 24,9 + 56,9 + 8,9 + 5,8 GB y overhead |

No se han publicado resultados de MMLU ni de otros benchmarks estándar fuera de la batería Quality-200 y las métricas de fidelidad descritas.

## Requisitos de hardware

- VRAM/memoria: 24,9 GB solo para pesos; el despliegue de producción medido requiere ~100,6 GB estáticos en memoria unificada con mem-fraction-static 0.85.
- GPU recomendada: NVIDIA DGX Spark (GB10 / Grace-Blackwell, SM121, 128 GB de memoria unificada), que es el objetivo explícito del checkpoint.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en la configuración descrita; los pesos solos ya ocupan 24,9 GB y el pool KV de producción exige mucha más memoria.
- Opciones de despliegue: SGLang sobre imágenes Docker oficiales (stack v0.6.6/v0.6.7 del autor), con perfil de drafter Kearuga (overlay de cinco ficheros) o perfil stock sin overlay. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT de 0,23 s (C1), 0,28 s (C2) y 0,33 s (C4) en la sonda bench/scale.py.
- Throughput: 44,7 tok/s agregados en C1 y 131 tok/s en C4 con el drafter Kearuga; el rendimiento es idéntico con el bloqueo de reloj de GPU activado o desactivado, porque el bucle de decodificación está limitado por ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B Kearuga | 19,76 B | Pool de 932K tokens (4 × 262K) | Apache 2.0 | Hugging Face, 45 descargas | Cuantización híbrida para DGX Spark |
| Qwen/Qwen3.8-27B (base BF16) | no disponible en la informacion | no disponible | Apache 2.0 (heredada) | Hugging Face | 51,8 GiB de pesos; referencia de fidelidad |
| z-lab/Qwen3.8-27B-DFlash2 (drafter stock) | no disponible | no disponible | no disponible | Hugging Face | Línea base de decodificación especulativa; Kearuga le supera en +14,5% C1 y +10,8% C4 |

No se dispone de datos de otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- El nombre comercial "27B" no coincide con los 19,76 mil millones de parámetros reales; conviene verificar el recuento antes de dimensionar hardware.
- La fidelidad no es perfecta: KL de 0,0165 y 0,0208, acuerdo top-1 del 95% en held-out y solo un 50% de continuaciones idénticas de 32 tokens. En producción esto puede traducirse en divergencias en tareas de alta precisión.
- El rendimiento publicado está medido con thinking desactivado y temperatura 0; no hay datos sobre el modo thinking ni sobre temperaturas altas.
- El stack de serving está atado a SGLang y a imágenes Docker oficiales con un overlay propio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El hardware objetivo es una DGX Spark con 128 GB de memoria unificada; el despliegue en GPUs de consumo o en clústeres convencionales no está validado.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad; al ser una cuantización del base, hereda los sesgos de este sin que el autor los analice.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del checkpoint cuantizado ni sobre el drafter asociado.
- El proyecto es de un único autor, con 45 descargas y 6 likes: madurez y soporte comunitario limitados.
- Las cifras de throughput dependen del drafter Kearuga v1.0 y del stack v0.6.6/v0.6.7; versiones distintas pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xWhiteMage/Qwen3.8-27B-Kearuga
- Drafter Kearuga DFlash 2: https://huggingface.co/0xWhiteMage/Qwen3.8-27B-Kearuga-DFlash2
- Drafter stock de referencia: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Stack de serving SGLang para DGX Spark: https://github.com/0xWhiteMage/Qwen3.8-27B-Kearuga-SGLang-DGX-Spark-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor en X: https://x.com/0xWhiteMage
- Donaciones Ko-fi: https://ko-fi.com/0xwhitemage
