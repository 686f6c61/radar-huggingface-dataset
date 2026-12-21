# benthecarman/Inkling-2-Mini-uncensored-GGUF

## Resumen

Inkling-2-Mini-uncensored-GGUF es la conversión a formato GGUF de cuantizaciones del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `benthecarman`. Se trata de un modelo multimodal (image-text-to-text) de arquitectura Mixture of Experts (MoE) con aproximadamente 26.070 millones de parámetros totales, afinado mediante técnicas de abliteración para eliminar rechazos en conversación. El repositorio incluye además borradores de decodificación especulativa (DFlash 2 y DSpark MTP) entrenados específicamente sobre este checkpoint, lo que permite acelerar la inferencia en `llama.cpp`.

El modelo resuelve el problema de ejecutar un LLM multimodal de 26B parámetros en hardware de consumo mediante cuantizaciones que van desde IQ4_XS (13,7 GiB) hasta Q8_0 (25,9 GiB), manteniendo el proyector de visión (`mmproj-F16.gguf`). Su relevancia actual radica en combinar decodificación especulativa de última generación (hasta 165,2 tok/s en RTX 5090 con DFlash 2) con una ventana de contexto de 65.536 tokens y soporte de tool calling, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con soporte `inkling2_loop` |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado con `-c 65536`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (y BF16 para los borradores) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más NVFP4/MXFP8 y W4A16 INT4 en repos alternativos |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint `thinkingmachines/Inkling-2-Mini`, convertido a GGUF mediante `ggml-org/llama.cpp` con soporte para `inkling2_loop`, DFlash 2 y DSpark MTP. La arquitectura MoE combina un backbone transformer con expertos dispersos, y el modelo original incorpora capacidades multimodales mediante un proyector de visión (`mmproj-F16.gguf`, 610 MiB). El proceso de abliteración aplicado en el checkpoint padre (`spellbreak/Inkling-2-Mini-uncensored`) reduce la tasa de rechazo del 91,0% del modelo base al 6,32%–7,58% en un conjunto de evaluación de 633 prompts, con una divergencia KL de 0,129 respecto al base y de solo 0,0059 en anclas benignas, lo que indica que la abliteración preserva el comportamiento en tareas estándar.

Los borradores especulativos DFlash 2 y DSpark fueron entrenados on-policy sobre este checkpoint uncensored. DFlash 2 parte de `incoai/Inkling-2-Mini-DFlash2` (Apache-2.0) y DSpark es un MTP (Multi-Token Prediction) afinado. Ambos están disponibles en Q8_0 y BF16. La evaluación del checkpoint padre reporta MMLU de 77,3% (14.042 preguntas, 5-shot generativo), HumanEval de 98,2% (164 problemas), BFCL v4 tool calling de 80,2% (1.205 prompts) e ICL de 99,1% (108 tareas, incluyendo 12/12 en NIAH de 4k y 16k).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y matemáticas (evaluado en MMLU y benchmarks de math).
- Generación de código (HumanEval 98,2%).
- Capacidad multimodal image-text-to-text mediante el proyector de visión `mmproj-F16.gguf`.
- Tool calling y function calling (BFCL v4 80,2%).
- Razonamiento multi-paso y uso en agentes.
- Modo de razonamiento configurable (`reasoning_effort="low"` en los benchmarks; etiquetas think en el modelo base).
- Comportamiento uncensored/abliterated: baja tasa de rechazo (6,32%–7,58%).
- Decodificación especulativa nativa con DFlash 2 y DSpark MTP.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con 65.536 tokens de contexto, suficiente para mantener historiales largos y documentación de producto sin truncar.
- Generación de código en producción: con HumanEval de 98,2% y soporte de tool calling (BFCL v4 80,2%), puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de tests.
- Agentes autónomos con herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que invocan APIs externas en flujos de trabajo complejos.
- Análisis de documentos e imágenes: la capacidad image-text-to-text con el proyector de visión permite extraer información de capturas, diagramas o documentos escaneados en local.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (13,7 GiB) y Q4_K_M (16,3 GiB) caben en GPUs de 16–24 GB, permitiendo inferencia privada en estaciones de trabajo sin GPU de datacenter.
- Investigación en seguridad y alineación: el modelo uncensored sirve para estudiar comportamientos de rechazo, sesgos y robustez en entornos controlados, con métricas de KL y tasas de rechazo publicadas.
- Servidores de inferencia de alto rendimiento: con DFlash 2 se alcanzan 165,2 tok/s en RTX 5090, adecuado para aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

Evaluación del checkpoint padre (`spellbreak/Inkling-2-Mini-uncensored`, NVFP4/MXFP8, `temperature=1.0`, `seed=0`):

| Benchmark | Base Inkling-2-Mini | Uncensored (parent) |
|---|---:|---:|
| Exact KL from base (300 prompts, BF16) | 0,000 | 0,129 |
| Exact BF16 KL on benign anchors (108) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot) | 76,6% | 77,3% |
| HumanEval (164 problemas, off/low) | 97,6% / 98,2% | 98,2% / 98,2% |
| BFCL v4 tool calling (1.205 prompts) | 79,5% | 80,2% |
| ICL (108 tareas, 4k/16k NIAH) | — | 99,1% (107/108) |
| Held-out refusal set (633, low/off) | 91,0% / 91,0% | 6,32% / 7,58% |

Benchmark de decodificación especulativa (`llama.cpp`, Q4_K_M, RTX 5090):

| Drafter | Overall | draft_acc (len) | Code | Math | Chat | Uncensored | tool_use |
|---|---:|---:|---:|---:|---:|---:|---:|
| None | 114,0 tok/s | — | 114,0 | 113,6 | 115,3 | 115,4 | — |
| Bundled DSpark (BF16) | 134,2 tok/s | 27,55% (2,93) | 177,0 | 149,7 | 100,9 | 90,2 | — |
| This DSpark (BF16) | 135,3 tok/s | 27,88% (2,95) | 177,1 | 150,4 | 101,0 | 91,7 | — |
| This DSpark (Q8_0) | 143,3 tok/s | 27,88% (2,95) | 190,0 | 158,8 | 106,4 | 97,4 | — |
| incoai DFlash 2 (BF16) | 164,5 tok/s | 31,63% (3,21) | 213,7 | 185,3 | 128,0 | 116,8 | 145,6 / 165,1 |
| This DFlash 2 (BF16) | 164,0 tok/s | 31,65% (3,22) | 210,3 | 181,2 | 128,1 | 117,2 | 157,1 / 174,3 |
| This DFlash 2 (Q8_0) | 165,2 tok/s | 31,29% (3,19) | 213,3 | 186,3 | 129,0 | 118,8 | 161,1 / 175,2 |

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ4_XS 13,7 GiB (16 GB+), Q4_K_M 16,3 GiB (24 GB), Q5_K_M 18,5 GiB (24 GB+), Q6_K 21,9 GiB (32 GB), Q8_0 25,9 GiB (32 GB).
- GPU recomendadas: RTX 5090 (benchmarks oficiales a 165,2 tok/s con DFlash 2), GPUs de 24 GB como RTX 4090 o RTX 3090 para Q4_K_M/Q5_K_M, GPUs de 32 GB o memoria unificada de Apple Silicon para Q6_K/Q8_0.
- Cabe en GPU de consumo: sí, desde 16 GB con IQ4_XS hasta 32 GB con Q8_0.
- Opciones de despliegue: `llama.cpp` (`llama-server`), formatos alternativos NVFP4/MXFP8 para SGLang y vLLM en Blackwell/Hopper, y W4A16 INT4 para vLLM en Ampere.
- Latencia y throughput: 114,0 tok/s sin drafter; 143,3 tok/s con DSpark Q8_0 (1,26x); 165,2 tok/s con DFlash 2 Q8_0 (1,45x) en RTX 5090 con Q4_K_M.
- El proyector de visión añade 610 MiB y los borradores especulativos entre 386 MiB y 955 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored (este) | 26,07B | 65.536 | MMLU 77,3%, HumanEval 98,2% | Apache-2.0 | GGUF, NVFP4/MXFP8, W4A16 |
| Base Inkling-2-Mini | 26,07B | no disponible | MMLU 76,6%, HumanEval 97,6% | no disponible | checkpoint original |
| spellbreak/Inkling-2-Mini-uncensored | 26,07B | no disponible | MMLU 77,3%, HumanEval 98,2% | Apache-2.0 | NVFP4/MXFP8, W4A16 |

No se dispone de datos de benchmarks para modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteración elimina salvaguardas de rechazo (tasa de rechazo del 6,32%–7,58%), lo que implica riesgo de generar contenido dañino o inapropiado sin filtros; no es adecuado para despliegues públicos sin moderación adicional.
- Riesgo de alucinación inherente a los LLM; el modelo no incluye mecanismos de verificación factual.
- La evaluación de KL muestra una divergencia de 0,129 respecto al base, lo que puede afectar sutilmente a comportamientos en dominios sensibles.
- Los idiomas soportados no están documentados en la información disponible.
- Aunque la licencia es Apache-2.0, el uso comercial del modelo uncensored conlleva responsabilidad legal sobre el contenido generado.
- El contexto máximo verificado en la configuración de ejemplo es de 65.536 tokens; no se documentan pruebas más allá de ese límite.
- El rendimiento de decodificación especulativa depende del hardware; en GPUs inferiores a RTX 5090 las cifras serán menores.
- Los borradores DFlash 2 y DSpark están entrenados sobre este checkpoint concreto y pueden no ser compatibles con otras variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint uncensored padre: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Formato W4A16: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-W4A16
- Borrador DFlash 2 upstream: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Patrocinador: https://maple.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
