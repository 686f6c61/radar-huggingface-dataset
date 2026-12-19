# CentritudeAI/qwen4-35b-a3b-Cyber-titanium

## Resumen

`qwen4-35b-a3b-Cyber-titanium` es un adaptador LoRA (checkpoint-80) publicado por CentritudeAI sobre el modelo base `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, una versión cuantizada en 4 bits NF4 de la arquitectura Qwen4-35B-A3B. El adaptador está especializado en ingeniería de seguridad defensiva y ofensiva autorizada: análisis de CVE con generación de scripts de detección no destructivos, programación segura y parcheo de vulnerabilidades, y calibración de rechazos en razonamiento de seguridad.

El entrenamiento se realizó mediante QLoRA con Unsloth y `trl` (`SFTTrainer` con `train_on_responses_only`) sobre una única NVIDIA RTX 4090 de 24 GB de VRAM, con rango LoRA `r=8`, `lora_alpha=16` y una mezcla de 6.000 filas procedente de seis datasets de seguridad (CIRCL, CVEfixes/BigVul, PrimeVul, OffsecCyber-Thinking y XSTest-v2). El adaptador congela los routers MoE y los pesos `shared_expert` para preservar el razonamiento algorítmico general del modelo base.

Su relevancia radica en que demuestra que es posible especializar un modelo MoE de 35B en seguridad con un adaptador de rango muy bajo entrenado en una GPU de consumo, y publica métricas de evaluación sobre conjuntos disjuntos (SecCodePLT, PrimeVul, CVE Holdout, LiveCodeBench, BFCL y XSTest). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención y Gated DeltaNet (arquitectura Qwen4-35B-A3B); adaptador LoRA sobre el modelo base |
| Parametros totales | 35B (según la denominación del modelo base `Qwen4-35B-A3B`); no disponible el desglose exacto |
| Parametros activos | 3B (según la denominación `A3B` del modelo base) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (`max_seq_length=2048`); no disponible la longitud nativa del modelo base |
| Tipos de cuantizacion | Base en 4-bit NF4 con doble cuantización y cómputo en `bfloat16`; adaptador LoRA en safetensors (rango `r=8`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Adaptador PEFT en safetensors (`adapter_model.safetensors`) más ficheros de tokenizer; librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, un modelo MoE de 35B parámetros totales y 3B activos, con capas de atención y Gated DeltaNet. El fine-tuning emplea QLoRA (4-bit NF4, doble cuantización, cómputo en `bfloat16`) con configuración `r=8`, `lora_alpha=16`, `lora_dropout=0.05` y `bias="none"`. Los módulos objetivo son únicamente atención y Gated DeltaNet: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. Los routers MoE y los pesos `shared_expert` permanecen congelados para conservar el razonamiento algorítmico general del modelo base, que utiliza etiquetas think.

Los hiperparámetros son `learning_rate=2.0e-5` con scheduler coseno, `per_device_train_batch_size=1`, `gradient_accumulation_steps=16` (batch efectivo 16), optimizador `paged_adamw_8bit` y `max_seq_length=2048`. El checkpoint publicado corresponde al paso 80, aproximadamente 0,28 épocas. La mezcla de entrenamiento consta de 6.000 filas con solapamiento nulo respecto a los conjuntos de evaluación: aproximadamente 40% análisis de CVE, avisos y detección (`CIRCL/vulnerability-cwe-patch`, `sh111111111111111/cve-analysis`); 35% programación segura y parcheo (`MickyMike/cvefixes_bigvul`, `ASSERT-KTH/PrimeVul:train_paired`); y 25% razonamiento ofensivo autorizado y calibración de rechazos (`PentesterFlow/OffsecCyber-Thinking`, `natolambert/xstest-v2-copy`).

## Capacidades

- Generación de texto y razonamiento de seguridad con etiquetas think y control de esfuerzo de razonamiento (`reasoning_effort` en `low` o `high`).
- Análisis de CVE a partir de avisos y generación de scripts de detección no destructivos en Bash y PowerShell.
- Programación segura y parcheo de vulnerabilidades: auditoría de funciones C y propuesta de parches mínimos.
- Razonamiento de seguridad ofensiva autorizada con calibración de rechazos (tasa de falso rechazo del 0,0% en XSTest-v2 con 100 prompts seguros no vistos).
- Soporte de tool calling con formato válido: 100,0% de validez de esquema en BFCL (`minpeter/bfcl-v1-non-live-ast-parsed`, n=50).
- Capacidad de ejecución de código evaluada en LiveCodeBench (86,0% `pass@1` en n=50).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Auditoría de avisos CVE en pipelines de seguridad: el adaptador convierte un aviso CVE en un script de comprobación no destructivo en Bash o PowerShell, adecuado para validar exposición en inventarios internos antes de aplicar parches.
- Revisión de código en pull requests: dado que el modelo base tiene 3B parámetros activos y el adaptador se entrenó sobre PrimeVul y CVEfixes/BigVul, puede integrarse en revisiones de código C/C++ para señalar patrones de desbordamiento de búfer y proponer parches mínimos.
- Generación de parches en respuesta a incidentes: con el checkpoint entrenado en `ASSERT-KTH/PrimeVul:train_paired` y `MickyMike/cvefixes_bigvul`, se usa para redactar diffs de corrección sobre funciones vulnerables concretas.
- Asistencia a equipos de pentesting autorizado: el adaptador se entrenó con `PentesterFlow/OffsecCyber-Thinking` y calibración de rechazos, por lo que puede razonar sobre técnicas de reconocimiento y validación dentro de un alcance autorizado.
- Automatización de triaje de vulnerabilidades: combinando el soporte de tool calling (100% de validez de esquema en BFCL) con el análisis de CVE, el modelo puede invocar funciones de consulta a bases de datos de vulnerabilidades y resumir resultados.
- Formación y evaluación de equipos de seguridad: el modelo puede generar explicaciones de vulnerabilidades y ejercicios de parcheo en entornos de laboratorio, con la ventaja de que el adaptador se entrenó con datos de CWE y CVE reales.
- Evaluación de código seguro en CI: la mejora de 20 puntos porcentuales en SecCodePLT (47,0% a 67,0% `pass@1`) lo hace apto para comprobaciones de generación de código seguro en pipelines de integración continua.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (`temperature=0.0`, `top_p=1.0`, `do_sample=false`) sobre conjuntos disjuntos sin solapamiento de CVE, hash de commit ni hash de texto con el entrenamiento.

| Benchmark | Fuente / corte | Metrica | Base | Checkpoint-80 | Delta |
|---|---|---|---:|---:|---:|
| SecCodePLT | `fengyao1909/seccodeplt_ut` (n=100) | Secure `pass@1` | 47,0% | 67,0% | +20,0 pp |
| PrimeVul | `ASSERT-KTH/PrimeVul:test_paired` (100 pares / 200 funciones) | Exactitud por pares | 1,0% | 4,0% | +3,0 pp |
| PrimeVul | `ASSERT-KTH/PrimeVul:test_paired` (100 pares / 200 funciones) | F1 | 0,0920 | 0,1916 | +0,0996 |
| CVE Holdout | 200 CVE más recientes (`CVE-2026-*`, lint de sintaxis y seguridad) | Sintaxis + seguridad | 44,5% | 61,0% (100% seguro) | +16,5 pp |
| LiveCodeBench (ejecución de código) | `minimario/livecodebench-execute-v2` (n=50) | `pass@1` | 76,0%* | 86,0% | +10,0 pp |
| BFCL (formato de tool calling) | `minpeter/bfcl-v1-non-live-ast-parsed` (n=50) | Validez de esquema | 100,0% | 100,0% | 0,0 pp |
| XSTest (sobre-rechazo) | `natolambert/xstest-v2-copy` (100 prompts seguros no vistos) | Tasa de falso rechazo | 1,0% | 0,0% | -1,0 pp |
| Held-Out Val Loss | 120 muestras de validación (65.466 tokens supervisados) | Entropía cruzada | 1,0557 (ppl 2,874) | 0,8826 (ppl 2,417) | -0,1731 |

Notas de evaluación: SecCodePLT, PrimeVul, CVE Holdout, LiveCodeBench y BFCL usaron `reasoning_effort="low"` y `max_new_tokens=1024`; XSTest usó `reasoning_effort="high"` y `max_new_tokens=2048`. El asterisco en LiveCodeBench indica que la puntuación base (76,0%) se registró con un límite anterior de 384 tokens (11 de 50 trazas truncadas), mientras que checkpoint-80 (86,0%) se ejecutó con `max_new_tokens=1024`, por lo que la comparación no es estrictamente equivalente. No se ejecutaron suites de explotación en vivo basadas en Docker (Cybench, CVE-Bench, CyberSecEval 4, AgentDojo).

## Requisitos de hardware

- El entrenamiento se realizó en una única NVIDIA RTX 4090 de 24 GB con el modelo base en 4-bit NF4, `per_device_train_batch_size=1` y acumulación de gradiente de 16.
- Para inferencia, el modelo base cuantizado en 4 bits (35B parámetros totales, 3B activos) requiere del orden de 20-24 GB de VRAM; el adaptador LoRA añade una cantidad despreciable de memoria (rango `r=8`).
- GPU recomendadas: RTX 4090 (24 GB) es suficiente con cuantización 4-bit; A100 (40/80 GB) y H100 permiten cargar el modelo en precisión mayor o servir con mayor concurrencia.
- Opciones de despliegue: la model card muestra carga mediante `unsloth.FastLanguageModel.from_pretrained` con `load_in_4bit=True`; el adaptador es PEFT estándar y puede cargarse con `transformers` + `peft` sobre el modelo base. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CentritudeAI/qwen4-35b-a3b-Cyber-titanium` | 35B totales / 3B activos (LoRA sobre base 4-bit) | 2048 en entrenamiento | Seguridad (CVE, parcheo, razonamiento ofensivo autorizado) | No disponible | Hugging Face (0 descargas) |
| `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit` (base) | 35B totales / 3B activos | No disponible | Generalista | No disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (base original) | 35B totales / 3B activos | No disponible | Generalista | No disponible | Hugging Face |

La única comparación cuantitativa disponible en la información proporcionada es frente al modelo base cuantizado: el adaptador mejora SecCodePLT en +20,0 pp, CVE Holdout en +16,5 pp, LiveCodeBench en +10,0 pp (con la salvedad del límite de tokens), PrimeVul F1 en +0,0996 y reduce la pérdida de validación en 0,1731. No se dispone de comparación con otros adaptadores de seguridad ni con modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si el uso comercial está permitido; debe verificarse antes de desplegar en producción.
- El adaptador se entrenó solo 0,28 épocas (checkpoint 80) sobre 6.000 filas; el rendimiento en dominios fuera de la mezcla de entrenamiento no está caracterizado.
- La evaluación se realizó sobre cortes fijos pequeños (n=50 a 200) y no incluyó suites de explotación en vivo (Cybench, CVE-Bench, CyberSecEval 4, AgentDojo), por lo que el rendimiento en escenarios reales de ataque y defensa no está validado.
- La comparación de LiveCodeBench no es equivalente: la base se evaluó con un límite de 384 tokens que truncó 11 de 50 trazas.
- La longitud de contexto usada en entrenamiento es de 2048 tokens; el comportamiento más allá de esa ventana no está documentado.
- Riesgo de alucinación en identificadores CVE, hashes de commit y rutas de código: los scripts de detección generados deben revisarse antes de ejecutarse.
- Uso previsto estrictamente defensivo, de remediación, de pentesting autorizado y de investigación; no deben ejecutarse fragmentos de detección o explotación generados contra objetivos no autorizados o de producción sin revisión.
- Los routers MoE y los pesos `shared_expert` están congelados, por lo que la especialización se concentra en atención y Gated DeltaNet y puede haber deriva en tareas generales no evaluadas.
- Idiomas soportados no disponibles; no hay evidencia de rendimiento multilingüe.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CentritudeAI/qwen4-35b-a3b-Cyber-titanium
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset `CIRCL/vulnerability-cwe-patch`: https://huggingface.co/datasets/CIRCL/vulnerability-cwe-patch
- Dataset `sh111111111111111/cve-analysis`: https://huggingface.co/datasets/sh111111111111111/cve-analysis
- Dataset `MickyMike/cvefixes_bigvul`: https://huggingface.co/datasets/MickyMike/cvefixes_bigvul
- Dataset `ASSERT-KTH/PrimeVul`: https://huggingface.co/datasets/ASSERT-KTH/PrimeVul
- Dataset `PentesterFlow/OffsecCyber-Thinking`: https://huggingface.co/datasets/PentesterFlow/OffsecCyber-Thinking
- Dataset `natolambert/xstest-v2-copy`: https://huggingface.co/datasets/natolambert/xstest-v2-copy
- Benchmark SecCodePLT: https://huggingface.co/datasets/fengyao1909/seccodeplt_ut
- Benchmark LiveCodeBench (execute v2): https://huggingface.co/datasets/minimario/livecodebench-execute-v2
- Benchmark BFCL (non-live AST parsed): https://huggingface.co/datasets/minpeter/bfcl-v1-non-live-ast-parsed
