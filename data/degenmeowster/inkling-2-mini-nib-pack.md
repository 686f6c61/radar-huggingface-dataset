# degenmeowster/Inkling-2-Mini-Nib-Pack

## Resumen

Inkling-2-Mini-Nib-Pack es un paquete de cuantizaciones del modelo base Thinking Machines Inkling-2-Mini, un transformer MoE híbrido de 26.070.391.040 parámetros (26B) con atención en bucle ("looped hybrid-attention"), un codificador de visión de 23 capas y drafters especulativos MTP DSpark/DFlash 2. El autor del paquete es el usuario de Hugging Face `degenmeowster`, que publica bajo licencia Apache 2.0 y distribuye los pesos en formato GGUF junto con overlays propietarios PRISM v3 (`VQ4 + LDLQ`). El paquete está específicamente orientado a GPUs AMD RDNA3 (`gfx1100`/`gfx1101`), RDNA3.5 (`gfx1151`) y RDNA4 (`gfx1201`/`gfx1200`) mediante el runtime Nib, con configuraciones desde 12 GB hasta 48 GB de VRAM.

El problema que resuelve es el desperdicio de memoria de las cuantizaciones estándar: según la model card, el modelo base se entrenó nativamente con los expertos MoE de las capas 0-19 en NVFP4 y los de las capas 20-23 en MXFP8, mientras que atención, embeddings, LM head, controladores de bucle y normas están en BF16. Un GGUF `Q8_0` convencional (25,90 GiB) reconvierte las capas 0-19 a 8 bits, añadiendo unos 9,5 GiB sin ganancia de calidad. Este pack ofrece tres niveles nativos NVFP4 y dos overlays PRISM v3 de 3 bits que reducen el peso total hasta 9,58 GiB, permitiendo ejecutar el modelo completo con contexto `262.848` tokens y KV en `Q8_0` en GPUs de 12-16 GB.

La relevancia actual del paquete es doble: por un lado, demuestra una ruta de cuantización consciente de la precisión de entrenamiento (mixed-precision nativa) en lugar de una cuantización uniforme posterior; por otro, es uno de los pocos artefactos publicados que apuntan explícitamente al ecosistema AMD ROCm/RDNA con kernels HIP propios, un nicho tradicionalmente desatendido frente a CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención en bucle ("looped hybrid-attention"), más codificador de visión de 23 capas y drafters MTP DSpark/DFlash 2 |
| Parámetros totales | 26.070.391.040 (26B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.848 tokens (según la model card del pack) |
| Tipos de cuantización | NVFP4 (capas 0-19 o 0-23 de expertos MoE), MXFP8 (capas 20-23 en el modelo base), Q8_0 (atención, embeddings, LM head, capas 20-23 en variantes mixtas), F32 (normas y controladores), PRISM v3 VQ4 + LDLQ (4D, 10-12 bits por grupo en overlays) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes NVFP4 y mmproj), `.prism_vq4` (overlays PRISM v3), `safetensors` (drafter MTP), `.bin` (shortlist int32), parches C++/HIP |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines, es un MoE híbrido de 26B parámetros con atención en bucle: los controladores de bucle ("loop controllers") se mantienen en BF16 en todas las variantes del pack, lo que sugiere que la arquitectura repite bloques de atención con parámetros de control independientes. Incorpora además un codificador de visión de 23 capas (empaquetado aparte como `mmproj-Inkling-2-Mini-Q8_0.gguf`, 329,89 MiB) y un sistema de decodificación especulativa MTP con dos drafters: DSpark (3 capas, empaquetado como `mtp.safetensors` en BF16, 606,35 MiB, con un shortlist de vocabulario de 32.834 entradas en `draft_shortlist.bin`) y DFlash 2.

El detalle técnico más relevante es la precisión de entrenamiento nativa: los expertos MoE de las capas 0-19 se entrenaron en NVFP4 y los de las capas 20-23 en MXFP8, mientras que atención, embeddings, LM head, controladores de bucle y normas quedaron en BF16. El pack respeta esa rejilla en la variante `NVFP4-Mixed` y ofrece degradaciones controladas (`NVFP4-23`, `NVFP4-All`) que convierten más capas a NVFP4 a cambio de un aumento medido de divergencia KL. Los overlays PRISM v3 aplican cuantización vectorial 4D (`VQ4`) con corrección LDLQ sobre los expertos MoE, con asignaciones de 10 o 12 bits por grupo (`gu`/`dn`), y requieren un parche C++/HIP (`nib_prism_v2/`, 122,6 KiB) para los kernels de prefill WMMA, decodificación `half4` en LDS y verificación por lotes de DFlash 2/DSpark. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `image-text-to-text` y tag `conversational`.
- Procesamiento de imagen y texto combinados mediante el codificador de visión de 23 capas (variantes con `mmproj`), con soporte declarado de resolución 1080p/1440p en GPUs de 16 GB.
- Razonamiento multi-paso y decodificación especulativa mediante los drafters MTP DSpark (3 capas) y DFlash 2, con verificación por lotes.
- Ejecución de contexto largo: hasta 262.848 tokens con KV en `Q8_0` en configuraciones de 16 GB o superiores.
- Despliegue en GPUs AMD RDNA3, RDNA3.5 y RDNA4 mediante el runtime Nib y kernels HIP/OpenMP.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "thinking" explícito, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en estación de trabajo AMD: con la variante `NVFP4-23` en una RX 7900 XT (20 GB) se desbloquea el contexto completo de 262.848 tokens con KV en `Q8_0`, lo que permite mantener historiales de conversación de cientos de miles de tokens sin truncado ni recuperación externa.
- Análisis de documentos e imágenes en local: el codificador de visión de 23 capas, empaquetado como `mmproj` en `Q8_0`, permite tareas image-text-to-text (descripción, extracción de datos de capturas o diagramas) en GPUs de 16 GB con resolución 1080p/1440p.
- Inferencia en GPU de consumo de 12 GB: la variante `PRISM-v3-ArmB` ocupa 9,58 GiB de pesos y encaja en una RX 7700 XT, habilitando un asistente local de 26B parámetros donde un modelo denso equivalente no cabría.
- Servicio multiusuario ligero: la model card menciona `--slots 8` en la configuración de 20 GB y `--slots 4` en la de 16 GB, lo que permite atender varias sesiones concurrentes en un solo nodo AMD sin recurrir a GPUs de datacenter.
- Evaluación de cuantizaciones y reproducibilidad: el directorio `eval/` incluye logs JSON de SQNR por capa y evaluaciones KLD/PPL sobre WikiText-2, útil para investigadores que comparen estrategias de cuantización mixta frente a `Q8_0`, `IQ4_NL` o `UD-Q4_K_XL`.
- Decodificación especulativa de alto throughput: con el drafter DSpark y DFlash 2, la configuración `PRISM-v3-ArmB` en 16 GB reporta 158,5 tok/s, adecuada para generación interactiva o pipelines de resumen por lotes.
- Prototipado en ROCm: el kit de parches `nib_prism_v2/` (HIP/OpenMP) sirve como base para desarrolladores que quieran portar kernels PRISM v3 a otras arquitecturas o integrarlos en sus propios runtimes.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización (KLD y coincidencia Top-1 frente a `Q8_0`) y de throughput, no benchmarks de tareas estándar.

| Variante | Tamaño en disco | Pesos en GPU | KLD medio | Top-1 igual | Throughput |
|---|---:|---:|---:|---:|---:|
| `NVFP4-Mixed` | 16,42 GiB | 15,89 GiB | 0,0033-0,0035 | 97,46 % | no disponible |
| `NVFP4-23` | 14,99 GiB | 14,46 GiB | 0,00483 | 97,10 % | no disponible |
| `NVFP4-All` | 14,52 GiB | 13,98 GiB | 0,00529 | 96,98 % | no disponible |
| `PRISM-v3-All12b` | 8,90 GiB | 10,53 GiB (total) | 0,0285 (vs. Mixed) | 92,95 % (Top-5 99,83 %) | no disponible |
| `PRISM-v3-ArmB` | 7,95 GiB | 9,58 GiB (total) | 0,0429 (vs. Mixed) | 91,31 % (Top-5 99,64 %) | 158,5 tok/s (16 GB) |
| Referencia `IQ4_NL` | no disponible | no disponible | 0,0095 | no disponible | no disponible |
| Referencia `UD-Q4_K_XL` | no disponible | no disponible | 0,0107 | no disponible | no disponible |

Según la model card, `NVFP4-All` (14,52 GiB) presenta aproximadamente la mitad del KLD de los GGUF de 4 bits estándar citados, ahorrando 1,90 GiB de VRAM. Los overlays PRISM v3 reducen entre 5,8 y 6,8 GiB respecto a `NVFP4-Mixed` y superan a `GSQ-RCO-IQ3_S` entre un 10,5 % y un 14,8 % en decodificación bruta. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 9,58 GiB de pesos (PRISM-v3-ArmB) hasta 15,89 GiB (NVFP4-Mixed), más KV cache en `Q8_0` para contexto largo; la configuración completa de 262K contexto con DFlash 2 en 16 GB queda en 15,86 GiB totales según la model card.
- GPUs recomendadas por variante: `NVFP4-Mixed` para 24-48 GB (RX 7900 XTX, Radeon AI PRO R9700, W7900, W7800); `NVFP4-23` para 20 GB (RX 7900 XT); `NVFP4-All` y `PRISM-v3-All12b` para 16 GB (RX 9070 XT, RX 7800 XT, RX 9060 XT); `PRISM-v3-ArmB` para 12-16 GB (RX 7700 XT, RX 9070 XT, RX 7800 XT).
- Cabe en GPU de consumo: sí, desde una RX 7700 XT de 12 GB con `PRISM-v3-ArmB`; en 16 GB se desbloquean contexto de 70-74K con `NVFP4-All` o el contexto completo de 262K con los overlays PRISM.
- Opciones de despliegue: runtime Nib (https://github.com/Chromadera/nib) sobre ROCm con kernels HIP/OpenMP; el formato GGUF es compatible con llama.cpp, pero los kernels PRISM v3 y los parches `nib_prism_v2/` son específicos de Nib. Compatibilidad con vLLM, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: 158,5 tok/s reportados para `PRISM-v3-ArmB` en 16 GB con contexto 262K y DFlash 2; el resto de configuraciones no dispone de cifras publicadas.
- Arquitecturas soportadas: AMD RDNA3 (`gfx1100`/`gfx1101`), RDNA3.5 (`gfx1151`) y RDNA4 (`gfx1201`/`gfx1200`). Soporte CUDA: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | 26B | 262.848 | BF16/NVFP4/MXFP8 nativo | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Nib-Pack (este) | 26B | 262.848 | NVFP4 y PRISM v3 VQ4, 7,95-16,42 GiB | Apache 2.0 | Hugging Face, orientado a AMD ROCm |
| GGUF `Q8_0` estándar de Inkling-2-Mini | 26B | 262.848 | Q8_0, 25,90 GiB | Apache 2.0 | Hugging Face |
| GGUF `IQ4_NL` / `UD-Q4_K_XL` de Inkling-2-Mini | 26B | 262.848 | 4 bits, KLD 0,0095-0,0107 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque en la información disponible no se identifican modelos de terceros con arquitectura y tamaño equiparables. Frente a las cuantizaciones estándar del propio Inkling-2-Mini, este pack reduce el peso entre 9,5 y 18 GiB y mejora el KLD entre 2 y 3 veces en las variantes NVFP4, a costa de requerir el runtime Nib y hardware AMD.

## Limitaciones y advertencias

- Los overlays PRISM v3 degradan la fidelidad de forma medible: KLD de 0,0285 (All12b) y 0,0429 (ArmB) frente a `NVFP4-Mixed`, con Top-1 del 92,95 % y 91,31 % respectivamente; no son adecuados para tareas que exijan máxima precisión.
- El pack está atado al runtime Nib y a kernels HIP/OpenMP propios; los parches `nib_prism_v2/` deben aplicarse manualmente y no hay garantía de compatibilidad con llama.cpp, vLLM u otros motores.
- Soporte exclusivo de GPUs AMD RDNA3/RDNA3.5/RDNA4 según la model card; no se documenta soporte CUDA ni CPU.
- El autor del paquete (`degenmeowster`) no es el desarrollador del modelo base; la calidad de las cuantizaciones depende de un tercero y los checksums SHA-256 publicados deben verificarse antes de usar los pesos.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe homogéneo.
- La licencia Apache 2.0 del paquete no exime de verificar la licencia y condiciones del modelo base `thinkingmachines/Inkling-2-Mini` para uso comercial.
- El contexto completo de 262.848 tokens solo es viable con KV en `Q8_0` y configuraciones de VRAM específicas; en GPUs de 16 GB con `NVFP4-All` el contexto práctico baja a 70-74K.
- El repositorio ocupa 68,4 GB, muy por encima del peso de una sola variante; conviene descargar únicamente el archivo necesario.

## Enlaces

- Hugging Face del pack: https://huggingface.co/degenmeowster/Inkling-2-Mini-Nib-Pack
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Nib: https://github.com/Chromadera/nib
