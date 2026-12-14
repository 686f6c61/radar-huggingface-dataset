# akhilaaa3/inkling-2-mini-self-acting-context

## Resumen

Inkling-2-Mini Self-Acting Context es un adaptador LoRA publicado por el usuario akhilaaa3 (equipo liderado por @adola700) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE con 24 capas y atencion de ventana deslizante en proporcion 5:1 con ventana de 1024 tokens. El adaptador se ha entrenado para que el modelo gestione de forma proactiva su propio contexto de KV-cache mediante cuatro herramientas que preservan el prefijo (`collapse_tail`, `fork_subtask`, `pin_ledger`, `reopen_or_grep`), en lugar de depender de mecanismos de auto-compactacion de emergencia.

El entrenamiento se realizo con el framework White Circle Halo 1.3.0 en dos etapas secuenciales: un SFT calibrado por turnos de decision (78 pasos, `r=16`, `alpha=32`, perdida de evaluacion 0.5037, 89.2% de precision de tokens) y un GRPO offline con DAPO (178 pasos, `kl_beta=0.015`, KL final 0.0009). El adaptador raiz es la composicion exacta de rango (`max_abs_diff = 5.82e-11`) de ambas etapas, con `r=32` y `lora_alpha=64`, aplicada sobre las proyecciones de atencion de la torre de texto.

La relevancia del trabajo radica en que demuestra que un modelo pequeno puede aprender a gestionar su propia memoria de trabajo en tareas de agente de codigo y matematicas, reduciendo el pico de contexto y el tiempo por episodio sin sacrificar —de hecho, mejorando— la precision. Fue creado para la competicion White Circle Halo (pista `ft-inkling`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 24 capas y atencion de ventana deslizante 5:1 (ventana 1024) sobre el modelo base; adaptador LoRA sobre proyecciones de atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 36.864 tokens en el servidor vLLM de referencia; evaluado a 8K, 16K y 32K |
| Tipos de cuantizacion | checkpoint nativo NVFP4/MXFP8; el adaptador se fusiona en dicho checkpoint |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA); checkpoint fusionado NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 24 capas con atencion de ventana deslizante en proporcion 5:1 y ventana de 1024 tokens. El adaptador LoRA se aplica sobre las proyecciones de atencion de la torre de texto: `q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj`. El adaptador raiz (`r=32`, `lora_alpha=64`) es la suma de rangos matematicamente exacta de dos etapas: `stages/sft_v3_lora/` (`r=16`, `alpha=32`, 78 pasos, entrenamiento solo sobre el ultimo turno del asistente, perdida de evaluacion 0.5037, 89.2% de precision de tokens) y `stages/grpo_v1_lora/` (`r=16`, `alpha=32`, 178 pasos, GRPO offline con DAPO, `kl_beta=0.015`, KL final 0.0009).

La innovacion central es el "self-acting context": el modelo aprende a invocar cuatro herramientas que preservan el prefijo de la KV-cache para gestionar su propia memoria (`collapse_tail` para colapsar la cola, `fork_subtask` para bifurcar subtareas, `pin_ledger` para fijar un registro y `reopen_or_grep` para reabrir o buscar). El objetivo del entrenamiento es que el modelo actue de forma proactiva antes de que el contexto se sature, en lugar de esperar a la auto-compactacion de emergencia. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Gestion proactiva del contexto mediante cuatro herramientas que preservan el prefijo de la KV-cache.
- Razonamiento matematico: 78.7% en el conjunto de desarrollo de matematicas (AIME 2018-2023) y 86.7-89.3% en los tests bloqueados AIME 2025 y 2026.
- Generacion de codigo para agentes: 56.0% en el conjunto de desarrollo de codigo (25 repositorios SWE-smith a 32K) y 100% (30/30) en BigCodeBench-Hard.
- Razonamiento multi-paso y agentico: media de 5.9 turnos en BigCodeBench-Hard.
- Tool calling: el servidor de referencia activa `--enable-auto-tool-choice` con parser de herramientas `inkling`.
- Modo de razonamiento: el servidor de referencia activa `--reasoning-parser inkling`, lo que implica etiquetas think.
- Capacidades multilingues: no disponibles.
- Vision y audio: no disponibles.

## Casos de uso

- Agente de codigo en repositorios grandes: el modelo puede recorrer un repositorio de decenas de miles de tokens manteniendo el contexto bajo control mediante `collapse_tail` y `reopen_or_grep`, lo que reduce el pico de KV-cache hasta un 39% y acelera cada episodio entre un 34.5% y un 53.5%.
- Resolucion de problemas matematicos de competicion: con 78.7% en el conjunto de desarrollo y 86.7-89.3% en AIME 2025/2026, es adecuado para pipelines de evaluacion y generacion de soluciones paso a paso con verificacion.
- Atencion al cliente con conversaciones largas: la gestion proactiva del contexto permite mantener dialogos multi-turno sin que el historial sature la ventana, bifurcando subtareas (`fork_subtask`) cuando el usuario cambia de tema.
- Analisis de documentos cientificos (OOD): 50% de precision y F1 de 0.495 en QASPER sin entrenamiento especifico en documentos, lo que lo hace util para resumen y extraccion sobre papers.
- Automatizacion de tareas de ingenieria de software en CI/CD: integrado via API compatible con OpenAI en vLLM, puede ejecutarse como paso de evaluacion o generacion de parches con cache de prefijos activada.
- Investigacion sobre gestion de contexto en agentes: sirve como referencia reproducible para estudiar el efecto del GRPO offline sobre politicas de gestion de memoria en modelos pequenos.
- Despliegue en produccion con cuantizacion NVFP4: el checkpoint fusionado de aproximadamente 20 GB puede servirse con el backend Triton MoE y cache de prefijos para reducir latencia en cargas concurrentes.

## Benchmarks y rendimiento

Resultados publicados por el autor en hardware verificado (NVIDIA B200):

| Benchmark | Base + auto-compact | GRPO + auto (control) | GRPO + self-acting | Delta |
|---|---:|---:|---:|---:|
| Disjoint Dev Code (25 repos SWE-smith @ 32K) | 48.0% (98.6 s/ep, 20.6k pico) | 48.0% (70.0 s/ep, 17.9k pico) | 56.0% (45.8 s/ep, 12.5k pico) | +8.0 pts, -39% pico, -41% sin cache |
| Disjoint Dev Math (15 AIME 2018-2023 x 5 @ 8K) | 69.3 ± 6.0% (62.3 s/ep) | 70.7 ± 3.7% (61.6 s/ep) | 78.7 ± 5.6% (51.9 s/ep) | +9.4 pts vs base, +8.0 vs control |
| Pooled Disjoint Dev (n=100, bootstrap pareado 10k) | 64.0% | 65.0% (701.8 s) | 73.0% (549.5 s) | +9.0 pts (p=0.0038), -21.7% tiempo |
| Locked Test AIME 2025 (30 x 5 = 150 @ 8K) | no disponible | no disponible | 86.7 ± 3.3% (2.548 pico mediano) | test sin contaminacion |
| Locked Test AIME 2026 (30 x 5 = 150 @ 8K) | no disponible | no disponible | 89.3 ± 3.7% (2.627 pico mediano) | combinado AIME 25/26: 88.0 ± 1.4% |
| Locked Test BigCodeBench-Hard (30 @ 16K) | no disponible | no disponible | 100.0% (30/30, 5.9 turnos) | test sin contaminacion |
| Locked Test OOD QASPER Papers (24 @ 8K) | no disponible | no disponible | 50.0% (F1 0.495, 6.8 s/ep) | transferencia OOD |
| Locked Test SWE-bench_Verified (4 Py3.14 @ 32K) | no disponible | no disponible | 25.0% (1/4), 93.2% KV hit | test sin contaminacion |

## Requisitos de hardware

- VRAM estimada: el checkpoint nativo fusionado ocupa aproximadamente 20 GB en NVFP4/MXFP8; el adaptador LoRA por si solo ocupa 0.1 GB.
- GPU recomendadas: NVIDIA B200 para las mediciones publicadas; el checkpoint NVFP4 requiere GPU con soporte para ese formato (Blackwell o posterior).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; el formato NVFP4 y el backend Triton MoE limitan el despliegue a hardware mas reciente.
- Despliegue: vLLM con la imagen de White Circle Halo, `--quantization inkling2`, `--moe-backend triton`, `--max-model-len 36864`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser inkling` y `--reasoning-parser inkling`. La fusion del adaptador se realiza en CPU en unos 35 segundos con `merge_peft_adapters.py --streaming`.
- Latencia y throughput: medidos en B200 a nivel de episodio (45.8 s/ep en codigo, 51.9 s/ep en matematicas); no se publican cifras de throughput de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini Self-Acting Context | no disponible (base MoE 24 capas) | hasta 36.864 en servidor | 56.0% dev code, 78.7% dev math, 88.0% AIME 25/26 | other |
| Inkling-2-Mini (base + auto-compact) | no disponible | no disponible | 48.0% dev code, 69.3% dev math | no disponible |
| GRPO v1 + auto (control del mismo autor) | no disponible | no disponible | 48.0% dev code, 70.7% dev math | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no documenta sesgos conocidos; al ser un adaptador sobre un modelo base de terceros, hereda los sesgos de dicho modelo.
- Riesgo de alucinacion inherente a los modelos generativos; los benchmarks de codigo y matematicas no garantizan correccion en dominios abiertos.
- SWE-bench_Verified solo alcanza 25% (1/4) en el test bloqueado, lo que indica margen de mejora en tareas reales de ingenieria de software.
- El rendimiento en QASPER (50%) sugiere transferencia limitada a dominios fuera de distribucion.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Licencia "other": es necesario revisar los terminos exactos antes de uso comercial; ademas, el modelo base tiene su propia licencia que puede imponer restricciones adicionales.
- El despliegue de referencia depende del formato NVFP4 y del backend Triton MoE, lo que limita la portabilidad a hardware no Blackwell.
- El adaptador se publica con 0 descargas y 0 likes; no hay validacion independiente de los resultados.
- La fecha de creacion del repositorio (2026-12-14) y los tests AIME 2026 indican que el material puede requerir verificacion adicional por parte del lector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilaaa3/inkling-2-mini-self-acting-context
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Space interactivo: https://huggingface.co/spaces/akhilaaa3/self-acting-context-inkling
- Datasets de entrenamiento y evaluacion: https://huggingface.co/datasets/akhilaaa3/self-acting-context-inkling-data
- Codigo: https://github.com/adola700/halo/tree/ft-inkling-self-acting
