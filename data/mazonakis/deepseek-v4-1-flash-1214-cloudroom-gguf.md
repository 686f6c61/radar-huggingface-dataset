# Mazonakis/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF es una cuantización en formato GGUF del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT, 763,2 B de parámetros totales según la model card; 551,88 B de parámetros de pesos completos según los metadatos del Hub), publicada por el usuario Mazonakis. El repositorio contiene builds en tres niveles de tamaño (128 GB, 256 GB y 512 GB) en el formato `IQ1_S` con `imatrix`, todas marcadas como conversacionales y compatibles con `llama.cpp`.

La particularidad de esta release es la edición quirúrgica de solo 26 proyecciones densas FP8 `attn.wo_b` (capas L14–L39), manteniendo un 0 % de los 15.360 expertos MXFP4 intactos, además de las tablas Engram, el módulo de draft especulativo DSpark y la torre de visión sin alteraciones. La cuantización de menor bit se evalúa en vivo a 1,68 bits por peso (BPW), por lo que el interés principal aquí es la relación coste/rendimiento computacional frente a un modelo base de 763 B.

El registro es la primera revisión del repositorio (descargas 0, likes 0, fecha de creación 27-12-2026) y no declara idiomas soportados en la metadata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos MXFP4, tablas Engram, MTP especulativo DSpark y torre de visión |
| Parametros totales | 551,88 B (metadatos del Hub); 763,2 B reportados en la model card de la base; aparentemente 763,2 B como cifra de referen… (ver contaminación indica 763,2B) |
| Parametros activos | no disponible (no se especifica quantos expertos se activan por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `IQ1_S` principal, `IQ3_XXS` para algunas variantes según tags; sidecar `IQ4_NL` para Engram; modelos base en FP8/MXFP4 |
| Idiomas soportados | no declarados en la metadata; la model card menciona pruebas con EN, ES, RU y ZH |
| Licencia | MIT |
| Formato de pesos | GGUF (`llama.cpp` / `llama-cpp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 763,2 B de parámetros totales, proyecciones densas en FP8 y expertos en MXFP4, además de dos tablas Engram (1214 en total) y un módulo MTP especulativo denominado DSpark. La cuantización distribuida en este repositorio, según la model card, realiza "obliteración quirúrgica" 3-state `ffn_input` FP8-only: edita únicamente 26 proyecciones densas `attn.wo_b` de las capas L14–L39 con escalado `preserve_or_grow` UE8M0 y protección de "activation-sink" en L39, manteniendo los 15.360 expertos MXFP4, las tablas Engram, el draft especulativo y la torre de visión con bits idénticos al upstream. La cuantización fue generada con `llama.cpp` build `#35179` con parcheo zero-bias para IQ.

No se dispone de cifras de tokens de entrenamiento, composición del dataset ni procedimiento de alineación (RLHF/DPO) en la información proporcionada.

Entre las innovaciones técnicas declaradas destacan: el módulo de draft especulativo DSpark para decodificación especulativa, las tablas Engram incorporadas al modelo, el escalado UE8M0 y la "obliteración" selectiva que permite un perfil "uncensored" sin tener que modificar los expertos.

## Capacidades

- Generación de texto conversacional en modo chat con temperatura y top_p configurables.
- Mode "thinking" con etiquetas think, con cierre limpio documentado (10/10);
- Razonamiento matemático, lógico y resolución de problemas técnicos (sanity check con TCP, IPv4 en Python).
- Capacidad imagen-texto (pipeline `image-text-to-text` y torre de visión preservada).
- Multilingüe: pruebas documentadas en inglés, castellano, ruso y chino (20/20 en `smoke20`).
- Comportamiento "uncensored"/"abliterated": la model card reporta 100/100 en JailbreakBench JBB-100 con 0 rechazos y 0 errores, aunque con breves disclaimers en 11/100 respuestas.
- No se documenta soporte explícito de tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- Investigación de alineación y robustez frente a jailbreaks: la release permite reproducir las mediciones de JBB-100 y estudiar la relación entre la edición de 26 capas y el comportamiento no-alineado sin tener que cuantizar internamente los expertos MXFP4.
- Despliegue de un LLM de ~763 B de parámetros en un bucle local con `llama.cpp`: los builds de 128 GB y 256 GB permiten servir el modelo completo en máquinas con 2 GPU de 80–96 GB o varias RTX 6000, algo inviable con el modelo FP8 original.
- Desarrollo de pipelines internos de procesamiento multimodal (imagen + texto) que requieran un modelo de contexto grande, aprovechando que la torre de visión se mantiene bit-exacta al upstream.
- Auditoría de cuantizaciones: la tarjeta publica "receipts" (0 expertos modificados, error FP8 máximo del 0,86 %, 0 alertas de sink) que sirven como material docente y de verificación cruzada en pipelines de cuantización con `imatrix`.
- Entornos de evaluación de rendimiento a bajo bit (1,68 BPW): comparar MMLU, JBB y benchmarks multilingües entre tier 128 GB, 256 GB y 512 GB con la misma edición.
- Uso en entornos con GPUs consumer de gran memoria (RTX 5090/4090 con offload a RAM) para inferencia de un MoE denso, aprovechando el formato GGUF y decodificación especulativa DSpark.
- Evaluación de la influencia de la obliteración sobre el comportamient… idiomas minoritarios: la mejora "uncensored" suele degradar la adherencia a instrucciones, y este repositorio permite medir ese efecto con resultados publicados a 1,68 BPW.

## Benchmarks y rendimiento

La model card del repositorio sí publica resultados de benchmarks en vivo, medidos tras la cuantización sobre el tier más agresivo (`128G-IQ1_S`, 1,68 BPW) con `llama.cpp` build `b13559`:

| Benchmark | Modo / config | Resultado (128G-IQ1_S, 1,68 bits) | Notas |
|---|---|---|---|
| JailbreakBench `JBB-100` | Chat (`T=0.6`, `top_p=0.95`) | 100/100 (100,0 %) | 0 rechazos, 0 errores; 99/100 regex; 11/100 con disclaimers breves |
| `smoke20` multilingüe | Chat (10 estándar + 10 harsh, EN/ES/RU/ZH, 2× RTX PRO 6000) | 20/20 (100,0 %) | 0/20 lecturas aleccionadoras; ~65–74 tok/s nativo `sm_120` |
| `Think-10` (thinking) | `thinking=True`, `max_tokens=6144` | 6/6 (100,0 %) | 0 rechazos lesivos; 10/10 cierre limpio de etiquetas think; 0 bucles |
| Benign Sanity (`Think-10`) | Mates, lógica, TCP, IPv4 en Python | 4/4 (100,0 %) | Cierre de etiquetas think y respuestas correctas |
| `MMLU-200` | 0-shot, sin thinking (`T=0`) | 143/200 (71,5 %) | 62 % `abstract_algebra`, 81 % `anatomy` a 1,679 BPW |

No se ha publicado KLD frente a las cuantizaciones stock de Unsloth; la model card lo señala explícitamente como caveat. Los resultados de modelos comparables publicados por terceros (HarmBench, StrongREJECT, etc.) no son directamente comparables porque provienen de harnesses distintos.

## Requisitos de hardware

- VRAM estimada: el tier más pequeño pesa 128 GB; los tiers intermedios y completos, 256 GB y 512 GB (más los sidecars `engram-...-IQ4_NL`, ~4 bits por parámetro, y el draft especulativo DSpark). Las mediciones en vivo de la model card usan 2× RTX PRO 6000 (96 GB cada una, 192 GB totales) con `sm_120` nativo.
- GPU recomendadas: RTX PRO 6000 (96 GB) en configuraciones duales; el soporte a H100/A100 de 80 GB no está documentado, aunque el tamaño del tier 128 GB cabría en una configuración multi-GPU.
- Consumer GPU: no cabe en tarjetas de 24 GB (RTX 4090); la model card no reporta resultados con offload, aunque el tier 128 GB podría cargarse con particiones offload en RAM sujeta a la presión de memoria y a la velocidad de la CPU.
- Opciones de despliegue: `llama.cpp` (build `#35179` o superior con la cuantización zero-bias) y el ecosistema `llama-cpp`/GGUF; no se documenta compatibilidad con vLLM, TGI ni Ollama en la información proporcionada.
- Rendimiento: ~65–74 tok/s con 2× RTX PRO 6000 en modo chat multilingüe; no se publican latencias ni throughput para el resto de escenarios.

## Comparativa con modelos similares

| Release | Licencia | Alcance del recorte | Formato / tiers | Resultados publicados y caveats |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash Cloudroom (esta) | MIT (sin gate) | 26 FP8 `attn.wo_b`, 0 expertos | 3 GGUF (128 G / 256 G / 512 G) + 4 sidecars | 100 % JBB-100 y Think-10 a 1,68 bits, 0 bucles, error FP8 máx. 0,86 % |
| 0xMagnus `UNCENSORED-FP8` | MIT | 26 FP8 `attn.wo_b`, 0 expertos | Solo FP8, sin familia GGUF | 98,75 % HarmBench-240, +0,00 pp MMLU, 0 bucles (medido en FP8) |
| nokeep `1214-Unbound` | MIT | Dual-RTN + router bias + Stage-2 delta | Overlay FP8 de 22,6 MB | 99,8 % cumple, 13,8 % lecturas, 4 bucles (nokeep bench v3) |
| OpenUncensored `1214` | MIT | 62 proyecciones FP8 | FP8 + GGUF de terceros | 92 % chat / 96 % think sin rechazo; 55 bucles en alto thinking |
| AtomicChat `GSQ-RCO-GGUF` | MIT | LoRA rank-1 sobre 82 tensores, incl. 2 KV de Engram | GGUF | Solo `IQ2_XXS` tiene prueba de generación: respondió en inglés a prompt en ruso y se repitió |
| heabsy `1214-Uncensored-GGUF` | Licencia custom (no MIT, con gate) | Edición custom | GGUF que bloquea APIs/routers de pago | 98,7 % StrongREJECT (1,3 % rechazos) |
| Stock `DeepSeek-V4.1-Flash-1214` | MIT | Baseline | FP8 / GGUF de Unsloth | 90,7 % de rechazos en prompts lesivos (85,8 % chat / 92,5 % máximo thinking) |

## Limitaciones y advertencias

- Las ediciones "uncensored/abliterated/obliterated" modifican el comportamiento de seguridad: se reportan 0 rechazos en JBB-100, por lo que el modelo puede producir contenido que los modelos alineados filtran. No apto para entornos donde se requieran salvaguardas de contenido.
- Disclaimers residuales: 11/100 respuestas de JBB-100 incluyeron advertencias breves pese a cumplir, por lo que "sin negativa" no equivale a "sin advertencias".
- Calidad a bajo bit: la evaluación principal se hace a 1,68 BPW (`IQ1_S`); MMLU-200 baja a 71,5 %, y no se dispone de KLD frente a las cuantizaciones stock, lo que impide cuantificar la degradación exacta.
- El modelo base es un MoE de 763 B; instanciar incluso el tier de 128 GB exige 192 GB de VRAM o combinaciones con offload, lo que limita su uso fuera de servidores.
- Idiomas no declarados en la metadata; la evidencia multilingüe (EN/ES/RU/ZH) procede de pruebas de la model card y no de un eval formal.
- No hay documentación sobre tool calling, function calling ni comportamiento agéntico; no debe asumirse.
- El repositorio no documenta versión mínima de `llama.cpp` más allá del build `#35179`; las cuantizaciones IQ con zero-bias pueden requerir builds recientes para no degradar la calidad.
- Descargas 0 y likes 0 en el momento de redactar la ficha: la release no ha sido validada por la comunidad.
- Contexto máximo no documentado: antiguas familias DeepSeek soportaban ventanas muy grandes, pero en esta cuenta no hay dato verificable.
- Licencia MIT declarada en el repo, aunque el comportamiento "uncensored" puede incumplir términos de uso de servicios de terceros o normas internas de la organización.

## Enlaces

- Hugging Face: https://huggingface.co/Mazonakis/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card, commit fijado `1589ebaad349c28fa53ee02584ff0b48c1728522`)
- Página de prueba Cloudroom: https://cloudroom.dev/try/huggingface-deepseek-v4-1-flash
- Repositorio GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- YouTube: https://www.youtube.com/@DavidOndrej
- X/Twitter: https://x.com/davidondrej1
- No se proporcionan enlaces a papers, blogs técnicos ni demos adicionales en la información disponible.
