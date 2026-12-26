# Chargezen/Chargezen-FinePrint-Trap-4B-LoRA

## Resumen
Chargezen-FinePrint-Trap-4B-LoRA es un adaptador LoRA de rango 24 entrenado sobre el modelo base Qwen/Qwen3.5-4B, especializado en auditoria de clausulas contractuales comerciales en ingles (legal-nlp, contract-redline). Lo desarrolla Chargezen y su funcion es clasificar trampas tipicas de letra pequena (clausulas evergreen de renovacion automatica, ventanas de preaviso por meses o en palabras, suelos de precio) y emitir una redline JSON con tres campos: `trap_class`, `action` y `notice_days`.

El problema que resuelve es el miscalibrado del modelo base al operar sobre prosa contractual cruda: sin apoyo, el modelo base acierta solo el 40,00 % de las auditorias exactas multicampo; con un hook determinista de hechos calculados (`[COMPUTED_CONTRACT_FACTS]`) sube al 51,67 %, y tras el post-entrenamiento LoRA alcanza el 81,67 % (lift total de +41,67 %, IC bootstrap pareado al 95 % [+25,00 %, +58,33 %]). El repositorio publica pesos `bfloat16` compatibles con PEFT y pesos nativos de Apple MLX bajo `mlx/adapters.safetensors`, con una diferencia maxima de delta lineal de 0,00e+00 entre ambos.

Es relevante porque demuestra una descomposicion reproducible entre aritmetica determinista de fechas y adaptacion ligera de pesos, ejecutable en estacion de trabajo local (M5 Pro, 6,36 GB de memoria Metal pico, 3,31 minutos de entrenamiento). Se distribuye bajo licencia Apache-2.0 con weights safetensors de 5,70 MB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 24) sobre transformer Qwen3.5 (modelo base Qwen/Qwen3.5-4B); PEFT + MLX |
| Parametros totales | 4B en el modelo base; adaptador de 5,70 MB (no disponible el numero exacto de parametros del adaptador) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se ofrece cuantizacion en este repo (pesos `bfloat16`); existen variantes separadas oficiales MLX 4-bit y GGUF Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`adapter_model.safetensors` para PEFT; `mlx/adapters.safetensors` para MLX) |

## Arquitectura y entrenamiento
El adaptador aplica LoRA de rango 24 sobre 15 matrices de proyeccion del modelo base (`down_proj, gate_proj, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, k_proj, o_proj, out_proj, q_proj, up_proj, v_proj`). El entrenamiento usa masked-prompt LoRA durante 100 iteraciones sobre 480 clausulas de entrenamiento, con datos derivados de clausulas reales de contratos comerciales en ingles: CUAD v1 (CC-BY-4.0, Hendrycks et al., 2021, arXiv:2103.06268) y filas publicas de SEC EDGAR (`TeraflopAI/SEC-EDGAR`, Apache-2.0 / dominio publico federal de EE. UU.). La validacion divide el conjunto por clausulas (contract-disjoint) con un test de 60 clausulas.

La innovacion metodologica es el diseno de ablacion de tres brazos: (A) base sin adaptar sobre texto crudo (40,00 %), (B) base sin adaptar mas `[COMPUTED_CONTRACT_FACTS]` (51,67 %), y (C) LoRA entrenado mas `[COMPUTED_CONTRACT_FACTS]` (81,67 %). El hook determinista aporta aritmetica exacta de dias de preaviso (por ejemplo, "three calendar months" = 90 dias) y fechas de renovacion; el LoRA alinea los umbrales de accion de procurement empresarial. La perdida de validacion baja de 1,0980 a 0,0950 (-91,35 %), con McNemar exacto de 2,236e-05 (A vs C) y 2,935e-03 (B vs C). No se documentan RLHF ni DPO.

## Capacidades
- Clasificacion de trampas contractuales (`trap_class`) y decision de accion (`action`) en clausulas comerciales en ingles.
- Aritmetica de ventanas de preaviso y fechas de renovacion mediante el hook determinista `[COMPUTED_CONTRACT_FACTS]`.
- Salida JSON con validacion de esquema del 100,00 % en el test held-out.
- Emision de `null` en `max_price_increase_pct` cuando no hay tope o es ilimitado, en lugar de inventar cifras entre exhibits.
- Generacion de texto (`text-generation`) y soporte de inferencia en transformers/PEFT, MLX y Ollama (via variante GGUF).
- Alcance de clausulas individuales de 130 a 740 caracteres.
- No se documenta soporte de tool calling, modo thinking ni capacidades multimodales en la informacion disponible.

## Casos de uso
- Triage de contratos de procurement: el modelo audita cada clausula y emite una redline JSON con `trap_class`, `action` y `notice_days`, permitiendo priorizar las clausulas con escalado duro antes de revision humana.
- Deteccion de renovacion automatica (evergreen): con las fechas calculadas por el hook, identifica plazos de cancelacion mal calibrados y avisa de renovaciones inminentes.
- Normalizacion de ventanas de preaviso: convierte expresiones como "three calendar months" en 90 dias exactos, evitando el error de miscalibrado del base.
- Control de suelos y topes de precio: senala clausulas con `max_price_increase_pct` ausente o ilimitado y marca escalado, sin inventar topes entre exhibits.
- Inferencia local sin exfiltracion: al ejecutar LoRA + hook en estacion de trabajo (MLX en Apple Silicon o PEFT en Linux), los borradores confidenciales no se envian a servicios en la nube.
- Automatizacion de redlines en pipelines: el 100,00 % de validez de esquema JSON y `temp = 0.0` permiten integrar la salida en flujos deterministas de comparacion y revision de contratos.

## Benchmarks y rendimiento
| Brazo de ablacion (FinePrintTrapBench-2027, n = 60, temp = 0,0) | Esquema JSON valido | Precision multicampo exacta (`trap_class` + `action` + `notice_days`) | Lift vs. A (IC bootstrap 95 %) | McNemar exacto p vs. C |
|---|---:|---:|---:|---:|
| A: Qwen3.5-4B sin adaptar (clausula cruda) | 100,00 % | 40,00 % | base | 2,236e-05 |
| B: Qwen3.5-4B sin adaptar + `[COMPUTED_CONTRACT_FACTS]` | 100,00 % | 51,67 % | +11,67 % | 2,935e-03 |
| C: LoRA post-entrenado + `[COMPUTED_CONTRACT_FACTS]` | 100,00 % | 81,67 % | +41,67 % ([+25,00 %, +58,33 %]) | — |
| Perdida de validacion (LoRA) | — | 1,0980 -> 0,0950 (-91,35 %) | — | — |

Tiempo de entrenamiento: 100 iteraciones, 480 clausulas, 3,31 minutos en un Apple M5 Pro con 6,36 GB de memoria Metal pico. Diferencias de pesos PEFT vs MLX: 0,00e+00 (umbral < 1e-5) en las 15 matrices adaptadas. Gate auxiliar `Chargezen/FinePrint-12M-ONNX`: 7,888 ms en INT8. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM base: pesos `bfloat16` de un modelo de 4B requieren aproximadamente 8-9 GB en inferencia si se cargan en precision completa; el adaptador LoRA anade 5,70 MB.
- GPUs recomendadas: cualquier GPU con mas de 8 GB de VRAM (RTX 4070/4080/4090, A100, H100); con cuantizacion Q4_K_M via GGUF cabe en GPUs de consumo de 6-8 GB.
- Apple Silicon: inferencia nativa con `mlx_lm` y el repo `Chargezen/Chargezen-FinePrint-Trap-4B-MLX-4bit`; entrenamiento verificado en Apple M5 Pro (6,36 GB Metal pico).
- Opciones de despliegue: transformers + PEFT, `mlx_lm`, Ollama (`ollama run hf.co/Chargezen/Chargezen-FinePrint-Trap-4B-GGUF:Q4_K_M`), y gate ONNX separado (`Chargezen/FinePrint-12M-ONNX`, 7,888 ms).
- Latencia y throughput: no disponibles para el modelo de 4B; solo el gate ONNX reporta 7,888 ms.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-FinePrint-Trap-4B-LoRA (adaptador) | 4B base + LoRA r24 | No disponible | 81,67 % precision exacta multicampo en FinePrintTrapBench-2027 | Apache-2.0 | Hugging Face; MLX y GGUF oficiales |
| Qwen/Qwen3.5-4B (base sin adaptar) | 4B | No disponible | 40,00 % sobre texto crudo; 51,67 % con `[COMPUTED_CONTRACT_FACTS]` | No disponible en la ficha | Hugging Face |
| Chargezen/FinePrint-12M-ONNX (gate auxiliar) | 12M | No disponible | 7,888 ms INT8; tarea de filtrado, no redline | No disponible en la ficha | Hugging Face |

No se identifican en la informacion proporcionada otros modelos de auditoria contractual comparables de 4B; la comparativa se limita al modelo base y al gate auxiliar del mismo autor.

## Limitaciones y advertencias
- Alcance restringido a clausulas individuales en ingles de 130-740 caracteres; no resuelve acuerdos que distribuyan definiciones, anclas de renovacion y tarifas entre distintos exhibits.
- Emite `null` en `max_price_increase_pct` cuando el tope no aparece en la clausula, por lo que puede omitir limites definidos fuera de ella.
- Solo ingles: utilidad limitada en contratos en castellano u otros idiomas.
- Es un asistente privado de triage de procurement, no asesoria legal licenciada; las redlines requieren revision humana.
- La licencia Apache-2.0 cubre el adaptador; los datos de CUAD son CC-BY-4.0 y los contratos de SEC EDGAR estan sujetos al disclaimer de The Atticus Project, por lo que se debe mantener la atribucion.
- Riesgo de alucinacion no documentado de forma cuantificada; la validez de esquema JSON del 100,00 % no garantiza correccion semantica fuera de la distribucion de entrenamiento.
- Los resultados (81,67 %) provienen de un test pequeño (n = 60), por lo que la incertidumbre es apreciable (IC bootstrap [+25,00 %, +58,33 %]).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Chargezen/Chargezen-FinePrint-Trap-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-FinePrint-Trap-4B-MLX-4bit
- Variante GGUF: https://huggingface.co/Chargezen/Chargezen-FinePrint-Trap-4B-GGUF
- Gate ONNX 12M: https://huggingface.co/Chargezen/Chargezen-FinePrint-12M-ONNX
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/FinePrintTrapBench-2027
- Demo (Space): https://huggingface.co/spaces/Chargezen/FinePrint-AutoRenewal-Trap-Detector
- CUAD v1 (dataset): https://huggingface.co/datasets/theatticusproject/cuad-qa
- Paper CUAD (Hendrycks et al., 2021): https://arxiv.org/abs/2103.06268
- The Atticus Project: https://www.atticusprojectai.org/cuad
- Disclaimer de The Atticus Project: https://www.atticusprojectai.org/disclaimer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- SEC EDGAR (dataset): https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR
