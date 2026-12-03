# Emansec/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF

## Resumen
Inkling-2-Mini-Unbound-Fast-AntiOverthink es una cuantización GGUF publicada por el usuario Emansec sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con núcleo "loopeado" de 26.070.390.272 parámetros (26,4B) y 128 expertos con 8 activos por token. El autor lo presenta como un ensamblaje de post-entrenamiento sobre varias ramas (Lucebox-Fast, Unbound v2.1, Pi-adapted) que combina razonamiento conciso, abliteración (eliminación del rechazo), control del "overthinking" y ajuste agéntico con RPO on-policy sobre el dataset procedural-pile.

La relevancia del artefacto es doble: por un lado demuestra un pipeline de post-entrenamiento (abliteración + LoRA + model soup + cuantización NVFP4/Q8_0) sobre un MoE de 26B; por otro, el autor reporta que su variante `PROC_075` de 16,34 GiB supera en sus propias pruebas al Q8_0 oficial de 25,91 GiB de harness-hub en matemáticas de competición, razonamiento procedural y eficiencia agéntica. Conviene tratar esas cifras con cautela: son benchmarks autoinformados por el autor, sin replicación independiente.

El modelo se distribuye en formato GGUF para llama.cpp, LM Studio y Ollama, con licencia Apache 2.0 y soporte declarado de inglés y portugués. El repositorio ocupa 143,7 GB e incluye varios ficheros activos, un drafter especulativo y un master FP32 de los tensores de control.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo loopeado (`inkling2_loop`, 3 pasadas); 128 expertos, 8 activos |
| Parámetros totales | 26.070.390.272 (26,4B) |
| Parámetros activos | 8 de 128 expertos por token (número absoluto de parámetros activos: no disponible) |
| Longitud de contexto | 262.144 tokens (según la configuración de evaluación `ctx=262144` reportada por el autor) |
| Tipos de cuantización | NVFP4 (MoE) + Q8_0 (denso); IQ4_NL (MoE) + Q8_0 (denso); master FP32 de control |
| Idiomas soportados | Inglés (en), portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también `mtp.safetensors` para el drafter y `ctrl_master_fp32_proc_075.safetensors`) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con un núcleo recurrente ("looped") que aplica tres pasadas (`inkling2_loop`) sobre el bloque central, con 128 expertos y 8 activos por token. Sobre esa base, el autor encadena varias etapas: la rama Lucebox-Fast (razonamiento conciso), la abliteración Unbound v2.1 (eliminación del comportamiento de rechazo), un ajuste anti-overthinking identificado como `g50_b26`, un trasplante de control "Inkblot", un LoRA agéntico Pi con `alpha=0.75` y dos rondas de Recursive Self-Improvement (RSI1 + RSI2).

La etapa final, `PROC_075`, se entrena on-policy con RPO sobre `reasoning-core/procedural-pile` (nivel ≥ 3: ejecución de código dura, seguimiento de estado, parsing, planificación y lógica), con anclas disjuntas de UI/Python/JS. Durante ese entrenamiento se congelan los 18 routers MoE (`--freeze-routers`) y se ajustan 183 tensores TRUE-FP32 del plano de control más 72 matrices LoRA `r=32` en las capas L6..23 (`q/v/o/rel`). El resultado se fusiona en un Model Soup de redondeo estocástico FP32 → Q8_0 al 75 %. El autor indica que probó cinco recetas de merge de atención sobre `PROC_075` y que todas degradaron la calibración on-policy, por lo que mantiene la versión limpia.

## Capacidades
- Generación de texto conversacional multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento matemático de competición (el autor reporta 31/32 en DeepScaleR-32 con `effort=high` y `T=0`).
- Razonamiento procedural: ejecución de código, seguimiento de estado, parsing, planificación y lógica.
- Generación de código en Python y JavaScript, incluyendo tareas de sistemas (MVCC, máquina virtual de bytecode, Raft).
- Uso de terminal y herramientas en sandbox (el autor reporta 10/10 en Terminal-10 con 31 llamadas).
- Generación de HTML/JS visual verificada con Playwright (3/3 al primer intento, 0 errores JS según el autor).
- Comportamiento "sin rechazo" (abliterado) con compuerta de canarios 5/5 y 3/3 reportada.
- Modo anti-overthinking: el autor reporta 0 bucles en Procedural-Test60 y menor consumo de tokens de pensamiento.
- Soporte de decodificación especulativa mediante el drafter `mtp.safetensors` (DSpark).
- Idiomas: inglés y portugués.

## Casos de uso
- Razonamiento matemático asistido: el modelo puede resolver problemas de competición con cadena de pensamiento controlada (`effort=high`), útil en herramientas de tutoría o verificación de soluciones; el autor reporta 96,9 % en DeepScaleR-32.
- Generación de código en producción: con soporte de tool calling y ejecución en sandbox, encaja en pipelines de CI/CD para generar parches, tests o scripts de automatización; el autor reporta 9/12 en Holdout12-Code.
- Agentes autónomos de terminal: la variante está optimizada para reducir llamadas a herramientas (-16 %) y tokens (-38 %) según el autor, lo que abarata tareas de tipo Terminal-10 en entornos controlados.
- Tareas de sistemas y code review: su desempeño en HardCode-3 (MVCC, VM de bytecode, Raft) sugiere uso en generación de código de infraestructura y revisión de implementaciones concurrentes.
- Generación de interfaces web: produce HTML/JS visual verificado con Playwright (3/3 al primer intento según el autor), aplicable a prototipado rápido de dashboards o demos.
- Razonamiento procedural sobre datos estructurados: con `procedural-pile` como dataset de ajuste, es adecuado para parsing, planificación y lógica sobre flujos con estado.
- Despliegue local en GPU de consumo: al ocupar 16,34 GiB en NVFP4/Q8_0, cabe en GPUs de 24 GB o más y permite prototipado sin infraestructura de datacenter.
- Evaluación de seguridad y red-teaming: al estar abliterado, sirve para estudiar comportamientos sin rechazo en entornos de investigación controlados.

## Benchmarks y rendimiento
Los datos siguientes son autoinformados por el autor en la model card, evaluados en una RTX PRO 6000 Blackwell de 96 GB con el motor `maya-ik2`, `ctx=262144`, `effort=high` y `MAYA_CORTHEON=rescue`. No hay replicación independiente.

| Benchmark / Métrica | PROC_075 (16,34 GiB) | RSI2-Soup-Pi75 (16,34 GiB) | harness-hub pi-adapted Q8_0 (25,91 GiB) |
|---|---:|---:|---:|
| Throughput de decodificación | 310-331 tok/s | 295-327 tok/s | 215-265 tok/s |
| DeepScaleR-32 (8K, high, T=0) | 31/32 (96,9 %) | 30/32 (93,8 %) | 28/32 (87,5 %) |
| Procedural-Test60 (no visto) | 42/60 (70,0 %) | 41/60 (68,3 %) | 36/60 (60,0 %) |
| Holdout12-Code (9 Py + 3 JS) | 9/12 (64,3 s) | 8/12 | 10/12 (208,7 s) |
| HardCode-3 (MVCC, VM, Raft) | 2/3 (79,7 s) | 2/3 | 2/3 (338,4 s) |
| Terminal-10 Sandbox (high) | 10/10, 31 llamadas, 5,5K tok | 10/10, 31 llamadas | 10/10, 37 llamadas, 8,9K tok |
| 3 HTML visuales (128K, Playwright) | 0 err JS, 81,5 s, 3,1K tok | 0 err JS, 76,0 s | 0 err JS, 316,6 s, 39,7K tok |
| Suite completa 7 puertas | ~17,0 min | ~18,5 min | 47,3 min |

## Requisitos de hardware
- VRAM estimada: ~28 GB para el fichero de 16,34 GiB (NVFP4/Q8_0), según el propio autor; ~38,5 GB para el Q8_0 oficial de 25,91 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (hardware de las pruebas), A100 40/80 GB, H100, y GPUs de consumo de 24 GB o más (RTX 3090, 4090) para el fichero de 16,34 GiB con margen ajustado.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más, siempre que se use el fichero NVFP4/IQ4_NL; el Q8_0 de 25,91 GiB no cabe en 24 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (para el IQ4_NL), y el motor propietario `maya-ik2` / `luce_server` del autor para el fichero NVFP4 con decodificación especulativa vía `mtp.safetensors`.
- Latencia y throughput: 310-331 tok/s de decodificación en RTX PRO 6000 Blackwell según el autor; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Unbound-Fast-AntiOverthink (PROC_075) | 26,4B (MoE, 8 activos) | 262.144 | Apache 2.0 | GGUF (NVFP4/Q8_0, IQ4_NL) | Abliterado, anti-overthinking, RPO procedural |
| harness-hub/Inkling-2-Mini-pi-adapted | 26,4B | 262.144 (según pruebas) | no disponible | GGUF Q8_0 (25,91 GiB) | Base oficial pi-adapted; referencia del autor |
| Lucebox/Inkling-2-Mini-Fast-GGUF | 26,4B | no disponible | no disponible | GGUF | Rama "Fast" de razonamiento conciso |
| nokeepai/Inkling-2-Mini-Unbound | 26,4B | no disponible | no disponible | no disponible | Rama abliterada Unbound v2.1 |
| migtissera/Tess-4.5-26B-A3B | 26B (A3B) | no disponible | no disponible | no disponible | Usado por el autor en ablaciones de merge |

## Limitaciones y advertencias
- Todos los benchmarks son autoinformados por el autor, sin replicación independiente ni evaluación por terceros; tómense como indicativos.
- Modelo abliterado ("uncensored"): elimina el comportamiento de rechazo, lo que puede producir contenido dañino, sesgado o inseguro sin filtros; no apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente a modelos de 26B, especialmente en dominios fuera de matemáticas, código y razonamiento procedural.
- Soporte multilingüe limitado a inglés y portugués; el rendimiento en castellano no está documentado.
- El fichero NVFP4 depende del motor propietario `maya-ik2` / `luce_server` del autor para aprovechar la decodificación especulativa; en llama.cpp/LM Studio/Ollama se usa el IQ4_NL.
- El autor reporta que los merges externos de atención degradan la calibración on-policy, lo que sugiere fragilidad del ajuste ante post-entrenamientos adicionales.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de ajuste (`procedural-pile`, anclas UI/Python/JS) no está detallada y conviene auditar antes de uso en producción.
- No hay información sobre sesgos específicos ni sobre evaluación de seguridad más allá de la compuerta de canarios del autor.

## Enlaces
- Hugging Face: https://huggingface.co/Emansec/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Informe técnico en portugués: `RELATORIO_TECNICO_PT.md` en el repositorio
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Rama Fast: https://huggingface.co/Lucebox/Inkling-2-Mini-Fast-GGUF
- Rama Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Rama Pi-adapted: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- GGUF oficial pi-adapted: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Dataset: https://huggingface.co/datasets/reasoning-core/procedural-pile
- Modelo de comparación: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
