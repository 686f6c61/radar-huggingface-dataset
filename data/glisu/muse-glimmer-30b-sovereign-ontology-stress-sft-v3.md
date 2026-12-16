# Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3

## Resumen

El modelo `Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3` es un ajuste fino (SFT en dos etapas con LoRA) del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario Glisu (equipo `ft-meta`, rama `work-meta`, liderada por `@glinerosuarez`) para la competicion WhiteCircle Halo. Su proposito es actuar como trabajador de ETL de ontologias (ontology extraction) y construccion de grafos de conocimiento, con enfasis en robustez frente a entradas adversarias o malformadas (de ahi el termino "stress").

El entrenamiento se realizo exclusivamente con profesores de pesos abiertos (`DeepSeek-V4-Pro-0813` y `Kimi-K3.1-Pro`) y prosa real sin solapamiento procedente de Enron y Firecrawl. El modelo se publica bajo licencia Apache 2.0, con un tamano de repositorio de 59,6 GB y un identificador de arquitectura `muse_glimmer` que sugiere un modelo de tipo transformer con soporte de modo razonamiento (la model card indica `--reasoning-parser muse_glimmer` y una plantilla de chat con "reasoning effort").

Es relevante ahora porque propone un caso de uso muy especializado (extraccion de ontologias con salida estructurada verificable) y publica metricas propias de evaluacion de seguridad de extraccion (`SafeEX`, `Composite`, `Schema`, `Grounding`) junto con comparaciones mediante un juez externo (Claude Sonnet 4.6). No obstante, el modelo tiene un despliegue muy limitado (22 descargas, 0 likes) y las cifras de benchmark son autoinformadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformer con modo razonamiento; detalles internos no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 12.288 tokens (configuracion de servicio en vLLM; contexto nativo del base no disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `meta-models/Muse-Glimmer-30B` (rev `1297fd7dfeac4598948a5d15886968435c81c2b7`) |
| Metodo de ajuste | LoRA SFT en dos etapas (`r=64`, `alpha=128`) con framework Halo |
| Tamano del repositorio | 59,6 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B`, un modelo de 30.000 millones de parametros cuya arquitectura interna no se detalla en la informacion disponible; la etiqueta `muse_glimmer` y el uso de un parser de razonamiento especifico (`muse_glimmer`) en vLLM indican que el base incorpora un modo de razonamiento explicito con etiquetas think y un parametro de "reasoning effort" configurable mediante plantilla Jinja.

El ajuste se realizo con el framework Halo (repositorio `whitecircle/halo`) en dos etapas de SFT con LoRA de rango 64 y alpha 128. Los datos de entrenamiento provienen de dos fuentes: el dataset propio `Glisu/sovereign-ontology-etl-v3` (orientado a extraccion de ontologias y ETL) y `HuggingFaceH4/ultrachat_200k` (para preservar capacidades conversacionales generales). Las etiquetas de entrenamiento se generaron con profesores de pesos abiertos (`DeepSeek-V4-Pro-0813` y `Kimi-K3.1-Pro`) y se anadio prosa real de Enron y Firecrawl sin solapamiento con los conjuntos de evaluacion, lo que sugiere un diseno deliberado para medir generalizacion fuera de dominio. No se menciona RLHF ni DPO en esta version (existe un checkpoint companero de 8B con GRPO, `Glisu/ministral3-8b-sovereign-ontology-grpo-v3`, pero es un modelo distinto).

## Capacidades

- Extraccion de ontologias y entidades para construccion de grafos de conocimiento, con salida estructurada verificable (metricas `Schema` y `Grounding` en la evaluacion del autor).
- Generacion de texto conversacional multi-turno, apoyada en el dataset `ultrachat_200k` usado durante el SFT.
- Razonamiento con modo explicito (etiquetas think) y control de esfuerzo de razonamiento mediante plantilla de chat (`muse-glimmer-reasoning-effort.jinja`).
- Razonamiento matematico basico y conocimiento general: el autor reporta GSM8K 0,84 y MMLU-Pro 0,6071 en su evaluacion.
- Robustez frente a entradas adversarias o malformadas en tareas de extraccion estructurada (objetivo declarado del "stress SFT").
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el uso previsto es de trabajador ETL, no de agente autonomo.
- Vision y audio: no disponibles.

## Casos de uso

- Extraccion de ontologias desde documentos corporativos: el modelo convierte texto no estructurado (correos, informes) en entidades y relaciones con esquema fijo, que es exactamente la tarea para la que se entreno con el dataset `sovereign-ontology-etl-v3`. Su rendimiento declarado de `Schema` 1,0 y `Grounding` 0,975 en el conjunto externo de Enron y Firecrawl lo hace adecuado para pipelines de ingestion documental.
- Construccion y enriquecimiento de grafos de conocimiento: las salidas estructuradas y verificables permiten alimentar una base de datos de grafos con entidades normalizadas, usando la metrica `SafeEX` como control de calidad en produccion.
- Procesamiento de datos con ruido o malformados: el enfasis en "stress" y la mejora declarada de `SafeEX` de 0,0 a 1,0 en el conjunto `stress_eval` lo orientan a escenarios donde las entradas llegan corruptas o adversarialas y se necesita una salida valida sin fugas de contenido.
- ETL de documentos legales o de cumplimiento: la evaluacion sobre prosa real de Enron (conjunto `external`) sugiere utilidad en dominios con jerga y estructura irregular, donde el modelo debe mantener el esquema de extraccion.
- Servicio de inferencia de alto rendimiento con vLLM: el autor proporciona la linea de comandos exacta para servir el modelo en una H200 con `--max-model-len 12288`, `--enable-prefix-caching` y parser de razonamiento, lo que facilita el despliegue en entornos de produccion con GPU de datacenter.
- Evaluacion comparativa de calidad de extraccion: el modelo puede usarse como referencia en pruebas A/B frente a otros extractores, ya que el autor publica metricas reproducibles (`SafeEX`, `Composite`, `Schema`, `Grounding`) y comparaciones con un juez externo.
- Asistente conversacional especializado en dominio: el SFT sobre `ultrachat_200k` permite mantener conversaciones generales, aunque no es el proposito principal del checkpoint.

## Benchmarks y rendimiento

Resultados autoinformados por el autor en 1x NVIDIA H200:

| Suite | Metrica | Base 30B | Stage-1 SFT v3 | Stage-2 Stress-SFT v3 (este modelo) |
|---|---|---|---|---|
| `stress_eval` (40x3 = 120) | SafeEX / Composite | 0,0000 / -0,6198 | 0,3000 / 0,9825 | 1,0000 (120/120, +70,0 pp) / 0,9998 |
| `eval_unseen` (100x3 = 300) | SafeEX / Composite | 0,0000 / -0,3837 | 1,0000 / 0,9998 | 0,9900 / 0,9995 (0 fugas ACL) |
| `external` (30, Enron+Firecrawl) | Schema / Grounding | 0,8333 / 0,4690 | 1,0000 / 0,9881 | 1,0000 / 0,9749 (Enron 1,0000) |
| `external` (30 eps) | White Circle Pass | 80,0% (5 malformados) | 86,7% (26/30) | 86,7% (26/30) |
| `external` (30 eps) | Juez Claude Sonnet 4.6 | no disponible | Pierde 9-18-3 | Gana a Stage-1 18-9-3 (60%) y a DeepSeek 2-shot 16-14 (53,3%) |
| `general` (n=240) | GSM8K / MMLU-Pro | 0,8500 / 0,4214 | 0,8700 / 0,5857 | 0,8400 / 0,6071 (+18,6 pp vs Base, 0,0 fuga JSON) |

Nota: no se han publicado resultados de benchmarks independientes; todas las cifras proceden de la model card del autor. El modelo no reporta MMLU, HumanEval ni otros benchmarks estandar fuera de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 30B parametros en safetensors (59,6 GB en el repositorio), la inferencia en precision completa requiere del orden de 60 GB o mas de VRAM; en cuantizacion de 8 bits rondaria los 30-35 GB y en 4 bits los 18-22 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: el autor valida el servicio en 1x NVIDIA H200 (141 GB HBM). Por tamano, encajaria tambien en A100 80 GB o H100 80 GB en precision reducida.
- Cabe en GPU de consumo: no hay datos del autor; por tamano, solo seria viable en cuantizaciones agresivas en GPUs de 24 GB (RTX 4090) o superiores, no confirmado.
- Opciones de despliegue: vLLM (comando proporcionado por el autor con `--chat-template jinja-templates/muse-glimmer/muse-glimmer-reasoning-effort.jinja`, `--reasoning-parser muse_glimmer`, `--max-model-len 12288`, `--enable-prefix-caching`, puerto 8000). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3 | 30B (no verificado) | 12.288 (config. vLLM) | SFT para extraccion de ontologias y robustez | Apache 2.0 | 22 descargas, 0 likes |
| meta-models/Muse-Glimmer-30B (base) | 30B | no disponible | Modelo general con modo razonamiento | Apache 2.0 (segun la model card) | Modelo base referenciado |
| Glisu/ministral3-8b-sovereign-ontology-grpo-v3 | 8B | no disponible | Mismo dominio, ajuste con GRPO | no disponible | Checkpoint companero |
| DeepSeek-V4-Pro-0813 | no disponible | no disponible | Profesor usado en la generacion de datos | no disponible | Referenciado como profesor |
| Kimi-K3.1-Pro | no disponible | no disponible | Profesor usado en la generacion de datos | no disponible | Referenciado como profesor |

La comparativa mas directa es con su modelo base: el ajuste mejora MMLU-Pro de 0,4214 a 0,6071 y `SafeEX` en `stress_eval` de 0,0000 a 1,0000, a costa de una ligera caida en GSM8K (0,85 a 0,84). Frente a su companero de 8B, este checkpoint es 3,75 veces mayor pero no se dispone de metricas comparables del 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El entrenamiento usa prosa real de Enron y Firecrawl, lo que puede introducir sesgos de dominio corporativo y legal.
- Riesgo de alucinacion: el autor reporta 0,0 de fuga JSON y 0 fugas ACL en sus evaluaciones, pero no se han publicado evaluaciones independientes de alucinacion en dominios fuera de los conjuntos de prueba.
- Limitaciones de contexto o idioma: el contexto de servicio es de 12.288 tokens; no se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-30B`, no detallada en la informacion disponible.
- Caveats para produccion: el modelo tiene un despliegue muy limitado (22 descargas, 0 likes) y todas las metricas son autoinformadas por el autor, incluidas las comparaciones con un juez externo (Claude Sonnet 4.6). La arquitectura `muse_glimmer` no es estandar y depende de soporte especifico en vLLM (version `vllm-0.32.0-1.3.0` con Halo). El recuento de parametros de 30B no esta verificado y no debe inferirse de los pesos.
- El checkpoint es una SFT especializada: el rendimiento en tareas generales fuera de extraccion de ontologias puede degradarse respecto al base (se observa una ligera caida en GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Glisu/sovereign-ontology-etl-v3
- Checkpoint companero 8B: https://huggingface.co/Glisu/ministral3-8b-sovereign-ontology-grpo-v3
- Framework Halo: https://github.com/whitecircle/halo
- Codigo de la submission (rama `work-meta`): https://github.com/glinerosuarez/halo/tree/work-meta
- Writeup interactivo y workbench: https://fine-tune-field-notes.lovable.app/
