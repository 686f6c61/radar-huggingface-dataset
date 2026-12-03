# Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF

## Resumen

Inkling-2-Mini-Atlas-Elastic-GGUF es una colección de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts (MoE) "looped" de 26.070 millones de parámetros con una ventana de contexto nativa de 1.048.576 tokens. El trabajo lo publica Atlas3D bajo licencia Apache 2.0 y está pensado para ejecutarse en `llama.cpp` (en concreto con su fork Atlas Engine v7), lo que permite desplegar el modelo en GPUs de consumo desde 12 GB de VRAM.

La innovación principal es la "elastic loop-tiered quantization": en lugar de aplicar una cuantización uniforme a todas las capas, se conserva mayor precisión en el núcleo de razonamiento (bloques 6-17, que se ejecutan 3 veces por token) y en la "coda" de salida (bloques 20-23), mientras se comprimen más agresivamente las capas de preludio y puente de un solo paso (bloques 0-5 y 18-19). Según el autor, esto reduce la divergencia KL frente a BF16 en un 20,1% respecto a una asignación uniforme del mismo tamaño de archivo.

El resultado es un conjunto de archivos GGUF entre 7,90 y 12,60 GiB que caben en GPUs consumer (RTX 4090, 4080, 3090, 3060 de 12 GB) manteniendo contexto de 64K, lo que convierte un modelo de 26B MoE con contexto de un millón de tokens en algo desplegable en hardware asequible. Es relevante ahora porque demuestra que la cuantización selectiva por estructura de cómputo (capas repetidas) supera a la cuantización uniforme en modelos con bucles de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con núcleo "looped" (bloques 6-17 ejecutados 3 veces por token) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (64K probados en las configuraciones de VRAM de la model card) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q8_0 (mezclas por tier A/B/C) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16 safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,07B parámetros con una estructura poco habitual: un núcleo de razonamiento (bloques 6 a 17) que se ejecuta tres veces por cada token generado, flanqueado por capas de preludio (0-5), puente (18-19) y coda de salida (20-23) de un solo paso. Esta repetición interna multiplica el cómputo efectivo del núcleo sin aumentar el número de parámetros, y es la razón por la que la cuantización uniforme resulta especialmente dañina: el error se acumula tres veces en las capas más críticas para el razonamiento.

El trabajo de Atlas3D no reentrena el modelo; produce cuantizaciones "clean-room" de un solo paso directamente desde BF16 sin pérdidas (48,64 GiB) usando una importance matrix de WikiText-2 calculada en BF16 (`atlas-inkling2-bf16-imatrix.gguf`, 512×128 chunks). La asignación de precisión es por tiers: tier A (mayor precisión) para el núcleo looped y la coda, tier B intermedio, tier C (más agresivo) para preludio y puente. El autor valida la decisión con una ablación causal byte a byte (`Atlas-9G` vs `RevLoop-9G`) al mismo tamaño exacto de archivo (11.230.604.832 bytes), donde la asignación loop-tiered reduce la KLD de WikiText-2 (64 chunks) frente a BF16 en un 20,1% (0,05668 vs 0,07092, >9,4σ) y baja la discrepancia de routing de la coda de salida (v47) frente a Q8_0 del 19,23% al 17,39%. No se dispone de información sobre el dataset de entrenamiento original, tokens vistos ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso potenciado por el núcleo looped de 3 pasadas.
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens nativos, con configuraciones validadas a 64K en GPUs consumer.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Integración con `llama.cpp` y el fork Atlas Engine v7 (decodificación especulativa DSpark mencionada para los packs `atlas-ingine`).
- Cuantizaciones elásticas que permiten elegir el equilibrio calidad/VRAM según el hardware.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio o modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en local: con 1M de tokens de contexto nativo, el modelo puede ingerir bases de código completas, expedientes o libros técnicos en una sola pasada sin chunking, algo inviable en modelos de contexto 8K-32K.
- Asistente de código en estación de trabajo: el pack `Atlas-12G` (12,60 GiB, 15,92 GiB de VRAM pico a 64K) permite autocompletado y refactorización multiarchivo en una RTX 4090 o 3090, manteniendo el contexto del repositorio.
- Despliegue en portátiles gaming con 12 GB: el pack `Atlas-8G-Q20Down` (7,90 GiB) cabe en una GPU de 12 GB con 64K de contexto (11,33 GiB pico), habilitando asistentes locales sin depender de la nube.
- Procesamiento por lotes en servidores con poca VRAM: el pack `Atlas-8G` (9,68 GiB) permite servir conversaciones con contexto largo en GPUs de 16 GB, útil para pipelines de resumen y extracción de información.
- Investigación sobre cuantización: la ablación byte a byte publicada (loop-tiered vs uniforme) sirve como referencia metodológica para estudiar cómo afecta la cuantización a arquitecturas con capas repetidas.
- RAG de gran escala: la ventana de 64K-1M permite incluir decenas de fragmentos recuperados simultáneamente, reduciendo la pérdida de contexto que sufren los pipelines RAG con ventanas cortas.
- Evaluación comparativa de MoE en consumer: sirve para medir en hardware asequible el comportamiento de un MoE de 26B con routing dinámico, gracias a las métricas de deriva de routing publicadas.

## Benchmarks y rendimiento

Datos de la model card medidos con `llama-perplexity` (WikiText-2 test, c=512, b=512, 64 chunks) contra logits BF16 de referencia (PPL = 6,8928) y `atlas-eval-dump` (200 prompts estratificados, discrepancia top-8 de expertos enrutados frente a Q8_0):

| Archivo | Tamano (GiB) | Tiers A / B / C (gate_up) | PPL 64-ch | KLD vs BF16 | Same Top-1 | Deriva routing media / peor visita vs Q8_0 | VRAM pico @ 64K |
|---|---:|---|---:|---:|---:|---:|---:|
| BF16 (padre) | 48,64 | BF16 | 6,8928 | 0,00000 | 100,00% | — | — |
| Q8_0 ref | 25,91 | Q8_0 | 6,8965 | 0,00320 ± 0,00007 | 97,57% | 0,00% / 0,00% | 29,26 GiB |
| IQ4_NL ref | 16,42 | IQ4_NL | 6,9225 | 0,00901 ± 0,00015 | 95,73% | 7,03% / 11,85% | 19,73 GiB |
| Atlas-12G | 12,60 | IQ3_XXS / IQ3_S / IQ4_NL | 6,9860 | 0,01989 ± 0,00036 | 94,16% | 9,19% / 14,94% | 15,92 GiB |
| Atlas-11G | 11,85 | IQ2_S / IQ3_XXS / IQ4_XS | 7,0093 | 0,02862 ± 0,00059 | 93,05% | 10,32% / 16,47% | ~15,2 GiB |
| Atlas-10G | 11,22 | IQ2_XS / IQ2_S / IQ4_XS | 7,0815 | 0,04349 ± 0,00078 | 91,27% | 12,00% / 19,05% | 14,54 GiB |
| Atlas-9G | 10,46 | IQ2_XXS / IQ2_XS / IQ3_S | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |

No se han publicado resultados en la información disponible para benchmarks de tarea estándar (MMLU, HumanEval, GSM8K). Los datos anteriores son métricas de fidelidad de cuantización, no de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada a 64K de contexto (KV híbrida): 11,33 GiB (`Atlas-8G-Q20Down`), 13,11 GiB (`Atlas-8G`), 14,54 GiB (`Atlas-10G`), 15,92 GiB (`Atlas-12G`), 19,73 GiB (IQ4_NL), 29,26 GiB (Q8_0).
- GPUs recomendadas: RTX 4090/3090 (24 GB) para el pack de 12G con margen; RTX 4080/4070 Ti Super (16 GB) para 10G/11G; RTX 3060 12 GB para el pack `Atlas-8G-Q20Down` a 64K.
- Cabe en GPU consumer: sí, desde 12 GB de VRAM con el pack de 7,90 GiB.
- Opciones de despliegue: `llama.cpp` y Atlas Engine v7 (fork de Atlas3D); los packs `atlas-ingine` están orientados a CUDA con decodificación especulativa DSpark y contexto hasta 1M.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Atlas-Elastic-GGUF (este) | 26,07B MoE looped | 1.048.576 tokens | Apache 2.0 | GGUF 7,90-12,60 GiB para llama.cpp |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B MoE looped | 1.048.576 tokens | no disponible en la informacion | BF16 safetensors (48,64 GiB) |
| Q8_0 del mismo modelo (referencia interna) | 26,07B MoE looped | 1.048.576 tokens | Apache 2.0 | GGUF 25,91 GiB, VRAM pico 29,26 GiB |
| IQ4_NL del mismo modelo (referencia interna) | 26,07B MoE looped | 1.048.576 tokens | Apache 2.0 | GGUF 16,42 GiB, VRAM pico 19,73 GiB |

No se dispone de información sobre modelos de otros desarrolladores comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de 2-3 bits (Atlas-9G, 10G, 11G) degradan la fidelidad: la KLD frente a BF16 sube hasta 0,04349 en el pack de 10G, con una deriva de routing media del 12% y peor visita del 19,05% frente a Q8_0.
- El pack de menor tamaño (`Atlas-8G-Q20Down`) aplica un "Q20Down" adicional que no está cuantificado en la tabla de benchmarks publicada; su calidad real no está documentada en la información disponible.
- El rendimiento depende del fork Atlas Engine v7; no se garantiza paridad funcional con `llama.cpp` upstream.
- Riesgo de alucinación: no cuantificado en la información disponible; esperable en un modelo base sin datos de alineación publicados.
- Sesgos conocidos: no disponibles; el dataset de entrenamiento del modelo base no se documenta en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no figura en la información disponible.
- El contexto de 1M de tokens solo se valida en los packs `atlas-ingine`; en GGUF las pruebas publicadas llegan a 64K.
- El repositorio ocupa 77,8 GB, por lo que la descarga selectiva de un único archivo es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección completa (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Atlas Engine v7 (fork de llama.cpp): https://github.com/Atlas3DSS/atlas-engine
- Pack atlas-exl3-9g-ingine: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Pack atlas-10g-ingine: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Pack atlas-12g-ingine: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
