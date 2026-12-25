# ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete de inferencia precompilado y firmado por ember-inference-engine sobre los pesos del modelo DeepSeek-V4.1-Flash-1214. No se distribuye como pesos sueltos, sino como un artefacto CUDA-graph cerrado integrado con el runtime Ember v0.4.0 (Rust, sin Python ni PyTorch). El objetivo es servir el modelo en modo multimodal image-text-to-text sobre cuatro GPU Blackwell SM120a (RTX PRO 6000) en topología DP4 + EP4 + CP4 con catálogo dual y decodificación especulativa.

El paquete ocupa 1.199 GB en el repositorio y el autor reporta 83,918 GiB de VRAM mapeada por rank, incluyendo pesos, 277 CUDA graphs capturados, activaciones y buffers. La arquitectura base es un transformer Mixture-of-Experts con atención MLA y 40 capas, con cuantización 8-bit MXFP4 en pesos MoE y BF16 en atención. El interés para un equipo de infraestructura radica en que demuestra un despliegue multiusuario a gran escala (hasta C=1024 concurrentes, 180,0 millones de tokens KV en dos niveles) sin NVLink ni switch PCIe, con el código de exportación abierto para replicar el paquete.

El modelo está licenciado MIT y el runtime Ember, Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atención MLA, 40 capas, decodificación especulativa |
| Parametros totales | no disponible (no se publica recuento verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (evaluado con NIAH 4k–128k); prefill en frío de 128k soportado |
| Tipos de cuantizacion | MoE en MXFP4 / W4A8_MX (prefill W4A4-MX); atención y LM head en BF16; logits objetivo en FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y artefacto); runtime y forks de exportación Apache-2.0 |
| Formato de pesos | safetensors (paquete firmado; SHA-256 de `model.safetensors`: `3e8010ff95f61719233fa0b0709bfca4d93649486767204a42b0989d2cd05f90`) |

Otros datos relevantes del paquete:

| Parametro | Valor |
|---|---|
| Topologia de despliegue | 4 GPU Blackwell SM120a; DP4-EP4 + CP4; sin NVLink ni switch PCIe |
| Catalogo de CUDA graphs | Catálogo dual, 277 graphs (200 wide + 77 narrow, 5 de visión) |
| VRAM mapeada | 83,918 GiB por rank (pesos + graphs + activaciones + buffers) |
| Huella en host | 183,11 GiB (196,6 GB) de tablas Engram mapeadas, deduplicadas 1× entre los 4 ranks |
| KV cache | 314.810 páginas GDDR7 (40,3M tokens) + 1.091.358 páginas Host-NUMA (139,7M tokens); 1.406.168 páginas totales, 180,0M tokens KV vivos |
| Página KV MLA | 113.920 bytes por página (single-head, idéntica en TP4, DP4-EP4 y CP4) |
| Runtime | Ember v0.4.0 (Rust, enlaza solo `libcuda.so.1`) |
| `package_id` firmado | `441fa5ed80df48f5ac37ba0436ff45e8b5950664816bce2eea139a17957768d3` |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`) |

## Arquitectura y entrenamiento

Se trata de un transformer Mixture-of-Experts con atención Multi-head Latent Attention (MLA) y 40 capas. El paquete reparte los 96 expertos enrutados por rank con paralelismo de expertos (EP4) combinado con paralelismo de datos (DP4) y paralelismo de contexto (CP4). La integración se apoya en un Elastic Shadow EPLB firmado (`k4` CSF) con 640 slots asignados (40 capas × 4 × 4), 34 de las 40 capas intercambiando activamente y `router_correction_bias`, lo que reduce entre un 8,3 % y un 12,8 % los envíos por PCIe con 0 fallos reportados.

La innovación de diseño principal es que las páginas KV de MLA (113.920 bytes) tienen un layout idéntico en TP4, DP4-EP4 y CP4, de modo que la conmutación Narrow → Wide cuesta 0,00 ms y 0 B, y la Wide → Narrow entre 0,42 y 2,79 ms mediante copias P2P por PCIe solapadas, compartiendo además los 96 expertos por rank con copia cero. Se emplea decodificación especulativa y cuantización nativa del checkpoint en NVFP4 / W4A8_MX con combinación BF16 en EP.

No se publican detalles sobre el dataset de entrenamiento, número de tokens ni si se usó RLHF o DPO para el modelo base; esos datos corresponden a DeepSeek, no al autor de este paquete. Lo que sí se documenta es la verificación de fidelidad: paridad de logits y greedy en el primer token 58/58 (0 flips, diferencia máxima top-1 de 0,000098), 51.230 tok/s en prefill en frío de 128k, y 22/22 (100 %) en NIAH de 4k a 128k.

## Capacidades

- Generación de texto con contexto de hasta 128.000 tokens.
- Entrada multimodal image-text-to-text (pipeline declarado en Hugging Face; 5 CUDA graphs de visión).
- Razonamiento, matemáticas y código: el autor reporta 56/58 (96,6 %) en GSM8K y 588,6–603,1 tok/s en trazas reales de codificación.
- Tool calling y function calling en modo wide: 32/32 en herramientas wide y 4/4 en `response_format`; `packed_tool_mask == declared`.
- Flujos agénticos multiturno: 35/36 en agente agéntico, con ladder de trazas reales y `--strict`.
- Gestión de caché multiusuario a gran escala: hasta C=1024 concurrentes con 99,96 % de aciertos de caché y 180,0M de tokens KV vivos en dos niveles (GDDR7 + host NUMA).
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada a alta concurrencia: el despliegue sostiene 1.024 conversaciones simultáneas con 180,0M de tokens KV vivos (92,5 % de los 179,5M) y 166,10M medidos en una prueba de estrés de 6,9 horas con 121.914 peticiones y 0 respuestas cortadas, por lo que encaja en centros de contacto con miles de sesiones largas.
- Generación de código en producción: 588,6 tok/s con C=1 y 603,1 en G6 sobre trazas reales de codificación, con soporte de tool calling y de `response_format`, adecuado para pipelines de CI/CD que llaman a herramientas externas.
- Agentes multietapa de larga duración: la caché en dos niveles permite mantener 240 agentes activos durante horas sin perder contexto, con 0 turnos fallidos en el ladder `--traces real --strict`.
- Análisis de documentos e imágenes: el paquete incluye 5 CUDA graphs de visión y un pipeline image-text-to-text, útil para extracción de información de documentación técnica o capturas.
- Atención al cliente y asistentes con recuperación de contexto largo: NIAH 22/22 entre 4k y 128k y TTFT p50 de 179,5 ms con 99,96 % de caché en caliente permiten ventanas grandes con latencia baja.
- Ingesta y resumen de repositorios o expedientes: prefill en frío de 51.230 tok/s en 128k (2,509 s) hace viable procesar lotes densos de documentos de hasta 128.000 tokens.
- Razonamiento matemático y evaluación interna: GSM8K 56/58 (96,6 %) permite usar el modelo como referencia o generador de soluciones en pipelines de validación, aunque no sustituye a un solver simbólico.

## Benchmarks y rendimiento

Los datos siguientes provienen del autor, medidos sobre 4× RTX PRO 6000 Blackwell PCIe Gen4 ×16 conectadas a root ports de CPU, sin switch ni NVLink, a 325 W por tarjeta (+250 core / +6000 mem de offset NVML), con `--ep-shadow auto`.

Nota sobre escala temporal: los resultados de Suite 1 (`lil-bench 1.7.1`) están en tok/s; los de Suite 2 (ladder de agente real) también en tok/s.

| Prueba | C=1 | C=8 | C=16 | C=32 | C=128 | C=256 | C=1024 |
|---|---|---|---|---|---|---|---|
| Suite 1, decode ctx=0 (`lil-bench`) | 377,5 | 1.293,7 | 1.819,7 | 2.320,4 | — | — | — |
| Suite 1, pico puro ctx=0 | 369,1 | — | — | 2.283,6 | 5.531,3 | 8.044,0 | 13.530,3 |
| Suite 2, agente real multiturno | 588,6 (603,1 G6) | 1.504,6 | 1.940,5 | 2.848,5 | 6.847,0 | 9.563,9 | 14.300,4 |

Otras métricas publicadas:

| Metrica | Valor |
|---|---|
| Prefill en frío 32k | 45.900 tok/s (0,703 s) |
| Prefill en frío 128k | 51.230 tok/s (2,509 s) |
| TTFT p50 en Suite 2 | 179,5 ms (99,96 % cached) |
| Decode ctx=128k, C=1 / C=8 / C=16 / C=32 | 313,6 / 1.264,9 / 1.759,2 / 2.337,8 tok/s |
| Eficiencia energética en pico | 10,89 tok/s/W de placa; 10,41 tok/s/W de TDP (excluye CPU/DDR4 del host) |
| GSM8K | 56/58 (96,6 %) |
| Agentic | 35/36 |
| Herramientas wide | 32/32 |
| `response_format` | 4/4 |
| NIAH 4k–128k | 22/22 (100 %) |

No hay resultados de MMLU ni HumanEval en la información disponible. La comparación con el modelo de referencia indica que este paquete supera al TP4 público Hyperflare a 600 W en decode en todos los escalones publicados, y al TP4 puro a 450 W en todos menos C=8 y C=16 (dentro del 3 % con 125 W menos por tarjeta).

## Requisitos de hardware

- VRAM: 83,918 GiB por rank de VRAM mapeada (no solo pesos), repartidos en 4 GPU; 1.199 GB de repositorio.
- GPU soportadas: 4× RTX PRO 6000 Blackwell SM120a conectadas por PCIe Gen4 ×16 a root ports de CPU; no requiere NVLink ni switch PCIe.
- No cabe en GPU de consumo: el paquete exige el conjunto de 4 tarjetas Blackwell SM120a y un runtime con soporte SM120a; no hay variante GGUF ni cuantización de menor tamaño publicada.
- Host: 183,11 GiB (196,6 GB) de tablas Engram en memoria NUMA, deduplicadas entre ranks; se recomienda abundante memoria host y afinidad NUMA.
- Despliegue: runtime Ember v0.4.0 (Rust, enlaza solo `libcuda.so.1`, sin Python/PyTorch/NCCL). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Consumo y latencia: 325 W por tarjeta configurado en las pruebas (+250 core / +6000 mem NVML), 16,365 MHz en P2 y hasta 17.001 MHz de memoria; TTFT p50 de 179,5 ms en Suite 2; prefill de 128k en 2,509 s.
- Topologías: catálogo dual DP4-EP4 + CP4 con C1024 = 256/rank × 4; flota narrow para C ≤ 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE (este) | no disponible | 128k | 14.300,4 tok/s a C=1024; 377,5 tok/s a C=1 en `lil-bench`; GSM8K 96,6 % | MIT (pesos), Apache-2.0 (runtime) | Paquete firmado en Hugging Face; runtime y forks de exportación en GitHub |
| Referencia pública Hyperflare TP4 (600 W, issue #895) | no disponible | no disponible | Inferior en decode en todos los escalones publicados según el autor | no disponible | Issues y repos de ember-inference-engine |
| Upstream TP4 puro compilado a 450 W | no disponible | no disponible | 469,6 tok/s a C=1 (base de comparación de Suite 2) | no disponible | Repos de ember-inference-engine |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |

No se dispone de datos de otros modelos MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete está acoplado a hardware Blackwell SM120a y a cuatro GPU; no hay variante para GPU consumer ni topologías distintas.
- La huella de VRAM (83,918 GiB/rank) y el requisito de 183,11 GiB de host hacen inviable el despliegue en una única máquina convencional sin memoria suficiente.
- El repositorio pesa 1.199 GB; la descarga y verificación por SHA-256 y `package_id` son pasos obligatorios antes de servir.
- El runtime Ember v0.4.0 es un proyecto joven (librería declarada `ember`); la reproducibilidad depende de compilar el paquete con los forks de exportación publicados.
- El modelo base no declara idiomas soportados, por lo que no hay garantía de cobertura multilingüe más allá del inglés previsible.
- Riesgo de alucinación no cuantificado: el autor solo publica resultados de fidelidad logit/greedy y de tareas concretas (GSM8K, agentic, herramientas), no tasas de alucinación.
- Sesgos conocidos: no disponibles.
- Uso comercial permitido por la licencia MIT de los pesos y Apache-2.0 del runtime, asumiendo las condiciones de atribución de ambas.
- Las pruebas de estrés reportan 1 fallo de cliente 404 por TTL expirado (recuperado automáticamente) y 1 fallo previo al arranque en el recuento del panel; el autor indica 0 respuestas cortadas.
- Los datos de benchmarks y de rendimiento son autoinformados por el autor y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Ember v0.4.0: https://github.com/ember-inference-engine/ember/releases/tag/v0.4.0
- Fork FlashInfer dExports: https://github.com/ember-inference-engine/flashinfer/tree/v0.4.0
- Recipes y runbook de autoexportación: https://github.com/ember-inference-engine/hyperflare-recipes/blob/v0.4.0/docs/SELF_EXPORT_RUNBOOK.md
- Fork Hyperflare inference: https://github.com/ember-inference-engine/hyperflare-inference/tree/v0.4.0
- Referencia pública Hyperflare TP4: https://github.com/NVIDIA/hyperflare-inference/issues/895
