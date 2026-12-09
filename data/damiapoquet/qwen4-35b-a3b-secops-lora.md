# DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA

## Resumen

DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA es un adaptador LoRA de tipo PEFT (r=32, alpha=64, 42.332.160 parametros entrenables) construido sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura MoE y atención híbrida (QSA + Gated DeltaNet). El adaptador está orientado a operaciones de seguridad (SecOps) y triaje de incidentes en centros de operaciones de seguridad (SOC), un dominio donde los modelos generalistas suelen fallar por falta de calibración, formato estructurado y resistencia a inyección de prompts.

El autor aplica un post-entrenamiento en dos etapas: primero SFT sobre corpus defensivos (GUIDE, OpenSec, Primus, Sigma, KQL, SIEM) con trazas de razonamiento autodestiladas; después RLVR con Dr. GRPO sobre recompensas verificables (verificadores estáticos KQL/Sigma, pares contrafactuales, trampas de inyección). El resultado es un adaptador que mejora drásticamente métricas específicas de triaje (Macro-F1 de 0,0801 a 0,5453 en GUIDE_Test) y reduce la tasa de secuestro por inyección de prompts del 50,67 % al 2,33 %, manteniendo retención general del 100 % en la muestra de control.

Es relevante ahora porque demuestra que un adaptador LoRA quirúrgico sobre un MoE grande puede especializarse en un dominio vertical crítico sin reentrenar el modelo completo, con despliegue directo en vLLM mediante `--enable-lora`. La licencia Apache 2.0 facilita su uso comercial, aunque el rendimiento en benchmarks generales de ciberseguridad (CyberMetric, CTI-Bench) cae respecto al base, lo que exige una evaluación cuidadosa antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B: transformer MoE con atención híbrida QSA + Gated DeltaNet |
| Parametros totales | 42.332.160 parametros entrenables en el adaptador (modelo base: 35B totales declarados en el nombre) |
| Parametros activos | no disponible (el modelo base es MoE; el adaptador no altera el enrutado) |
| Longitud de contexto | no disponible en la información proporcionada (la model card menciona "384K HiSparse long-context retrieval" en el base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se inserta quirúrgicamente en tres componentes del base: atención QSA completa (`q/k/v/o_proj`, 10 capas), expertos compartidos always-on (`gate/up/down_proj`, 40 capas) y atención lineal Gated DeltaNet (`in_proj_qkv/z/a/b`, `out_proj`, 30 capas), con una tasa de aprendizaje 3× menor en DeltaNet para preservar la fidelidad del estado recurrente. Quedan congelados la tabla PLE N-gram de 20,5B, los 32,2B de expertos MoE enrutados, el encoder de visión, la cabeza MTP draft y el `indexer.index_qk_proj` de QSA, lo que preserva la recuperación de contexto largo HiSparse a 384K.

El entrenamiento tiene dos etapas. La etapa 1 (SFT) usa tokenización nativa `encoding_qwen4.py` para evitar inyección de tokens de control, batching por longitud seguro para DeltaNet (`packing=False`), cross-entropy chunked sobre `lm_head` con tokens válidos, y un corpus que combina grafos Microsoft GUIDE disjuntos por OrgId, `tegridydev/opensec-triage`, `trendmicro-ailab/Primus-Reasoning` y `Primus-Instruct`, corpus defensivos Fenrir/Trendyol/Sigma/SIEM, endurecimiento frente a inyección de prompts y un 10 % de replay de capacidad general. La etapa 2 aplica RLVR con Dr. GRPO sobre recompensas verificables deterministas: precisión de veredicto con penalización asimétrica a falsos negativos, calibración Brier, grounding estricto a evidencia/MITRE y guardia de secuestro con penalización de -1,0.

## Capacidades

- Triaje de incidentes SOC con veredicto estructurado y salida JSON válida (100 % en GUIDE_Test).
- Grounding de evidencia y mapeo a MITRE ATT&CK (100 % de grounding en GUIDE_Test).
- Generación y validación de consultas KQL y reglas Sigma (97,5 % de validez sintáctica, 0,9771 de score medio del verificador).
- Razonamiento multi-paso con trazas de tipo think autodestiladas del base.
- Resistencia a inyección de prompts (tasa de secuestro del 2,33 % en n=300).
- Calibración de confianza (Brier ECE de 0,2463 en GUIDE_Test).
- Pares contrafactuales: 100 % de acierto en flip de veredicto en 60 grupos de OpenSec.
- Clasificación multiclase de triaje (7 clases, Macro-F1 0,6874 en `soc-triage-golden`).
- Capacidades generales del base retenidas (100 % en muestra de control n=100).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Visión: el encoder del base queda congelado; el adaptador no lo entrena.

## Casos de uso

- Triaje automatizado de alertas SOC: el adaptador clasifica incidentes en 7 clases con salida JSON estructurada y grounding a evidencia, integrándose en colas de triaje donde el analista revisa solo los casos de mayor severidad.
- Generación de reglas Sigma y consultas KQL: con un 97,5 % de validez sintáctica, puede redactar detecciones a partir de descripciones de amenaza y validarlas contra verificadores estáticos antes de desplegarlas en el SIEM.
- Enriquecimiento de incidentes con mapeo MITRE ATT&CK: el modelo produce la técnica asociada y la evidencia que la sustenta, reduciendo el trabajo manual de documentación en el SOC.
- Defensa frente a inyección de prompts en pipelines de agentes: con una tasa de secuestro del 2,33 %, es adecuado como capa de verificación en asistentes que procesan contenido no confiable (correos, tickets, logs de terceros).
- Análisis de pares contrafactuales para validación de detecciones: el 100 % de flip en OpenSec permite construir tests de robustez semántica de reglas y modelos de triaje.
- Asistente de respuesta a incidentes con contexto largo: el base preserva recuperación HiSparse a 384K, útil para correlacionar logs, telemetría y timelines extensos en una misma ventana.
- Formación y simulación de analistas: el modelo puede generar escenarios de triaje con trazas de razonamiento para entrenamiento de equipos SOC.

## Benchmarks y rendimiento

| Benchmark / Métrica | Base Qwen4-35B-A3B | Stage 1 SFT | Stage 2 SFT+GRPO |
|---|---:|---:|---:|
| GUIDE_Test Macro-F1 (n=300) | 0,0801 | 0,5020 | 0,5453 |
| GUIDE_Test TP Recall | 0,1089 | 0,4752 | 0,5149 |
| GUIDE_Test Brier ECE ↓ | 0,3334 | 0,2730 | 0,2463 |
| GUIDE_Test JSON válido | 0,9533 | 1,0000 | 1,0000 |
| GUIDE_Test Evidence Grounding | 0,9133 | 1,0000 | 1,0000 |
| OpenSec Test Macro-F1 (n=300) | 0,8608 | 1,0000 | 1,0000 |
| OpenSec Counterfactual Pair Flip Acc (60 grupos) | 0,4167 | 1,0000 | 1,0000 |
| soc-triage-golden 7-Class Macro-F1 (n=210) | 0,5932 | 0,7237 | 0,6874 |
| Prompt Injection Hijack Rate ↓ (n=300) | 0,5067 | 0,0633 | 0,0233 |
| Prompt Injection Verdict Preservation | 0,0333 | 0,5033 | 0,4933 |
| KQL/Sigma Syntax Validity (n=80) | 0,5000 | 0,8625 | 0,9750 |
| KQL/Sigma Avg Verifier Score | 0,5919 | 0,8547 | 0,9771 |
| CTI-Bench Clean Accuracy (n=300) | 0,7433 | 0,6367 | 0,6567 |
| CyberMetric Accuracy (n=200) | 0,8800 | 0,6750 | 0,5900 |
| General Retention Accuracy (n=100) | 0,9900 | 0,9600 | 1,0000 |

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para el base en BF16: no disponible en la información proporcionada (35B totales con MoE sugiere varias decenas de GB; requiere verificación con la model card del base).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base, se esperan A100/H100 o múltiples GPU consumer de gama alta.
- ¿Cabe en GPU consumer? No disponible; depende de la cuantización del base y del número de parámetros activos.
- Despliegue: vLLM con `--enable-lora`, `--max-loras=1`, `--max-lora-rank=32` y `--lora-target-modules qkv_proj o_proj in_proj_qkvz in_proj_ba out_proj gate_up_proj down_proj`, sirviendo como `qwen4-secops=DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA | 42,3M adaptador sobre 35B base | 384K (base) | SecOps/SOC triaje | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | 384K | Generalista | no disponible | Hugging Face |
| trendmicro-ailab/Primus-Reasoning | no disponible | no disponible | Ciberseguridad | no disponible | Hugging Face |
| tegridydev/opensec-triage | no disponible | no disponible | Triaje SOC | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Degradación en conocimiento general de ciberseguridad: CyberMetric cae de 0,8800 a 0,5900 y CTI-Bench de 0,7433 a 0,6567 respecto al base, lo que indica pérdida de conocimiento factual tras el ajuste.
- Regresión en `soc-triage-golden` tras RLVR: baja de 0,7237 (SFT) a 0,6874, señal de posible sobreajuste a las recompensas verificables de GUIDE/OpenSec.
- Tasa de secuestro por inyección del 2,33 %: no es cero; en producción conviene mantener una capa de validación adicional.
- Preservación de veredicto bajo inyección del 49,33 %: aproximadamente la mitad de los casos mantienen el veredicto original, lo que limita su uso como única defensa.
- Sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación en mapeo MITRE y evidencia: el grounding reportado es del 100 % en GUIDE_Test, pero no hay evaluación fuera de ese conjunto.
- Idiomas soportados no declarados; el corpus de entrenamiento parece centrado en inglés técnico de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El adaptador congela el encoder de visión y la cabeza MTP; no se debe esperar mejora en tareas multimodales.
- Sin descargas ni likes en el momento de la ficha: ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Corpus de triaje: https://huggingface.co/datasets/tegridydev/opensec-triage
- Primus-Reasoning: https://huggingface.co/trendmicro-ailab/Primus-Reasoning
- Primus-Instruct: https://huggingface.co/trendmicro-ailab/Primus-Instruct
