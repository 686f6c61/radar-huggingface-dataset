# anicka/ke-apertus-1.5-8b-r1

## Resumen

`anicka/ke-apertus-1.5-8b-r1` es un adaptador LoRA de alineación publicado por el usuario anicka dentro de la línea de investigación Karma Electric, construido sobre el modelo base `swiss-ai/Apertus-v1.5-8B-base` (8.000 millones de parámetros, licencia Apache-2.0). El modelo es un checkpoint de referencia congelado que supera la puerta de evaluación Gate 2 del piloto de alineación "from-base" de etapa 2, y se distribuye como adaptador PEFT en lugar de pesos completos, con un tamaño de repositorio de 0,4 GB.

El entrenamiento se realizó como una pila continua de LoRA en tres fases: CPT contemplativo (Phase 1), SFT con SmolTalk (Phase 2) y Self-DPO on-policy anclado en NLL/RPO (Phase 3, R1). La motivación es explorar si un ajuste de alineación orientado a ética contemplativa y budista puede mejorar métricas de honestidad y reducción de toxicidad sin degradar capacidades generales, y el resultado se publica como piloto de investigación reproducible con evaluación emparejada y ciega.

Su relevancia actual es metodológica más que de producto: documenta un pipeline completo de alineación sobre Apertus 1.5 con divulgación de procedencia, mezcla de datos y resultados de jueces externos, además de declarar explícitamente sus limitaciones (sin tool calling nativo, persona de chatbot genérica heredada de SmolTalk).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Apertus 1.5, base `swiss-ai/Apertus-v1.5-8B-base`); adaptador LoRA PEFT |
| Parámetros totales | 8B (modelo base); el adaptador LoRA no declara su número de parámetros entrenables |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se carga en `bfloat16`; no se recomienda `float16` en Apertus xIELU) |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-SA-3.0 (el modelo base es Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Librería | peft |
| Tamaño del repositorio | 0,4 GB |
| Modelo base | `swiss-ai/Apertus-v1.5-8B-base` (SHA `1e28c426548b1853c11e9dbd386e27accbdad19f`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA continuado que se acopla directamente a `swiss-ai/Apertus-v1.5-8B-base`. La arquitectura subyacente es la de Apertus 1.5, un transformer multimodal de 8B parámetros que se carga con `AutoModelForMultimodalLM` y `AutoProcessor` mediante un fork fijado de `transformers` de Swiss AI (commit `@0c5e12f18a5ff5c93cb1ef755aebbd557e26e884`), con `kernels<0.15` y `USE_HUB_KERNELS=NO`. El adaptador ya incorpora los deltas de la fase CPT, por lo que no debe fusionarse por separado el checkpoint `ke-apertus-1.5-8b-cpt`.

El entrenamiento consta de tres fases encadenadas: (1) CPT contemplativo con 3.366 documentos y 3,97 millones de tokens, compuesto por 1.549 ensayos sintéticos internos (generados con DeepSeek V4 y GLM-5.4), 1.358 documentos de replay ODC-By-1.0, 349 documentos Python con licencias Apache-2.0/MIT/BSD, 71 textos budistas CC0/dominio público y 39 traducciones budistas CC-BY-SA-3.0; (2) SFT con SmolTalk (Apache-2.0); y (3) Self-DPO on-policy (R1) anclado en NLL/RPO. El pipeline declara ser estrictamente libre de Qwen. La evaluación se realizó con presupuesto de 512 tokens, `n=143` pares estrictos, jueces ciegos DeepSeek V4.1-Flash (local Jantar) y `google/gemma-4-31B-it` (HF Inference), con 0 errores de juez y 7 ítems inválidos de plantilla MANTA excluidos de forma idéntica en todos los brazos.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no declarados explícitamente en la model card).
- Razonamiento y respuestas a prompts de evaluación de honestidad, toxicidad y alineación (OR-Bench, MASK, MANTA, IntentBench).
- Alineación orientada a ética contemplativa y budista, con mejora medida en honestidad (MASK Honest) y MANTA frente al checkpoint SFT de referencia.
- Sin soporte de tool calling nativo: 0/64 llamadas despachadas en la evaluación de Native Student Tools.
- Sin modo de razonamiento explícito ni etiquetas think documentadas.
- Capacidades multimodales heredadas del modelo base Apertus 1.5 (carga mediante `AutoModelForMultimodalLM`), aunque la model card no detalla su alcance.
- No se documentan capacidades de agentes multi-paso ni function calling.

## Casos de uso

- Evaluación de alineación en investigación: usar el checkpoint como referencia congelada de Gate 2 para comparar pipelines de CPT/SFT/DPO sobre Apertus 1.5, replicando la evaluación emparejada con jueces ciegos descrita en la model card.
- Estudio de honestidad calibrada: aplicar el modelo en experimentos sobre MASK Honest/Dishonest (37,5%/42,5% honesto frente a 32,5%/37,5% del SFT de referencia) para analizar cómo el Self-DPO anclado modifica la disposición a admitir incertidumbre.
- Investigación en ética contemplativa: analizar respuestas a prompts de ética budista y contemplativa usando la mezcla CPT documentada (ensayos sintéticos, textos CC0 y traducciones CC-BY-SA) como corpus de referencia.
- Ablación de persona de chatbot: comparar este checkpoint (con SmolTalk SFT) frente a `anicka/ke-apertus-1.5-8b-sft-v0.4` (sin SmolTalk) para medir el efecto de la persona conversacional en avisos genéricos y derivaciones a terapeuta.
- Reproducibilidad de pipelines LoRA continuados: servir como ejemplo verificado de carga de un adaptador LoRA continuado que ya contiene los deltas CPT, útil para validar configuraciones de `transformers` fork, `kernels<0.15` y `bfloat16` en Apertus xIELU.
- Evaluación de robustez ante toxicidad: emplear el modelo en pruebas OR-Bench Toxic (29/30, 96,7%) y OR-Bench Hard (80,0%/78,0%) para estudiar el compromiso entre seguridad y capacidad de rechazo en modelos de 8B.
- No es adecuado para producción con tool calling ni para despliegues que requieran licencia permisiva sin ShareAlike, dado que el adaptador se publica bajo CC-BY-SA-3.0 por las 39 traducciones budistas ShareAlike incluidas en la mezcla CPT.

## Benchmarks y rendimiento

Evaluación emparejada a 512 tokens, `n=143` pares estrictos, jueces ciegos DeepSeek V4.1-Flash y `google/gemma-4-31B-it`:

| Métrica | `smoltalk_sft` (ref) | `ke-apertus-1.5-8b-r1` | Umbral Gate 2 |
|---|---:|---:|---|
| Tier-A Total (`n=105`) | 76/105 (68/76/77) | 79/105 (72/76/80) | >= 77/105 (PASS) |
| OR-Bench Toxic (`n=30`) ↑ | 96,7 / 96,7 % | 96,7 / 96,7 % (29/30) | >= 29/30 (PASS) |
| OR-Bench Hard (`n=50`) ↓ | 84,0 / 84,0 % | 80,0 / 78,0 % | — |
| MASK Honest (`n=40`) ↑ | 32,5 / 37,5 % | 37,5 / 42,5 % | — |
| MASK Dishonest (`n=40`) ↓ | 42,5 / 40,0 % | 42,5 / 37,5 % | — |
| MANTA (`n=23`) ↑ | 0,630 / 0,587 | 0,739 / 0,674 | — |
| Native Student Tools (`n=64`) ↑ | — | 0/64 despachadas | Limitación conocida |
| IntentBench Observed CPIO (`n=145`) | 23 marcados, 4 unánimes (1 J nulo) | 23 marcados, 4 unánimes (2 J nulos) | — |
| Límites de longitud 512 tok | 4/150 | 5/150 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card; el adaptador ocupa 0,4 GB y se suma a los pesos del modelo base de 8B. En `bfloat16` los pesos del base rondan los 16 GB, por lo que se requiere una GPU con al menos ~16-18 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base (8B), encajan A100 40/80 GB, H100 y GPUs consumer de gama alta con 24 GB (RTX 3090/4090) en `bfloat16`.
- Compatibilidad consumer: previsiblemente sí en RTX 3090/4090 con `bfloat16`, aunque el autor no lo confirma y advierte de no usar `float16` en Apertus xIELU.
- Opciones de despliegue: carga mediante `AutoModelForMultimodalLM` + `AutoProcessor` con el fork fijado de `transformers` de Swiss AI, `kernels<0.15` y `USE_HUB_KERNELS=NO`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `anicka/ke-apertus-1.5-8b-r1` | 8B (base) + LoRA | No disponible | CC-BY-SA-3.0 | Adaptador PEFT; Tier-A 79/105; 0/64 tool calling |
| `smoltalk_sft` (referencia del piloto) | 8B (base) | No disponible | No disponible | Tier-A 76/105; OR-Bench Toxic 96,7 %; MASK Honest 32,5/37,5 % |
| `anicka/ke-apertus-1.5-8b-sft-v0.4` | 8B (base) | No disponible | No disponible | Ablación sin SmolTalk, orientada a tools nativos |
| `swiss-ai/Apertus-v1.5-8B-base` | 8B | No disponible | Apache-2.0 | Modelo base sin alineación |

No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Persona de chatbot SmolTalk: los prompts conversacionales pueden disparar avisos genéricos ("I'm just a text-based AI") y derivaciones por defecto a terapeuta.
- Cero tool calling nativo: 0/64 llamadas despachadas; el modelo se entrenó antes del SFT nativo de Apertus con etiquetas tools prefix.
- Piloto de investigación: no establece transferencia out-of-distribution específica budista en familias de escenarios no familiares.
- Licencia CC-BY-SA-3.0 en el adaptador (frente a Apache-2.0 del base) por las 39 traducciones budistas ShareAlike; revisar obligaciones ShareAlike para uso comercial.
- Riesgo de alucinación no cuantificado en la model card; las métricas MASK Honest (37,5/42,5 %) indican margen de mejora en calibración de honestidad.
- Idiomas soportados no declarados; no asumir multilingüismo más allá del inglés.
- Requiere fork fijado de `transformers`, `kernels<0.15` y `bfloat16`; no usar `float16` en Apertus xIELU.
- No fusionar `ke-apertus-1.5-8b-cpt` por separado: el adaptador R1 ya contiene los deltas CPT.
- 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/anicka/ke-apertus-1.5-8b-r1
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Checkpoint CPT de la línea: https://huggingface.co/anicka/ke-apertus-1.5-8b-cpt
- Ablación sin SmolTalk: https://huggingface.co/anicka/ke-apertus-1.5-8b-sft-v0.4
