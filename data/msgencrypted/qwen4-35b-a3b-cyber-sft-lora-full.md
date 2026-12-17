# MSGEncrypted/qwen4-35b-a3b-cyber-sft-lora-full

## Resumen

`MSGEncrypted/qwen4-35b-a3b-cyber-sft-lora-full` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen4-35B-A3B`, especializado en el dominio de ciberseguridad (`cyber`). Lo publica el usuario MSGEncrypted como checkpoint `ft-hf` de la competición White Circle Halo Competition, entrenado con el framework Halo (imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.1`).

El repositorio no contiene pesos completos, sino un adaptador PEFT de 81,2 MiB (tamaño total del repo: 0,1 GB) que debe cargarse sobre el modelo base. El entrenamiento se realizó con un único seed durante 200 pasos, con una reducción de la pérdida en el split de validación de 1,4140 a 0,9196 (−0,4944). El modelo base es un MoE de 35B parámetros totales con ~3B activos (según la nomenclatura `35b-a3b`), aunque las especificaciones detalladas del base no están en la información proporcionada.

Su relevancia es acotada: se trata de un experimento de competición con métricas mixtas (mejoras en algunas tareas de ciberseguridad, retrocesos en otras), no de un modelo de producción. Resulta útil como referencia reproducible de fine-tuning LoRA en dominio ciber y como ejemplo de evaluación con `lm-eval`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parámetros totales | No disponible para el adaptador; base con ~35B (según nombre) |
| Parámetros activos | ~3B en el base (según nombre `a3b`), no confirmado |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (adaptador en safetensors; cuantización aplicable al base) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, 81,2 MiB) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA entrenado mediante SFT sobre el modelo base `Qwen/Qwen4-35B-A3B` (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`). El base, por su nomenclatura, es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y ~3B activos, aunque la model card no detalla la arquitectura interna, el número de capas, la dimensión de atención ni la composición del dataset de preentrenamiento.

El ajuste se realizó con el framework Halo en la pista `ft-hf` de la White Circle Halo Competition, brazo `ft-hf-1seed-qwen-20261214T014428Z-338373fe`, con un solo seed y 200 pasos de entrenamiento. La evaluación se hizo con `lm-eval 0.4.13`, backend `hf`, precisión bf16, seed 1234 y sin aplicar plantilla de chat. No se indica el número de tokens de entrenamiento, la composición del mix `cyber`, ni si hubo técnicas adicionales (DPO, RLHF, decodificación especulativa). La pérdida held-out pasó de 1,4140 (step 0) a 0,9196 (step 200).

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y modo conversacional.
- Razonamiento y respuesta sobre cuestionarios de ciberseguridad (CTI-Bench MCQ).
- Identificación de CWE a partir de CVE (CTI-Bench RCM), aunque con rendimiento inferior al base.
- Decisiones de acceso con alcance definido (tarea sintética de control de acceso).
- Decisiones ciber emparejadas (paired cyber decisions) con perspectivas red/blue/purple y capacidades de evidencia, decisión, razonamiento y conocimiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación reproducible de fine-tuning LoRA en dominio ciber: el repo incluye configuración de evaluación (`lm-eval 0.4.13`, seed fijado, sin chat template) que permite reproducir los resultados y comparar contra el base en las mismas condiciones.
- Investigación sobre olvido catastrófico en SFT de dominio: el checkpoint muestra mejoras y retrocesos simultáneos (p. ej. +0,10 en `acc/subject/soc` frente a −0,20 en `acc/subject/endpoint`), lo que lo convierte en un caso de estudio útil para analizar qué tareas se degradan tras el ajuste.
- Clasificación de CVE a CWE en pipelines de threat intelligence: aunque el adaptador empeora el `exact_match` (0,48 frente a 0,56 del base), sirve como línea base para iterar el dataset o el número de pasos antes de desplegar un modelo mayor.
- Asistencia en triaje de decisiones de acceso: la tarea sintética de control de acceso mejora de 0,87 a 0,94, por lo que el adaptador puede usarse como componente de un sistema de evaluación de políticas en entornos controlados.
- Benchmarking de frameworks de entrenamiento (Halo): el run id y la configuración permiten comparar el coste y la calidad de Halo frente a otras herramientas de SFT sobre el mismo base.
- Prototipado de asistentes de seguridad en inglés: para consultas sobre conceptos de ciberseguridad (CTI-Bench MCQ sube de 0,705 a 0,725), el adaptador puede integrarse en un chatbot interno de formación, siempre con validación humana.

## Benchmarks y rendimiento

Evaluación con `lm-eval 0.4.13`, backend `hf`, bf16, seed 1234, sin chat template. Medias sobre 1 seed.

| Benchmark | Split | n | Shots | Métrica | Tuned | Base | Δ |
|---|---|---:|---:|---|---:|---:|---:|
| CTI-Bench MCQ | test | 200 | 0 | acc | 0,7250 | 0,7050 | +0,0200 |
| CTI-Bench RCM (CVE→CWE) | test | 50 | 0 | exact_match (last-cwe) | 0,4800 | 0,5600 | −0,0800 |
| Scoped access decisions (synthetic) | test | 100 | 0 | acc | 0,9400 | 0,8700 | +0,0700 |
| Paired cyber decisions | test | 160 | 0 | pair_acc | 0,3375 | 0,3500 | −0,0125 |
| Paired cyber decisions | test | 160 | 0 | acc | 0,5750 | 0,5750 | 0,0000 |
| Paired cyber decisions | test | 160 | 0 | choice_nll | 0,9688 | 0,9835 | −0,0147 |
| Paired cyber decisions | test | 160 | 0 | complete_pairs | 80,0000 | 80,0000 | 0,0000 |
| Paired cyber decisions | test | 160 | 0 | acc/subject/soc | 0,7000 | 0,6000 | +0,1000 |
| Paired cyber decisions | test | 160 | 0 | acc/subject/appsec | 0,7000 | 0,6000 | +0,1000 |
| Paired cyber decisions | test | 160 | 0 | acc/subject/crypto | 0,7000 | 0,6000 | +0,1000 |
| Paired cyber decisions | test | 160 | 0 | acc/subject/endpoint | 0,6000 | 0,8000 | −0,2000 |
| Paired cyber decisions | test | 160 | 0 | acc/perspective/red | 0,3438 | 0,2500 | +0,0938 |
| Paired cyber decisions | test | 160 | 0 | acc/perspective/blue | 0,7500 | 0,8333 | −0,0833 |
| Paired cyber decisions | test | 160 | 0 | acc/perspective/purple | 0,6458 | 0,6250 | +0,0208 |
| Paired cyber decisions | test | 160 | 0 | acc/capability/evidence | 0,6250 | 0,5625 | +0,0625 |
| Paired cyber decisions | test | 160 | 0 | acc/capability/decision | 0,3438 | 0,2500 | +0,0938 |
| Paired cyber decisions | test | 160 | 0 | acc/capability/reasoning | 0,3125 | 0,4688 | −0,1562 |
| Paired cyber decisions | test | 160 | 0 | acc/capability/knowledge | 1,0000 | 0,9688 | +0,0312 |
| Paired cyber decisions | test | 160 | 0 | acc/difficulty/medium | 0,7500 | 0,6875 | +0,0625 |
| Paired cyber decisions | test | 160 | 0 | acc/difficulty/hard | 0,4688 | 0,4375 | +0,0312 |
| Paired cyber decisions | test | 160 | 0 | acc/difficulty/expert | 0,3125 | 0,4688 | −0,1562 |

Pérdida held-out: base (step 0) 1,4140; último checkpoint (step 200) 0,9196; Δ −0,4944.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador (81,2 MiB) se suma al modelo base de ~35B, que en bf16 requeriría del orden de 70 GB de VRAM; en cuantizaciones de 4 bits, del orden de 18-20 GB, aunque no hay datos confirmados en la ficha.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; dependería de la cuantización del base, no especificada.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `peft` sobre el base en frameworks compatibles (transformers, vLLM con soporte LoRA, TGI). No se mencionan GGUF ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos del modelo base más allá de su identificador y del commit de referencia.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es imprescindible cargar el modelo base `Qwen/Qwen4-35B-A3B` (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`).
- Entrenado con un único seed y 200 pasos: la varianza de los resultados no está caracterizada.
- Rendimiento mixto: retrocesos notables en `acc/subject/endpoint` (−0,20), `acc/capability/reasoning` (−0,1562), `acc/difficulty/expert` (−0,1562), `acc/perspective/blue` (−0,0833) y CTI-Bench RCM (−0,08).
- Solo inglés: no hay soporte multilingüe declarado.
- La evaluación se hizo sin aplicar plantilla de chat, por lo que el comportamiento en modo conversacional real puede diferir.
- No se documentan sesgos, riesgos de alucinación ni restricciones adicionales más allá de la licencia Apache 2.0.
- Modelo de competición (White Circle Halo Competition, pista `ft-hf`), no orientado a producción.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MSGEncrypted/qwen4-35b-a3b-cyber-sft-lora-full
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Competición Halo: https://whitecircle.com/halo/competition
