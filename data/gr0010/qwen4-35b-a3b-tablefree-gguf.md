# gr0010/Qwen4-35B-A3B-TableFree-GGUF

## Resumen

Qwen4-35B-A3B-TableFree-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B-TableFree, un derivado de Qwen4-35B-A3B publicado por el desarrollador independiente gr0010. El modelo base original es un transformer de tipo Mixture of Experts (MoE) con 35.875.202.944 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B), e incorpora capacidades de visión (pipeline image-text-to-text). La innovación principal de esta familia es la eliminación de la tabla de lookup PLE de 41 GB que el modelo original necesita en la capa 2, lo que reduce drásticamente el consumo de RAM de CPU durante la inferencia.

Este repositorio concreto ofrece tres cuantizaciones GGUF (Q3_K_XL, Q4_K_XL y Q8_K_XL) generadas mediante una técnica propia denominada Intact-Teacher Quantization-Aware Distillation (QAD), en lugar de post-entrenamiento de cuantización estándar (PTQ). La versión Q3_K_XL ocupa 15,52 GB en disco y requiere 13,69 GiB de VRAM, lo que la hace ejecutable en GPUs de 16 GB y en Macs de 24 GB o más, manteniendo según el autor un 98,75% de recuperación respecto al modelo original en las pruebas publicadas.

El modelo es relevante porque demuestra que es posible ejecutar un MoE multimodal de 35B parámetros con contexto largo en hardware de consumo, sin el lastre de memoria de la tabla PLE original, y con un rendimiento en razonamiento, matemáticas y visión cercano al modelo completo. La licencia es Apache 2.0 y los pesos están disponibles en formato GGUF para llama.cpp, además de los safetensors BF16 del modelo base para vLLM y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision encoder y MTP (multi-token prediction) |
| Parametros totales | 35.875.202.944 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | No disponible (el autor menciona un límite de 65.536 tokens en las evaluaciones) |
| Tipos de cuantizacion | Q3_K_XL (15,52 GB), Q4_K_XL (22,08 GB), Q8_K_XL (40,81 GB); vision encoder en BF16 (mmproj-BF16.gguf, 0,90 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file, compatible con llama.cpp); safetensors BF16 en el modelo base |
| Tamano del repo | 95,6 GB |
| Descargas | 18 |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.875 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Incorpora un encoder de visión de 334 tensores (preservado intacto en el fichero mmproj-BF16.gguf) y una cabeza de multi-token prediction (MTP) que, según el autor, no consume VRAM adicional salvo que se active. La característica arquitectónica más destacable es la eliminación de la tabla de lookup PLE de 41 GB que el Qwen4 original requiere en la capa 2: el autor señala que eliminar esa tabla de forma directa degrada el modelo (perplejidad de 4,6 a 30,8), por lo que desarrolló una destilación quirúrgica en dos etapas para absorberla en el modelo TableFree BF16, manteniendo visión y MTP intactos y alcanzando una perplejidad de 4,76.

Las cuantizaciones de este repositorio no se generaron con PTQ estándar, sino con una QAD progresiva con profesor intacto y optimización quirúrgica de tensores, sin tensores de 2 bits. El autor reporta perplejidad de 4,82 para Q4_K_XL y 4,92 para Q3_K_XL, y afirma que Q3_K_XL supera a un PTQ estándar de 4 bits en tamaño de 3 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (reasoning effort) en llama.cpp.
- Razonamiento matemático: resultados publicados en AIME 2025 (90,0% en Q3_K_XL) y GPQA-Diamond (84,0% en 100 ítems, 86,4% en 184 ítems).
- Comprensión de imágenes y gráficos: pipeline image-text-to-text con encoder de visión Qwen4; ChartQA del 94,0% en Q3_K_XL.
- Generación de código: LiveCodeBench v6 del 56,7% en Q3_K_XL.
- Soporte de tool calling y function calling: el autor menciona que el trabajo agéntico con herramientas se mantiene casi sin pérdida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking) con etiquetas think, activable mediante `--reasoning-effort`.
- Multi-token prediction (MTP) integrado, con 0 MiB de VRAM adicional salvo que se active.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente de razonamiento local en GPU de consumo: con Q3_K_XL (13,69 GiB de VRAM) se puede desplegar en una RTX 4090 o en un Mac de 24 GB para tareas de razonamiento matemático y científico, gracias a su rendimiento en AIME 2025 y GPQA.
- Análisis de documentos con gráficos: el encoder de visión y el 94,0% en ChartQA permiten extraer datos de tablas, gráficos e infografías en flujos de automatización documental.
- Generación de código asistida en local: con LiveCodeBench del 56,7% y soporte de tool calling, se puede integrar en editores o pipelines de CI/CD para autocompletado y revisión de código sin enviar datos a la nube.
- Agentes multi-paso con herramientas: el soporte de function calling y el modo de razonamiento permiten construir agentes que consultan APIs, ejecutan cálculos y encadenan pasos, manteniendo el contexto hasta 65.536 tokens en las evaluaciones.
- Despliegue en portátiles y equipos sin GPU dedicada: la reducción de RAM de CPU de 39,1 GiB a 0,40 GiB en Q3_K_XL permite ejecutar el modelo en Macs de 24 GB o portátiles con 16 GB de VRAM compartida.
- Investigación y fine-tuning sobre el modelo base: los safetensors BF16 de Qwen4-35B-A3B-TableFree permiten ajuste fino y RL en vLLM o transformers sin la tabla PLE de 41 GB.
- Procesamiento por lotes de alto rendimiento: con 232 tok/s de mediana y 274 tok/s de pico en una RTX 4090 (Q3_K_XL), es adecuado para tareas de generación masiva donde el coste por token importa.

## Benchmarks y rendimiento

| Modelo | Disco total | RAM PLE CPU | MTP-2 misma GPU | AIME 2025 (30) | ChartQA Vision (100) | Media 2 suites |
|---|---:|---:|---:|---:|---:|---:|
| Stock Qwen4 BF16 (+41 GB PLE) | 112,81 GB | 39,1 GiB | 110,1 tok/s (1,00x) | 93,3% (28/30) | 93,0% (93/100) | 93,2% |
| TableFree BF16 (autor) | 71,81 GB | 0,97 GiB | 161,7 tok/s (1,47x) | No disponible | 93,0% (93/100) | No disponible |
| TableFree Q3_K_XL (autor) | 15,52 GB | 0,40 GiB | 201,1 tok/s (1,83x) | 90,0% (27/30) | 94,0% (94/100) | 92,0% (98,75%) |

Resultados adicionales de Q3_K_XL reportados por el autor: GPQA-Diamond 84,0% (84/100) y 86,4% en 184 ítems (frente al 86,9% oficial del modelo stock), LiveCodeBench v6 56,7% (17/30), AIME con semilla bonus 96,3% (26/27). Q4_K_XL: ChartQA-100 del 91,0% (164,1 tok/s) y 169/200 (84,5%) en la evaluación de 5 suites, frente a 170/200 (85,0%) de Q3_K_XL y 167/200 (83,5%) de un PTQ estándar de 4 bits. Q8_K_XL: perplejidad 4,762 y Top-1 del 96,8%.

## Requisitos de hardware

- VRAM estimada: Q3_K_XL 13,69 GiB (14,06 GiB con MTP-2); Q4_K_XL 19,61 GiB; Q8_K_XL 37,05 GiB; encoder de visión 0,84 GiB adicional.
- GPU recomendadas: RTX 4090 (16 GB no basta para Q4, sí para Q3), GPUs de 24 GB para Q4_K_XL, GPUs de 48 GB o más para Q8_K_XL.
- Cabe en GPU de consumo: sí, Q3_K_XL en GPUs de 16 GB y Macs de 24 GB o más; Q4_K_XL en GPUs de 24 GB y Macs de 32 GB o más.
- Opciones de despliegue: llama.cpp (versión stock, commit 9aeaa88 en las pruebas), con soporte de `--reasoning-effort` y MTP; el modelo base BF16 en vLLM y transformers.
- Latencia y throughput: 201,1 tok/s con MTP-2 en una RTX 4090 para Q3_K_XL (232 tok/s de mediana, 274 de pico), frente a 110,1 tok/s del modelo stock BF16; Q4_K_XL a 164,1 tok/s en la misma GPU.
- RAM de CPU: 0,40 GiB para Q3_K_XL, frente a 39,1 GiB del modelo stock con tabla PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TableFree-GGUF Q3_K_XL | 35,9B totales / ~3B activos | Hasta 65.536 en evaluaciones | AIME 90,0%, ChartQA 94,0%, GPQA-D 86,4% | Apache 2.0 | GGUF, 15,52 GB |
| Qwen4-35B-A3B stock BF16 (+41 GB PLE) | 35,9B totales / ~3B activos | No disponible | AIME 93,3%, ChartQA 93,0%, GPQA-D 86,9% | Apache 2.0 (modelo original) | Safetensors BF16, 112,81 GB |
| PTQ estándar de 4 bits (referencia del autor) | 35,9B totales / ~3B activos | No disponible | 167/200 (83,5%) en 5 suites | Apache 2.0 | GGUF de 4 bits |
| Unsloth UD-Q3_K_XL (referencia del autor) | 35,9B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | GGUF, aproximadamente el doble de tamaño |

## Limitaciones y advertencias

- Pérdida de conocimiento factual cerrado: el autor reporta que TriviaQA cae del 80,2% al 57,3% en BF16 al eliminar la tabla PLE, por lo que las preguntas de cultura general con nombres propios sin contexto empeoran.
- Riesgo de alucinación en dominios factuales: coherente con la pérdida anterior, el modelo puede inventar datos en preguntas cerradas de conocimiento enciclopédico.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe en la model card.
- Longitud de contexto no especificada: solo se menciona un límite de 65.536 tokens usado en las evaluaciones, no la ventana oficial del modelo.
- Checkpoint temprano: el autor lo describe como un checkpoint inicial de un proyecto mayor (Wolle-One), por lo que puede haber cambios y falta de validación externa.
- Trazabilidad limitada: 18 descargas y 1 like en el momento de la ficha, sin evaluaciones independientes publicadas.
- Cuantizaciones Q3_K_XL y Q4_K_XL generadas con QAD propietaria: los resultados reportados son del propio autor y no han sido replicados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener sus propias condiciones que conviene verificar antes de producción.
- El modelo depende de la versión de llama.cpp: las pruebas se hicieron con el commit 9aeaa88 y funciones como MTP y reasoning effort pueden requerir versiones recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree-GGUF
- Modelo base BF16: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- Proyecto Wolle: https://wolle.ai
- Perfil del autor: https://gr.bio
- Apoyo en Ko-fi: https://ko-fi.com/grdotbio
- Hilo con demos en X: https://x.com/grdotbio
