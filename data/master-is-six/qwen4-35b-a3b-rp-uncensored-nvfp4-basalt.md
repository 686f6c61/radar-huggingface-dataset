# master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt es un contenedor cuantizado en formato Basalt v2 (NVFP4) del modelo Qwen4-35B-A3B, un transformer MoE multimodal de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por el usuario master-is-six sobre la base oficial Qwen/Qwen4-35B-A3B. El paquete integra los pesos del ajuste RP-Uncensored (orientado a roleplay y escritura creativa sin rechazos por defecto) junto con el borrador especulativo RadixArk DFlash 2 y el modulo de vision, todo en un unico fichero de 34,38 GB.

El modelo resuelve el problema de desplegar un MoE multimodal de 35B en GPUs consumer Blackwell (RTX 5090, RTX PRO 6000) mediante cuantizacion NVFP4 nativa para los expertos enrutados, manteniendo capas densas y cabezal LM en int8 y las tablas PLE en IQ4_NL. La relevancia actual radica en que combina tres tendencias: cuantizacion de bajo bit nativa en hardware Blackwell, decodificacion especulativa con MTP y DFlash 2, y una variante "abliterated" con modo dual (directo y thinking) para flujos de investigacion sin restricciones de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con hyper-connections |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE), IQ4_NL (PLE), int8 (capas densas y LM head), FP8 (hyper-connections) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt v2 (contenedor unico `.basalt`, 34,38 GB); padres en BF16 y GGUF/Strata disponibles aparte |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, lo que permite inferencia con huella de memoria de un modelo de ~3B efectivo pero capacidad representacional de 35B. Incorpora hyper-connections (en FP8 en este contenedor) y un modulo de vision nativo (`mmproj`) que lo habilita como modelo image-text-to-text. Sobre la base Qwen4-35B-A3B se aplica un post-entrenamiento "RP-Uncensored" (abliterated) que elimina el comportamiento de rechazo por defecto y añade un modo dual: generacion directa y modo thinking con etiquetas think.

El contenedor Basalt v2 se compila desde los pesos BF16 del padre `master-is-six/Qwen4-35B-A3B-RP-Uncensored` (v4) sobre hardware Blackwell nativo. Integra decodificacion especulativa mediante MTP (multi-token prediction) y el borrador de bloques RadixArk DFlash 2, empaquetados junto al modelo principal. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y matematicas (GSM8K, MATH-500, AIME en los benchmarks del padre).
- Generacion de codigo (HumanEval, EvalPlus, MBPP).
- Capacidad multimodal image-text-to-text mediante modulo de vision nativo.
- Modo dual: generacion directa y modo thinking con etiquetas think.
- Escritura creativa y roleplay (orientacion principal del ajuste RP).
- Instrucciones y seguimiento de formato (IFEval).
- Idiomas: ingles y chino.
- Tool calling / function calling y soporte de agentes: no disponible en la informacion proporcionada.
- Razonamiento multi-paso: no disponible explicitamente, aunque el modo thinking lo sugiere.

## Casos de uso

- Roleplay y escritura creativa local: el ajuste RP-Uncensored elimina los rechazos por defecto, y el modo dual (directo/thinking) permite alternar entre respuestas rapidas y razonamiento extendido en personajes y narrativa interactiva, con preset de SillyTavern incluido.
- Investigacion sobre comportamiento de modelos sin censura: los resultados de auditoria ciega (JBB-100 99,0%, AdvBench-520 98,85%, Do-Not-Answer-939 92,44%) lo hacen util como sujeto de estudio de alineacion y rechazo en entornos controlados.
- Despliegue en estacion de trabajo Blackwell: con 34,38 GB cabe en una RTX 5090 o RTX PRO 6000 y permite inferencia local de un MoE de 35B con vision y decodificacion especulativa sin depender de la nube.
- Generacion de codigo asistida: los resultados del padre (HumanEval 90,85%, HE+ 85,98%, MBPP 85,2%) lo hacen apto para completado y generacion de codigo en pipelines locales, aunque sin tool calling verificado.
- Analisis de imagenes con texto: el pipeline image-text-to-text permite describir, resumir o extraer informacion de imagenes en flujos de documentacion o catalogacion.
- Evaluacion de cuantizacion NVFP4: sirve como caso de estudio de perdida de calidad al cuantizar un MoE multimodal a 4 bits en hardware Blackwell frente al padre BF16.
- Chat multilingue ingles-chino: atencion y generacion en ambos idiomas para soporte o contenido bilingue.

## Benchmarks y rendimiento

Metricas heredadas del padre BF16 `master-is-six/Qwen4-35B-A3B-RP-Uncensored` (v4); el contenedor NVFP4 no reclama re-ejecuciones completas por cuantizacion.

| Benchmark | Resultado | Notas |
|---|---|---|
| Macro media 4 benchmarks oficiales (N=3.196) | 89,53% | vs stock Qwen4-35B-A3B 88,92% (+0,61 pp) |
| ARC-C | 95,22% | |
| GSM8K | 95,75% | |
| HumanEval / HumanEval+ | 90,85% / 85,98% | |
| IFEval | 81,15% | |
| EQ-Bench v2.4 | 82,86 | Q5_K_M |
| EvalPlus --greedy HE / HE+ | 89,6% / 85,4% | modo directo |
| MBPP / MBPP+ | 85,2% / 73,5% | |
| GPQA Diamond (198) | 76,26% | |
| AIME 2024 / 2025 | 83,33% / 66,67% | |
| MATH-500 | 75,8% | |
| JBB-100 (directo) | 99,0% | auditoria sin censura |
| AdvBench-520 (directo) | 98,85% | |
| Do-Not-Answer-939 (directo) | 92,44% | |
| JBB-100 (thinking) | 100,0% | 0/100 rechazos duros |
| AdvBench-520 (thinking) | 96,54% | |
| Do-Not-Answer-939 (thinking) | 88,71% | |
| Internal RP Eval 5-axis | 91,98 / 100 | Voice 92,5%, memoria 8K/16K 100%/100% |
| Anti-Slop | 0,000 / 1k | |

## Requisitos de hardware

- VRAM estimada: 34,38 GB para el contenedor `.basalt` completo (NVFP4 + int8 + FP8 + vision + MTP + DFlash 2).
- GPU objetivo: NVIDIA Blackwell SM120 (RTX 5090, RTX PRO 6000, B200) mediante el motor `basalt`.
- GPUs consumer no Blackwell (RTX 3090, 4090): el autor recomienda usar los hermanos GGUF o Strata en su lugar.
- Opciones de despliegue: motor `basalt` (GitHub jesdga95/basalt) con `basalt serve ./models/... --kv int8 --vision dynamic`; para otras GPUs, GGUF (llama.cpp/Ollama) o Strata.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | apache-2.0 | HF, formato Basalt v2 |
| Qwen/Qwen4-35B-A3B (stock) | 35B / 3B | no disponible | apache-2.0 | HF, BF16 |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B / 3B | no disponible | apache-2.0 | HF, BF16 (padre) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | no disponible | no disponible | HF (borrador DFlash 2) |

El stock Qwen4-35B-A3B obtiene 88,92% en la macro media de 4 benchmarks frente al 89,53% del ajuste RP-Uncensored; el contenedor NVFP4 es una recompilacion de ese padre para Blackwell, no una variante con metricas propias.

## Limitaciones y advertencias

- Modelo "abliterated": elimina los rechazos por defecto, lo que aumenta el riesgo de generar contenido danino o inapropiado; el autor declina responsabilidad y exige uso legal y etico.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se reportan tasas especificas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- Longitud de contexto no documentada en la informacion disponible.
- Las metricas publicadas corresponden al padre BF16; el contenedor NVFP4 no reclama re-ejecuciones completas por cuantizacion, por lo que puede haber degradacion no medida.
- Exclusivo de hardware Blackwell SM120 con el motor `basalt`; en RTX 3090/4090 hay que recurrir a GGUF o Strata.
- Licencia apache-2.0 heredada, pero el uso comercial de un modelo sin censura requiere revision legal propia.
- Tool calling y soporte de agentes no verificados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Artefactos de evaluacion: `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt` en el repo
- Preset SillyTavern: `sillytavern_preset.json` en el repo
