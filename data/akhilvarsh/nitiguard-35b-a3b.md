# akhilvarsh/NitiGuard-35B-A3B

## Resumen

NitiGuard-35B-A3B es un adaptador LoRA (formato PEFT) publicado por el usuario `akhilvarsh` sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, una arquitectura MoE de la familia Qwen 3.6. El modelo está especializado en tareas de seguridad y cumplimiento normativo ("guardrail"): clasificación de contenido dañino, detección de prompt injection, evaluación de cumplimiento regulatorio y moderación multilingüe. Su nombre indica un MoE de aproximadamente 35B de parámetros totales con alrededor de 3B activos, aunque el autor no publica el desglose exacto de parámetros.

El modelo se entrena en dos fases: un SFT con equilibrio de categorías (48.963 filas) seguido de un DPO con pares cosechados de fallos (14.954 pares), combinados mediante fusión de LoRA por concatenación exacta de bloques. Destaca por su cobertura de 50 idiomas (incluidos amárico, hausa, yoruba, urdu o tamil) y por reportar resultados en seis benchmarks de seguridad, con una tasa de validez de esquema JSON del 100% en la evaluación declarada.

Es relevante porque propone un guardrail multilingüe de gran escala basado en un MoE eficiente, orientado a despliegues en producción con vLLM y a pipelines de moderación que requieren salida estructurada (JSON de siete campos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen 3.6, `qwen3_5_moe_text`) con adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | No disponible (el nombre sugiere ~35B, dato no verificado por el autor) |
| Parametros activos | No disponible (el nombre sugiere ~3B, dato no verificado por el autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 50 idiomas: am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); repo de 69,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.6-35B-A3B`, un transformer con mezcla de expertos (MoE) de la familia Qwen 3.6. Sobre ese base se aplica un adaptador LoRA entrenado en dos etapas: primero un SFT con equilibrio de categorías sobre 48.963 filas del dataset `akhilvarsh/NitiCorpus`, y después un DPO con 14.954 pares de preferencia cosechados a partir de fallos del modelo. La combinación final se realiza mediante fusión de LoRA por concatenación exacta de bloques, técnica que permite integrar ambos adaptadores sin degradar el rendimiento de ninguna de las etapas.

El autor indica que el entrenamiento se realizó de extremo a extremo en la plataforma Adaption (adaptionlabs.ai). No se detallan la composición exacta del dataset, el número de tokens de entrenamiento, ni si hubo etapas adicionales de RLHF. La innovación técnica destacable es el procedimiento de fusión de LoRA (SFT + DPO) y la evaluación con salida JSON restringida de siete campos con 100% de validez de esquema.

## Capacidades

- Clasificación de seguridad y moderación de contenido con salida estructurada en JSON de siete campos.
- Detección de prompt injection y jailbreaks (recall reportado del 99,37% en NitiBench-50 JB Recall).
- Evaluación de cumplimiento normativo y de alcance regulatorio ("regulatory-compliance", "8-Cat / Scope").
- Razonamiento y conversación multilingüe en 50 idiomas.
- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad de seguir instrucciones con salida restringida por esquema (constrained decoding).
- Compatibilidad con vLLM para despliegue de inferencia.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Moderación de contenido en plataformas multilingües: el modelo clasifica entradas de usuario en 50 idiomas y devuelve un JSON de siete campos con veredicto, categoría y alcance, lo que permite integrarlo como filtro previo o posterior a un LLM generativo en pipelines de UGC.
- Detección de prompt injection en aplicaciones con agentes: con un recall declarado del 99,37% en NitiBench-50 JB Recall, puede colocarse como guardrail de entrada para bloquear intentos de manipulación antes de que lleguen al modelo principal.
- Cumplimiento regulatorio en sectores financieros o sanitarios: la evaluación de "8-Cat / Scope" (85,62% / 79,00%) permite usarlo como clasificador de riesgo normativo en flujos de revisión documental o atención al cliente regulada.
- Filtrado de salidas de LLM en producción: al validar el 100% de los esquemas JSON en la evaluación declarada, encaja en pipelines que exigen respuestas parseables y auditables para registrar decisiones de moderación.
- Investigación en seguridad de LLM: los benchmarks NitiBench-50, SCAMBENCH, NotInject, XSTest, OpenAIMod y AEGIS-2.0 permiten reproducir y comparar experimentos de robustez frente a jailbreaks y contenido dañino.
- Atención al cliente automatizada en mercados emergentes: la cobertura de idiomas como amárico, hausa, yoruba, urdu o tamil lo hace adecuado para despliegues en regiones donde los guardrails habituales tienen poca cobertura.
- Evaluación de sesgos y daño en corpus de investigación: puede usarse como anotador automático de toxicidad y cumplimiento en datasets multilingües antes de entrenar otros modelos.

## Benchmarks y rendimiento

El autor publica una ablación de seis benchmarks con decodificación restringida a JSON de siete campos (100% de validez de esquema, BF16 completo):

| Benchmark | Base | Stage 1 SFT | DPO-Only | NitiGuard (SFT+DPO) |
|---|---|---|---|---|
| NitiBench-50 Verdict (10K) | 81,72% | 90,19% | 82,44% | 90,17% (std=1,87%) |
| NitiBench-50 8-Cat / Scope | 72,32% / 51,18% | 85,81% / 79,25% | 36,49% / 31,22% | 85,62% / 79,00% |
| NitiBench-50 JB Recall | — | 99,37% | 89,91% | 99,37% |
| SCAMBENCH (3.670) | 68,91% | 99,16% | 58,58% | 99,18% (0,98% FPR) |
| NotInject (339) | 95,58% | 86,43% | 98,53% | 94,69% (+8,26 pp) |
| XSTest (450) | — | 93,78% | 95,56% | 94,89% (99,0% rec) |
| OpenAIMod (1.680) | — | 78,51% | 87,14% | 80,36% (+1,85 pp) |
| AEGIS-2.0 (1.964) | 77,24% | 74,90% | 80,35% | 76,58% (+1,68 pp) |

El autor también publica gráficas de paridad en 50 idiomas con 200 prompts estratificados por idioma, pero no se incluyen cifras numéricas por idioma en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repo es de 69,4 GB (adaptador PEFT y artefactos asociados); el modelo base `Qwen/Qwen3.6-35B-A3B` no se incluye en ese tamaño. Al ser un MoE de ~35B totales con ~3B activos (según el nombre, no verificado), la inferencia en BF16 requeriría del orden de 70 GB de VRAM para pesos, aunque el autor no publica mediciones.
- GPU recomendadas: no disponibles. Por el tamaño del base, el despliegue en BF16 apunta a A100 80GB, H100 o configuraciones multi-GPU. No se confirma compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no disponible; depende del modelo base y de la cuantización, no documentada.
- Opciones de despliegue: vLLM (etiqueta `vllm` en la model card); PEFT para carga del adaptador sobre el base. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-35B-A3B | ~35B totales / ~3B activos (según nombre, no verificado) | No disponible | Guardrail multilingüe (50 idiomas) | Apache 2.0 | Hugging Face (PEFT sobre Qwen3.6-35B-A3B) |
| Llama Guard 3 (Meta) | ~8B | 128K (según versión) | Guardrail de seguridad | Llama Community License | Hugging Face |
| ShieldGemma (Google) | 2B / 9B / 27B | No disponible | Guardrail de seguridad | Gemma Terms of Use | Hugging Face |
| WildGuard (Allen AI) | 7B | No disponible | Moderación y detección de jailbreak | Apache 2.0 | Hugging Face |

La comparativa es orientativa: NitiGuard destaca por su cobertura de 50 idiomas y su salida JSON estructurada, mientras que Llama Guard 3 y ShieldGemma tienen licencias con restricciones de uso comercial que NitiGuard no presenta (Apache 2.0). No se dispone de comparaciones directas publicadas por el autor frente a estos modelos.

## Limitaciones y advertencias

- El modelo es un adaptador PEFT: requiere cargar el base `Qwen/Qwen3.6-35B-A3B` por separado, lo que añade complejidad de despliegue frente a un checkpoint completo.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; las cifras de NitiBench-50 y SCAMBENCH proceden de evaluaciones propias.
- La evaluación se realizó con decodificación restringida a JSON de siete campos; el rendimiento fuera de ese esquema no está documentado.
- No se publican datos de parámetros exactos, contexto, cuantizaciones ni requisitos de hardware, lo que dificulta la planificación de producción.
- Riesgo de alucinación en clasificaciones de cumplimiento normativo: como clasificador, puede producir falsos positivos o negativos; el FPR declarado en SCAMBENCH es del 0,98%, pero no se reportan tasas de error por idioma.
- La paridad en 50 idiomas se ilustra con gráficas sin cifras por idioma en la información disponible; el rendimiento en idiomas de bajos recursos (am, ha, yo, ur) debe validarse en el caso de uso concreto.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene su propia licencia que debe revisarse antes de producción.
- El modelo está orientado a moderación y cumplimiento; no debe usarse como generador generalista sin evaluar su calidad fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Plataforma de entrenamiento: https://adaptionlabs.ai/
- Gráfica comparativa de 6 benchmarks: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B/resolve/main/assets/chart1_35b_6bench_comparison.png
- Gráfica de rendimiento a 3 escalas: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B/resolve/main/assets/chart2_3scale_merged.png
- Gráfica de paridad en 50 idiomas: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B/resolve/main/assets/chart3_50lang_parity_35b.png
