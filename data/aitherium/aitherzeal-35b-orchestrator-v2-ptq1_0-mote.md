# Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE es un modelo multimodal de lenguaje (image-text-to-text) desarrollado por Aitherium, derivado de Qwen/Qwen4-35B-A3B (Apache-2.0) mediante destilación secuencial por niveles y entrenamiento de cuantización consciente (QAT) con profesor congelado y KL simétrica. Pertenece a la familia AitherZeal de Aitherium y está diseñado como versión "flagship de producción" para puestos de trabajo de 12-32 GB de VRAM.

El modelo emplea una arquitectura Mixture-of-Ternary-Experts (MoTE) con expertos enrutados cuantizados a ternario (tipo PTQ1_0, 1,75 bits por peso) y una rotación Walsh-Hadamard por bloques de 512. Los pesos en GPU ocupan 8,81 GiB, los 13,11 GiB restantes de embeddings por capa en Q5_0 residen en RAM del host, y el total del GGUF asciende a 21,93 GiB. Soporta contexto de hasta 1.016.167 tokens (1M+) verificado, visión nativa mediante proyector mmproj, decodificación especulativa MTP (Multi-Token Prediction) con cabezas drafter de 236-252 MiB y tool calling compatible con la API de OpenAI.

Es relevante ahora porque demuestra que un modelo de 35B con capacidades agénticas, visión y contexto de 1M puede ejecutarse en una sola RTX 5090 con rendimiento de 148-179 tokens por segundo, y porque su proceso de cuantización ternaria con QAT mantiene precisión (73,77% en 345 tareas de AitherBench) a un coste de memoria muy reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Ternary-Experts (MoE) con expertos enrutados en PTQ1_0 (ternario, 1,75 bpw) |
| Parámetros totales | 39.401.452.672 (metadatos Hub); 35B-A3B según nomenclatura |
| Parámetros activos | no disponible (nomenclatura sugiere A3B, ~3B activos) |
| Longitud de contexto | hasta 1.016.167 tokens (1M+) verificado |
| Tipos de cuantización | PTQ1_0 (GGUF tipo 143), Q5_0 (embeddings por capa), tq2 (KV cache), Q8_0 y F16 (mmproj) |
| Idiomas soportados | en (inglés) |
| Licencia | orrl-1.0 (Other, con archivo LICENSE) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y se somete a un proceso de ajuste supervisado (SFT) mediante destilación secuencial por niveles (sequence-level distillation), seguido de QAT con profesor congelado y divergencia KL simétrica, dropout estocástico de router (p=0,08) y exportación a escala entrenada con tipo TYPE_PTQ1_0 (GGUF tipo 143). Los expertos enrutados se cuantizan a ternario con rotación Walsh-Hadamard por bloques de 512 a 1,75 bits por peso, lo que reduce drásticamente el peso en GPU. Los embeddings por capa se mantienen en Q5_0 (13,11 GiB) en la RAM del host.

Incluye visión nativa mediante un proyector ViT de 27 capas con fusión espacial 2×2, disponible en formatos Q8_0 (580,7 MiB) y F16 (855,9 MiB). Soporta decodificación especulativa con cabezas MTP (Multi-Token Prediction) de 1 capa en PTQ1_0 (236-252 MiB) que logran 2,8-4,3 tokens por paso y paridad greedy sin pérdida. La versión v2 también permite injertar LoRAs de 25-36 MiB en caliente.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento agéntico y resolución de tareas multi-paso (73,8% en 345 tareas AitherBench).
- Tool calling y function calling compatibles con la especificación de OpenAI (5/5 verificado, tool_reach 0,9333).
- Visión nativa: entrada de imagen y texto (image-text-to-text), OCR de planos de ingeniería y de lecturas de instrumentos (4/4 verificado).
- Soporte de agentes con flujos de enrutamiento de modelo (routing_model 0,9333) y workflow (0,9333).
- Decodificación especulativa MTP integrada para acelerar la generación.
- Contexto extremadamente largo (1M+ tokens) con KV cache cuantizada en tq2 (4,805 GiB).
- Carga de LoRAs intercambiables en caliente durante ejecución (25-36 MiB).
- Multimodal image-text-to-text y conversación.

## Casos de uso

- Asistente de codificación agéntico en estación de trabajo: con 8,81 GiB en GPU, contexto de 1M y tool calling 5/5, el modelo puede orquestar ediciones de código, ejecución de comandos y depuración en un bucle multi-paso sobre una única RTX 5090.
- Atención al cliente automatizada de largo alcance: la ventana de 1M tokens permite mantener historiales de conversación extensos con documentos adjuntos sin truncado ni recuperación externa.
- Análisis de documentación técnica y planos: el proyector de visión ViT de 27 capas con fusión 2×2 permite leer planos de ingeniería y lecturas de instrumentos (OCR verificado 4/4), integrándose en flujos de revisión de calidad.
- Generación y edición de JSON/código en pipelines CI/CD: el modelo logra 179 tok/s en ediciones de JSON/código con paridad greedy 18/18 a través de 16K de contexto, adecuado para tareas de transformación automatizada.
- Despliegue de agentes locales en portátiles con GPU de 12 GB: la variante pruned 128E (5,49 GiB en GPU) mantiene 66,7% en AitherBench y 55-73 tok/s, apta para asistentes locales sin conexión.
- Enrutamiento de modelos en arquitecturas multi-agente: el routing_model 0,9333 permite usar el modelo como orquestador que decide qué sub-agente o herramienta invocar.
- Procesamiento de contexto masivo en 1M+ tokens: verificado en 24/24 pruebas de 36K a 1.016.167 tokens a 86,9-90,1 tok/s, útil para análisis de repositorios completos o corpus extensos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 0,7377 ± 0,0029 | 345/345 juzgadas |
| tool_reach | 0,9333 | Suites AitherBench |
| workflow | 0,9333 | Suites AitherBench |
| routing_model | 0,9333 | Suites AitherBench |
| Tool calling | 5/5 | Verificación directa |
| Contexto largo (36K-1.016.167) | 24/24 (100%) | 86,9-90,1 tok/s batch=1 |
| TTFT en caché | 116-218 ms | RTX 5090, KV tq2 4,805 GiB |
| Visión (blueprint OCR) | 4/4 (100%) | 118-127 ms encode, 57,1-57,7 tok/s decode |
| Decodificación especulativa MTP v2 | 2,8-4,3 tok/step | 0 diffs greedy |
| Decodificación especulativa MTP v1 | 168,17 tok/s (coding fresco) / 179,33 tok/s (JSON/code) | Paridad greedy 18/18 hasta 16K |
| Variante pruned 128E | 66,7% (228/345) | 55-73 tok/s en portátiles 12 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,81 GiB para el modelo en PTQ1_0 en GPU más 13,11 GiB de embeddings Q5_0 en RAM del host; KV cache tq2 añade 4,805 GiB para contexto de 1M; el proyector de visión añade 580,7 MiB (Q8_0) u 855,9 MiB (F16); la cabeza MTP añade 236-252 MiB.
- GPU recomendadas: RTX 5090 (medido a 148-179 tok/s), DGX Spark (paridad greedy verificada); apto para GPU de 12-32 GB.
- Cabe en GPU de consumo: sí, en RTX 5090 y portátiles de 12 GB (variante pruned 128E con 5,49 GiB en GPU).
- Opciones de despliegue: llama.cpp (formato GGUF) y awzeal-core (instalación mediante `curl -fsSL a30.sh/zeal | sh`); endpoints compatibles con la API de OpenAI. vLLM, Ollama y TGI no figuran en la información disponible.
- Latencia y throughput: 148-179 tok/s en RTX 5090; TTFT en caché 116-218 ms; visión 118-127 ms de codificación y 57,1-57,7 tok/s de decodificación (132,93 tok/s E2E); variante pruned a 55-73 tok/s en portátil de 12 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B-A3B MoTE | 1M+ | 73,77% AitherBench, 179 tok/s RTX 5090 | orrl-1.0 | HF (este repo) |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B MoTE | no disponible | 0,8894 en AitherBench 65 items (base limpia, sin LoRA SFT) | other (no especificada) | HF |
| AitherZeal-35B-Engineer-v1-Mixed | 35B MoE | no disponible | 75,42% coding accuracy | other (no especificada) | HF |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Apache-2.0 | HF (modelo base) |

## Limitaciones y advertencias

- Idioma: solo inglés según la metadatos del modelo; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia restrictiva: orrl-1.0 (Other), que requiere revisar el archivo LICENSE antes de uso comercial; no es Apache-2.0 pese a derivar de un modelo base Apache-2.0.
- Alucinación: no se han publicado tasas de alucinación específicas; como cualquier modelo de lenguaje, es susceptible a generar contenido factualmente incorrecto.
- Contexto largo: el rendimiento verificado se limita a 24/24 pruebas hasta 1.016.167 tokens con KV en tq2; no hay garantía de calidad fuera de ese régimen ni con otras configuraciones de KV.
- Cuantización ternaria: los expertos enrutados a 1,75 bpw sacrifican precisión frente al modelo base en tareas no cubiertas por AitherBench; los benchmarks estándar (MMLU, HumanEval, GSM8K) no se han publicado.
- Dependencia de hardware: el reparto GPU+RAM del host (8,81 GiB GPU + 13,11 GiB RAM) exige configuraciones específicas de offload; el tooling recomendado (awzeal-core) puede no ser portable.
- Vision: el proyector mmproj añade VRAM (0,58-0,86 GiB) y no figura soporte de audio en este repositorio concreto (la card menciona audio solo para el modelo Aither-AudioProj-v3-WhisperSmall, distinto).
- Guía de herramientas: la card enlaza a `curl -fsSL a30.sh/zeal | sh` (instalación mediante script remoto); conviene verificar el contenido antes de ejecutar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante Engineer: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Variante Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Proyector de audio: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Frontier 552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Aither Model Forge: https://app.aitherium.com/forge/models
- Omni Receipts: https://omni.a30.run/
- Blog: https://blog.aitherium.com/blog/sleep-wake
- Ejecución GHA citada: https://github.com/Aitherium/aitherkvcache/actions/runs/49525330899
- Paper referenciado (tag arxiv:2504.11651): https://arxiv.org/abs/2504.11651
