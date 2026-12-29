# asoba/nehanda-v4.3-GGUF

## Resumen

Nehanda-v4.3-27B-GGUF es la exportación cuantizada en formato GGUF del modelo asoba/nehanda-v4.3-27B, un modelo de lenguaje causal de 27.320.697.856 parámetros (~27B) orientado a la síntesis de evidencia y a la disciplina epistémica. Lo desarrolla asoba, y su linaje parte de huihui-ai/Huihui-Qwen3.8-27B-abliterated, sobre el que se aplicó un currículo QLoRA de cinco etapas (SFT y DPO) con posterior fusión del adaptador.

El problema que ataca es el de la síntesis RAG con fuentes ponderadas por credibilidad: el modelo lee registros de fuentes ordenados, corrige premisas falsas antes de responder, distingue lo conocido de lo inferido y lo desconocido, preserva los conflictos sin resolver entre fuentes y cita los títulos en corchetes. Frente a un modelo genérico, su ventaja es epistémica: evita inventar hechos, fechas, citas o estadísticas y declara abiertamente cuándo las fuentes no contienen la respuesta.

Este repositorio es un export en texto únicamente, sin proyector de visión, destinado a inferencia local con llama.cpp y aplicaciones compatibles. Incluye cuantizaciones K-quant de 4 bits (Q4_K_M) y de 3 bits (Q3_K_L), pensadas para ejecutarse en una única GPU de estación de trabajo o en una máquina con memoria unificada. El repositorio ocupa 65,8 GB y acumula 2.447 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (transformer), basado en Qwen3.8-27B abliterado |
| Parametros totales | 27.320.697.856 (~27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto de entrenamiento: 2.048 tokens (etapas 1, 2 y 5) y 4.096 tokens (etapas 3 y 4). El quickstart propone `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant) y Q3_K_L; exportadas con `save_pretrained_gguf` de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (según la insignia de la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | GGUF (texto únicamente, sin proyector de visión) |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje causal de ~27B parámetros sin mezcla de expertos. Su linaje parte de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una base abliterada que elimina el comportamiento de rechazo heredado de los desarrolladores originales. Sobre esa base se aplicó un currículo QLoRA de cinco etapas que combina SFT y DPO, con el adaptador final fusionado en el checkpoint de 16 bits. Las etapas 1, 2 y 5 se entrenaron con secuencias de hasta 2.048 tokens, y las etapas 3 y 4 con hasta 4.096 tokens.

La formación está orientada a la síntesis fundamentada en evidencia: el modelo se entrenó para leer registros de fuentes clasificados por credibilidad y producir una tesis factual que pondera la evidencia más fuerte frente a priors más débiles, conserva la incertidumbre y los conflictos, y no inventa datos. La exportación GGUF se generó a partir del checkpoint fusionado de 16 bits con `save_pretrained_gguf(..., "q4_k_m")` de Unsloth; el modelo base completo está en Transformers/vLLM en el repositorio original. No hay constancia de datos sobre número de tokens de entrenamiento, composición del dataset, ni de innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en formato de completado con plantilla textual `### Task / ### Response`, sin chat template y sin token BOS.
- Disciplina epistémica: corrige premisas falsas o no sustentadas antes de responder y separa lo conocido, lo inferido y lo desconocido.
- Síntesis RAG ponderada por credibilidad: prioriza evidencia más fuerte, conserva conflictos entre fuentes y cita títulos en corchetes en línea.
- Declaración explícita de ausencia de evidencia cuando las fuentes no contienen la respuesta.
- Evita la invención de hechos, citas, fechas y estadísticas.
- Soporte de modo de razonamiento mediante etiquetas think (el quickstart desactiva el thinking con `--chat-template-kwargs '{"enable_thinking": false}'`).
- Servidor compatible con la API de OpenAI a través de llama.cpp (`llama-server`), apto para integración en pipelines.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Visión, audio y tool calling: no disponible en la información proporcionada; este export es texto únicamente.

## Casos de uso

- Investigación asistida y síntesis de informes: se le pasan registros de noticias o datos económicos clasificados por credibilidad y produce una tesis factual citando los títulos en corchetes; el formato de completado con `### Task` reproduce exactamente el entrenamiento.
- Automatización de due diligence documental: al preservar conflictos entre fuentes en lugar de forzar una única respuesta, es adecuado para detectar contradicciones entre informes y señalar qué evidencia es más fuerte.
- Verificación de hechos en flujos internos: su disciplina epistémica le permite responder "las fuentes no lo contienen" y corregir premisas erróneas del usuario antes de continuar.
- Pipelines RAG autoalojados con llama.cpp: integrable con `llama-server` y su endpoint compatible con OpenAI para sustituir APIs en entornos con requisitos de soberanía de datos.
- Asistentes de análisis de documentación regulatoria o técnica: dadas fuentes largas (hasta 8.192 tokens con `-c 8192`, reservando 1.024 para la respuesta), sintetiza posturas divergentes con pesos de credibilidad.
- Despliegue en estación de trabajo única: cuantizado en Q4_K_M, cabe en una GPU de gama alta o en una máquina de memoria unificada, lo que lo hace apto para uso de investigación local sin infraestructura de servidor.
- Generación de resúmenes con trazabilidad de citas: útil en informes donde cada afirmación debe poder rastrearse al título de la fuente.

## Benchmarks y rendimiento

El modelo base fusionado de 16 bits (`asoba/nehanda-v4.3-27B`) obtiene **87,21 % (750/860)** en `google/FACTS-grounding-public` con voto mayoritario de 3 jueces: gemini-3.5-flash-lite 95,93 %, gpt-4o-mini 73,60 % y claude-sonnet-5 63,72 %, con 48,49 % unánime. Esto supone +5,00 pp respecto a Nehanda v3.1 (82,21 %).

| Benchmark | Resultado | Modelo | Notas |
|---|---|---|---|
| FACTS Grounding (public) | 87,21 % (750/860) | Nehanda v4.3-27B (16 bits) | Voto mayoritario 3 jueces; no evaluado en GGUF Q4_K_M ni Q3_K_L |
| FACTS Grounding (public) | 82,21 % | Nehanda v3.1 | Referencia anterior del autor |

No se han publicado resultados de benchmarks MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~27B en Q4_K_M suele requerir del orden de 16–20 GB de VRAM o memoria unificada, más overhead de contexto; el repo completo (65,8 GB) incluye varias cuantizaciones.
- GPU recomendadas: según la documentación, una GPU de estación de trabajo individual o máquina con memoria unificada; con `-ngl 99` se descargan todas las capas a GPU.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (clase RTX 4090) con Q4_K_M; Q3_K_L reduce aún más el requisito.
- Despliegue: llama.cpp (`llama-server` y `llama-cli`), LM Studio, Jan, Ollama (`ollama run hf.co/asoba/nehanda-v4.3-GGUF:Q4_K_M`) y cualquier app compatible con GGUF; el modelo base completo está disponible para Transformers/vLLM.
- Contexto de ejecución: `-c 8192` deja margen para fuentes clasificadas más 1.024 tokens de respuesta; ajustable según memoria.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Nehanda-v4.3-27B | ~27B | Entrenamiento 2.048–4.096; despliegue 8.192 | Apache 2.0 | GGUF / 16 bits | 87,21 % FACTS Grounding |
| Nehanda v3.1 | no disponible | no disponible | no disponible | no disponible | 82,21 % FACTS Grounding |
| Huihui-Qwen3.8-27B-abliterated (base) | ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de FACTS Grounding se midieron sobre el checkpoint base de 16 bits; no se ha evaluado separadamente en GGUF Q4_K_M ni Q3_K_L, por lo que la degradación por cuantización es desconocida.
- Export solo de texto: no incorpora proyector de visión; no debe esperarse soporte multimodal.
- El modelo se entrenó con el formato plano `### Task / ### Response`, sin chat template ni token BOS; usar el endpoint de Chat Completions puede degradar la calidad respecto al endpoint de Completions.
- Contexto de entrenamiento limitado a 4.096 tokens (2.048 en algunas etapas); usar ventanas mayores a 8.192 sin verificación puede degradar la coherencia.
- Base abliterada: la supresión del comportamiento de rechazo puede conllevar menor seguridad frente a contenido sensible, lo que exige controles adicionales en producción.
- Licencia Apache 2.0 según la insignia de la card, pero el campo de licencia del Hub figura como no disponible; verificar antes de uso comercial.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Riesgo de alucinación mitigado pero no eliminado: aunque la disciplina epistémica es una característica entrenada, no es una garantía absoluta.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/asoba/nehanda-v4.3-GGUF
- Modelo base (16 bits): https://huggingface.co/asoba/nehanda-v4.3-27B
- Sección de diseño (base abliterada): https://huggingface.co/asoba/nehanda-v4.3-27B#design-choice-abliterated-base
- Base abliterada: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Homepage: https://asoba.co
- Substack (Power Brief): https://asobapowerbrief.substack.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
