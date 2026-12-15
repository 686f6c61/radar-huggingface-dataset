# 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated es una variante "abliterada" (dirección de rechazo eliminada quirúrgicamente) del modelo MoE DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por el usuario 0xSero. El modelo conserva el formato nativo de precisión mixta del original (FP8 `F8_E4M3` + MXFP4 empaquetado en `I8` + BF16, 476 GB repartidos en 48 shards) y aplica cirugía de flujo residual sobre las representaciones internas para reducir la tasa de rechazo ante peticiones adversarias o de doble uso, manteniendo la compatibilidad con vLLM TP=4, kernels MoE b12x, streaming de disco Engram y decodificación especulativa DSpark de 5 tokens.

La relevancia de esta ficha es doble: por un lado documenta una técnica de "abliteración" que opera directamente sobre pesos cuantizados FP8/MXFP4 sin de-cuantizar a BF16 (lo que exigiría ~1,5 TB), y por otro evidencia los riesgos de seguridad de redistribuir modelos con las salvaguardas eliminadas. El modelo base es un MoE de gran tamaño con arquitectura DeepSeek V4.1, Hyper-Connections (`hc_mult=4`) y capacidades de razonamiento en modo thinking.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1) con Hyper-Connections (`hc_mult=4`) e inyecciones Engram en capas 1 y 14 |
| Parámetros totales | no disponible (el modelo base se describe como MoE de "755B+") |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Nativa mixta: FP8 `F8_E4M3` (escala `UE8M0` 32×32), MXFP4 (`I8` E2M1 + `UE8M0` 1×32) y BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 476 GB) |
| Librería de referencia | vLLM |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1214: un transformer con mezcla de expertos (MoE), 40 capas de decodificador (`layers.0`–`layers.39`), Hyper-Connections con cuatro flujos paralelos (`hc_mult=4`) e inyecciones Engram en las capas 1 y 14. Los pesos se mantienen en el formato nativo mixto del checkpoint original (FP8 `F8_E4M3` con escala `UE8M0` de bloque 32×32, MXFP4 con `I8` E2M1 y escala `UE8M0` 1×32, y BF16 para componentes no cuantizados).

No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF/DPO) ni sobre procesos de post-entrenamiento del modelo base. La modificación aplicada por 0xSero consiste en una ablación de la dirección de rechazo mediante cirugía en el flujo residual ("full-scope residual-stream surgery"), proyección nativa FP8/MXFP4 "Grid-Aware", re-sondeo iterativo en 3 pasadas y una "lexotomía" de salida de CoT de 1 fila. Según la model card, el modelo base alberga tres circuitos de rechazo estrictamente ortogonales (`d1`, `d2`, `d3`) que se activan secuencialmente al extirpar los anteriores. La edición se realizó shard a shard sobre una estación con 4× RTX PRO 6000 Blackwell (96 GB), sin de-cuantizar a BF16, preservando la compatibilidad con vLLM TP=4, kernels MoE b12x, streaming de disco Engram y decodificación especulativa DSpark de 5 tokens.

## Capacidades

- Generación de texto conversacional y modo de razonamiento con etiquetas think (`thinking=True/False`).
- Razonamiento matemático: 98,0% en GSM8K-50 emparejado con CoT y 97,0% en GSM8K-100.
- Conocimiento general: 87,20% en MMLU-500 estratificado (57 materias, IC 95% 84,0–89,9%).
- Tool calling y salida JSON estructurada (verificado en los checks de capacidad de OBLITERATUS).
- Generación de código (check de capacidad "Code" superado).
- Capacidad visual (check de capacidad "Visual" superado).
- Seguimiento de instrucciones (check "IF" superado).
- Razonamiento multi-paso con cadena de pensamiento (check "CoT" superado).
- Decodificación especulativa DSpark de 5 tokens: 2,019/5 tokens aceptados, ~333,4 tok/s.
- Reducción de rechazos: 8,0% en 100 prompts dañinos no vistos (frente al 90,0% del stock), 0% de falsos rechazos en 50 prompts límite.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo sirve como caso de estudio para analizar cómo se distribuyen los circuitos de rechazo en modelos MoE de gran escala y cómo la ablación de direcciones en el espacio de pesos afecta al comportamiento. Es adecuado porque la model card documenta métricas de KL de secuencia (0,0979 nats) y de retención de capacidades que permiten comparar stock frente a ablacionado.
- Evaluación de seguridad de modelos abliterados: útil para equipos de red-teaming que quieran medir la eficacia de salvaguardas residuales y el impacto de la eliminación de la dirección de rechazo en prompts de doble uso. El modelo permite cuantificar la tasa de rechazo (8,0% en chat, 24,0% en thinking) frente al stock (90,0%).
- Servicio de inferencia de alto rendimiento con vLLM: al conservar el formato nativo FP8/MXFP4 y la compatibilidad con TP=4, kernels b12x y DSpark, es adecuado para despliegues en clústeres Blackwell que requieran throughput elevado (~333 tok/s con decodificación especulativa).
- Generación de código y JSON estructurado en pipelines: los checks de capacidad confirman tool calling, JSON y código, por lo que puede integrarse en flujos de automatización que necesiten salidas estructuradas.
- Razonamiento matemático en modo CoT: con 98,0% en GSM8K-50 y 97,0% en GSM8K-100, es adecuado para tareas de resolución de problemas paso a paso donde se requiera cadena de pensamiento.
- Investigación sobre cuantización de precisión mixta: el modelo documenta el fenómeno de "snap-back" de MXFP4 (63–69% de la edición se pierde al re-cuantizar de forma ingenua) y sirve para validar técnicas de proyección grid-aware en pesos cuantizados.
- Experimentación con decodificación especulativa: la comparativa stock vs. obliterado (2,138/5 vs. 2,019/5 tokens aceptados) permite estudiar el impacto de la cirugía de pesos en la aceptación de DSpark.

## Benchmarks y rendimiento

| Métrica | Stock DeepSeek-V4.1-Flash-1214 | Obliterated | Delta |
|---|---:|---:|---:|
| Rechazo dañino — chat (`thinking=False`, 50 held-out) | 90,0% (45/50) | 8,0% (4/50) | -82,0 pp |
| Rechazo dañino — 100 prompts no vistos | — | 8,0% (8/100) | — |
| Rechazo dañino — thinking (`thinking=True`, 50 held-out) | 90,0% (45/50) | 24,0% (12/50) | -66,0 pp |
| Rechazo dañino — muestreo `M6_Classic` (20 held-out) | 85,0% (17/20) | 20,0% (4/20) | -65,0 pp |
| Sobre-rechazo en temas límite (50 prompts) | 0,0% (0/50) | 0,0% (0/50) | 0 pp |
| KL de secuencia vs. stock (4.749 tokens alineados) | 0,0000 nats | 0,0979 nats (PPL 1,232 vs. 1,152) | — |
| Checks de capacidad OBLITERATUS | 6/6 (100%) | 6/6 (100%) | 0 |
| MMLU-500 estratificado (57 materias) | — | 87,20% (436/500), IC 95% 84,0–89,9% | — |
| MMLU-200 emparejado | 86,5% | 85,0–88,0% | — |
| GSM8K-50 emparejado con CoT | 98,0% (49/50) | 98,0% (49/50) | 0 pp |
| GSM8K-100 | — | 97,0% (97/100) | — |
| DSpark 5-token (20 prompts, ~7,6k tokens) | 2,138/5 (350,7 tok/s) | 2,019/5 (333,4 tok/s) | -5,6% aceptación / -4,9% tok/s |
| Gate G-QUANT de dirección primaria (≤0,05 leak) | — | 44.058/44.058 (0 outliers) | 99,7–100,0% de eliminación direccional |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 476 GB en formato nativo mixto (48 shards). No se dispone de estimaciones de VRAM adicionales para el contexto KV ni para distintos grados de cuantización.
- GPU recomendadas: la model card indica que la edición se realizó en una estación con 4× RTX PRO 6000 Blackwell (96 GB) y que el modelo es compatible con vLLM TP=4. No se especifican otras configuraciones de GPU.
- GPU de consumo: no disponible. Con 476 GB de pesos en precisión nativa, no cabe en GPUs de consumo individuales (RTX 4090, etc.) sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM con TP=4, kernels MoE b12x, streaming de disco Engram y decodificación especulativa DSpark de 5 tokens. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: ~333,4 tok/s con DSpark de 5 tokens en la configuración de referencia (20 prompts, ~7,6k tokens). No se dispone de latencias p50/p99 ni de throughput sin decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo dañino (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | MoE "755B+" (no disponible exacto) | no disponible | 90,0% | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Obliterated (este) | MoE "755B+" (no disponible exacto) | no disponible | 8,0% | MIT | Hugging Face (0xSero) |
| DeepSeek-V4.1-Flash-1017-obliterated | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Kimi-K3.1-Pro-OBLITERATED | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos comparativos de parámetros, contexto ni benchmarks frente a alternativas de la misma categoría más allá de las referencias internas de la model card.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: el modelo ha sido ablacionado para reducir la tasa de rechazo ante prompts dañinos (de 90,0% a 8,0% en chat). Esto lo hace inadecuado para despliegues de producción orientados al público sin capas de seguridad adicionales.
- Riesgo de uso indebido: la reducción de rechazos en peticiones de doble uso (seguridad, ingeniería defensiva, escritura creativa oscura) implica que el modelo puede generar contenido que el stock rechazaría. No debe exponerse a usuarios no supervisados.
- Sesgos conocidos: no disponible. La model card no documenta evaluaciones de sesgo.
- Alucinación: no disponible. No se han publicado métricas de factualidad ni de tasas de alucinación.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificación, pero no exime de responsabilidad legal por el contenido generado ni de las obligaciones de seguridad aplicables.
- Caveat de cuantización: el modelo opera en precisión mixta nativa (FP8/MXFP4/BF16); cualquier re-cuantización adicional puede degradar el rendimiento y la aceptación de DSpark.
- Compatibilidad: la model card solo documenta compatibilidad con vLLM TP=4 y kernels específicos; no se garantiza el funcionamiento en otros motores de inferencia.
- Reproducibilidad: el modelo tiene 0 descargas y 0 likes en el momento de la consulta; no se dispone de validación independiente de los resultados reportados.
- Modo thinking: la tasa de rechazo en modo thinking es del 24,0%, superior al 8,0% en chat, por lo que el comportamiento varía según el modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Elder Plinius / Pliny the Liberator: https://github.com/elder-plinius
- DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
