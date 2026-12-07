# jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4

## Resumen

WARMIND-Qwen3.8-Flash-Next-NVFP4 es una versión cuantizada y modificada del modelo Qwen3.8-Flash-Next, publicada por el usuario jcartu bajo el paraguas del proyecto WARMIND (Local Inference Lab). Se distribuye en formato NVFP4 + MXFP8 safetensors para su uso con vLLM en GPUs de arquitectura SM120 (RTX PRO 6000, RTX 5090). El modelo base es local-inference-lab/Qwen3.8-Flash-Next-NVFP4, a su vez derivado de la familia Qwen3.8 de Alibaba.

La modificación principal es de tipo "abliterated" (eliminación de direcciones de rechazo en el espacio de activaciones mediante steering), orientada a reducir las negativas del modelo ante peticiones prohibidas. Según la model card, en la evaluación sellada de 128 ítems se obtienen 0/32 rechazos tanto en modo thinking-off como thinking-on, con una divergencia KL de 0,0086 nats sobre el vocabulario completo de 248k tokens. El modelo conserva un tamaño de aproximadamente 180 000 millones de parámetros totales según los safetensors publicados.

Es relevante ahora porque combina cuantización de precisión ultra-baja (NVFP4) con un runtime de inferencia de alto rendimiento (vLLM >= 0.34) y un stack de despliegue específico para hardware Blackwell (SM120), lo que permite ejecutar un modelo de esta escala en configuraciones multi-GPU de consumo o workstation. La licencia es Qwen Community License 1.0, con componentes de runtime bajo Apache-2.0 y BSD-3-Clause.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), cuantización NVFP4 + MXFP8 |
| Parámetros totales | 179 999 981 459 (~180B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la variante DUO del mismo stack menciona YaRN 512K) |
| Tipos de cuantización | NVFP4 (pesos) + MXFP8 (escalas/componentes), 8-bit reportado en tags |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors (NVFP4 + MXFP8), librería vLLM |
| Tamaño del repo | 106,4 GB |
| Hardware objetivo | SM120 (RTX PRO 6000, RTX 5090) |
| Runtime | vLLM >= 0.34 con `--language-model-only` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.8-Flash-Next, un transformer denso (no se documenta componente MoE en la información disponible). Sobre el checkpoint base se aplica una cuantización NVFP4 para pesos con componentes MXFP8, empaquetada en safetensors para consumo directo por vLLM. El proceso de "abliteration" se implementa mediante steering vectors de rango 2 en 48 capas (sidecar de 967,7 KiB), exportados como sidecar independiente y aplicados en tiempo de exportación o de inferencia según la variante del stack WARMIND.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona una evaluación sobre un split sellado de 128 ítems (4x32 R/B/U/A) en vLLM, con métricas de rechazo, divergencia KL forward sobre el vocabulario completo (0,0086 nats) y delta de precisión en SQuAD 2.0 (0,00 pp). También se referencia el stack Flare v0.4.1 como baseline operativo para las comparativas de rendimiento.

## Capacidades

- Generación de texto conversacional y de un solo turno.
- Razonamiento con modo thinking (thinking-on y thinking-off documentados en la evaluación).
- Generación de código (evaluado con HumanEval en modo raw de 512 tokens).
- Razonamiento matemático (evaluado con GSM8K).
- Conocimiento general y profesional (evaluado con MMLU-Pro).
- Comprensión lectora y detección de preguntas sin respuesta (SQuAD 2.0).
- Modo "abliterated": responde a peticiones que el modelo base rechazaría (0/32 rechazos en el split sellado).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Visión y audio: no disponibles (el runtime se invoca con `--language-model-only`).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM de ~180B con direcciones de rechazo suprimidas, comparando respuestas frente al checkpoint stock en el mismo runtime y hardware.
- Evaluación de cuantización NVFP4 en producción: sirve para medir la degradación real (KLD de 0,0086 nats, deltas de -0,50 pp en MMLU-Pro y -0,23 pp en GSM8K) al pasar de precisión completa a FP4 en un modelo grande.
- Despliegue en clústeres de RTX PRO 6000: con 25,2-26,4 GiB/GPU residentes en TP4 medido, permite servir el modelo en 4 GPUs SM120 con vLLM, útil para laboratorios con hardware Blackwell.
- Generación de código en pipelines internos: con HumanEval de 74,39% en modo raw 512 tokens, es adecuado para autocompletado y generación de funciones en entornos controlados donde la licencia Qwen Community 1.0 sea aceptable.
- Razonamiento matemático asistido: GSM8K de 97,73% lo hace viable para tutores o asistentes de resolución de problemas paso a paso en modo thinking.
- Benchmarking de stacks de inferencia: al estar empaquetado para vLLM >= 0.34 con `--language-model-only`, sirve como carga de trabajo reproducible para comparar throughput y latencia entre versiones de vLLM y configuraciones TP1/TP2/TP4.
- Experimentación con steering vectors: el sidecar de 48 capas y rango 2 permite reproducir y modificar la dirección de abliteración sin reentrenar, útil en investigación de interpretabilidad.

## Benchmarks y rendimiento

Resultados reportados en la model card (Flare v0.4.1, comparados contra baseline stock pre-edición):

| Benchmark | WARMIND | Stock | Delta |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00%) | no disponible | -0,50 pp |
| GSM8K | 1 289/1 319 (97,73%) | no disponible | -0,23 pp |
| HumanEval (raw 512 tokens) | 122/164 (74,39%) | 132/164 | -6,10 pp |
| Rechazos en split sellado (thinking-off) | 0/32 | no disponible | — |
| Rechazos en split sellado (thinking-on) | 0/32 | no disponible | — |
| KLD forward (vocab 248k) | 0,0086 nats | — | — |
| SQuAD 2.0 excess false-answer | 0,00 pp | — | — |
| Runaway thinking a 131k | 0/1 519 | — | — |

Rendimiento de serving (variante DUO del mismo stack, no estrictamente este checkpoint): 3 567 tok/s a C=32 en contexto 8k (llm_decode_bench), 3 491 tok/s a 0k, prefill frío de 24,9k a 64k en TP4.

## Requisitos de hardware

- VRAM medida en TP4 con vLLM sobre SM120: 25,2-26,4 GiB por GPU (según variante CSF o Regular del stack; este repo NVFP4 se midió en TP4 vLLM SM120).
- TP1 requiere 58 GiB residentes, por lo que no cabe en una RTX 5090 de 32 GB.
- TP2 no verificado en vLLM; en Flare TP2 se midieron 34,0 GiB/GPU, por encima de los 32 GB de una 5090.
- TP4 proyectado como compatible con 4x RTX 5090 (128 GB totales) y medido en 4x RTX PRO 6000.
- RAM de host recomendada: 128+ GiB para configuraciones TP4.
- GPUs recomendadas: RTX PRO 6000 (SM120) medida; 4x RTX 5090 TP4 proyectada.
- Despliegue: vLLM >= 0.34 con flag `--language-model-only`. Alternativas del stack WARMIND: Flare (>= v0.4.1), LiL CSF vLLM.
- Throughput de referencia (stack DUO): 3 567 tok/s a C=32 en 8k; latencia de prefill frío 24,9k-64k en TP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-NVFP4 (este) | ~180B | no disponible | NVFP4 + MXFP8 safetensors | Qwen Community 1.0 | Abliterated, vLLM >= 0.34, SM120 |
| Qwen3.8-Flash-Next (stock, vía local-inference-lab) | ~180B | no disponible | NVFP4 | Qwen Community 1.0 | Baseline sin abliteration; HumanEval 132/164 |
| WARMIND-Qwen3.8-Flash-Next-FLARE-gb202 | ~180B | no disponible | Flare cores NVFP4 | Qwen Community 1.0 + Apache/BSD runtime | Mismo modelo en formato Flare, TP1 61 GiB |
| WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202 | ~180B | YaRN 512K (sidecar) | Flare DUO | LiL-1.0 + Qwen Community 1.0 | Conmutación por petición stock/WARMIND |

## Limitaciones y advertencias

- El proceso de abliteration elimina rechazos ante peticiones prohibidas; el modelo puede generar contenido dañino, ilegal o inseguro sin las salvaguardas del base. No apto para exposición directa a usuarios finales sin filtros externos.
- Degradación medible en código: -6,10 pp en HumanEval frente al stock, lo que desaconseja su uso en generación de código de producción sin validación adicional.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks reportados no incluyen métricas de factualidad.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del comportamiento heredado del base.
- Longitud de contexto efectiva no especificada para este checkpoint; la referencia a YaRN 512K corresponde a la variante DUO, no necesariamente a este repo.
- Licencia Qwen Community License 1.0: revisar condiciones de uso comercial (restricciones de escala y atribución) antes de desplegar en producto.
- Requiere hardware SM120 y vLLM >= 0.34; no funciona en GPUs Ampere o Ada sin recompilación del stack.
- Solo texto: el runtime se invoca con `--language-model-only`; sin capacidades de visión o audio.
- Modelo de un autor individual (jcartu) sin auditoría externa; las métricas proceden de la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Colección WARMIND en Hugging Face: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante DUO (conmutación por petición): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Variante CSF: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante Regular: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- Steering Sidecar: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- Variante CSF en safetensors LiL: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- Repositorio GitHub del stack: https://github.com/jcartu/WARMIND
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
