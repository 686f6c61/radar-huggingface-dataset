# murphy01242/Qwen4-35B-A3B-MTP-1208-v4-EXL3

## Resumen

Qwen4-35B-A3B-MTP-1208-v4-EXL3 es un cabezal de borrador (draft head) MTP destilado para decodificación especulativa, publicado por el usuario murphy01242 como cuantización EXL3 del componente MTP del modelo base Qwen/Qwen4-35B-A3B. No es un modelo generativo autónomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica en su totalidad, de modo que la salida final es matemáticamente sin pérdida respecto al modelo objetivo. Su relevancia radica en que acelera la inferencia de un MoE de 35B de parámetros totales con 3B activos en despliegues ExLlamaV3, con incrementos medidos de hasta el 23,6 % en la media de ocho tareas sobre una DGX Spark GB10.

El artefacto contiene 226.897.792 parámetros (unos 114,9M entrenables: capa densa de 52,0M más LoRA de rango 32 sobre los 256 expertos enrutados del MTP, 62,9M adicionales), distribuidos en dos variantes de cuantización: 4bpw en el directorio raíz (433,0 MiB) y 3bpw en el subdirectorio `3bpw/` (337,0 MiB). Está pensado para emparejarse con el target murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 y con builds EXL3 oficiales del modelo base, y se distribuye bajo licencia Apache 2.0.

La ficha describe un componente de infraestructura de inferencia más que un modelo de propósito general: sus "capacidades" son las del modelo objetivo al que acompaña, y sus métricas relevantes son tasas de aceptación de tokens y aceleración de throughput, no benchmarks de conocimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) sobre MoE Qwen4; capa densa más LoRA rango 32 en 256 expertos enrutados, cuantizado en EXL3 para ExLlamaV3 |
| Parámetros totales | 226.897.792 (artefacto); 114,9M entrenables (52,0M densos + 62,9M LoRA) |
| Parámetros activos | No aplica al drafter; el modelo base Qwen4-35B-A3B activa 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso configura caché de 32.768 tokens) |
| Tipos de cuantización | EXL3 4bpw (raíz: dense=4bpw, experts=4bpw, indexer=8bpw mul1) y EXL3 3bpw (subcarpeta: dense=4bpw, experts=3bpw) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El componente es un cabezal MTP destilado que se inicializa directamente desde los pesos BF16 `mtp.*` oficiales de la versión 2026-12-08 de Qwen/Qwen4-35B-A3B, sin doble cuantización. Sobre esa base se descongelan la capa densa completa y un adaptador LoRA de rango 32 aplicado a los 256 expertos enrutados del MTP, que se fusiona de vuelta a BF16 con paridad declarada de max_err=0,00491 y mean_err=0,000510 antes de la cuantización EXL3. La cuantización usa Hessian real emparejada al target, con errores declarados de dense_err=0,00257 y exp_err=0,00125 en 4bpw, y exp_err=0,00482 en 3bpw.

El entrenamiento aplica destilación KL + TV + entropía cruzada top-1 con desenrollado de 4 pasos (k=1..4) sobre 5.600 rollouts bilingües EN/ZH de chat, código, matemáticas y JSON/tool, extraídos on-policy del modelo base limpio. Al ser un drafter especulativo, cada token propuesto se verifica contra el modelo objetivo, por lo que la calidad de generación no se degrada: el entrenamiento solo optimiza la tasa de aceptación y, con ella, la velocidad.

## Capacidades

- Aceleración de decodificación especulativa sin pérdida sobre el modelo objetivo Qwen4-35B-A3B en ExLlamaV3.
- Propuesta de hasta 8 tokens borrador por paso (configuración recomendada: num_draft_tokens=8, dynamic_draft_tokens=True, draft_confidence=0.45, sparse_draft_head=4096).
- Soporte bilingüe EN/ZH en la destilación, con mejoras de aceptación medidas en chat chino, chat inglés, código, matemáticas y JSON.
- Compatibilidad con el target murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 y con builds EXL3 oficiales del modelo base.
- Dos perfiles de memoria (4bpw y 3bpw) para ajustar el coste de VRAM del borrador.
- No incluye capacidades propias de generación, tool calling, visión ni agentes: estas dependen íntegramente del modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia: acoplado al target EXL3, el drafter eleva la media de ocho tareas de 75,1 a 92,8 tokens por paso (métrica de la model card), lo que reduce el tiempo por respuesta en despliegues interactivos EN/ZH.
- Generación de código en producción: la tarea Code pasa de 87,9 a 96,8 en la métrica de speedup, adecuado para asistentes de programación que necesitan throughput sostenido.
- Razonamiento matemático con cadenas largas: Math sube de 113,9 a 155,0, útil en pipelines que generan soluciones paso a paso donde la latencia acumulada importa.
- Salidas JSON y tool calling: JSON pasa de 122,5 a 157,3, lo que beneficia a orquestadores de agentes que emiten estructuras verificables token a token.
- Contextos largos: con 4K y 12K la métrica sube de 52,0/58,0 a 66,0/68,7, apropiado para resumen de documentos y conversaciones multi-turno extensas.
- Despliegue en hardware de borde o estación de trabajo: la variante 3bpw (337,0 MiB) permite añadir especulación con huella de memoria mínima en equipos con VRAM limitada, como la DGX Spark GB10 usada en las pruebas.
- Evaluación comparativa de drafters: sirve como referencia para medir tasas de aceptación k1/k2 frente al MTP original en holds bilingües.

## Benchmarks y rendimiento

Ganancias de aceptación sobre un holdout bilingüe de 200 muestras (model card del autor):

| Métrica | MTP BF16 12/08 | MTP-1208-v4 destilado | Delta |
|---|---:|---:|---:|
| Chat_AL3 | 2,518 | 2,663 | +0,145 |
| cn_chat (k1/k2) | 2,49 (74 % / 47 %) | 2,69 (78 % / 55 %) | +0,20 |
| en_chat (k1/k2) | 2,55 (77 % / 49 %) | 2,64 (78 % / 52 %) | +0,09 |
| Code_AL3 (cn/en) | 3,105 (2,92 / 3,29) | 3,202 (3,01 / 3,40) | +0,097 |

Speedup sobre NVIDIA DGX Spark GB10 con target 4.5bpw-YAQA-ng6:

| Drafter (num_draft / conf) | CN Avg | EN Chat | Code | Math | JSON | 4K / 12K | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Raw 12/08 3bpw (7 / 0,35) | 50,2 | 66,0 | 87,9 | 113,9 | 122,5 | 52,0 / 58,0 | 75,1 |
| MTP-1208-v4 4bpw (8 / 0,45) | 62,9 | 73,0 | 96,8 | 155,0 | 157,3 | 66,0 / 68,7 | 92,8 (+23,6 %) |

No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto es un componente de aceleración y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 433,0 MiB en 4bpw y 337,0 MiB en 3bpw, adicionales a la memoria del modelo objetivo.
- Caché de borrador: el ejemplo oficial usa max_num_tokens=32768, max_batch_size=2, max_history=16 y CacheLayer_fp16.
- GPU validadas: NVIDIA DGX Spark GB10 según la model card; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: la huella del drafter es compatible con cualquier GPU que ya aloje el target EXL3; no se especifican modelos concretos.
- Despliegue: ExLlamaV3 (librería exllamav3), cargando el componente con `Model.from_config(..., component="mtp")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: media de 92,8 frente a 75,1 del MTP original en la métrica de speedup agregada; no se publican tokens por segundo absolutos ni latencias en milisegundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-1208-v4-EXL3 (este) | Drafter MTP EXL3 | 226,9M (114,9M entrenables) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| MTP stock 12/08 BF16 (en Qwen/Qwen4-35B-A3B) | Drafter MTP original | No disponible | No disponible | Apache 2.0 | Incluido en el modelo base |
| Qwen/Qwen4-35B-A3B | MoE generativo | 35B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face |
| murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 | Target cuantizado EXL3 | 35B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face |

La comparación relevante es frente al MTP stock: misma licencia y misma función, con +23,6 % de media en speedup y mejor tasa de aceptación k1/k2 a cambio de un artefacto cuantizado específico para ExLlamaV3.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el target Qwen4-35B-A3B (preferentemente el build EXL3 indicado) y ExLlamaV3; no funciona en otros runtimes.
- Solo soporta inglés y chino en su destilación; el comportamiento en otros idiomas no está validado.
- Las ganancias de velocidad dependen del emparejamiento exacto con el target; con otros builds EXL3 pueden variar y no se documentan.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.
- Riesgo de alucinación y sesgos: heredados íntegramente del modelo objetivo, no evaluados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribución a Qwen y verificar las condiciones del modelo base.
- Los datos de rendimiento provienen únicamente de la model card del autor, sin replicación externa.

## Enlaces

- Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-MTP-1208-v4-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Target recomendado: https://huggingface.co/murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6
- Librería ExLlamaV3: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
