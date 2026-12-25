# jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF es un repositorio de conversiones GGUF cuantizadas en múltiples precisiones del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario jdziat. El modelo subyacente es un Mixture of Experts (MoE) de 95,19B parámetros totales con aproximadamente 6,7B activos por token, entrenado por Mistral y afinado posteriormente para tareas de ingeniería de software agéntica (SWE). Este repositorio añade cuantizaciones que van desde QTIP 2-bit (34,41 GiB) hasta Q8_0 (94,29 GiB), además de una cabeza drafter MTP para decodificación especulativa.

La relevancia principal radica en que permite ejecutar un modelo MoE de 95B en GPU de consumo de 32 GB o 48 GB mediante offload selectivo de capas MoE y cuantización agresiva. Según la model card, la variante QTIP2-Healed-RLVR alcanza un 90,0% en Agent SWE-20 y ~50 t/s en una GPU AMD Radeon AI PRO R9700 de 32 GB, mientras que MXFP4-RLVR llega al 95,0% en la misma tarea. El contexto nativo es de 1.048.576 tokens.

Advertencia importante: estas builds requieren el runtime Newt (jdziat/newt), ya que llama.cpp estándar no soporta la arquitectura nemochonk, QTIP 2-bit, AllPQ4_1 ni el drafter MTP hermano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid linear + sparse attention con Latent MoE de 512 expertos, más MTP (multi-token prediction) drafter |
| Parámetros totales | 95,19B (modelo base); 36.341.149.583 según metadatos del Hub para esta repo GGUF |
| Parámetros activos | ~6,7B por token |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantización | QTIP 2-bit, AllPQ4_1, MXFP4, Q4_K_M, Q6_K, Q8_0 (con múltiples variantes RLVR) |
| Idiomas soportados | Inglés (en) |
| Licencia | Mistral 5 Ecosystem Open Weight License (license: other en Hub) |
| Formato de pesos | GGUF (multi-shard, <45 GiB por shard) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de atención lineal + sparse attention con Latent MoE de 512 expertos y ~6,7B parámetros activos, que utiliza MTP para decodificación especulativa con una cabeza drafter de 1 capa (4,76 GiB). El post-entrenamiento reportado incluye RLVR (Reinforcement Learning with Verifiable Rewards) orientado a agentes SWE multi-turno, aunque los detalles concretos de número de tokens de entrenamiento, composición del dataset y fases de RLHF/DPO no están disponibles en la información proporcionada.

Las cuantizaciones QTIP 2-bit y AllPQ4_1 usan kernels propios del runtime Newt con LUTs personalizadas; los Q4_K_M, Q6_K y Q8_0 son k-quants estándar. La model card indica que las cabezas reparadas fijan nemochonk.context_length = 1048576, template Jinja nativo Mistral v15 y 0 stop-token leaks.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Razonamiento agéntico multi-turno orientado a SWE: la card reporta 100% de JSON válido en tool-calling en la evaluación SWE-20.
- Soporte de tool calling / function calling, con énfasis en evitar paradas tempranas y bucles en repositorios multi-fichero.
- Modos de esfuerzo de razonamiento (`reasoning_effort`): `low`, `high` y `max` (no `medium`) en el template Mistral v15.
- Decodificación especulativa mediante cabeza MTP compañera, con tasas de aceptación reportadas del 62%–82%.
- Generación de código en Python, Rust, Go y JavaScript (100% en esas lenguajes según la card sobre SWE-20).
- Resolución de problemas matemáticos (MATH-500 reportado en la card).
- Contexto de 1M tokens para repositorios y documentos extensos.
- Multilingüe: solo inglés (no se anuncian capacidades multilingües adicionales).

## Casos de uso

- Asistente de desarrollo en repositorios multi-fichero: con 1M de contexto y entrenamiento agéntico, el modelo puede mantener el estado de múltiples ficheros y editar código coherentemente a lo largo de una tarea larga.
- Automatización de revisiones de código en CI: con tool calling JSON válido (reportado 100%) y MTP para acelerar la decodificación, puede integrarse en pipelines para sugerencias y parches.
- Agentes de resolución de incidencias (issue-to-PR): el salto reportado de 35% a 90%–95% en Agent SWE-20 lo hace adecuado para pipelines que traducen una issue en un parche.
- Inferencia local en GPU consumer de 32 GB: la variante QTIP2-Healed-RLVR con offload de 4–10 capas MoE logra ~49–51 t/s en una R9700, habilitando despliegue on-premise sin servidor.
- Generación de código asistida con decodificación especulativa: la cabeza MTP con 62%–82% de aceptación reduce la latencia percibida en tareas interactivas de edición.
- Tareas de matemáticas y razonamiento simbólico: la variante MXFP4-RLVR reporta 90,0% en MATH-500 y 18/20 en problemas de nivel 5, útil como asistente de problemas matemáticos de nivel avanzado.
- Experimentación con cuantizaciones extremas (2-bit) en investigación: permite medir el impacto real de QTIP 2-bit y AllPQ4_1 sobre un MoE de 95B en benchmarks de código y matemáticas.

## Benchmarks y rendimiento

| Benchmark | Base MXFP4 | MXFP4-RLVR | QTIP2-Healed-RLVR |
|---|---|---|---|
| Agent SWE-20 | 35,0% | 95,0% (19/20) | 90,0% |
| MATH-500 | 86,0% | 90,0% (18/20 Level 5) | no disponible |
| LiveCodeBench v6 Hard | 15,0% | 30,0% | no disponible |
| HumanEval (effort=low) | 97,0% | 88,4% | 80,5% |
| HumanEval+ (effort=low) | 92,1% | 82,3% | 73,8% |
| Truncaciones LiveCodeBench v6 | 24 | 8 | no disponible |
| Truncaciones MATH-500 | no disponible | 0 | no disponible |

Datos tomados de la model card. El resto de benchmarks (MMLU, GSM8K, HumanEval en effort distintos) no están publicados en la información disponible.

## Requisitos de hardware

- QTIP2-Healed-RLVR (34,41 GiB): cabe en GPU de 48 GB+ completamente en VRAM; en GPU de 32 GB requiere offload de 4–10 capas MoE a RAM del sistema (49,4–50,7 t/s reportados en R9700).
- AllPQ4_1 (45,88 GiB): adecuado para GPU de 48 GB o superior.
- MXFP4 (54,04 GiB, 2 shards): recomendado para GPU de 64 GB o superior.
- Q4_K_M (54,96 GiB, 2 shards): 64–96 GB de VRAM/unified.
- Q6_K (72,84 GiB, 2 shards): 96–128 GB.
- Q8_0 (94,29 GiB, 3 shards): 128 GB unified o multi-GPU.
- Cabe en GPU consumer de 32 GB (R9700, RTX 5090) con offload selectivo de MoE.
- Throughput reportado: 49,36 t/s con offload de 4 capas MoE en 32 GB; 50,69 t/s con 10 capas + MTP (aceptación 82,2%); 91,5 t/s totalmente en GPU de 48 GB+.
- Opciones de despliegue: runtime Newt (obligatorio); llama.cpp estándar no soporta esta arquitectura ni las cuantizaciones QTIP 2-bit, AllPQ4_1 ni el drafter MTP hermano. No se mencionan Ollama, vLLM ni TGI como soportados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,19B totales / ~6,7B activos | 1M | 35,0% | Mistral 5 Ecosystem Open Weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview QTIP-GGUF (esta repo, MXFP4-RLVR) | 95,19B totales / ~6,7B activos | 1M | 95,0% | Mistral 5 Ecosystem Open Weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview QTIP-GGUF (QTIP2-Healed-RLVR) | 95,19B totales / ~6,7B activos | 1M | 90,0% | Mistral 5 Ecosystem Open Weight | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere el runtime Newt (jdziat/newt) en su última release; llama.cpp estándar no puede cargar esta arquitectura, las cuantizaciones QTIP 2-bit/AllPQ4_1 ni el drafter MTP.
- Trade-off en HumanEval a `effort=low`: la card reconoce caída de 97,0%/92,1% (base) a 88,4%/82,3% (MXFP4-RLVR) y 80,5%/73,8% (QTIP2-Healed) en puzzles Python de un solo turno; el autor indica que lo aborda en v2.
- El modelo solo anuncia inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no se reportan evaluaciones de calibración o tasa de alucinación en la información disponible.
- Sesgos: no se detallan análisis de sesgos en la model card.
- Offload incorrecto de pesos a GTT/PCIe degrada seriamente el throughput en GPU de 32 GB; la card recomienda forzar offload selectivo de 4–10 capas MoE.
- `reasoning_effort=medium` no está soportado por el template Mistral v15.
- Licencia Mistral 5 Ecosystem Open Weight: es necesario revisar los términos exactos en LICENSE.md del repositorio para uso comercial.
- El tamaño total del repo es de 665,4 GB, lo cual exige planificar el almacenamiento y descargar solo las variantes necesarias; todas las builds multi-parte están partidas en shards <45 GiB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Newt: https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
- Licencia (LICENSE.md en el repo): https://huggingface.co/jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF/blob/main/LICENSE.md
