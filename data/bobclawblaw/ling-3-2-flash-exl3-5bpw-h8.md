# BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8

## Resumen

Ling-3.2-flash-EXL3-5bpw-h8 es una cuantización mixta EXL3 del modelo multimodal `inclusionAI/Ling-3.2-flash`, publicada por el usuario BobClawblaw. El modelo base pertenece a la familia Ling (arquitectura MoE `bailing_moe_v3_vl` con torre de visión Qwen3-VL de 27 capas) y está orientado a tareas de image-text-to-text, conversación, tool calling y razonamiento multi-paso. La cuantización emplea un codebook EXL3 `mul1` calibrado con un pase Hessian en streaming de 98.304 tokens, y está diseñada específicamente para Apple Silicon con Metal 4 NAX (referencia: 1x Apple M5 Ultra con 512 GB de memoria unificada) mediante el runtime TensorFold.

La particularidad de esta ficha es que no cuantiza todo el modelo: solo los 512 expertos enrutados por capa del MoE se almacenan en EXL3, mientras que el backbone de atención, capas densas, router, normas, embeddings, `lm_head`, la capa 72 MTP y la torre de visión completa (861 MiB, 333 tensores) se conservan en BF16 verbatim. Las 8 últimas capas MoE (L64–L71) y la capa MTP nativa (L72) se elevan a 8.0 bpw para preservar la fidelidad en tool calling y en el criterio de parada.

El repositorio ocupa 409,5 GB repartidos en 144 shards, con un layout de 381,4 GiB. El modelo está pensado para despliegue local de alta capacidad en hardware Apple de gama muy alta, no para GPUs convencionales, y su relevancia actual radica en demostrar que es viable ejecutar un MoE multimodal grande con contexto nativo de 262K tokens y decodificación especulativa (DFlash2 externo o MTP nativo) en memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal `bailing_moe_v3_vl` (transformer con atención KDA/MLA, 512 expertos enrutados por capa, torre de visión Qwen3-VL de 27 capas, capa MTP nativa en L72) |
| Parametros totales | no disponible (el recuento del repo no está verificado y no se debe inferir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K, RoPE nativo) |
| Tipos de cuantizacion | EXL3 `mul1` mixta: 5.00 bpw en capas MoE L04–L63, 8.00 bpw en L64–L71 y L72; BF16 verbatim en el resto; opcional `q4_g64` on-the-fly para prefill en Metal 4 NAX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (144 shards, 409,5 GB de repo, 381,4 GiB de layout) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Ling (Bailing), con atención KDA/MLA, 512 expertos enrutados por capa y una torre de visión Qwen3-VL de 27 capas. La cuantización de BobClawblaw aplica EXL3 con codebook `mul1` exclusivamente a los expertos enrutados, calibrada mediante un pase Hessian en streaming de 98.304 tokens con datos orientados a tool calling. Las capas L04–L63 quedan a 5.00 bpw (SNR de `gate_up` entre 27,35 y 28,22 dB; `down_proj` entre 25,15 y 25,55 dB), mientras que L64–L71 y la capa MTP L72 suben a 8.00 bpw (SNR de `gate_up` 43,22–44,52 dB; `down_proj` 36,79–43,77 dB), sin expertos muertos según el criterio SwiGLU limit=10. El resto de componentes (atención, densas, router, normas, embeddings, `lm_head`, MTP y ViT) permanece en BF16.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta una innovación de despliegue: decodificación especulativa con un drafter externo DFlash2 (`BobClawblaw/Ling-3.2-flash-DFlash2`, bloque de 2,56 ms, cabeza fusionada Q6 NAX) o con la capa MTP nativa L72, más un modo de prefill Metal 4 NAX con `q4_g64` y verificación bit-exacta `KS4` para decodificación a 55+ tok/s.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable y desactivable; las trazas de lógica pasan 10/10 en ambos modos sin fugas de etiquetas think.
- Generación de código y trazas de código (code-trace a 65,3 tok/s en las pruebas del autor).
- Capacidades de visión nativas en BF16: color-shape, OCR de código, conteo de objetos, layout espacial, comparación multi-imagen y lectura de gráficos de barras (6/6 en la cualificación).
- Soporte de tool calling / function calling (5/5 en las pruebas de tools) y de agentes con razonamiento multi-turno (PASS en `agentic-hermes` con 12K–35K tokens).
- Salida estructurada (18/18 en structured) y control de muestreo (9/9 en sampling).
- Contexto largo nativo de 262K tokens con caché caliente (84,0% de acierto de caché en el turno 1 de Hermes).
- Capacidades multilingües: no disponible.
- Decodificación especulativa integrada vía MTP nativo (L72) o drafter externo DFlash2.

## Casos de uso

- Agentes autónomos multi-turno en local: el modelo mantiene conversaciones de 12K–35K tokens con tool calling y lectura de trazas, adecuado para orquestadores que necesitan contexto largo y llamadas a herramientas fiables en una máquina Apple de 512 GB.
- Atención al cliente automatizada con contexto extenso: los 262K tokens de ventana permiten arrastrar historiales largos y documentos de referencia sin truncar, con caché caliente que reduce el TTFT a 5,58 s de media en turnos sucesivos.
- Análisis de documentos e imágenes: la torre de visión BF16 de 27 capas permite OCR de código, lectura de gráficos y comparación de múltiples imágenes, útil en pipelines de extracción de datos de PDFs e informes.
- Generación y revisión de código en pipelines de CI/CD: el soporte de salida estructurada (18/18) y tool calling permite integrar el modelo como revisor o generador de parches con formato JSON validado.
- Asistente de razonamiento con modo thinking: para problemas de lógica y matemáticas donde se requiere traza explícita, activando el modo thinking (10/10 en las pruebas de lógica del autor).
- Despliegue de investigación en Apple Silicon: como referencia reproducible de cuantización EXL3 mixta con runtime TensorFold, útil para estudiar el impacto de bpw por capa en fidelidad de tool calling.
- Razonamiento sobre repositorios y bases de código: el contexto de 262K y la decodificación especulativa (64,8 tok/s con DFlash2) permiten indexar y consultar codebases grandes en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos disponibles son de cualificación funcional del autor en 1x Apple M5 Ultra (512 GB unificada, macOS) con TensorFold @ `03d01957`:

| Prueba | Resultado | Detalle |
|---|---|---|
| `agentic-hermes` (12K–35K, multi-turno) | PASS | 8 respuestas, 4/4 lectura de traza, pico 40.087 tokens, turno 1 a 1.048,4 tok/s, 84,0% caché caliente, 63,7 s totales |
| Prefill en frío (4K / 8K / 16K / 32K) | PASS | 1.037,1 / 1.152,6 / 1.119,9 / 988,8 tok/s |
| DFlash2 vs sin drafter | PASS | 64,8 tok/s con drafter vs 32,0 tok/s sin drafter (2,02x), 4/4 SHA exacto, 60% de aceptación |
| Ruler de decodificación (c=1) | PASS | 48,0 / 65,5 / 66,3 / 72,8 tok/s en frío; 48,5 / 65,5 / 66,2 / 72,8 tok/s tras calentar |
| Lógica (thinking off / on) | PASS 10/10 · 10/10 | 41,5 / 40,9 tok/s de media, 0 errores, 0 fugas de etiquetas think |
| Visión BF16 | PASS 6/6 | 34,2 tok/s |
| Structured / Tools / Sampling | PASS | 18/18 structured, 5/5 tools, 9/9 sampling |
| MTP nativo L72 (sin drafter externo) | PASS | 55,2 tok/s / 37,4 s en Hermes |
| Backbone BF16 verbatim | PASS | 36,4 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 409,5 GB en disco y el layout declarado es de 381,4 GiB; el autor lo ejecuta en 1x Apple M5 Ultra con 512 GB de memoria unificada y un 18% de RAM libre en reposo. No cabe en GPUs consumer ni en GPUs de centro de datos convencionales de 80 GB sin sharding extremo o descarga a disco.
- GPU recomendadas: Apple M5 Ultra (512 GB) es el objetivo declarado; no se documentan configuraciones para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no. El tamaño del modelo y el requisito de memoria unificada de cientos de GB lo descartan.
- Opciones de despliegue: TensorFold (runtime del autor, rama `feat/ling-3.2-flash-metal-exl3`) sobre Metal 4 NAX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill en frío de 988,8–1.152,6 tok/s entre 4K y 32K; decodificación de 32,0 tok/s sin drafter, 55,2 tok/s con MTP nativo y 64,8 tok/s con DFlash2; TTFT caliente de 0,40–0,70 s en el ruler y 5,58 s de media en Hermes; visión a 34,2 tok/s.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables de la misma categoría (MoE multimodal cuantizado para Apple Silicon) en la información proporcionada. La única referencia directa es el propio modelo base sin cuantizar:

| Modelo | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-flash-EXL3-5bpw-h8 | EXL3 mixta 5/8 bpw + BF16 | 262K | MIT | Hugging Face (126 descargas, 1 like) |
| inclusionAI/Ling-3.2-flash | BF16 (base) | 262K | no disponible | Hugging Face (modelo base) |
| Ling-3.2-flash-DFlash2 | drafter especulativo | no aplica | no disponible | Hugging Face (drafter externo) |

## Limitaciones y advertencias

- El modelo está calibrado y cualificado exclusivamente para Apple Silicon con Metal 4 NAX y el runtime TensorFold; no hay evidencia de funcionamiento en CUDA, vLLM o llama.cpp.
- El repositorio pesa 409,5 GB y requiere hardware con cientos de GB de memoria unificada; no es desplegable en infraestructura convencional.
- La cuantización EXL3 a 5 bpw en las capas L04–L63 introduce pérdida (SNR de 25,15–28,22 dB); el autor compensa con 8 bpw en las 8 últimas capas y en L72, pero no hay evaluación independiente del impacto en tareas fuera de las pruebas de cualificación.
- Riesgo de alucinación no cuantificado: no hay benchmarks académicos publicados que permitan estimar la tasa de alucinación.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Licencia MIT: permite uso comercial, pero el modelo base `inclusionAI/Ling-3.2-flash` tiene licencia no disponible en la información proporcionada, por lo que conviene verificar la compatibilidad antes de uso comercial.
- Las métricas de rendimiento proceden de un único entorno (1x Apple M5 Ultra) y de un harness propio del autor (`recipe-harness`); no hay replicación independiente.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo depende de código personalizado (`custom_code`) y de una rama concreta de TensorFold, lo que añade riesgo de mantenimiento y reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Drafter DFlash2: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Runtime TensorFold (rama Metal EXL3): https://github.com/BobClawblaw/TensorFold/tree/feat/ling-3.2-flash-metal-exl3
- Commit de TensorFold usado en la cualificación: https://github.com/BobClawblaw/TensorFold/commit/03d019575724f1d0c109747e8b9f6c78fe576acc
- Repo de receta para M5 Ultra: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Dashboard de telemetría: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/
- Última ejecución verificada: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-044309-quick/
- Ejecución MTP nativo: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-031318-quick/
- Trazas de lógica (10 preguntas): https://bobclawblaw.github.io/recipe-harness/logic/ling-32-flash-exl3-5bpw-h8-m5/
- Estadísticas Hessian por capa: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8/blob/main/quant_stats.jsonl
