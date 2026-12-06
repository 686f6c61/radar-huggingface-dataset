# Elarihdan/Qwen3.8-35B-A3B-Distill-Basalt

## Resumen

Qwen3.8-35B-A3B-Distill-Basalt es un empaquetado en formato Basalt del modelo empero-ai/Qwen3.8-35B-A3B-Distill, que a su vez deriva de la familia Qwen3.6-35B-A3B de Alibaba (licencia Apache-2.0). El autor del empaquetado, Elarihdan, no modifica los pesos del modelo original: solo cambia el formato de almacenamiento para optimizar la inferencia en GPUs NVIDIA Blackwell (sm_120) mediante cuantización NVFP4 en los expertos enrutados y Q8_0 en las matrices densas.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 35.900 millones de parametros totales y aproximadamente 3.000 millones activos por token, distribuidos en 256 expertos con 8 activos por token. Consta de 40 capas: 30 capas Gated DeltaNet (atención lineal híbrida) y 10 capas de atención clásica. Soporta hasta 262.144 tokens de contexto y mantiene la capa de predicción multi-token (MTP) del modelo original como drafter para decodificación especulativa.

La relevancia de este empaquetado radica en que un único archivo de 21,1 GiB cabe en una RTX 5090 de 32 GB, permitiendo 8 slots de 65.536 tokens de contexto con caché KV en NVFP4, con un throughput de decodificación de hasta 1.161 tokens/s en 8 peticiones concurrentes. El modelo está orientado a generación de código y texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet + 10 capas de atención, con capa MTP |
| Parametros totales | 35.900 millones (35,9B) |
| Parametros activos | ~3.000 millones por token (256 expertos, 8 activos) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados; Q8_0 en matrices densas; caché KV en int8 o NVFP4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (archivo único `.basalt`, 21,1 GiB); existe GGUF Q4_K_M del modelo base |

## Arquitectura y entrenamiento

La arquitectura combina 30 capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en secuencias largas, con 10 capas de atención clásica. El componente MoE cuenta con 256 expertos enrutados de los que se activan 8 por token, lo que permite mantener un coste de inferencia cercano a un modelo de 3B pese a tener 35,9B de parametros totales. Incluye una capa de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa, activada por defecto con ventana de 8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base es empero-ai/Qwen3.8-35B-A3B-Distill, un destilado de Qwen3.6-35B-A3B; los detalles del proceso de destilación no están disponibles. La innovación técnica de este repositorio es exclusivamente el empaquetado: cuantización NVFP4 de expertos con Q8_0 en densas, preservación de la capa MTP como drafter y caché KV en NVFP4 para maximizar el número de slots de contexto en 32 GB de VRAM.

## Capacidades

- Generación de texto y código en inglés, con resultados medidos en HumanEval+ y MBPP+ (EvalPlus).
- Razonamiento multi-paso mediante modo thinking (desactivable en inferencia).
- Decodificación especulativa nativa a través de la capa MTP del propio modelo.
- Soporte de contexto largo: hasta 262.144 tokens, con 8 slots concurrentes de 65.536 tokens en una RTX 5090.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo alcanza 565 tokens/s en una sola petición y 1.018 tokens/s agregados con 8 peticiones concurrentes en una RTX 5090, adecuado para asistentes de código con baja latencia.
- Autocompletado y revisión de código en IDE: con 65.536 tokens de contexto por slot, puede mantener el contexto de un repositorio mediano y responder en milisegundos gracias a la decodificación especulativa MTP.
- Procesamiento por lotes de documentación técnica: la lectura de prompts de 16k tokens a 23.800–25.400 tokens/s (rama `qwen35moe-batched-drafter`) permite indexar y resumir grandes volúmenes de texto en inglés.
- Servicio multi-usuario en una sola GPU: 8 slots concurrentes de 65k contexto con caché KV NVFP4 hacen viable desplegar un endpoint de generación de texto para un equipo pequeño en hardware consumer de gama alta.
- Generación de tests unitarios: los benchmarks HumanEval+ y MBPP+ con ejecución real de soluciones indican capacidad para producir código verificable en Python, Go y TypeScript.
- Evaluación de calidad de cuantización: el repositorio incluye los ficheros KLD de referencia y scripts reproducibles (`basalt-bench --quality 100 --kld-base`), útil para investigadores que comparan esquemas de cuantización.
- Prototipado de agentes de código: el modo thinking y el contexto largo permiten cadenas de razonamiento multi-paso sobre bases de código extensas, aunque el soporte de tool calling no está documentado.

## Benchmarks y rendimiento

Rendimiento de inferencia en RTX 5090 32 GB a 450 W (Basalt NVFP4 frente a llama.cpp Q4_K_M):

| Metrica | Basalt NVFP4 | llama.cpp Q4_K_M | llama.cpp Q4_K_M + draft-mtp |
|---|---|---|---|
| Una petición, tokens/s | 565 | 275 | 371 |
| Prompt de 5,4k tokens, tokens/s | 16.800 | 10.200 | 9.400 |
| 8 peticiones simultáneas, tokens/s totales | 1.018 | 746 | 589 |
| 1 / 2 / 4 peticiones, tokens/s totales | 544 / 603 / 872 | 266 / n/a / 566 | 336 / n/a / 518 |

Comparativa de ramas a 600 W (media de 15 ejecuciones por celda):

| Metrica | `qwen35moe` | `qwen35moe-batched-drafter` |
|---|---|---|
| 1 petición | 584 | 584 |
| 2 peticiones, total | 634 | 689 |
| 4 peticiones, total | 919 | 1.082 |
| 8 peticiones, total | 1.000 | 1.161 |
| Lectura de prompt 16k | 15,0k–16,1k | 23,8k–25,4k |
| Lectura de prompt 64k | 13,6k–13,9k | 19,6k–20,3k |

Calidad de cuantización frente a BF16 (wikitext-2, 100 chunks de 512 tokens, perplejidad de referencia BF16 = 6,6994):

| Variante | Perplejidad | KL media | KL percentil 99 | Acuerdo top-1 |
|---|---|---|---|---|
| Este pack, KV int8 | 6,7336 (+0,51%) | 0,0130 | 0,115 | 94,5% |
| Este pack, KV NVFP4 | 6,7477 (+0,72%) | 0,0164 | 0,129 | 94,2% |
| llama.cpp Q4_K_M | 6,8086 (+1,63%) | 0,0285 | 0,234 | 92,5% |

En prompts largos (6 chunks de 16.384 tokens), la KL media con KV int8 es 0,0122–0,0123 y con NVFP4 0,0154–0,0156, con acuerdo top-1 del 94,3–95,1%. Los benchmarks de código (HumanEval+ con 164 problemas y MBPP+ con 378 problemas, más un set privado de 24 tareas en Go y TypeScript) se mencionan en la model card, pero los resultados numéricos completos no están incluidos en la información disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria, por ejemplo RTX 5090; el formato NVFP4 requiere estas arquitecturas.
- VRAM: el archivo pesa 21,1 GiB; con caché KV NVFP4 caben 8 slots de 65.536 tokens en 32 GB. Con caché KV int8 se necesitan aproximadamente 31 GiB y empieza a paginar.
- CUDA 13 y una sola tarjeta.
- Motor de inferencia: Basalt (MIT, de jesdga95), con soporte `qwen35moe` que aún no está en la rama principal; se requieren las ramas `qwen35moe`, `qwen35moe-batched-drafter` o `qwen35moe-fp4-prefill`.
- Alternativa: llama.cpp con el GGUF Q4_K_M del modelo base, aunque con menor throughput y solo 8 slots de 32k en f16.
- Potencia: las mediciones se tomaron a 450 W; la tarjeta por defecto opera a 600 W. La lectura de prompts escala con el límite de potencia; la decodificación apenas varía.
- No cabe en GPUs consumer de gama media ni en tarjetas sin soporte NVFP4/Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Qwen3.8-35B-A3B-Distill-Basalt | 35,9B | ~3B | 262.144 | Basalt NVFP4 | Apache-2.0 | Blackwell (RTX 5090) |
| empero-ai/Qwen3.8-35B-A3B-Distill | 35,9B | ~3B | no disponible | safetensors (BF16) | Apache-2.0 | GPU con suficiente VRAM |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | safetensors, GGUF | Apache-2.0 | Amplia variedad |
| GGUF Q4_K_M del modelo base | 35,9B | ~3B | 32k por slot en 8 slots | GGUF | Apache-2.0 | llama.cpp, múltiples GPUs |

La ventaja del pack Basalt es el mayor throughput (565 frente a 275 tokens/s en una petición) y mejor fidelidad a BF16 (KL media 0,0130 frente a 0,0285), a cambio de exigir hardware Blackwell y un motor no integrado aún en la rama principal.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documentan capacidades multilingües.
- Requiere GPU NVIDIA Blackwell (sm_120) y CUDA 13; no es desplegable en Ampere, Ada ni arquitecturas anteriores.
- El soporte `qwen35moe` en Basalt no está en la rama principal, lo que implica usar ramas de desarrollo y builds concretos (`fa73f3ff1b`, `a193a710`); riesgo de inestabilidad y cambios de API.
- La cuantización NVFP4 introduce una degradación medible: +0,72% de perplejidad y acuerdo top-1 del 94,2% frente a BF16; aceptable para código, pero a considerar en tareas de alta precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- Los benchmarks de código del set privado de 24 tareas tienen una variación de ±2 tareas entre ejecuciones, por lo que diferencias menores son ruido.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso; verificar antes de usarlo en pipelines agénticos.
- La licencia Apache-2.0 permite uso comercial, pero el autor del empaquetado no ofrece garantías sobre el modelo base ni sobre el motor Basalt (MIT).
- El modelo base es un destilado de un modelo Qwen no publicado oficialmente como Qwen3.8; conviene validar la procedencia y los términos del modelo original antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Elarihdan/Qwen3.8-35B-A3B-Distill-Basalt
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- GGUF del modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF
- Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality.md
- EvalPlus (HumanEval+, MBPP+): https://github.com/evalplus/evalplus
