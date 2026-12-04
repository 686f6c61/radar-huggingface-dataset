# Dyluhn/ergo-exl3-project

## Resumen

Ergo-exl3-project (checkpoint `choiceB156`) es un proyecto experimental de cuantización desarrollado por el usuario Dyluhn sobre el modelo Amazon Ergo 1.1T (`Amazon-FMR/Ergo-mxfp8`), un transformer MoE de aproximadamente 1,1 billones de parámetros totales y unos 55B activos, con 64 capas y 256 expertos enrutados por capa. El objetivo del proyecto es comprimir el modelo aproximadamente 7,5 veces, hasta 145,10 GiB, mediante una cuantización EXL3-V3 de tipo GF2 puro, de modo que pueda servirse en hardware de consumo y estación de trabajo (2 GPU Radeon AI PRO R9700 de 64 GiB en total más 128 GiB de DDR5) sin lecturas de NVMe en estado estacionario, usando el runtime radiance sobre AMD RDNA4 (gfx1201).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión agresiva con poda de expertos (REAP) orientada a servir un modelo de escala trillonaria en hardware no empresarial; por otro, es un ejemplo transparente de publicación de un checkpoint con defectos de calidad conocidos y auditados. El autor declara explícitamente que este checkpoint falló su propio umbral de calidad (Layer-16 Gate 1), presenta caídas ocasionales de tokens de sintaxis en Python/código y degrada gravemente el rendimiento en idiomas distintos del inglés.

Se trata, por tanto, de un artefacto de investigación y diagnóstico, no de un modelo listo para producción. La model card incluye informes de evaluación (`final_eval.json`, `gate1_report.json`) y una auditoría de causa raíz que detalla los fallos, lo que lo convierte en material útil para estudiar los límites de la cuantización extrema en arquitecturas MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados por capa, ~55B activos) |
| Parametros totales | ~1,1 billones (1.1T) |
| Parametros activos | ~55B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-V3 GF2 puro (codebook `cb_gf2.bin`), con asignaciones K variables por banda de capas (K=4.0 backbone, K entre 1.125 y 4.0 en expertos, K=4.5 en `output.weight`, K=2.5 en `tok_embeddings`) |
| Idiomas soportados | Inglés (calibración exclusivamente en inglés; el multilingüe degrada severamente) |
| Licencia | amazon-ergo-open-weight-license (`other`) |
| Formato de pesos | Contenedor `.rad` (RAD2) y `.safetensors` (254 shards EXL3-V3 GF2) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 64 capas, 256 expertos enrutados por capa y aproximadamente 55B parámetros activos sobre un total de ~1,1T. El proyecto de cuantización aplica un codebook EXL3-V3 GF2 puro con absorción causal completa de `down_proj` (4096), un prior de poda de neuronas multidominio CAPE con `alpha=0.5` antes de la rotación, asimetría `K_down = K_up + 0.25`, un router `gate` Split-Half Qronos con curación de `router_bias` y un pulido empírico-bayesiano Split-Half de `expert_output_norm`.

El proceso de compresión incluye poda de expertos REAP orientada al dominio objetivo: se eliminan los 32 expertos no-SE de menor saliencia por capa MoE (de 256 a 224 expertos conservados por capa), exportados en orden `[SE | Hot | Std]` con paridad EP2. La calibración usó 512 documentos estratificados centrados en inglés (524.288 tokens, dos mitades emparejadas de 256 documentos: code 144, tools 72, math 60, web 52, reasoning 48, qa 40, chat 40, science 24, agentic 20, long-agentic 12), con cero documentos multilingües. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en inglés con arquitectura MoE de gran escala (1,1T totales, ~55B activos).
- Razonamiento y matemáticas: la mezcla de calibración incluye dominios de math y reasoning, aunque no hay evaluación específica publicada.
- Generación de código: el dominio `code` es el mayoritario en la calibración, pero el checkpoint presenta caídas ocasionales de tokens de sintaxis en Python/código, confirmadas también en PyTorch exacto.
- Tool calling y agentes: la calibración incluye dominios `tools`, `agentic` y `long-agentic`, lo que sugiere soporte previsto para flujos multi-paso y uso de herramientas, sin benchmarks publicados que lo confirmen.
- Capacidades multilingües: muy limitadas; el autor reporta degradación severa en no inglés (KL = 2,91, PPL = 83,6) por la poda de 32 expertos por capa sobre una mezcla de calibración solo en inglés.
- Capacidad especial: modo de pensamiento (thinking) no confirmado en la información disponible; el modelo se distribuye con plantilla de chat Jinja propia.

## Casos de uso

- Investigación en cuantización extrema: servir el checkpoint en 2× Radeon AI PRO R9700 (64 GiB VRAM) más 128 GiB DDR5 permite estudiar el comportamiento de un MoE de 1,1T con ~7,5× de compresión y sin lecturas de NVMe en estado estacionario, a ~5,0–5,3 tok/s de decodificación.
- Auditoría de fallos de cuantización: los informes `final_eval.json` y `gate1_report.json` y la auditoría de causa raíz permiten reproducir el fallo del umbral Layer-16 Gate 1 y analizar la caída de tokens de sintaxis en código.
- Evaluación de poda REAP en MoE: comparar la eliminación de 32 expertos por capa (256 a 224) frente al profesor sin podar ayuda a medir el coste de calidad de la poda orientada al dominio.
- Generación de texto en inglés de baja latencia en hardware AMD RDNA4: el contenedor `.rad` pre-tileado y la configuración asimétrica TP2/EP2 están pensados para despliegue directo con radiance.
- Estudio de colocación elástica VRAM/RAM: el perfil `expert_profile.json` (`radiance-expert-stats/1`) permite experimentar con la colocación de expertos entre VRAM, RAM y fichero según la tasa de aciertos de decodificación.
- Reproducción de pipelines de conversión: la receta `rad-convert` de importación sin recuantización sirve para validar flujos de conversión de safetensors a contenedor RAD2.
- No recomendado para atención al cliente, producción de código ni aplicaciones multilingües, dado el estado de diagnóstico del checkpoint.

## Benchmarks y rendimiento

Evaluación sobre 32 documentos estrictamente reservados (32.768 tokens) de `public.jsonl` frente al profesor sin podar `Amazon-FMR/Ergo-mxfp8`. Nota: la evaluación usó `tok_embeddings` BF16 sin cuantizar; la cuantización a K=2.5 se aplicó después.

| Metrica | Resultado |
|---|---|
| KL media (cabeza K=4.5, embeddings BF16) | 0,6296 (0,6293 con cabeza BF16) |
| KL mediana | 0,3013 |
| KL P95 | 2,4646 |
| Acuerdo Top-1 | 77,23% (77,24% con cabeza BF16) |
| PPL profesor MXFP8 -> choiceB156 | 3,607 -> 6,307 |
| Subconjunto ex-multilingüe (29/32 docs) | KL media 0,3934, Top-1 80,87% |
| KL no inglés | 2,91 |
| PPL no inglés | 83,6 |
| Throughput de decodificación | ~5,0–5,3 tok/s en 2× Radeon AI PRO R9700 |
| Tamaño comprimido | 145,10 GiB (contenedor `.rad`) / 144,89 GiB (safetensors) |

## Requisitos de hardware

- VRAM estimada: 64 GiB en 2 GPU (32 GB por Radeon AI PRO R9700) más 128 GiB de DDR5; el checkpoint de 145,10 GiB cabe al 100% con cero lecturas de NVMe en estado estacionario.
- GPU recomendadas: 2× AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`); el proyecto está orientado a ROCm y al runtime radiance.
- GPU de consumo: no cabe en una sola GPU de consumo; requiere el tándem multi-GPU más DDR5 descrito.
- Opciones de despliegue: runtime radiance con el contenedor `.rad` y configuración asimétrica TP2/EP2; receta `rad-convert` para importación sin recuantización desde safetensors.
- Latencia y throughput: ~5,0–5,3 tok/s de decodificación en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dyluhn/ergo-exl3-project (choiceB156) | ~1,1T totales, ~55B activos | no disponible | amazon-ergo-open-weight-license | Hugging Face (0 descargas) | Cuantización GF2 experimental, 145,10 GiB, fallos de calidad auditados |
| Amazon-FMR/Ergo-mxfp8 (profesor) | ~1,1T totales, ~55B activos | no disponible | amazon-ergo-open-weight-license | Hugging Face | Modelo base sin podar ni cuantizar; PPL 3,607 en el conjunto reservado |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint de investigación y diagnóstico: el autor declara que falló su propio umbral Layer-16 Gate 1; no debe desplegarse en producción.
- Caídas ocasionales de tokens de sintaxis en Python/código durante la generación en vivo, confirmadas también en PyTorch exacto, lo que descarta bugs del runtime o de la plantilla.
- Degradación severa en idiomas distintos del inglés (KL = 2,91, PPL = 83,6) por la poda de 32 expertos por capa sobre una mezcla de calibración solo en inglés.
- La evaluación de `final_eval.json` se hizo con `tok_embeddings` BF16 sin cuantizar; la cuantización posterior a K=2.5 presenta `relL2 = 0,1815–0,1901` y no fue evaluada, por lo que el impacto real es incierto.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos; la calibración centrada en inglés y en dominios técnicos puede sesgar la distribución.
- Licencia `amazon-ergo-open-weight-license` (categoría `other`): es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que las restricciones no están detalladas en la información disponible.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en ventanas largas.
- Hardware muy específico (ROCm, RDNA4, `gfx1201`, runtime radiance); no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Dyluhn/ergo-exl3-project
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Runtime radiance: https://codeberg.org/StillDeadcode/radiance
