# hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-1.65BPW es una cuantizacion de precision mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte el 19 de diciembre de 2026. Utiliza el esquema HTR-W1.1 (quarter-bit fractional trellis, generador rdna24) para comprimir la parte MoE enrutada del modelo a una media de 1,6450 bits por peso (bpw), con un peso estimado de 104,42 GiB para esa seccion y un repositorio total de 276,0 GB.

El modelo es relevante porque demuestra que es posible reducir un transformer MoE de gran escala a menos de 1,7 bpw manteniendo una fidelidad razonable frente al profesor original: en la evaluacion KL de 6 dominios, el modelo alcanza un KL medio de 0,1823 y un Top-1 del 86,74 % respecto a las logits del profesor FP8/FP4. La cuantizacion esta orientada al hardware AMD Strix Halo (gfx1151, arquitectura RDNA), lo que la convierte en una referencia practica para ejecutar modelos MoE grandes en GPUs integradas de AMD con memoria unificada.

La ficha describe la cuantizacion y su evaluacion; los datos de arquitectura, contexto e idiomas del modelo base no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214); cuantizacion HTR-W1.1 con trellis fraccional de cuarto de bit, generador rdna24 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 precision mixta: MoE enrutado a 1,6450 bpw de media (w13 gate+up 1,5539 bpw; w2 down 1,8273 bpw); backbone y shared_experts en K5/K4; draft DSpark-5 MTP a K2.00; Engram SSD lm4 a 4 bits; normas, routers y escalas en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors por shards (con manifest.json de SHA-256 y tamanos); no se indica GGUF |

## Arquitectura y entrenamiento

La cuantizacion parte de DeepSeek-V4.1-Flash-1214 y aplica un plan de asignacion de bits por capa (alloc_plan.json, etiqueta "HTR-W1.1-1.65bpw (Option 2: 14 Hot Fisher Layers Boosted)"). Catorce capas consideradas "Fisher-hot" (L01, L23, L27 y L29-L39) se recodifican con un plan w2 separado (media w13 K1.59, w2 K2.37), mientras que las otras 26 capas son identicas byte a byte a la release base de 1,55 bpw. Los histogramas de niveles K van de K1.00 a K2.50 en w13 y de K1.00 a K3.00 en w2.

Los componentes no modificados respecto a la release base son: backbone (dense/ y shared_experts/) con K5 en head, shared_experts, attn.{wq_a,wkv,wo_b} y engram.wkv, y K4 en attn.wq_b y attn.wo_a.g0..7; draft con 3 capas DSpark-5 MTP a K2.00; Engram SSD con tablas n-grama lm4 de 4 bits en L1 y L14 (aproximadamente 55,3 GB cada una); y unquantized/ con normas, routers y escalas en BF16/FP32. Se conservan hessians_dense/ y routing_stats.safetensors para permitir intercambios sin recalibracion. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el modelo base DeepSeek-V4.1-Flash-1214; las capacidades concretas del base no se detallan en la informacion disponible.
- Razonamiento, codigo, conocimiento factual y documentos largos: la evaluacion KL cubre explicitamente los dominios agentic, code, factual, reasoning, long-doc y multilingual, lo que confirma que el modelo conserva comportamiento en esas areas, aunque no se publican benchmarks de tarea.
- Capacidad agentica: se evalua un dominio agentic de 4k tokens, lo que sugiere soporte de flujos multi-paso, aunque no se documenta tool calling de forma explicita.
- Multilingue: existe un dominio multilingual de 2k tokens en la evaluacion; los idiomas concretos no se listan.
- Modo borrador (draft): incluye 3 capas DSpark-5 MTP, lo que habilita decodificacion especulativa en el modelo base.
- Engram SSD: tablas n-grama lm4 de 4 bits en L1 y L14, una innovacion de memoria de n-gramas del modelo base.

## Casos de uso

- Inferencia local en AMD Strix Halo: la cuantizacion esta disenada para gfx1151/RDNA con memoria unificada; el peso de 104,42 GiB del MoE enrutado y los 276 GB totales del repo encajan en configuraciones de memoria unificada de gran capacidad, permitiendo ejecutar un MoE de gran escala sin GPU discreta de datacenter.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye kld4_report.json con KL, NLL, PPL y solapamiento top-5 por dominio, lo que lo convierte en una referencia reproducible para investigar precision mixta y asignacion de bits por capa.
- Servicio de generacion de codigo en pipelines de desarrollo: el dominio code obtiene el mejor resultado de la evaluacion (KL 0,0510, Top-1 96,23 %), por lo que es el uso donde la cuantizacion pierde menos fidelidad respecto al profesor.
- Razonamiento y matematicas: el dominio reasoning presenta KL 0,0261 y Top-1 95,22 %, adecuado para tareas de razonamiento estructurado donde el margen de error frente al modelo completo es minimo.
- Procesamiento de documentos largos: el dominio long-doc de 8k tokens mantiene KL 0,0933 y Top-1 88,46 %, util para resumen y extraccion sobre contextos extensos.
- Flujos agenticos: el dominio agentic de 4k tokens obtiene KL 0,3191 y Top-1 82,87 %, aceptable para prototipos de agentes aunque con mayor deriva que otros dominios.
- Intercambio rapido de variantes: al conservar hessians_dense/ y routing_stats.safetensors, permite cambiar entre las releases de 1,55, 1,65 y 3,125 bpw sin recalibrar, util para desplegar distintas calidades segun recursos.

## Benchmarks y rendimiento

Evaluacion KL teacher-forced en float64 sobre el conjunto fijo eval_6domain_disjoint.npz (196.608 tokens, 68 pasadas, vocabulario de 129.280 tokens), vista estandar (todas las posiciones puntuadas, 196.540 tokens):

| Dominio | Tokens | KL mean | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 32.760 | 0,3191 | 1,6760 | 82,87 | 95,24 | 8,101 → 8,500 |
| Code 4k | 32.760 | 0,0510 | 0,2426 | 96,23 | 99,71 | 1,359 → 1,405 |
| Factual 2k | 32.752 | 0,2002 | 0,9223 | 84,79 | 98,20 | 3,716 → 4,307 |
| Reasoning 2k | 32.752 | 0,0261 | 0,1025 | 95,22 | 99,88 | 2,133 → 2,139 |
| Long-doc 8k | 32.764 | 0,0933 | 0,4235 | 88,46 | 98,42 | 3,022 → 3,223 |
| Multilingual 2k | 32.752 | 0,4041 | 1,4765 | 72,87 | 94,29 | 10,103 → 13,503 |
| 5-domain standard | 163.780 | 0,1549 | 0,7594 | 87,51 | 98,10 | 3,187 → 3,549 |
| 6-domain overall | 196.540 | 0,1823 | 0,8892 | 86,74 | 97,62 | 3,723 → 4,106 |

Vista overlap-free (182.043 tokens, excluyendo posiciones solapadas con el pack de calibracion):

| Dominio | Tokens | KL mean | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 22.537 | 0,3646 | 1,9426 | 81,66 | 94,68 | 8,970 → 9,762 |
| Code 4k | 30.117 | 0,0535 | 0,2618 | 96,00 | 99,70 | 1,379 → 1,430 |
| Factual 2k | 32.145 | 0,2009 | 0,9298 | 84,79 | 98,18 | 3,697 → 4,292 |
| Reasoning 2k | 32.651 | 0,0254 | 0,1002 | 95,26 | 99,90 | 2,094 → 2,097 |
| Long-doc 8k | 32.078 | 0,0941 | 0,4273 | 88,36 | 98,39 | 3,030 → 3,234 |
| Multilingual 2k | 32.515 | 0,4048 | 1,4765 | 72,79 | 94,27 | 10,218 → 13,665 |
| 5-domain standard | 159.506 | 0,1572 | 0,7698 | 87,32 | 98,06 | 3,229 → 3,603 |
| 6-domain overall | 182.043 | 0,1829 | 0,8837 | 86,62 | 97,64 | 3,664 → 4,076 |

Comparativa dentro de la familia de releases (mismo conjunto, profesor y arnes):

| Variante | bpw MoE enrutado | KL 6 dominios (estandar / overlap-free) | Top-1 % | Top-5 % |
|---|---:|---:|---:|---:|
| 1.55 bpw (base) | 1,55 | 0,2036 / 0,2055 | 86,02 | 97,33 |
| 1.65 bpw (este repo) | 1,6450 | 0,1823 / 0,1829 | 86,74 | 97,62 |
| K3Plus 3.125 bpw | 3,1250 | 0,0738 / 0,0695 | 92,47 | 99,20 |

## Requisitos de hardware

- VRAM estimada: 104,42 GiB solo para el MoE enrutado; el repositorio completo ocupa 276,0 GB, incluyendo backbone, draft y las tablas Engram SSD lm4 (aproximadamente 55,3 GB cada una). El total en memoria supera con holgura los 200 GB, por lo que no cabe en GPUs consumer discretas.
- GPU recomendadas: AMD Strix Halo (gfx1151, RDNA) con memoria unificada de gran capacidad, que es el objetivo explicito de esta cuantizacion. No se documentan requisitos para A100, H100 ni RTX 4090; estas ultimas no tienen VRAM suficiente para el conjunto completo.
- Cabe en consumer GPU: no en GPUs discretas de consumo; si en sistemas Strix Halo con memoria unificada amplia.
- Opciones de despliegue: el repo solo indica formato safetensors por shards; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI. La decodificacion especulativa con las capas DSpark-5 MTP es aplicable si el runtime del modelo base lo soporta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | bpw / precision | KL 6 dominios (estandar) | Top-1 % | Top-5 % | Licencia |
|---|---|---:|---:|---:|---:|---|
| DeepSeek-V4.1-Flash-1214-HTR-1.55BPW | Cuantizacion HTR-W1.1 | 1,55 | 0,2036 | 86,02 | 97,33 | MIT |
| DeepSeek-V4.1-Flash-1214-HTR-1.65BPW (este) | Cuantizacion HTR-W1.1 | 1,6450 | 0,1823 | 86,74 | 97,62 | MIT |
| DeepSeek-V4.1-Flash-1214-HTR-3.125BPW | Cuantizacion HTR-W1.1 K3/K4 asimetrica | 3,1250 | 0,0738 | 92,47 | 99,20 | MIT |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base FP8/FP4 | no disponible | referencia (profesor) | 100 | 100 | no disponible |

No se dispone de comparativas con cuantizaciones de otros esquemas (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,65 bpw introduce una perdida medible: KL medio de 0,1823 en 6 dominios y PPL que pasa de 3,723 a 4,106; el dominio multilingual es el mas afectado (PPL 10,103 → 13,503, Top-1 72,87 %), por lo que no es recomendable para tareas multilingues exigentes sin validacion previa.
- El dominio agentic muestra la mayor deriva (KL 0,3191, Top-1 82,87 %, PPL 8,101 → 8,500); en flujos multi-paso el error puede acumularse.
- La evaluacion es de divergencia KL frente al profesor, no de benchmarks de tarea (MMLU, HumanEval, GSM8K); no hay evidencia publicada de rendimiento en tareas estandar.
- El modelo base es FP8/FP4 y no se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto del base; deben asumirse los del modelo original.
- El repo ocupa 276,0 GB y el MoE enrutado 104,42 GiB, lo que restringe el despliegue a sistemas con memoria unificada o multi-GPU de gran capacidad.
- La licencia MIT se aplica al artefacto de cuantizacion; la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no aparece en la informacion proporcionada y debe verificarse antes de uso comercial.
- La cuantizacion esta optimizada para gfx1151/RDNA; en otras arquitecturas el rendimiento y la compatibilidad de los kernels HTR-W1.1 no estan garantizados.
- Solo se registran 61 descargas y 0 likes, por lo que el artefacto tiene validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release base 1.55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
- Release 3.125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
- Informe de evaluacion KL: kld4_report.json (en el repositorio)
- Manifiesto de shards: manifest.json (en el repositorio)
- Plan de asignacion de bits: alloc_plan.json (en el repositorio)
