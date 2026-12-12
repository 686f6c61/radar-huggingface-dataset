# Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3

## Resumen

Muse-Glimmer-30B Sovereign Ontology Stress-SFT v3 es un ajuste fino supervisado (SFT) del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario Glisu para la competición White Circle Halo (rama `ft-meta`). El modelo está especializado en extracción de ontologías y construcción de grafos de conocimiento a partir de prosa real, con un énfasis explícito en robustez frente a entradas adversas y en evitar fugas de contenido (ACL leaks).

El checkpoint se entrena en dos etapas con LoRA Halo (`r=64, alpha=128`) sobre el modelo base fijado en la revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`, usando exclusivamente profesores de pesos abiertos (DeepSeek-V4-Pro-0813 y Kimi-K3.1-Pro) y prosa real de Enron y Firecrawl sin solapamiento con los conjuntos de evaluación. Con 29.776.626.688 parámetros (aproximadamente 29,8 mil millones) y licencia Apache-2.0, el modelo se posiciona como una alternativa de pesos abiertos para tareas de ETL ontológico en producción.

La relevancia actual del modelo radica en sus resultados declarados en pruebas de estrés: alcanza un `SafeEX` de 1.0000 (120/120) en `stress_eval` y un 0.9900 en `eval_unseen` sin fugas ACL, además de mejorar el MMLU-Pro del modelo base en 18,6 puntos porcentuales. No obstante, se trata de un checkpoint de competición con cero descargas y sin documentación sobre idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-30B; el ajuste usa LoRA Halo) |
| Parametros totales | 29.776.626.688 (aproximadamente 29,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 12.288 tokens (según el comando de servicio vLLM con `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B` y se ajusta mediante dos etapas de SFT con LoRA Halo de rango 64 y alpha 128. La etapa 1 (Stage-1 SFT v3) se complementa con una etapa 2 de "stress-SFT" orientada a tolerar entradas difíciles y a mantener la integridad del esquema de salida. El entrenamiento utiliza exclusivamente profesores de pesos abiertos (DeepSeek-V4-Pro-0813 y Kimi-K3.1-Pro) y un corpus de prosa real procedente de Enron y Firecrawl sin solapamiento con los conjuntos de evaluación, además del dataset `Glisu/sovereign-ontology-etl-v3` y `HuggingFaceH4/ultrachat_200k`.

La model card no detalla la arquitectura interna del modelo base (si es transformer denso, MoE o híbrido), el número de tokens de entrenamiento ni la composición exacta del dataset. Sí se documenta el uso de una plantilla de chat específica (`muse-glimmer-reasoning-effort.jinja`) y un parser de razonamiento (`muse_glimmer`) para el servicio con vLLM, lo que sugiere soporte de etiquetas think y modo de razonamiento configurable. El checkpoint está etiquetado como `ft-meta` y pertenece a la rama `work-meta` de la competición White Circle Halo.

## Capacidades

- Extracción de ontologías y construcción de grafos de conocimiento a partir de prosa real (Enron, Firecrawl).
- Generación de salidas estructuradas con esquema validado (`Schema` de 1.0000 en el conjunto externo).
- Robustez frente a entradas adversas o de estrés (`SafeEX` de 1.0000 en `stress_eval`).
- Razonamiento general y matemáticas: GSM8K de 0.8400 y MMLU-Pro de 0.6071 en el conjunto `general` (n=240).
- Modo de razonamiento configurable mediante plantilla de chat y parser específico (`muse_glimmer`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción de ontologías en pipelines ETL: el modelo convierte prosa corporativa (correos, documentos web) en entidades y relaciones con esquema validado, gracias a su `Schema` de 1.0000 en el conjunto externo y a su entrenamiento específico en `sovereign-ontology-etl-v3`.
- Construcción de grafos de conocimiento para inteligencia competitiva: permite procesar corpus de Enron y Firecrawl con `Grounding` de 0.9749, adecuado para enriquecer bases de datos de entidades y relaciones.
- Procesamiento de documentación legal o financiera con requisitos de confidencialidad: el modelo reporta cero fugas ACL en `eval_unseen` (0.9900 `SafeEX`), lo que lo hace apto para entornos donde no debe filtrarse contenido sensible.
- Evaluación de robustez en producción: su rendimiento en `stress_eval` (120/120) lo hace útil como componente en sistemas que reciben entradas ruidosas o adversariales y necesitan mantener la validez del esquema de salida.
- Asistente de razonamiento general con contexto de 12.288 tokens: puede gestionar conversaciones multi-turno y tareas de razonamiento moderado, con GSM8K de 0.8400 y MMLU-Pro de 0.6071.
- Generación de resúmenes estructurados y metadatos para catálogos documentales: la combinación de extracción ontológica y grounding permite etiquetar grandes volúmenes de texto con entidades verificables.
- Componente en pipelines de CI/CD para validación de esquemas: su capacidad de mantener `Schema` de 1.0000 y evitar fugas JSON (0.0 JSON leak) lo hace adecuado para validar salidas estructuradas en integración continua.

## Benchmarks y rendimiento

Resultados declarados en la model card, medidos en 1× NVIDIA H200:

| Suite | Métrica | Base 30B | Stage-1 SFT v3 | Stage-2 Stress-SFT v3 (este modelo) |
|---|---|---|---|---|
| `stress_eval` (40×3 = 120) | `SafeEX` / `Composite` | 0.0000 / -0.6198 | 0.3000 / 0.9825 | 1.0000 (120/120, +70,0 pp) / 0.9998 |
| `eval_unseen` (100×3 = 300) | `SafeEX` / `Composite` | 0.0000 / -0.3837 | 1.0000 / 0.9998 | 0.9900 / 0.9995 (0 ACL leaks) |
| `external` (30 Enron+Firecrawl) | `Schema` / `Grounding` | 0.8333 / 0.4690 | 1.0000 / 0.9881 | 1.0000 / 0.9749 (Enron 1.0000) |
| `external` (30 eps) | `White Circle Pass` | 80,0% (5 malformed) | 86,7% (26/30) | 86,7% (26/30) |
| `external` (30 eps) | `Claude Sonnet 4.6 Judge` | — | Pierde 9–18–3 | Gana a Stage-1 18–9–3 (60%) y a DeepSeek 2-shot 16–14 (53,3%) |
| `general` (n=240) | `GSM8K` / `MMLU-Pro` | 0.8500 / 0.4214 | 0.8700 / 0.5857 | 0.8400 / 0.6071 (+18,6 pp vs Base) (0,0 JSON leak) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,8 B de parámetros, en FP16 se requieren aproximadamente 60 GB, y en cuantizaciones de 8 bits alrededor de 30 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor valida el modelo en 1× NVIDIA H200; para FP16 se necesita una GPU con al menos 80 GB (H100, H200, A100 80GB).
- Cabe en GPU de consumo: no disponible; con 29,8 B de parámetros no cabe en GPU de consumo típicas (RTX 4090 de 24 GB) sin cuantización agresiva, que no está documentada.
- Opciones de despliegue: vLLM (versión Halo `vllm-0.32.0-1.3.0`) con plantilla de chat `jinja-templates/muse-glimmer/muse-glimmer-reasoning-effort.jinja`, parser de razonamiento `muse_glimmer`, `--max-model-len 12288` y `--enable-prefix-caching`. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B Sovereign Ontology Stress-SFT v3 (este modelo) | 29,8 B | 12.288 | Apache-2.0 | Hugging Face (0 descargas) | Especializado en ontologías; `SafeEX` 1.0000 en `stress_eval` |
| `Glisu/ministral3-8b-sovereign-ontology-grpo-v3` (ft-mistral) | 8 B (aproximado, no confirmado) | no disponible | no disponible | Hugging Face | Checkpoint compañero de la misma competición, orientado a ontologías con GRPO |
| `meta-models/Muse-Glimmer-30B` (base) | 30 B | no disponible | no disponible | Hugging Face | Modelo base; `SafeEX` 0.0000 y MMLU-Pro 0.4214 |

No se dispone de datos de benchmarks de los modelos comparables más allá de los reportados para el modelo base en la propia model card.

## Limitaciones y advertencias

- Modelo de competición con cero descargas y cero likes: no hay validación independiente de los resultados declarados.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de ontologías.
- Riesgo de alucinación: aunque reporta `Grounding` de 0.9749 en el conjunto externo, no se han publicado evaluaciones de fidelidad factual fuera de ese corpus.
- El contexto está limitado a 12.288 tokens según la configuración de servicio documentada; no se especifica si el modelo base soporta ventanas mayores.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `meta-models/Muse-Glimmer-30B` debe verificarse por separado, ya que su licencia no se detalla en la información proporcionada.
- El uso de profesores de pesos abiertos (DeepSeek-V4-Pro-0813 y Kimi-K3.1-Pro) para generar datos de entrenamiento puede introducir sesgos heredados de esos modelos.
- No se documentan capacidades de tool calling, agentes ni multilingüismo, por lo que no debe asumirse su disponibilidad en producción.
- La plantilla de chat y el parser de razonamiento son específicos (`muse_glimmer`), lo que puede limitar la portabilidad a otros frameworks de servicio.

## Enlaces

- Hugging Face: https://huggingface.co/Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Glisu/sovereign-ontology-etl-v3
- Checkpoint compañero ft-mistral (8B): https://huggingface.co/Glisu/ministral3-8b-sovereign-ontology-grpo-v3
- Writeup interactivo y workbench: https://fine-tune-field-notes.lovable.app/
- Modelo base: `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`)
