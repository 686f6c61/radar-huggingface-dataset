# abhinand/Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8

## Resumen

Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8 es una cuantización mixta en formato EXL3 del modelo fishaudio/realtime1-mini-thinker, publicada por el usuario abhinand. El modelo base es un MoE de texto con arquitectura Qwen3.5 (qwen3_5_moe_text) orientado a conversación de voz en tiempo real, con un encoder de audio causal en streaming y una pipeline audio-text-to-text. Esta versión cuantizada reduce el peso a unos 19,6 GiB en disco y 19,5-20,0 GiB de VRAM en ejecución, pensada para stacks de voz full-duplex en una sola GPU de 32 GB (RTX 5090 o AMD Radeon AI PRO R9700).

La cuantización combina 4,0 bpw para los expertos MoE enrutados (40 capas × 256 expertos) con 8,0 bpw para atención, Gated DeltaNet, expertos compartidos y lm_head, dejando en BF16 las embeddings, los routers, ciertas proyecciones de DeltaNet y los 525 tensores del encoder de audio. Se omite la cabeza MTP en tiempo de ejecución para ajustarse al presupuesto de VRAM. El modelo se distribuye bajo la Fish Audio Community License 1.1 y su relevancia radica en hacer viable un modelo de voz en tiempo real de casi 9.600 millones de parámetros en hardware de consumo de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE de texto con encoder de audio causal en streaming (Gated DeltaNet + atención) |
| Parámetros totales | 9.636.879.360 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV cache de 16K en las mediciones de VRAM) |
| Tipos de cuantización | EXL3 mixta: 4,0 bpw en expertos MoE enrutados; 8,0 bpw en atención, Gated DeltaNet, expertos compartidos y lm_head; BF16 en embeddings, routers, proyecciones DeltaNet y encoder de audio |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license-1.1 (licencia comunitaria de Fish Audio, no estándar) |
| Formato de pesos | safetensors (EXL3, requiere exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de texto con arquitectura Qwen3.5 que incorpora capas de Gated DeltaNet junto con atención, y se acompaña de un encoder de audio causal en streaming de 525 tensores que permite procesar audio en tiempo real. La cuantización se construyó con exllamav3 v1.7.4 usando un codebook `mul1` para los expertos enrutados, con `--moe_affinity_eps 0.01` y `--out_scales auto`. La cabeza MTP (multi-token prediction) se omite en tiempo de ejecución para mantenerse por debajo de 20 GiB de VRAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización reporta métricas de fidelidad frente al BF16 original: KL de 0,16488 nats con 91,58 % de Top-1 en diálogo con herramientas, y KL de 0,03308 nats con 91,09 % de Top-1 en texto técnico y código; el lm_head alcanza 52,89 dB de SQNR.

## Capacidades

- Generación de texto y razonamiento en modo "think" (etiquetas think), según el nombre del modelo base.
- Procesamiento de audio en streaming mediante encoder causal, orientado a conversación de voz en tiempo real.
- Pipeline audio-text-to-text: entrada de audio y texto, salida de texto.
- Soporte de diálogo con herramientas (tool dialogue), según las métricas de evaluación reportadas.
- Capacidad de código y texto técnico (evaluada en la cuantización con KL de 0,03308 nats).
- Arquitectura MoE con 40 capas y 256 expertos enrutados por capa.
- Capacidades multilingües: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.

## Casos de uso

- Asistentes de voz en tiempo real: el encoder de audio causal en streaming permite procesar audio conforme llega, adecuado para stacks full-duplex en una sola GPU de 32 GB.
- Atención al cliente telefónica automatizada: el modelo combina entrada de audio con generación de texto y diálogo con herramientas, útil para gestionar conversaciones multi-turno con acceso a sistemas externos.
- Transcripción y comprensión de audio con razonamiento posterior: el modo "think" permite analizar el contenido del audio antes de responder.
- Asistencia técnica con acceso a herramientas: las métricas de tool dialogue (91,58 % Top-1 frente a BF16) indican que la cuantización conserva el comportamiento de llamada a herramientas.
- Generación y revisión de código en pipelines técnicos: la baja degradación en texto técnico y código (KL de 0,03308 nats) lo hace viable para tareas de código en producción.
- Despliegue en estaciones de trabajo con GPU de consumo de gama alta: al caber en 32 GB (RTX 5090 o Radeon AI PRO R9700), permite prototipar aplicaciones de voz localmente sin infraestructura de servidor.
- Sistemas de voz con presupuesto de latencia ajustado: la omisión de la cabeza MTP y la cuantización 4 bpw reducen el footprint para priorizar velocidad de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente al BF16:

| Métrica | Valor |
|---|---|
| KL en Tool Dialogue (vs BF16) | 0,16488 nats (91,58 % Top-1) |
| KL en Technical/Code (vs BF16) | 0,03308 nats (91,09 % Top-1) |
| SQNR de lm_head | 52,89 dB |
| Huella en disco | 19,6 GiB |
| VRAM en ejecución | ~19,5-20,0 GiB (con KV cache de 16K y encoder de audio en BF16) |

## Requisitos de hardware

- VRAM estimada: ~19,5-20,0 GiB en ejecución con KV cache de 16K y encoder de audio en BF16.
- GPU recomendadas: RTX 5090 o AMD Radeon AI PRO R9700 (32 GB), según la model card.
- Cabe en GPU de consumo de gama alta con 32 GB; no cabe en GPUs de 24 GB o menos en la configuración medida.
- Motor de despliegue: exllamav3 v1.7.4 (formato EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8 | 9,64 B (MoE) | no disponible | Fish Audio Community License 1.1 | Cuantización EXL3 4/8 bpw, ~20 GiB VRAM |
| fishaudio/realtime1-mini-thinker (BF16) | 9,64 B (MoE) | no disponible | Fish Audio Community License 1.1 | Modelo base sin cuantizar; mayor footprint |
| Alternativas de voz en tiempo real | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La licencia Fish Audio Community License 1.1 es una licencia comunitaria no estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- La cabeza MTP se ha omitido en tiempo de ejecución, por lo que no se dispone de decodificación multi-token especulativa.
- La cuantización introduce degradación medible frente al BF16 (KL de 0,16488 nats en tool dialogue), mayor que en texto técnico y código.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base.
- Requiere exllamav3 v1.7.4; no se garantiza compatibilidad con otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El contexto máximo no está documentado; las mediciones usan KV cache de 16K, lo que no implica que sea el límite del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Licencia: https://huggingface.co/abhinand/Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8/blob/main/LICENSE
- Atribuciones: https://huggingface.co/abhinand/Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8/blob/main/NOTICE
