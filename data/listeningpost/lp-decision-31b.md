# listeningpost/LP-Decision-31B

## Resumen
LP-Decision-31B es un modelo de decisión tipado desarrollado por Listening Post, construido mediante ajuste completo (full-parameter FSDP2) sobre google/gemma-4-31B-it. Resuelve un problema concreto: servir un motor de decisión comercialmente seguro con un único backbone de 31,27B parámetros, un adaptador LoRA de "thinking toggle" de 1,50B y un drafter especulativo MTP de 0,47B, sumando 33,24B parámetros únicos servidos (por debajo del límite de 35B) y sin descargas externas de pesos en tiempo de ejecución.

El modelo combina dos sistemas: System 1 (backbone completo de 31,27B en FP8 con contexto de 128k, chunking de MLP y gather global de KV) y System 2 (LoRA rank-192/96 sobre todas las capas más drafter MTP), activado por un router analítico de 0,04 ms para peticiones analíticas de menos de 200 palabras. La licencia Apache-2.0 y la ausencia de dependencias externas lo hacen relevante para despliegues en producción con requisitos de cumplimiento estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B) con backbone FSDP2 de 60 capas, LoRA de thinking toggle y drafter MTP especulativo |
| Parametros totales | 33,24B únicos servidos (31,27B backbone + 1,50B LoRA + 0,47B MTP) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | FP8 (backbone) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards, 61,4 GB en disco) |

## Arquitectura y entrenamiento
El backbone System 1 es un Gemma 4 31B ajustado con FSDP2 sobre las 60 capas sin congelar, con 30,70B parámetros de texto, 0,58B de torre de visión no usada y 1,38M de parámetros de readout/dials. Se entrenó con casos multidominio descontaminados, enriquecidos con 53.954 distribuciones de probabilidad continuas post-thinking, usando ListNet ranking loss, Soft-F1/cardinalidad por caso completo, KL anclada a oro con calibración Brier y permutación del 100% del orden de opciones. Incluye chunking de MLP denso (8.192 tokens) y gather de KV global por spans virtuales (327.680 filas) para evitar picos de VRAM en contexto largo.

System 2 añade un LoRA de rank 192 en las matrices `.self_attn.` y `.mlp.` de las 60 capas, rank 96 en `embed_tokens` y deltas 1D exactos de RMSNorm (411 pares 2D y 54 deltas 1D). Se activa mediante un router analítico L58 (tau_anal=0,88, tau_lp=0,74) con presupuestos adaptativos (960/1344 tokens), decodificación especulativa MTP de 5 tokens, rescate forzado con etiquetas channel y fusión log-lineal calibrada (T=1,8, w=0,72 en parada natural y 0,60 en cierre forzado).

## Capacidades
- Generación de texto y razonamiento analítico con modo thinking activable mediante router.
- Clasificación y decisión tipada con opciones múltiples y calibración de confianza.
- Tool calling y automatización (área Tools & Automation con 89,99 raw / 88,49 chance-corrected).
- Razonamiento multi-paso y agentes con presupuestos adaptativos de tokens.
- Comprensión de lenguaje (84,06 raw) y recuperación/clasificación (81,25 raw).
- Capacidad de visión presente en el backbone (0,58B de torre) aunque marcada como no usada en el cómputo servido.
- Caché de prefijo causal para documentos largos (4,13x de mejora en tiempo total con 15 preguntas sobre 8.192 tokens).
- Reparaciones en CPU sin GPU: override de política, recalibración de confianza, supresión de trampas de encuadre y rollback atómico en 45 µs.

## Casos de uso
- Atención al cliente automatizada: gestión de conversaciones multi-turno con hasta 128k tokens de contexto, con latencia mediana de 58,5 ms y sin errores en 140.620 peticiones.
- Clasificación y enrutamiento de tickets: el modelo produce decisiones tipadas con calibración Brier y Soft-F1, adecuado para pipelines que requieren probabilidades fiables.
- Análisis de contratos y documentos largos: la caché de prefijo causal procesa un contrato de 18 páginas (8.192 tokens) una sola vez y responde 15 preguntas con 6,3x menos latencia por pregunta.
- Automatización de herramientas y agentes: soporta tool calling con hasta 300 ramas ToolRet y presupuestos adaptativos, integrándose en flujos de CI/CD y orquestadores.
- Cumplimiento y override de políticas: el motor de reparación en CPU permite sobrescribir políticas de cliente (0% a 100%) con 3,05 s y 2,36 GB de RAM pico, sin GPU.
- Despliegue en hardware de consumo profesional: cabe en una única RTX PRO 6000 Blackwell de 96 GB con 0 OOMs, y es compatible con AMD Framework Desktop de 128 GB.
- Sistemas de decisión con requisitos de auditoría: rollback atómico de 45 µs y sidecar de 182 bytes para recalibración permiten trazabilidad y reversión inmediata.

## Benchmarks y rendimiento

| Area | Raw | Chance-Corrected Skill | Coverage |
|---|---:|---:|---:|
| Knowledge & Reasoning | 75,00 | 69,63 | 100,0% |
| Language Understanding | 84,06 | 77,10 | 100,0% |
| Retrieval & Classification | 81,25 | 76,87 | 100,0% |
| Tools & Automation | 89,99 | 88,49 | 100,0% |
| Arts & Human Taste | 80,81 | 68,27 | 100,0% |
| Public Decision Index 0.3 (completo 33,24B) | 81,91 | 76,32 | 100,0% |
| Standalone System-1 Fast Only (31,27B) | 81,01 | 75,20 | 100,0% |

Latencia en 1x RTX PRO 6000 (140.620 peticiones, batch_size=1): p50 58,51 ms, p80 220,57 ms, mean 625,55 ms, 0 OOMs, 0 errores. Muestra estratificada de 2.000 filas: p50 92,25 ms, p80 847,69 ms, mean 792,64 ms.

## Requisitos de hardware
- VRAM estimada: modelo en FP8 con 33,24B parámetros únicos; cabe en 96 GB con KV cache de 1,44 GB para 8.192 tokens en 60 capas (50 sliding + 10 global).
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), validada con 0 OOMs en 140.620 peticiones.
- Compatibilidad adicional: AMD Framework Desktop de 128 GB (informe de compatibilidad disponible).
- No cabe en GPU de consumo estándar (RTX 4090 de 24 GB) en FP8 completo; se requeriría cuantización adicional no documentada.
- Opciones de despliegue: safetensors con FSDP2; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 58,5 ms, p80 220,6 ms, mean 625,6 ms en batch_size=1; reparaciones en CPU con 2,36 GB de RAM pico y 0 GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LP-Decision-31B | 33,24B únicos | 128k | Apache-2.0 | Hugging Face (listeningpost) |
| google/gemma-4-31B-it (base) | 31B | No disponible | No disponible | Hugging Face |
| Configuración previa de Listening Post (dual-model) | 62,60B | No disponible | No disponible | No disponible |

El modelo reduce un 46,9% los parámetros únicos frente a la configuración dual anterior de 62,60B, manteniendo cobertura del 100% y añadiendo el modo thinking y el drafter especulativo.

## Limitaciones y advertencias
- El modelo está especializado en decisiones tipadas; su rendimiento en generación abierta no está documentado en la información disponible.
- Los idiomas soportados no están especificados; no se garantiza cobertura multilingüe más allá del inglés.
- La torre de visión (0,58B) está presente pero marcada como no usada en el cómputo servido; las capacidades visuales no están verificadas.
- El modo thinking se activa solo en peticiones analíticas de menos de 200 palabras mediante router; fuera de ese umbral no se aplica.
- Requiere hardware de gama profesional (96 GB VRAM) para el despliegue completo en FP8; no hay cuantizaciones alternativas documentadas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-31B-it tiene su propia licencia no detallada en la información proporcionada.
- Riesgo de alucinación no cuantificado; la calibración Brier y la recalibración de confianza mitigan parcialmente el problema en tareas de decisión.
- El repositorio tiene 0 descargas y 2 likes, sin validación comunitaria extensa.

## Enlaces
- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
