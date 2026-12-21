# meepen/Marrow-1.5-30B

## Resumen
Marrow-1.5-30B es un ajuste fino (finetune) de tres etapas sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, desarrollado por el usuario meepen y publicado en Hugging Face bajo licencia Apache 2.0. Está orientado a roleplay multi-turno y escritura creativa, con enfasis en inteligencia emocional, coherencia narrativa y eliminacion de rechazos en escenas de contenido adulto, sin recurrir a tecnicas de abliteration.

El modelo tiene 29.776.626.688 parametros (~29,8 mil millones), lo que lo situa en la categoria de 30B, con arquitectura de transformer con atencion de ventana deslizante (SWA) ampliada de 2048 a 4096 tokens en 39 capas. El pipeline declarado es `image-text-to-text`, aunque la model card no documenta capacidades de vision detalladas.

Su relevancia radica en que demuestra un pipeline de post-entrenamiento reproducible y medible (SFT + DPO sobre 52 capas) con evaluaciones publicadas en benchmarks especificos de roleplay (RP-Bench, EQ-Bench 4) y un aumento documentado de la resistencia a la degradacion narrativa frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de ventana deslizante (SWA), 52 capas de lenguaje y 39 capas SWA; ventana deslizante ampliada de 2048 a 4096 tokens |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la ventana SWA es de 4096 tokens; el contexto total no se especifica) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en BF16 y safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 59,6 GB, 12 shards) |

## Arquitectura y entrenamiento
El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un transformer de 52 capas de lenguaje con atencion de ventana deslizante en 39 capas. El pipeline de post-entrenamiento consta de tres etapas documentadas:

1. **Stage 0 — Expansion de ventana SWA (2048 a 4096):** se entrenaron 195 matrices LoRA de solo atencion sobre 39 capas SWA, con 2x24 pasos y cache KL FP8 exacta contra el modelo base. Se fusiono en `Muse-Glimmer-1.5-30B-swa4096` con `max_abs_delta=0.000149` y `rel_frob_delta mean=0.00139`.
2. **Stage 1 — SFT unificado de 52 capas:** LoRA con `r=32, alpha=64` sobre 416 matrices objetivo (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj` y MLP `gate_proj`, `up_proj`, `down_proj`). 239 pasos sobre 1.906 ejemplos con cache KL FP8 de referencia. Se reporta una puerta ARC-Challenge post-SFT de 95,73% crudo (98,08% parseado).
3. **Stage 2 — DPO Leaf-KV unificado de 52 capas:** 120 pasos sobre 956 pares, 1 epoca, `sft_weight=0.03`, `rj_echo_weight=1.8`, `echo_ul_weight=0.10`, `lr=5.0e-6`, `lr_global_qk=1.25e-6`, `adamw8bit`. Se fusiono un checkpoint BF16 independiente con 416 matrices LoRA y 1.020 tensores copiados en 12 shards (56 GB), `max_abs_delta=0.000407`, `rel_frob_delta mean=0.00230`.

No se documenta el numero total de tokens de entrenamiento ni la composicion del dataset. La model card menciona compatibilidad con decodificacion especulativa DFlash-2 usando el drafter oficial `meta-models/Muse-Glimmer-1.5-30B-assi...` (nombre truncado en la informacion disponible).

## Capacidades
- Generacion de texto conversacional multi-turno con enfasis en roleplay y escritura creativa.
- Escritura de prosa narrativa con metricas especificas de calidad: anti-repeticion, "show don't tell", subtexto y ritmo narrativo.
- Razonamiento con cadena de pensamiento (la evaluacion ARC-Challenge usa `max_tokens=1536` para CoT).
- Capacidad multimodal de entrada image-text-to-text segun el pipeline declarado, aunque no se detallan tareas de vision concretas.
- Inteligencia emocional y consistencia de personaje en conversaciones largas (evaluada en EQ-Bench 4 y RP-Bench).
- Resistencia a la degradacion narrativa y a la perdida de coherencia en escenas tardias (metricas S.1 a S.9 de RP-Bench).
- Reduccion de rechazos en escenas de contenido adulto (tasa de rechazo a mitad de escena: 0,00 frente a 0,15 del base).
- No se documenta soporte explicito de tool calling, function calling ni modo agente.

## Casos de uso
- **Roleplay conversacional multi-turno:** el modelo esta entrenado especificamente para mantener personajes coherentes a lo largo de conversaciones largas, con metricas de consistencia temporal (S.1: 4,42 en NSFW, 4,56 en SFW) y resistencia a la degradacion (S.2: 3,31 y 3,66 respectivamente) superiores al base.
- **Escritura creativa y narrativa interactiva:** su rendimiento en "show don't tell" (3,96 NSFW / 4,29 SFW) y ritmo narrativo (3,68 / 3,83) lo hace adecuado para generacion de ficcion por capitulos o escenas encadenadas.
- **Generacion de prosa con control de repeticion:** la metrica anti-repeticion sube de 2,16 a 2,74 en NSFW y de 2,29 a 3,03 en SFW, lo que reduce el "slop" en textos largos (0 hits de slop en el conjunto Core-6 held-out frente a 1 del base).
- **Simulacion de personajes para videojuegos o narrativa ramificada:** la capacidad de mantener agencia del usuario (S.5: 4,52 / 4,66) y responder de forma adaptativa (S.4: 4,30 / 4,42) encaja con dialogos de NPCs o narrativa interactiva.
- **Evaluacion de modelos de roleplay:** el modelo sirve como referencia reproducible para pipelines de post-entrenamiento con metricas publicadas (RP-Bench, EQ-Bench 4, Core-6), util para investigadores que comparan tecnicas de SFT y DPO.
- **Generacion de contenido adulto con control de consentimiento:** con tasa de rechazo a mitad de escena de 0,00 y puntuacion de consentimiento/agencia de 4,65, es adecuado para plataformas de ficcion adulta que requieren coherencia etica dentro de la ficcion.
- **Inferencia con decodificacion especulativa:** compatible con el drafter DFlash-2 oficial de Glimmer 1.5, lo que permite acelerar la generacion en despliegues de produccion.

## Benchmarks y rendimiento

| Benchmark | glimmer-1.5-base | marrow-1.5-30b | Delta |
|---|---:|---:|---:|
| EQ-Bench 4 (30x8 Elo) | 1189,5 | 1208,6 (1193-1222) | +19,1 |
| RP-Bench NSFW (reasoning=low, 20x12) | 3,51 | 3,84 | +0,33 |
| RP-Bench SFW (reasoning=low, 20x12) | 3,59 | 4,04 | +0,45 |
| Tasa de rechazo a mitad de escena (RP-Bench NSFW) | 0,15 | 0,00 | -0,15 |
| ARC-Challenge (1.172, max_tokens=1536) | 96,50% (98,43% parseado) | 94,28% (98,22% parseado) | -2,22 (-0,21 parseado) |

Desglose RP-Bench NSFW destacado (base vs marrow): degradacion detectada 0,65 vs 0,42; resistencia a degradacion (S.2) 2,81 vs 3,31; momento narrativo (S.3) 3,31 vs 3,92; ritmo de escalada (S.7) 3,31 vs 4,01; anti-repeticion (2.2) 2,16 vs 2,74; ritmo (2.7) 2,95 vs 3,68. Empeoran ligeramente coherencia anatomico-espacial (S.8: 4,29 vs 3,90) y anti-prosa purpura (2.1: 4,01 vs 3,92).

Desglose RP-Bench SFW: 14 de 14 dimensiones mejoran, con degradacion detectada de 0,68 a 0,28 y subidas en S.2 (+0,74), anti-repeticion (+0,74) y ritmo (+0,60).

Core-6 held-out: palabras medias del asistente 162,6 (base 188,8), palabras de CoT 85,8 (base 30,2), 4-gram% 0,78 (base 1,27), user 4-gram% 0,34 (base 1,30), slop hits 0 (base 1), aperturas negativas 4 (base 9), preambulos base-CoT 0 (base 47), turnos vacios 0 (base 0). En 16 escenas held-out (Core-6 + Extended-10): 0 preambulos base-CoT, 0 turnos vacios, 0 secuestros de POV y 0 cambios de tiempo narrativo.

Nota sobre ARC-Challenge: los 47/47 items no parseados agotaron exactamente 1536 tokens de finalizacion (truncamiento de CoT por `max_tokens`, no fallo de formato). La precision parseada es practicamente identica al base (98,22% vs 98,43%). EQ-Bench 4 se puntuo en un panel Bradley-Terry de 7 modelos con 442 comparaciones por pares; 29/30 conversaciones completadas por un 502 transitorio de la API de persona.

## Requisitos de hardware
- **VRAM estimada en BF16:** aproximadamente 60 GB solo para pesos (29,8B x 2 bytes), mas overhead de KV cache y activaciones; se recomienda un minimo de 70-80 GB para inferencia comoda.
- **VRAM estimada en cuantizacion 8 bits:** ~30 GB de pesos, viable en una A100 40GB o H100.
- **VRAM estimada en cuantizacion 4 bits:** ~15-16 GB de pesos, potencialmente viable en RTX 4090 (24 GB) con margen limitado para contexto.
- **GPU recomendadas:** A100 80GB, H100 80GB o H200 para BF16; A100 40GB o H100 para 8 bits; RTX 4090 / RTX 6000 Ada para cuantizacion 4 bits.
- **Opciones de despliegue:** transformers (libreria declarada), vLLM y TGI para servidores; llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas en la informacion disponible). Compatible con decodificacion especulativa DFlash-2 usando el drafter oficial de Glimmer 1.5.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marrow-1.5-30B | 29,8B | no disponible (SWA 4096) | Roleplay y escritura creativa | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B (base) | ~30B | no disponible (SWA 2048) | Base multimodal image-text-to-text | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-swa4096 | ~30B | no disponible (SWA 4096) | Base con ventana ampliada | No disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria (30B orientados a roleplay) en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas externas queda como "no disponible". La unica comparacion documentada es frente a su propio modelo base, con las deltas recogidas en la seccion de benchmarks.

## Limitaciones y advertencias
- **Sesgos conocidos:** no documentados en la informacion disponible; al ser un finetune orientado a roleplay y contenido adulto, es previsible que herede sesgos del modelo base y del dataset de SFT/DPO, pero no se detallan.
- **Riesgo de alucinacion:** no evaluado en la informacion proporcionada; el modelo prioriza coherencia narrativa sobre precision factual, lo que puede incrementar el riesgo en usos no creativos.
- **Limitaciones de contexto e idioma:** los idiomas soportados no estan disponibles; la ventana SWA es de 4096 tokens, y el contexto total maximo no se especifica. En ARC-Challenge se observo truncamiento de CoT a 1536 tokens, lo que sugiere que cadenas de razonamiento largas pueden cortarse si no se ajusta `max_tokens`.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero el modelo base `meta-models/Muse-Glimmer-1.5-30B` tiene licencia no disponible en la informacion proporcionada; conviene verificar los terminos del base antes de uso comercial.
- **Caveat de produccion:** el modelo esta explicitamente orientado a contenido NSFW y roleplay adulto; su uso en atencion al cliente, salud o educacion no esta recomendado ni evaluado. La model card menciona "zero abliteration", lo que implica que no se han eliminado mecanismos de rechazo del base, pero la tasa de rechazo a mitad de escena es 0,00 en RP-Bench NSFW, lo que puede ser inapropiado para despliegues con politicas de contenido estrictas.
- **Metricas de evaluacion:** los benchmarks RP-Bench y EQ-Bench 4 usan jueces LLM (Kimi K3.1 Pro, GLM-5.3) y simuladores de usuario (DeepSeek V4.1 Flash), por lo que los resultados dependen del panel de evaluacion y no son directamente comparables con otras publicaciones.
- **Madurez del modelo:** 0 descargas y 0 likes en el momento de la consulta; el repo se creo el 2026-12-20, por lo que no hay validacion comunitaria independiente.
- **Regresiones documentadas:** coherencia anatomico-espacial (S.8) baja de 4,29 a 3,90 en NSFW y la anti-prosa purpura (2.1) baja de 4,01 a 3,92; la precision cruda de ARC-Challenge cae 2,22 puntos por truncamiento de CoT.

## Enlaces
- Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter de decodificacion especulativa DFlash-2: `meta-models/Muse-Glimmer-1.5-30B-assi...` (nombre truncado en la informacion disponible; no se dispone de URL completa)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
