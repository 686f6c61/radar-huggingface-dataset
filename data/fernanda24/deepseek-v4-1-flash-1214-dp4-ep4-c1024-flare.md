# Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete de inferencia firmado y empaquetado por Fernanda24 para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, compilado con la librería `ember` (runtime Rust de código abierto bajo Apache-2.0). El paquete no es un modelo entrenado desde cero, sino una exportación optimizada del checkpoint original: pesos cuantizados en NVFP4/W4A8-MX para el MoE, BF16 para atención MLA y LM head, y un contrato de "sombra elástica" (EPLB con `k4` CSF) para balanceo de expertos en tiempo de ejecución.

La relevancia del paquete radica en su enfoque de despliegue: está diseñado específicamente para 4 GPU RTX PRO 6000 Blackwell (SM120a) conectadas por PCIe Gen4 ×16 sin NVLink ni switch PCIe, con una geometría dual-catálogo DP4-EP4 + CP4 y 277 grafos CUDA firmados. El autor reporta cifras de rendimiento muy altas (hasta 14.300 tok/s en decodificación con C=1024, 51.230 tok/s en prefill de 128k) y una huella de VRAM de 83,918 GiB por rank, con 180,0M tokens de KV en dos niveles (GDDR7 + host NUMA).

El modelo es multimodal (pipeline `image-text-to-text`), con arquitectura MoE y atención MLA (Multi-head Latent Attention), y se distribuye bajo licencia MIT. El repositorio ocupa 1.199 GB y el paquete incluye verificación criptográfica (SHA-256 de `model.safetensors` y `package_id` firmado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention) y decodificación especulativa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (MoE; el paquete menciona 96 expertos enrutados por rank) |
| Longitud de contexto | no disponible explícitamente; el paquete reporta 180,0M tokens de KV en dos niveles y pruebas NIAH de 4k a 128k |
| Tipos de cuantización | NVFP4, W4A8_MX, W4A4-MX, MXFP4, BF16 (atención y LM head), FP32 (logits objetivo) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y artefacto del paquete); runtime y forks de exportación bajo Apache-2.0 |
| Formato de pesos | safetensors (empaquetado en runtime `ember`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE con atención MLA (Multi-head Latent Attention) y decodificación especulativa. El paquete exportado mantiene los pesos MoE en precisión nativa del checkpoint (NVFP4 / W4A8_MX) con combinación EP en BF16 sin pérdida, mientras que la atención MLA y el LM head se mantienen en BF16 con logits objetivo en FP32. La geometría de despliegue es Dual-Catálogo DP4-EP4 + CP4 (C1024 = 256/rank × 4, flota estrecha <= 32), con 277 grafos CUDA firmados (200 wide + 77 narrow, 5 de visión) y `packed_tool_mask == declared`.

La innovación técnica destacable es el mecanismo de "sombra elástica" (Elastic Shadow EPLB) con `k4` CSF firmado: 640 slots asignados (40 capas × 4 × 4), con 34 de 40 capas intercambiando activamente y `router_correction_bias`. El autor reporta entre 15,9% y 23,9% de deflexión remota y entre 8,3% y 12,8% de reducción de envíos por PCIe, sin fallos. Además, las páginas KV de MLA de una sola cabeza (113.920 B/página) son idénticas en layout entre TP4, DP4-EP4 y CP4, lo que permite conmutar Narrow → Wide en 0,00 ms / 0 B y Wide → Narrow en 0,42–2,79 ms mediante copias de páginas P2P por PCIe solapadas, compartiendo los 96 expertos enrutados por rank sin copia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling: el paquete reporta 32/32 en herramientas wide y `packed_tool_mask == declared`.
- Soporte de agentes y razonamiento multi-paso: el autor reporta 35/36 en pruebas Agentic y una prueba de estrés de 240 agentes durante 6,9 h con 121.914 peticiones y 0 respuestas rotas.
- Capacidades multilingües: no disponible.
- Modo de visión: el paquete incluye 5 grafos CUDA de visión.
- Decodificación especulativa integrada.
- Formato de respuesta estructurada: 4/4 en `response_format`.
- Razonamiento matemático: 56/58 (96,6%) en GSM8K según el autor.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de KV en dos niveles (180,0M tokens vivos reportados) y su soporte de tool calling, lo que permite integrar consultas a sistemas internos sin perder el hilo de la conversación.
- Generación de código en producción: soporta tool calling y `response_format` estructurado, por lo que puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas de test de forma controlada.
- Agentes autónomos multi-paso: el paquete reporta 35/36 en pruebas Agentic y una prueba de estrés de 240 agentes concurrentes durante 6,9 h con 121.914 peticiones, lo que lo hace adecuado para orquestación de tareas largas con recuperación de contexto.
- Procesamiento de documentos con visión: al ser un modelo `image-text-to-text`, puede extraer información de capturas, formularios o diagramas y combinarla con razonamiento textual en un mismo flujo.
- Inferencia de alto rendimiento en clústeres PCIe: el paquete está optimizado para 4 GPU RTX PRO 6000 Blackwell sin NVLink, lo que permite desplegar en servidores commodity con PCIe Gen4 ×16 y obtener hasta 14.300 tok/s en decodificación con C=1024 según el autor.
- Evaluación de calidad en producción: el paquete incluye verificación criptográfica (SHA-256 y `package_id` firmado) y gates de inspección (`ember inspect`, `unmapped_args_gate.py`, `deepseek41_export_package_gate.py`), lo que facilita auditorías de reproducibilidad en entornos regulados.
- Búsqueda y recuperación aumentada (RAG): la ventana de KV de 180,0M tokens vivos y las pruebas NIAH de 4k a 128k (22/22, 100%) permiten manejar corpus extensos sin truncar el contexto.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y se midieron en 4× RTX PRO 6000 PCIe Gen4 ×16 con puertos raíz de CPU directos, sin switch ni NVLink, a 325 W por tarjeta (`+250 core / +6000 mem` NVML VF offset).

| Prueba | Resultado reportado |
|---|---|
| Prefill en frío 32k | 45.900 tok/s (0,703 s) |
| Prefill en frío 128k | 51.230 tok/s (2,509 s) |
| Decodificación C=1 (0 / 64k / 128k ctx) | 377,5 / 314,9 / 313,6 tok/s |
| Decodificación C=8 (0 / 64k / 128k ctx) | 1.293,7 / 1.283,6 / 1.264,9 tok/s |
| Decodificación C=16 (0 / 64k / 128k ctx) | 1.819,7 / 1.775,6 / 1.759,2 tok/s |
| Decodificación C=32 (0 / 64k / 128k ctx) | 2.320,4 / 2.331,0 / 2.337,8 tok/s |
| Pico de decodificación pura (ctx=0) C=1024 | 13.530,3 tok/s (10,89 tok/s/W GPU board avg) |
| Escalera de agentes real C=1024 (warm) | 14.300,4 tok/s (179,5 ms p50 TTFT, 99,96% cached) |
| GSM8K | 56/58 (96,6%) |
| Agentic | 35/36 |
| Herramientas wide | 32/32 |
| `response_format` | 4/4 |
| NIAH 4k–128k | 22/22 (100%) |
| Paridad de logits/greedy first-token | 58/58 (0 flips; top1 max diff 0,000098) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; los datos anteriores son métricas internas del paquete reportadas por el autor.

## Requisitos de hardware

- VRAM estimada: 83,918 GiB por rank de VRAM mapeada total del paquete (pesos + 277 grafos CUDA capturados + activaciones + buffers de runtime; no es solo pesos). El paquete reporta 314.810 páginas KV calientes en GDDR7 (40,3M tokens; 73.249–80.539 por rank) y 1.091.358 páginas VMM en host NUMA (139,7M tokens; 272.839–272.840 por rank), para un total de 1.406.168 páginas de flota (180,0M tokens KV vivos).
- Huella en host: 183,11 GiB (196,6 GB) de tablas Engram mapeadas en host, deduplicadas 1× entre los 4 ranks.
- GPU recomendadas: 4× NVIDIA RTX PRO 6000 Blackwell (SM120a) por PCIe Gen4 ×16, sin NVLink ni switch PCIe. El paquete está compilado específicamente para SM120a.
- ¿Cabe en GPU consumer? No disponible; el paquete requiere 4 GPU Blackwell SM120a y 83,918 GiB de VRAM por rank, lo que excede cualquier GPU consumer.
- Opciones de despliegue: runtime `ember` v0.4.0 (Rust, enlaza solo `libcuda.so.1`, sin Python/PyTorch/NCCL). El autor menciona que el paquete se compila con forks de `flashinfer@v0.4.0`, `hyperflare-recipes@v0.4.0` y `hyperflare-inference@v0.4.0`.
- Latencia y throughput estimados: 179,5 ms p50 TTFT en la escalera de agentes con C=1024; 3,3 ms G6 / 7,2 ms ladder TTFT según el autor; 14.300,4 tok/s en decodificación C=1024 warm; 51.230 tok/s en prefill 128k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE (este paquete) | no disponible | 180,0M tokens KV vivos en dos niveles; NIAH hasta 128k | 14.300,4 tok/s C=1024 warm; 51.230 tok/s prefill 128k (según autor) | MIT (pesos) / Apache-2.0 (runtime) | Hugging Face, 112 descargas, 2 likes |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | MIT (según el paquete) | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| Hyperflare TP4 reference (450 W puro TP4) | no disponible | no disponible | 469,6 tok/s C=1 según el autor | no disponible | Referencia pública citada en `hyperflare#895` |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) más allá de las referencias internas del autor.

## Limitaciones y advertencias

- El paquete está compilado específicamente para GPU Blackwell SM120a (RTX PRO 6000) y no es portable a otras arquitecturas sin recompilación.
- Requiere 4 GPU y 83,918 GiB de VRAM por rank, además de 183,11 GiB de tablas Engram en host; no es desplegable en entornos de una sola GPU ni en GPU consumer.
- El rendimiento reportado depende de ajustes NVML VF (`+250 core / +6000 mem`) y de condiciones de medición concretas (325 W, PCIe Gen4 ×16, sin switch); no se garantiza en otras configuraciones.
- Los benchmarks son métricas internas del autor (lil-bench, escalera de agentes, GSM8K parcial); no se han publicado resultados de benchmarks estándar independientes.
- Riesgo de alucinación: no disponible en la información proporcionada; se aplica el riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: pesos y artefacto del paquete bajo MIT; runtime y forks de exportación bajo Apache-2.0. Verificar compatibilidad antes de uso comercial en productos derivados.
- El paquete incluye verificación criptográfica (SHA-256 y `package_id` firmado); cualquier modificación de pesos invalida la firma.
- El paquete se distribuye con 112 descargas y 2 likes en el momento de la consulta; la adopción comunitaria es limitada.
- La información sobre parámetros totales y activos no está disponible; no se debe inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Ember v0.4.0: https://github.com/ember-inference-engine/ember/releases/tag/v0.4.0
- Fork flashinfer v0.4.0: https://github.com/ember-inference-engine/flashinfer/tree/v0.4.0
- Fork hyperflare-recipes v0.4.0: https://github.com/ember-inference-engine/hyperflare-recipes/tree/v0.4.0
- Fork hyperflare-inference v0.4.0: https://github.com/ember-inference-engine/hyperflare-inference/tree/v0.4.0
- Runbook de autoexportación: https://github.com/ember-inference-engine/hyperflare-recipes/blob/v0.4.0/docs/SELF_EXPORT_RUNBOOK.md
- Referencia Hyperflare TP4: https://github.com/NVIDIA/hyperflare-inference/issues/895
