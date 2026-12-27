# ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1 es un modelo multimodal de tipo imagen-texto a texto resultante de la fusión (*model merging*) de diez variantes especializadas sobre la base Qwen3.5-9B. Lo publica inclusionAI como modelo base, y ggufvault distribuye esta versión cuantizada en GGUF (Q4_K_M) con el módulo de proyección visual (`mmproj`) incluido, lista para su despliegue local.

El modelo combina capacidades de visión (OCR, análisis de gráficos, *grounding* de coordenadas, comprensión de interfaces) con razonamiento general y de código, con una ventana de pensamiento (*thinking*) que según los datos del autor eleva los resultados en tareas de matemáticas y programación competitiva. Los números publicados muestran mejoras significativas sobre el modelo base en especialidades: GSM8K pasa de 69,75 a 96,06 y MATH-500 de 51,20 a 87,40.

Es relevante ahora porque ofrece un modelo de ~9,65 mil millones de parámetros con visión y razonamiento en un único archivo GGUF de 7,2 GB, ejecutable en hardware de consumo mediante llama.cpp, Ollama o LM Studio, con licencia Apache 2.0 y soporte bilingüe inglés-chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parámetros totales | 9,65B (metadatos del Hub: 9.197.093.888) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluación en ventanas de 16K) |
| Tipos de cuantización | GGUF estática Q4_K_M (esta versión); otros formatos no disponibles |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para visión |

## Arquitectura y entrenamiento

El modelo es una fusión de diez variantes (10in1) derivadas de Qwen3.5-9B, lo que da nombre al proyecto Uni-Merge. La arquitectura corresponde a `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa imagen y texto y genera texto, con plantilla de conversación ChatML embebida en el GGUF (7.756 caracteres) compatible con modo *thinking*.

No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base. Esta versión GGUF concreta se cuantizó con llama.cpp mediante cuantización estática K-Quants, calibrada con un corpus multimodal denominado `vlm_multimodal` (mezcla de pruebas OCR/GUI/gráficos, Bartowski v5 y teknum/OpenHermes-2.5), con 40 fragmentos de 512 tokens (~20.480 tokens de calibración), orientada a prompts de OCR, análisis de gráficos, *grounding* de coordenadas y diálogo multimodal.

## Capacidades

- Generación de texto y razonamiento general en inglés y chino.
- Comprensión de imágenes: OCR, interpretación de gráficos, comprensión de capturas de interfaz (GUI) y *grounding* de coordenadas en pantalla.
- Modo de razonamiento (*thinking*) con evaluación específica en ventanas de 16K, según los benchmarks publicados.
- Razonamiento matemático (GSM8K, MATH-500) y programación (LiveCodeBench).
- Soporte de *tool calling* / *function calling* mediante formato ChatML con etiquetas `tool_call`, documentado en la model card.
- Capacidad conversacional multi-turno con plantilla ChatML embebida.
- Capacidad multimodal imagen-texto a texto (`image-text-to-text`).

## Casos de uso

- **Automatización de capturas de pantalla y formularios:** el modelo puede situar elementos por coordenadas (evaluado en ScreenSpot-Pro y ZoomBench), útil para agentes que operan interfaces gráficas o extraen datos de formularios en pantalla.
- **Extracción de datos de documentos con OCR:** procesa documentos escaneados y tablas (olmOCR-Bench, HR-Bench-4K) para digitalizar facturas o informes manteniendo el diseño y el contenido.
- **Análisis de gráficos en informes:** interpreta gráficas y figuras de informes técnicos o dashboard, describiendo tendencias y valores con soporte bilingüe inglés-chino.
- **Tutor de matemáticas y razonamiento paso a paso:** la mejora en GSM8K (96,06) y MATH-500 (87,40) con modo *thinking* lo hace adecuado para asistencia educativa que explique el procedimiento de resolución.
- **Asistencia a la programación con herramientas:** soporta *tool calling*, por lo que puede integrarse en flujos de agente que invoquen ejecutores de código o APIs desde IDE o pipelines de CI.
- **Atención al cliente multimodal:** gestiona conversaciones con imágenes adjuntas (capturas de error, fotos de producto) y respuestas en inglés o chino, con alineación a instrucciones (IFEval 84,47) para respetar restricciones de formato.
- **Despliegue local en privacidad:** al ser GGUF Q4_K_M de 7,2 GB, permite ejecutar inferencia local en equipos de consumo sin enviar imágenes o documentos a servidores externos.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (referencia previa a la cuantización) comparando el modelo base Qwen3.5-9B con la fusión UniMerge:

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| **Media mejorada (7 benchmarks)** | 74,53 | 75,86 | +1,32 |
| GSM8K | 69,75 | 96,06 | +26,31 |
| MMLU | 67,23 | 86,53 | +19,30 |
| HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| Jev-Decisions | 55,40 | 61,00 | +5,60 |
| ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| ZoomBench | 48,70 | 52,49 | +3,79 |
| olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| vstar | 81,68 | 83,77 | +2,09 |
| MATH-500 (thinking 16K) | 51,20 | 87,40 | +36,20 |
| LiveCodeBench (thinking 16K) | 26,86 | 48,57 | +21,71 |
| GPQA-Diamond (thinking 16K) | 60,10 | 73,23 | +13,13 |
| **Media especialista (11 benchmarks)** | 56,81 | 69,69 | +12,88 |

No hay datos de benchmarks para la versión Q4_K_M cuantizada; las cifras anteriores corresponden al modelo en precisión original.

## Requisitos de hardware

- **VRAM estimada:** el archivo GGUF Q4_K_M ocupa 7,2 GB; en una GPU conviene reservar ~8-9 GB para pesos y caché KV adicional, y más si se amplía el contexto.
- **GPU recomendadas:** modelos con 12 GB o más de VRAM para uso cómodo (RTX 3060 12GB, RTX 4070, RTX 4080/4090); A100 o H100 para servir a mayor concurrencia.
- **GPU de consumo:** cabe en GPUs consumer con al menos 8 GB en cuantizaciones Q4, con posibles limitaciones de contexto; con 16 GB o más hay margen para ventanas largas.
- **Despliegue:** llama.cpp (2.0, con `mmproj` para visión), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints (tag `endpoints_compatible`). Para GPU de datacenter, vLLM requeriría pesos en safetensors del modelo base, no disponibles en este repo.
- **Latencia y throughput:** no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 (GGUF) | 9,65B | no disponible | Sí | Apache 2.0 | HF (este repo) |
| Qwen3.5-9B (base) | ~9B | no disponible | Sí (según arquitectura) | Apache 2.0 (no verificado en la fuente) | HF |
| Qwen2.5-VL-7B | ~7B | no disponible | Sí | Apache 2.0 (no verificado en la fuente) | HF |

La comparación se limita a la información disponible: no hay datos de rendimiento ni contexto publicados para estas alternativas en la fuente, por lo que no se puede comparar numéricamente. Frente a los modelos base, la fusión 10in1 reporta mejoras en la mayoría de benchmarks y especialmente en matemáticas, código y comprensión de documentos (HR-Bench-4K, olmOCR-Bench).

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta capacidad en castellano, por lo que su uso en español no está validado.
- Riesgo de alucinación en OCR y análisis de gráficos: los resultados en olmOCR-Bench (52,40) y MMMU (59,56) indican que falla con frecuencia en tareas visuales complejas.
- La cuantización Q4_K_M introduce pérdida de precisión; los benchmarks publicados corresponden al modelo sin cuantizar y no garantizan el mismo rendimiento en esta versión.
- No se dispone de información sobre sesgos del modelo ni sobre límites máximos de contexto verificados; las referencias a 16K corresponden a evaluaciones de *thinking*, no a la ventana completa del modelo.
- El modelo es una fusión de diez especialistas: el comportamiento podría degradarse fuera de los dominios cubiertos por esa mezcla.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5 y de las fuentes de los modelos fusionados, no detalladas en la card.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: sin validación comunitaria demostrable.
- La plantilla ChatML espera formato específico (`<|im_start|>`/`<|im_end|>`) y etiquetas `tool_call`; un formato incorrecto degradará las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
