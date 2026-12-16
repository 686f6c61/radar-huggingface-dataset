# BobClawblaw/Ling-3.2-flash-EXL3-4bpw

## Resumen

Ling-3.2-flash-EXL3-4bpw es una cuantización de 4 bits por peso (4,00 bpw, modo `mul1`) del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por el usuario BobClawblaw. El modelo base es un MoE híbrido de 72 capas que combina atención KDA (7:1) con MLA, 512 expertos enrutados con top-8 por capa, Multi-Token Prediction (MTP) nativo en la capa 72 y una torre de visión Qwen3-VL de 27 capas. Esta versión redistribuye el checkpoint en 144 shards `.safetensors` (291,4 GiB) con los expertos enrutados cuantizados a EXL3 y el resto de pesos (capas densas, backbones KDA/MLA, expertos compartidos, embeddings, `lm_head`, backbone MTP y torre de visión) conservados en BF16.

La relevancia de esta ficha radica en que es un empaquetado específico para inferencia nativa en Apple Silicon con Metal 4 y NAX mediante el motor TensorFold, con soporte de decodificación especulativa externa (DFlash2) y MTP nativo. El modelo mantiene una ventana de contexto nativa de 262.144 tokens (ampliable a 1M con YaRN x4) y capacidad de entrada image-text-to-text, incluyendo PDF en línea. Está pensado para entornos con memoria unificada muy grande (512 GB en un M5 Ultra), no para GPUs de consumo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (`bailing_moe_v3_vl`): 72 capas, atención KDA 7:1 + MLA, 512 expertos enrutados top-8, MTP nativo en capa 72, torre de visión Qwen3-VL de 27 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (RoPE plano); 1M opcional con YaRN x4 |
| Tipos de cuantizacion | EXL3 4,00 bpw (`mul1`) en expertos enrutados; BF16 verbatim en el resto de pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (144 shards, 291,4 GiB) |
| Libreria | tensorfold |
| Pipeline | image-text-to-text |
| Modelo base | inclusionAI/Ling-3.2-flash |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con 72 capas que alterna atención KDA (Kernelized/Linear Attention, en proporción 7:1) con MLA (Multi-head Latent Attention), lo que reduce el coste de atención en contextos largos. La capa MoE contiene 512 expertos enrutados con top-8 en 68 capas (L04–L71) más la capa 72 de MTP, y dispone de expertos compartidos. La torre de visión es Qwen3-VL de 27 capas, conservada íntegramente en BF16 (333 tensores, 861 MiB). El backbone MTP de la capa 72 se mantiene en BF16 (231 MiB), lo que permite decodificación especulativa nativa.

La cuantización EXL3 4,00 bpw se aplicó únicamente a los expertos enrutados mediante calibración Hessiana capa por capa con un flujo de 65.536 tokens multi-dominio. Los SNR de reconstrucción reportados son: `gate_up` mínimo 21,47 dB, mediana 22,26 dB, máximo 22,39 dB; `down_proj` mínimo 19,53 dB, mediana 19,66 dB, máximo 20,09 dB; sin outliers. La capa 72 MTP obtiene 23,13 dB en `gate_up` y 23,03 dB en `down_proj`. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de alineación (RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento y modo thinking (etiquetas think) con trazas verificadas en el harness de evaluación.
- Capacidad multimodal image-text-to-text: entrada de imágenes PNG, JPEG y WebP mediante la torre Qwen3-VL.
- Entrada de PDF en línea mediante la opción `--vision-pdf` del motor TensorFold.
- Soporte de tool calling / function calling (5/5 en el harness quick).
- Razonamiento agéntico multi-paso (prueba `agentic-hermes` superada en 48,2 s).
- Generación de código (85,9 tok/s en decodificación con DFlash2) y salidas estructuradas (87,5 tok/s).
- Decodificación especulativa mediante MTP nativo (capa 72) y drafter externo DFlash2.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes autónomos de larga duración: el contexto de 262K tokens y el soporte de tool calling permiten mantener estado de tarea y trazas de herramientas sin truncar; el harness `agentic-hermes` se supera en 48,2 s con 0 lecturas repetidas.
- Asistente de código en local sobre Apple Silicon: la decodificación a 85,9 tok/s en código con DFlash2 y la ventana de 262K permiten indexar repositorios completos y generar parches en un M5 Ultra con 512 GB.
- Análisis de documentos con visión: la torre Qwen3-VL en BF16 y la entrada de PDF en línea habilitan extracción de información de facturas, informes o capturas sin pipeline OCR separado.
- Atención al cliente multi-turno: el modelo mantiene conversaciones largas con caché de prefijo (32 GiB configurados) y reanudación de caché cálida en 0,354 s sobre 5,6K tokens.
- Generación estructurada para integración en APIs: las pruebas de salida estructurada (18/18) y sampling (9/9) indican fiabilidad para producir JSON o esquemas validables en pipelines.
- Razonamiento matemático y lógico: el modo thinking obtiene 10/10 en el conjunto de lógica del harness, adecuado para resolución de problemas paso a paso con trazas auditables.
- Investigación sobre cuantización EXL3: el checkpoint incluye `quant_stats.jsonl` con métricas Hessian por capa, útil para estudiar el impacto de 4 bpw en MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos disponibles son métricas de inferencia del harness propio del autor sobre un Apple M5 Ultra de 512 GB:

| Metrica | Valor |
|---|---|
| Decodificacion con DFlash2 (media) | 76,4 tok/s |
| Decodificacion con DFlash2 (pico) | 85,9 tok/s (codigo), 87,5 tok/s (estructurado) |
| Decodificacion sin drafter | 34,3 tok/s |
| MTP nativo capa 72 (standalone) | 57,8–62,3 tok/s |
| Prefill en frio 4K / 8K / 16K / 32K | 1.147,0 / 1.265,7 / 1.208,5 / 1.042,0 tok/s |
| TTFT en frio (40 tokens) | 166 ms |
| TTFT en frio (23 tokens con caché de plantilla) | 60 ms |
| Reanudacion de caché calida 5,6K | 0,354 s |
| Pruebas superadas (quick) | 100%: agentic-hermes, ttft-hello, story 2/2, asm 4/4, chain 4/4, logic 10/10, vision 6/6, structured 18/18, tools 5/5, sampling 9/9 |

## Requisitos de hardware

- El checkpoint ocupa 291,4 GiB en disco; requiere un sistema con al menos ~300 GB de memoria unificada o VRAM para cargarlo completo.
- Configuración de referencia: Apple M5 Ultra con 512 GB de memoria unificada y 32 GiB de caché de prefijo, dejando un 35% de RAM libre.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en A100/H100 de 80 GB en su forma actual; se necesitaría una cuantización adicional más agresiva o sharding multi-GPU, no documentada.
- Motor de despliegue: TensorFold (commit `edc7ba76`) con backend Metal 4 NAX para Apple Silicon. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: drafter externo `BobClawblaw/Ling-3.2-flash-DFlash2` o MTP nativo de la capa 72.
- Throughput y latencia estimados: ver tabla de benchmarks (76,4 tok/s medios con DFlash2; prefill 1.042–1.265 tok/s según longitud).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-EXL3-4bpw | no disponible | 262K (1M YaRN) | EXL3 4 bpw + BF16 | MIT | Hugging Face (117 descargas) |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | BF16 | MIT | Hugging Face |
| BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8 | no disponible | no disponible | EXL3 5 bpw | MIT | Hugging Face |
| BobClawblaw/Ling-3.2-flash-DFlash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (MoE multimodal de gran escala) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking y las trazas de lógica del harness son el único indicador cualitativo.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto nativo es 262K y la extensión a 1M con YaRN x4 es opcional y no verificada en el harness.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base también es MIT.
- Requisitos de hardware muy altos: 291,4 GiB de checkpoint y dependencia exclusiva de Apple Silicon con Metal 4 NAX y del motor TensorFold; no hay soporte documentado para GPUs NVIDIA ni para stacks estándar (vLLM, llama.cpp).
- La cuantización EXL3 4 bpw solo afecta a expertos enrutados; el resto en BF16 implica que no se obtiene la reducción de memoria de un 4-bit completo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El autor recomienda el checkpoint `EXL3-5bpw-h8` si se necesita mayor SNR en capas tardías.
- Los resultados del harness son del autor y de un único hardware (M5 Ultra); no hay validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Drafter DFlash2: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Checkpoint alternativo 5 bpw: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/ling-3.2-flash-metal-exl3
- Commit del motor: https://github.com/BobClawblaw/TensorFold/commit/edc7ba7629e3d1ba9956891f2364d22afb246a7a
- Receta para Mac: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Dashboard de telemetria: https://recipes.c21r.com/target/ling-32-flash-exl3-m5/
- Ultima ejecucion verificada: https://recipes.c21r.com/target/ling-32-flash-exl3-m5/20261211-203637-quick/
- Trazas de logica: https://recipes.c21r.com/logic/ling-32-flash-exl3-m5/
- Ejecucion MTP standalone: https://recipes.c21r.com/target/ling-32-flash-exl3-m5/20261211-030032-quick/
