# FujitsuPolycom/Bonsai-2.5-27B-Jetson-Flare

## Resumen

Bonsai-2.5-27B-Jetson-Flare es un paquete de inferencia optimizado, publicado por FujitsuPolycom, que adapta el modelo multimodal Ternary-Bonsai-2.5-27B (base de prism-ml) para ejecutarse en hardware NVIDIA Jetson Orin de 8 GB de memoria (arquitectura SM87/ga10b) mediante el runtime Hyperflare. Se trata de una cuantización ternaria extrema (PTQ1_0, ~1,625 bits por peso) del tronco de un modelo de 27.000 millones de parámetros, acompañada de una cabeza MTP en Q4_0 para decodificación especulativa y de un codificador de visión cuantizado en GPTQ.

El repositorio no contiene un modelo entrenado desde cero, sino una preparación específica de pesos y configuración orientada a dispositivos de borde: embeddings descargados a disco NVMe, corrección de los tokens estructurales de Qwen3.5 y dos variantes (visión+texto y solo texto). Su relevancia radica en que demuestra que un modelo de 27B con capacidades multimodales puede caber en 5,6–5,8 GiB de VRAM en una Jetson Orin Nano de 8 GB, con velocidades de decodificación de unos 21–23 tok/s y ventanas de contexto efectivas de entre 23.600 y 45.700 tokens según la variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated-DeltaNet (hybrid-gdn) y cabeza MTP; tronco cuantizado en ternario PTQ1_0 |
| Parametros totales | 27.000 millones (27B), según el nombre del modelo |
| Parametros activos | no disponible |
| Longitud de contexto | 23,6K–30,6K tokens (variante `ga10b` con visión); 36,9K–45,7K tokens (variante `text-only`) |
| Tipos de cuantizacion | Tronco ternario PTQ1_0 (~1,625 bits), MTP en Q4_0, visión en Q4_A64 / Q2_K16 (GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados para el runtime Hyperflare/flare (66 shards; 7,1 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo subyacente es Ternary-Bonsai-2.5-27B, un transformer híbrido basado en Gated DeltaNet (hybrid-gdn) con capacidades de visión (image-text-to-text) y una cabeza MTP (Multi-Token Prediction) destinada a decodificación especulativa. Sobre esta base, FujitsuPolycom aplica una cuantización post-entrenamiento ternaria PTQ1_0 al tronco, mantiene la MTP en Q4_0 con D=4 y Auto-TailSkip, y cuantiza el codificador de visión en GPTQ (Q4_A64/Q2_K16).

La preparación incluye una corrección de los 33 tokens `added_tokens` de Qwen3.5: restaura los seis tokens estructurales `USER_DEFINED` (etiquetas think, `tool_call` y `tool_response`) que la versión base marcaba como `NORMAL`, lo que elimina las paradas prematuras tras la etiqueta de cierre de razonamiento (de 21/59 a 0/59 en las pruebas del autor). Los 66 shards de pesos son idénticos byte a byte a la versión v2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) configurable mediante `enable_thinking`.
- Comprensión de imágenes y texto (pipeline image-text-to-text); verificado con OCR sobre 4 cuadrantes.
- Llamada a herramientas (tool calling) con formato OpenAI `<tool_call>` / `<tool_response>`, manteniendo la atomicidad de las llamadas.
- Decodificación especulativa mediante MTP (D=4) con Auto-TailSkip.
- Contexto largo con reutilización de caché de prefijo (99,96 % de reuso verificado a 19,3K y 26,9K tokens en la variante text-only).
- Capacidad de agente multi-paso orientada a prompts de más de 16K tokens (recomendada la variante text-only).
- Ejecución en Jetson Orin Nano 8 GB y Jetson AGX Orin con el runtime flare.

## Casos de uso

- Atención al cliente en dispositivo: con 23,6K–45,7K tokens de contexto efectivo y decodificación a 21–23 tok/s, el modelo puede gestionar conversaciones multi-turno localmente en una Jetson, sin enviar datos a la nube.
- Agentes de código en el borde: la variante `text-only` ofrece 36,9K–45,7K tokens de KV y mantiene la caché de prefijo hasta ~32,8K, adecuada para prompts de sistema largos y tool calling en pipelines de edición de código.
- Procesamiento de documentos con OCR: la variante `ga10b` integra visión y realiza OCR sobre imágenes (4/4 cuadrantes verificados en 5,60 s), útil para digitalización de formularios o recibos en campo.
- Análisis de contexto largo (NIAH): supera pruebas de aguja en pajar a 28,2K tokens (ga10b) y 42,9K tokens (text-only), lo que permite resumir informes extensos localmente.
- Asistente embebido en robótica o vehículos: el consumo de 5,6–5,8 GiB de VRAM cabe en una Orin Nano de 8 GB, permitiendo inferencia multimodal a bordo con baja latencia de prefijo (215 tok/s a 2K).
- Privacidad y cumplimiento en entornos industriales: al ejecutarse íntegramente en dispositivo con embeddings en NVMe local y licencia Apache 2.0, es apto para entornos donde los datos no pueden salir del equipo.
- Investigación en cuantización ternaria: sirve como referencia reproducible para evaluar PTQ ternario sobre modelos de 27B con arquitecturas híbridas GDN y decodificación especulativa.

## Benchmarks y rendimiento

Los datos publicados por el autor miden rendimiento de inferencia en Jetson Orin Nano Super 8 GB (SM87, 8 SM, NVMe local, stock flare 651d2b764989), no benchmarks académicos como MMLU o HumanEval.

| Metrica | `ga10b` (Vision + Text) | `text-only` |
|---|---|---|
| VRAM fija | 5,80 GiB | 5,60 GiB |
| KV en vivo (-200M / -200M #1272 / 0.95) | 23,6K / 25,9K / 30,6K | 36,9K / 37,5K / 45,7K |
| Prefill en frio (2K / 5K / 10K / 20K) | 214,8 / 212,2 / 209,6 / 195,5 tok/s | 215,1 / 212,4 / 209,9 / 195,1 tok/s |
| Decodificacion | 20,7–22,9 tok/s | 21,2–22,9 tok/s |
| Tail cacheado (2,9K + 59t) | 561 ms | 558 ms |
| Calidad y contexto largo | OCR 4/4 (5,60 s), `vision_test` (4,23 s), NIAH 28,2K PASS | 99,96 % reuso a 19,3K y 26,9K, NIAH 42,9K PASS |

Comparativa base vs. v3 (text-only): prefill en frío a 2K de 155,1 a 215,1 tok/s (+38,7 %), a 19,3–20K de 147,8 a 195,1 tok/s (+32,0 %), a 35,5–37K de 135,7 a 176,9 tok/s (+30,3 %); decodificación corta de 17,85 a 21,24 tok/s (+19,0 %); paradas EOS prematuras de 21/59 (35,6 %) a 0/59.

## Requisitos de hardware

- VRAM: 5,80 GiB fija en variante con visión y 5,60 GiB en text-only, más espacio de KV variable (23,6K–45,7K tokens según variante y límite de memoria).
- GPU: NVIDIA Jetson Orin Nano 8 GB (SM87/ga10b, recomendado modo Super 25W con `jetson-orin-slim` de 7.940 MiB MemTotal) y Jetson AGX Orin de 32/64 GB con stock JetPack.
- No es para GPU de consumo x86 (RTX 4090, etc.): el runtime flare apunta a Tegra SM87; no hay datos para otras GPUs.
- Almacenamiento: SSD NVMe local obligatorio para los embeddings descargados a disco (~6,0 GiB de descarga en `ga10b`, ~5,8 GiB en `text-only`).
- Despliegue: runtime stock `flare` CLI v0.5.1+ o superior (commit 651d2b764989 o posterior) con `--memory-limit -200M --embedding-table-storage disk --embedding-table-cache-size 0`; nombre servido OpenAI `Ternary-Bonsai-2.5-27B`.
- Latencia y throughput: prefill 195–215 tok/s, decodificación 20,7–22,9 tok/s, tail cacheado ~558–561 ms; concurrencia C=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-2.5-27B-Jetson-Flare | 27B | 23,6K–45,7K (efectivo en Jetson) | Ternario PTQ1_0, MTP Q4_0, visión GPTQ | Apache 2.0 | Hugging Face (FujitsuPolycom) |
| Ternary-Bonsai-2.5-27B-GGUF (prism-ml) | 27B | no disponible | Ternario + GGUF | no disponible | Hugging Face |
| Bonsai-2-9B | no disponible | no disponible | no disponible | no disponible | Hugging Face (mencionado) |

No se dispone de resultados de benchmarks académicos comparativos con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización ternaria de ~1,625 bits por peso: la pérdida de precisión frente al modelo original es esperable, aunque el autor reporta pruebas de calidad superadas.
- La cuantización ternaria y la de visión en Q2_K16 pueden degradar tareas sutiles (matemáticas, código complejo, OCR fino) más allá de las pruebas de NIAH y OCR reportadas.
- Riesgo de alucinación propio de modelos generativos; el contexto efectivo de 23,6K–45,7K es menor que el nominal del modelo base, y superarlo en `ga10b` con -200M desactiva la caché de prefijo (0 % de reuso por encima de ~19,5K).
- El paquete depende de un runtime específico (flare/Hyperflare) y de hardware Jetson SM87; no es portable directamente a llama.cpp, vLLM u Ollama en GPU x86.
- Requiere borrar cachés de página de Linux (`drop_caches`) y usar NVMe local; sin ese ajuste puede fallar por memoria.
- No se dispone de información sobre idiomas soportados ni sesgos conocidos; la licencia Apache 2.0 permite uso comercial, pero el modelo base de prism-ml no especifica su licencia en la información disponible.
- Las métricas se han medido con concurrencia C=1; el throughput con concurrencia mayor no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Bonsai-2.5-27B-Jetson-Flare
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Proyecto jetson-orin-slim: https://github.com/local-inference-lab/jetson-orin-slim
