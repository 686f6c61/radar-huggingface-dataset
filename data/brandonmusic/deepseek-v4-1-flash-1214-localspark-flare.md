# brandonmusic/DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE es un paquete de ejecución (runtime package) preparado para el modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por el usuario brandonmusic en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un adaptador y conjunto de artefactos de inferencia que equipan al modelo base con el decodificador especulativo sin pérdida LocalSpark, diseñado para servir en cuatro GPU NVIDIA RTX PRO 6000 Blackwell (arquitectura gb202, SM120) en paralelo de tensores.

El paquete utiliza Flare, un runtime de inferencia nativo en Rust desarrollado por NVIDIA Hyperflare, e incluye pesos preparados, kernels CUDA compilados para SM120, grafos de ejecución capturados (135 grafos por rango) y metadatos firmados. La carga se realiza directamente en la GPU sin Python ni compilación en tiempo de ejecución. El formato no es compatible con Transformers, vLLM, SGLang ni llama.cpp.

La relevancia de esta ficha radica en que documenta una propuesta de optimización de inferencia (decodificación especulativa con puente de atención cruzada sobre la caché KV global del modelo objetivo) sobre un modelo MoE multimodal de gran escala, con métricas de rendimiento medidas en hardware concreto y una licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214) con torre de visión; el paquete añade un decodificador especulativo LocalSpark con puente de atención cruzada KV global (GlobalKVTap) y cabeza Markov-fused LiteTree |
| Parámetros totales | No disponible (el modelo base tiene 40 capas transformer; el número total de parámetros no se indica) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens por petición; 21.175.296 tokens de caché KV agrupados en 4 GPU de 96 GiB (76,61 GiB/GPU cargados) |
| Tipos de cuantización | MXFP4, CSF, NVFP4, FP8 (según las etiquetas del repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario de Flare (pesos preparados, kernels CUDA SM120 compilados, grafos capturados); no compatible con safetensors estándar, GGUF, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE multimodal (texto e imagen) con 40 capas transformer, torre de visión y tablas Engram. El paquete LocalSpark mantiene estrictamente congeladas las 40 capas del transformer objetivo, los pesos de la torre de visión y las tablas Engram. La modificación se limita al lado de propuesta especulativa: sustituye el mecanismo de propuesta por un puente de atención cruzada KV global de solo lectura (GlobalKVTap) con 16 cabezas y rango 256 dentro de `mtp.2`, que atiende a la caché KV global comprimida congelada de la capa 20 del objetivo mediante los índices dispersos DSA top-512 ya calculados en la capa 36, sin VRAM KV adicional ni AllReduce TP4 adicional.

El paquete incorpora además un backbone MTP destilado en línea, una cabeza LiteTree Markov-fused de 16 nodos y profundidad 8, y nueve kernels personalizados SM120 para árbol, KV-tap y enrutador DSMEM PDL. La verificación ejecuta muestreo de rechazo paralelo de vocabulario multi-rango exacto en Flare, preservando la distribución de salida exacta del objetivo con `temperature=1.0` y `top_p=1.0` por defecto. El paquete soporta hasta 64 peticiones concurrentes y expone una API compatible con OpenAI. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 1.048.576 tokens por petición.
- Capacidades multimodales de visión: pipeline image-text-to-text, con torre de visión congelada del modelo base.
- Soporte de tool calling y function calling, validado en la puerta de release con 240/240 casos PASS (round-trip de herramientas, recuperación de errores, texto libre personalizado y llamadas paralelas).
- Razonamiento agéntico multi-paso y perfiles de razonamiento encadenados (LAVD, Estonia, Hotel Lights, 90/90 exactos).
- Capacidad de decodificación especulativa sin pérdida con siete tokens borrador por ronda y verificación adaptativa (presupuesto máximo de 128 tokens de verificación).
- Soporte de modo thinking (etiquetas think) en el modelo base, según se refleja en las pruebas Think-ON y Think-OFF.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens por petición y hasta 64 peticiones concurrentes, lo que permite mantener historiales largos y atender a varios usuarios en paralelo con una única instancia en cuatro GPU.
- Generación de código en producción con tool calling: la validación de 240/240 casos de llamadas a herramientas y el 82,80% en BFCL v4 lo hacen adecuado para pipelines de CI/CD que requieran invocar funciones, recuperar errores y encadenar llamadas paralelas.
- Asistentes agénticos multi-paso: los perfiles de razonamiento encadenado (90/90 exactos en LAVD, Estonia y Hotel Lights) permiten tareas de planificación y ejecución secuencial con estado persistente.
- Análisis de documentos e imágenes: el pipeline image-text-to-text y la torre de visión permiten procesar capturas, diagramas o documentos escaneados junto con texto en una misma conversación.
- Servicio de inferencia de alto rendimiento con API compatible con OpenAI: el paquete Flare expone una API OpenAI-compatible y alcanza 3.516,7 tok/s sostenidos con C=64 en decodificación a 0K, adecuado para servir cargas concurrentes en producción.
- Evaluación de razonamiento y conocimiento: con 89,50% en MMLU-Pro (200 preguntas, C=64) puede emplearse en tareas de QA técnica y razonamiento de dominio.
- Investigación en decodificación especulativa: el paquete sirve como banco de pruebas reproducible para estudiar puentes KV, árboles de borrador y verificación adaptativa en hardware Blackwell SM120.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card, medidos en cuatro RTX PRO 6000 Blackwell SM120 en TP4, con `temperature=1.0`, `top_p=1.0`, siete tokens borrador por ronda y verificación adaptativa.

| Medición | Stock 1214 (alpha=1.0) | LocalSpark (alpha=1.0, b128) | LocalSpark (alpha=0.5, b128) |
|---|---|---|---|
| Decodificación sostenida 0K, C=1 | 421,4 tok/s | 445,7 tok/s (+5,77%) | 438,5–459,5 tok/s (+9,04% pico) |
| Decodificación sostenida 0K, C=2 | 683,1 tok/s | 697,2 tok/s (+2,06%) | 641,7 tok/s (b256) |
| Decodificación sostenida 0K, C=4 | 920,5 tok/s | 939,8 tok/s (+2,10%) | 872,5 tok/s (b256) |
| Decodificación sostenida 0K, C=8 | 1.227,4 tok/s | 1.257,2 tok/s (+2,43%) | 1.174,3 tok/s (b256) |
| Decodificación sostenida 0K, C=16 | 1.787,2 tok/s | 1.794,5 tok/s (1.839,8 b256) | 1.790,5 tok/s (b256) |
| Decodificación sostenida 0K, C=32 | 2.481,5 tok/s | 2.551,5 tok/s (2.570,9 b256) | 2.440,8 tok/s |
| Decodificación sostenida 0K, C=64 | 3.397,8 tok/s | 3.503,3 tok/s (+3,10%) | 3.516,7 tok/s (+3,50%) |
| Decodificación sostenida 32K, C=1 | 405,6 tok/s | 411,9 tok/s (423,2 b256) | 439,8 tok/s (+8,43%) |
| Decodificación sostenida 32K, C=64 | 3.342,2 tok/s | 3.443,6 tok/s (+3,03%) | 3.469,7 tok/s (+3,81%) |
| Prefill en frío 8K/32K/64K/128K | N/A | 46,2K / 59,9K / 61,2K / 61,0K tok/s | 46,2K / 59,9K / 61,2K / 61,0K tok/s |
| 60 prompts estratificados (C=1) | 463,6 tok/s (d7 16,8%) | 474,7 tok/s (-438 us/st, d7 48,8%) | 493,5 tok/s (+6,45%, d7 47,7%) |
| 60 prompts estratificados (C=60) | 2.026,0 tok/s (66,5% raw) | 2.043,5 tok/s (73,7% raw, d7 56,3%) | 2.019,8 tok/s (67,1% raw) |
| HTML Tetris 1s burst (Think-ON high, 5 runs) | 998,4 mejor / 978,0 med | 1.024,1 mejor / 1.017,1 med (-192 us/st) | N/A |
| HTML Tetris 1s burst (Think-OFF, 5 runs) | 1.007,3 mejor / 999,8 med | 1.003,5 mejor / 992,5 med (957,8 mejor gen) | N/A |

Puertas de calidad y estrés adicionales:

| Prueba | Resultado |
|---|---|
| Agentic tool-call y multi-turno (C=30) | 240/240 PASS en 74,4 s (100% tool calls) |
| BFCL v4, 7 categorías (C=30) | 82,80% medio vs 81,59% de Stock 1214 (+1,20 pp), 0 errores de inferencia |
| Perfiles de razonamiento encadenados (C=30) | LAVD 30/30 EXACT, Estonia 30/30 PASS, Hotel Lights 30/30 EXACT (90/90, 0 truncamientos) |
| MMLU-Pro 200 preguntas (C=64) | 89,50% (179/200, IC 95% Wilson 84,48%–93,03%, 0 truncamientos) |
| Visión multimodal (C=1 y C=4) | 8/8 en lote concurrente C=4 PASS (3,04 s) |

## Requisitos de hardware

- VRAM: se requieren cuatro GPU de 96 GiB (RTX PRO 6000 Blackwell, gb202, SM120) en paralelo de tensores; el paquete carga 76,61 GiB/GPU. El repositorio ocupa 518,7 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell en configuración TP4 (GPUs 0 y 2 Max-Q a 300 W; GPUs 1 y 4 Workstation Edition a 450 W en las mediciones). No se indica soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo; el diseño exige cuatro tarjetas de 96 GiB.
- Memoria host: las tablas Engram residen en RAM del host (~189 GiB).
- Opciones de despliegue: únicamente el runtime Flare nativo en Rust (NVIDIA/hyperflare-inference) con kernels SM120 compilados; no es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI. Expone API compatible con OpenAI.
- Latencia y throughput: decodificación sostenida de 421,4–3.516,7 tok/s según concurrencia (C=1 a C=64); prefill en frío de 46,2K–61,2K tok/s para 8K–128K; 240/240 casos de tool-call en 74,4 s con C=30.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE | No disponible (base con 40 capas transformer) | 1.048.576 tokens | 3.516,7 tok/s (C=64, 0K); MMLU-Pro 89,50%; BFCL v4 82,80% | Apache 2.0 | Paquete Flare en Hugging Face, solo TP4 SM120 |
| DeepSeek-V4.1-Flash-1214 (Stock 1214) | No disponible | No disponible | 3.397,8 tok/s (C=64, 0K); BFCL v4 81,59% | No disponible en la información | Modelo base de DeepSeek AI |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo es ejecutable en el runtime Flare con kernels SM120 compilados; no puede cargarse en Transformers, vLLM, SGLang ni llama.cpp, lo que limita su portabilidad.
- Requiere hardware específico: cuatro RTX PRO 6000 Blackwell de 96 GiB y ~189 GiB de RAM host para las tablas Engram; no es viable en GPU de consumo ni en A100/H100 según la información disponible.
- El repositorio ocupa 518,7 GB, lo que implica requisitos de almacenamiento y transferencia considerables.
- La verificación sin pérdida solo está garantizada con la configuración por defecto (`temperature=1.0`, `top_p=1.0`); no se documenta el comportamiento con otras temperaturas o muestreo top-k.
- Los benchmarks se han medido en un hardware y configuración concretos (TP4, SM120, PCIe RO=1); el rendimiento en otras configuraciones no está documentado.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de componentes de terceros (NVIDIA NVLabs, Hyperflare, Local Inference Lab, Luke Alonso, Martin Vit, NVIDIA Nemotron) cuyos términos deben revisarse en `CREDITS.md`.
- El modelo base y el adaptador tienen fecha de creación en 2026-12-16 y 0 descargas; no hay evidencia de uso en producción ni validación independiente.
- La información sobre el modelo base DeepSeek-V4.1-Flash-1214 (parámetros, entrenamiento, idiomas) no está disponible en la ficha proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1214-LocalSpark-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Flare: NVIDIA/hyperflare-inference (referenciado en la model card)
- Recetas Hyperflare: hyperflare-recipes (Local Inference Lab, referenciado en la model card)
- FlashInfer / b12x: referenciados en la model card
- `CREDITS.md`: incluido en el repositorio del paquete
