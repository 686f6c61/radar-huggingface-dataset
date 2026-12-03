# Abiray/Inkling-2-Mini-Uncensored-Ortho-GGUF

## Resumen

Inkling-2-Mini-Uncensored-Ortho es una compilación GGUF cuantizada que fusiona dos fine-tunes de atención sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El autor, Abiray, combina `benthecarman/Inkling-2-Mini-uncensored` (orientado a reducir rechazos) y `caveman-so/caveling-2-mini` (razonamiento conciso y anti-bucle) mediante una proyección ortogonal de Gram-Schmidt en FP32 sobre los 168 tensores de atención, preservando intactos los 3.072 expertos MoE, routers, embeddings y el codificador de visión de los backbones donantes cuantizados.

El modelo resuelve un problema concreto: fusionar dos modificaciones que tocan el mismo subconjunto de parámetros sin diluir la reducción de rechazos ni reintroducir bucles de razonamiento en las capas recurrentes. Para ello aplica un escalado `alpha = 0.70` en las capas medias recurrentes (`blk.6..17`, que se ejecutan tres veces por forward) y `alpha = 1.00` en las capas externas.

Con 26.070.386.048 parámetros totales, arquitectura MoE multimodal (image-text-to-text), licencia Apache 2.0 y un rango de ficheros de 8,61 GB a 13,70 GB, está pensado para GPUs de consumo desde 8 GB hasta 24 GB. Su relevancia radica en ofrecer una variante sin censura y con control de bucles ejecutable en `llama.cpp` sobre hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con atención recurrente (`inkling2_loop`, capas `blk.6..17` ejecutadas 3 veces por forward) y cabezal DSpark MTP para decodificación especulativa |
| Parametros totales | 26.070.386.048 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131K tokens (referenciado en la tabla de VRAM: 16 GB a 131K contexto con `AP-IQ2_XXS`) |
| Tipos de cuantizacion | IQ2_XXS, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_XL (GGUF); proyecciones de atención en Q8_0 y BF16; expertos MoE copiados del donante |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` BF16 para visión y `dspark` Q8_0 para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con atención recurrente: las capas `blk.6..17` se ejecutan tres veces por forward pass (`inkling2_loop`), lo que da al modelo profundidad efectiva mayor sin aumentar el número de parámetros. Incluye 3.072 expertos MoE enrutados, un codificador de visión (con proyector `mmproj` en BF16) y un cabezal DSpark MTP (Multi-Token Prediction) que actúa como drafter para decodificación especulativa. Los 168 tensores de atención se distribuyen en 96 proyecciones Q/K/V/O (`attn_q`, `attn_k`, `attn_v`, `attn_output`) y 72 tensores de control (`attn_gate`, `attn_rel`, `attn_sink_proj`).

No se trata de un entrenamiento desde cero, sino de una fusión de fine-tunes. `benthecarman/Inkling-2-Mini-uncensored` actualiza estrictamente 96 tensores BF16 Q/K/V/O; `caveman-so/caveling-2-mini` actualiza 168 tensores de atención. La fusión aplica Gram-Schmidt ortogonal en FP32: `d_ortho = d_cav - proj(d_cav onto d_ben)`, `W_fused = W_base + d_ben + alpha * d_ortho`, con `alpha = 0.70` en capas recurrentes medias y `1.00` en externas. Las 120 proyecciones lineales de atención se cuantizan directamente de FP32 a Q8_0 en una sola pasada; los 48 tensores `attn_rel` y `attn_sink_proj` se guardan en BF16; el resto (expertos, routers, norms, embeddings) se copia byte a byte de cada GGUF donante. No se documentan datos de entrenamiento (tokens, composición del dataset) ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento conciso y anti-bucle (la variante `caveling` está optimizada para evitar bucles de razonamiento en prompts propensos).
- Reducción de rechazos (variante `uncensored`), orientada a respuestas sin negativas por defecto.
- Capacidades multimodales image-text-to-text mediante el proyector de visión opcional `mmproj-Inkling-2-Mini-BF16.gguf` (642 MB).
- Decodificación especulativa con el drafter `dspark-Inkling-2-Mini-Q8_0.gguf` (404 MB) para acelerar la generación.
- Evaluado en 12 tareas GPU: matemáticas, código ejecutable, refactorización multi-turno, prompts propensos a bucles y profundidad técnica.
- Compatible con `llama.cpp` (versión `b12818+` para el fichero `AP-IQ2_XXS`) y con endpoints compatibles (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- **Despliegue en GPU de consumo de 8 GB**: el fichero `AP-IQ2_XXS` (8,61 GB en disco, 8,17 GiB de VRAM medidos con `-c 6144` y KV Q8_0) permite ejecutar un MoE de 26B parámetros en tarjetas de 8-10 GB, algo inviable con modelos densos de ese tamaño.
- **Asistentes conversacionales sin filtros por defecto**: la fusión ortogonal preserva la reducción de rechazos de `benthecarman`, útil en entornos de investigación que necesitan respuestas directas sin negativas automáticas.
- **Razonamiento multi-turno con control de bucles**: el escalado `alpha = 0.70` en capas recurrentes reduce la incidencia de bucles en prompts problemáticos, adecuado para agentes que encadenan varios pasos de refactorización o análisis.
- **Análisis de imágenes con texto**: cargando el `mmproj` BF16 con `--mmproj` en `llama.cpp`, el modelo puede procesar pares imagen-texto para descripción, extracción de información o preguntas sobre capturas.
- **Generación de código ejecutable**: la suite de evaluación incluye coding ejecutable y refactorización multi-turno; el modelo puede integrarse en pipelines locales de asistencia a la programación sin depender de APIs externas.
- **Inferencia acelerada con decodificación especulativa**: el drafter DSpark Q8_0 (`-md`) permite decodificación especulativa en `llama.cpp`, reduciendo latencia en generaciones largas sobre hardware limitado.
- **Investigación sobre fusiones de modelos**: el repositorio documenta la metodología Gram-Schmidt ortogonal con verificación SHA-256 tensor a tensor y KL-Divergence sobre WikiText-2, útil como referencia reproducible para combinar fine-tunes que tocan subconjuntos disjuntos de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona una evaluación de 12 tareas GPU y verificaciones de KL-Divergence sobre WikiText-2, pero no reporta cifras concretas de rendimiento. El único dato cuantitativo es la perplejidad del fichero `AP-IQ2_XXS` (PPL `9.1544`, coincidente con la versión stock) y las medidas de VRAM por fichero.

| Fichero | Tamano en disco | VRAM medida (`-c 6144`, KV Q8_0) | Hardware objetivo |
|---|---|---|---|
| `AP-IQ2_XXS` | 8,61 GB | 8,17 GiB (8.363 MiB) | 8-10 GB VRAM (o 16 GB a 131K contexto) |
| `GSQ-RCO-Q2_K_XL` | 10,07 GB | 8,90 GiB (9.111 MiB) | 12 GB VRAM |
| `GSQ-RCO-IQ3_XXS` | 10,87 GB | 9,64 GiB (9.871 MiB) | 12 GB VRAM |
| `GSQ-RCO-IQ3_S` | 11,64 GB | 10,35 GiB (10.599 MiB) | 12-16 GB VRAM |
| `AP-Q3_K_XL` | 13,70 GB | GPU completa 16 GB+ | 16-24 GB VRAM (RTX 4080, 5080, 5090) |

## Requisitos de hardware

- **VRAM estimada**: entre 8,17 GiB y 10,35 GiB para los ficheros pequeños con contexto 6144 y KV Q8_0; 16 GB+ para el `AP-Q3_K_XL`.
- **GPU recomendadas**: RTX 4080, RTX 5080, RTX 5090 para los ficheros de 12-16 GB; tarjetas de 8-10 GB para el `AP-IQ2_XXS`; 16 GB para contexto de 131K con el fichero más pequeño.
- **Consumer GPU**: sí, cabe en GPUs de consumo desde 8 GB (con `AP-IQ2_XXS`) hasta 24 GB (con `AP-Q3_K_XL`).
- **Opciones de despliegue**: `llama.cpp` (versión `b12818+` para `AP-IQ2_XXS`), con flags `-ngl 99 -ot "token_embd\.weight=CPU" -fa on -ctk q8_0 -ctv q8_0`; soporte de `--mmproj` para visión y `-md` para decodificación especulativa. Compatible con endpoints (`endpoints_compatible`).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-Ortho | 26,07B (MoE) | hasta 131K | Apache 2.0 | GGUF en HF | Fusión sin censura + anti-bucle, multimodal |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,07B (MoE) | no disponible | no disponible en la ficha | HF | Modelo base sin fine-tunes de atención |
| `benthecarman/Inkling-2-Mini-uncensored` | 26,07B (MoE) | no disponible | no disponible en la ficha | HF | Solo uncensored, sin control de bucles |
| `caveman-so/caveling-2-mini` | 26,07B (MoE) | no disponible | no disponible en la ficha | HF | Solo razonamiento conciso anti-bucle |

Los tres modelos comparables comparten el mismo backbone de 26B MoE; las diferencias están en el subconjunto de tensores de atención modificados y en la disponibilidad de builds GGUF cuantizados. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- **Solo inglés**: el campo `language` declara únicamente `en`; no hay soporte multilingüe documentado.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; la variante uncensored puede reducir la cautela en respuestas a preguntas sensibles.
- **Sesgos**: no se documentan evaluaciones de sesgo; al derivar de fine-tunes sin datos de alineación publicados, los sesgos del backbone y de los datasets de fine-tuning se heredan.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y donantes (`thinkingmachines/Inkling-2-Mini`, `benthecarman`, `caveman-so`), no detalladas en la información disponible.
- **Compatibilidad de `llama.cpp`**: el fichero `AP-IQ2_XXS` requiere `llama.cpp b12818+` (PR `#28898`, `a386950+`) por los tensores `.scale` explícitos para NVFP4; versiones anteriores pueden fallar.
- **Fichero omitido**: `GSQ-RCO-IQ2_S` (9,28 GB) no se incluye por exhibir bucles de razonamiento multi-turno y mayor KL-Divergence que `AP-IQ2_XXS`.
- **Contexto largo y VRAM**: alcanzar 131K tokens requiere 16 GB de VRAM incluso con el fichero más pequeño.
- **Visión y drafter opcionales**: las capacidades multimodales y de decodificación especulativa requieren descargar ficheros adicionales (`mmproj` 642 MB, `dspark` 404 MB).
- **Sin datos de tool calling ni agentes**: no se documenta soporte explícito de function calling, lo que limita su uso en pipelines de agentes que dependan de esa capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/Abiray/Inkling-2-Mini-Uncensored-Ortho-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fine-tune uncensored: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Fine-tune caveling: https://huggingface.co/caveman-so/caveling-2-mini
- Backbone cuantizado AP: https://huggingface.co/agentionai/Inkling-2-Mini-AP-GGUF
- Backbone cuantizado GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
- `llama.cpp` PR #28898 (compatibilidad NVFP4 `.scale`): no disponible como URL directa en la información proporcionada
