# insilicogen/GM-LLM-Kanana-30B-LoRA

## Resumen

GM-LLM-Kanana-30B-LoRA es un conjunto de adaptadores LoRA (PEFT) desarrollados por Insilicogen que especializan el modelo coreano `kakaocorp/kanana-2-30b-a3b-instruct` en la interpretacion de variantes geneticas relacionadas con el cancer, fundamentada en literatura cientifica. El repo contiene dos adaptadores secuenciales: `ft_adapter` (fine-tuning sobre 42.918 pares de pregunta-respuesta extraidos de literatura oncologica) y `raft_adapter` (retrieval-augmented fine-tuning sobre 1.438 ejemplos con documentos de contexto y anotaciones ClinVar). El modelo base es un MoE de 30.000 millones de parametros totales, con aproximadamente 3.000 millones activos segun la nomenclatura a3b.

La relevancia del modelo radica en que propone un pipeline FT -> RAFT reproducible para tareas clinicas de alta especializacion, con evaluacion cuantitativa mediante LLM-as-a-judge frente al modelo base. El adaptador RAFT debe cargarse siempre despues de fusionar el adaptador FT en el modelo base, ya que se entreno sobre la version del modelo con FT ya integrado.

El modelo se distribuye bajo licencia `kanana-license` heredada del modelo base y esta orientado a investigacion, no a uso clinico autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MoE tipo transformer (Kanana-2-30B-A3B); los adaptadores son LoRA sobre capas de atencion y MLP |
| Parametros totales | ~30B en el modelo base; adaptadores LoRA de rango 16 (tamano del repo: 0,2 GB) |
| Parametros activos | ~3B (nomenclatura a3b del modelo base, no confirmado de forma explicita en la model card) |
| Longitud de contexto | 1024 tokens en FT, 4096 tokens en RAFT (longitud maxima de entrenamiento); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | No disponible en la model card; no se publican adaptadores cuantizados |
| Idiomas soportados | Coreano (ko), ingles (en); las respuestas se generan en coreano |
| Licencia | `kanana-license` (heredada del modelo base, enlazada en `kakaocorp/kanana-2-30b-a3b-instruct`) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un MoE (Mixture of Experts) sobre el que se aplican dos adaptadores LoRA con rango 16, alpha 32, dropout 0,2, aplicados a las capas de atencion y MLP. El primer adaptador (`ft_adapter`) se entrena con 42.918 pares de QA de literatura oncológica durante 1 epoca con learning rate 5e-5 y longitud maxima 1024 tokens. El segundo (`raft_adapter`) se entrena sobre 1.438 ejemplos de tipo retrieval-augmented fine-tuning que incluyen pregunta, bloque de anotacion ClinVar y cinco documentos recuperados, con 6 epocas, learning rate 5e-5 y longitud maxima 4096 tokens.

Un detalle de despliegue relevante es que el adaptador RAFT se entreno sobre el modelo base con el adaptador FT ya fusionado (`merge_and_unload`), por lo que deben cargarse en ese orden exacto. La base fija de revision es `312b532d8a26621f8a2294596a806637ad61ce59`. No se documentan innovaciones arquitectonicas adicionales; el trabajo se centra en el diseno del pipeline FT -> RAFT y en el analisis de la contribucion de cada componente, publicado en un articulo en revision en *Diagnostics* (MDPI) de 2026.

## Capacidades

- Generacion de texto en coreano orientada a interpretacion de variantes geneticas oncologicas.
- Integracion de anotaciones ClinVar y documentos de contexto en el prompt para generar respuestas fundamentadas.
- Formato de salida estructurado: `<body> ... </body>` seguido de `<citation>(Reference: doc_N, ...)</citation>`.
- Razonamiento con soporte de retrieval-augmented generation (RAFT) sobre hasta 5 documentos en contexto.
- Capacidades multilingues limitadas a coreano e ingles; la salida se produce en coreano.
- No se documenta tool calling, function calling ni soporte de agentes multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito mas alla del modelo base.

## Casos de uso

- Interpretacion asistida de variantes en paneles oncologicos: el adaptador RAFT procesa una pregunta mas una anotacion ClinVar y cinco documentos recuperados (guias, ensayos, articulos) para generar una respuesta citada utilizable por un genetista clinico como borrador de revision.
- Revision de literatura cientifica: el adaptador FT se uso sobre 42.918 pares de QA de literatura oncológica, lo que lo hace adecuado para extraer informacion estructurada de publicaciones sobre variantes y cancer.
- Sistemas RAG hospitalarios experimentales: el modelo esta disenado para recibir contexto recuperado por BM25 u otros recuperadores (la evaluacion con BM25 sobre 127 items obtuvo 0,839 de correccion), lo que permite integrarlo en pipelines RAG end-to-end.
- Curricula y formacion en genetica: dado su formato de respuesta estructurado y citado, puede usarse para generar material docente sobre variantes asociadas a cancer con trazabilidad de fuente.
- Analisis comparativo de anotaciones: al recibir el bloque de anotacion ClinVar en el prompt, puede utilizarse para explicar implicaciones clinicas de variantes concretas en un contexto de estudio.
- Investigacion metodologica sobre especializacion de dominios: el repo publica separadamente los adaptadores FT y RAFT para analizar la contribucion individual de cada etapa de entrenamiento, lo que sirve como referencia reproducible para estudios de especializacion en otros dominios biologicos.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de 548 items con anotacion ClinVar en la entrada. La metrica "correctness" es una puntuacion de LLM-as-a-judge (correcto 1 / parcial 0,5 / incorrecto 0) frente a respuestas de referencia.

| Metrica | Modelo base | GM-LLM |
|---|---|---|
| Correctness, juez Gemma4 | 0,678 | 0,939 |
| Correctness, juez Claude Sonnet 5.5 | 0,503 | 0,651 |
| Correctness con recuperacion real (BM25, 127 items), juez Gemma4 | — | 0,839 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- El modelo base es un MoE de ~30B parametros; en bfloat16 puede requerir del orden de 60 GB de VRAM o mas (estimacion a partir del tamano del base; la model card no aporta cifras).
- Los adaptadores LoRA suman solo 0,2 GB en disco y se pueden cargar en GPU junto al modelo base.
- El pipeline de carga recomendado usa `torch_dtype=torch.bfloat16` y `device_map="auto"`, lo que permite repartir el modelo entre varias GPU.
- En consumer GPU con VRAM limitada se requeriria una version cuantizada (por ejemplo, 4-bit) del modelo base, que no se distribuye en este repo; la compatibilidad con llama.cpp, Ollama o TGI no esta documentada por el autor.
- Opciones de despliegue plausibles: `transformers` + `peft` (el camino documentado), y frameworks que soporten adaptadores PEFT (vLLM o TGI) en funcion de la compatibilidad con el modelo base.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de dominios equivalentes en la informacion proporcionada. Como referencia, el propio modelo base actua como linea de base en la evaluacion (correctness 0,678 con juez Gemma4 frente a 0,939 del modelo especializado).

| Modelo | Parametros | Contexto | Rendimiento (correctness, Gemma4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kakaocorp/kanana-2-30b-a3b-instruct (base) | ~30B (MoE, ~3B activos) | no disponible | 0,678 | kanana-license | Hugging Face |
| GM-LLM-Kanana-30B-LoRA | ~30B base + adaptadores LoRA | 1024 (FT) / 4096 (RAFT) en entrenamiento | 0,939 | kanana-license | Hugging Face (repo PEFT) |
| Otros modelos de interpretacion de variantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion. El modelo no es un dispositivo medico y no debe utilizarse para decisiones clinicas standalone; las salidas requieren revision por expertos cualificados.
- La evaluacion principal se realizo con documentos gold en el contexto; con recuperacion real (BM25) la correccion cae a 0,839 con juez Gemma4, por debajo de 0,939.
- Los resultados dependen fuertemente de la correccion de la anotacion ClinVar recibida en la entrada; anotaciones erroneas se propagan directamente a las respuestas.
- La salida se genera en coreano; aunque el modelo comprende ingles, no se documenta una salida completamente en ingles.
- La licencia `kanana-license` impone restricciones de uso derivadas del modelo base: hay que consultar los terminos en el repositorio de `kakaocorp/kanana-2-30b-a3b-instruct` antes de cualquier uso comercial o en produccion.
- Riesgo de alucinacion inherente a la generacion con LLM, mitigado parcialmente por el formato de citacion, pero no eliminado.
- El repo es un conjunto de adaptadores, no un modelo autocontenido: exige descargar el modelo base desde Kakao y seguir el orden de fusion FT -> RAFT.

## Enlaces

- Hugging Face: https://huggingface.co/insilicogen/GM-LLM-Kanana-30B-LoRA
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct
- Licencia del modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct/blob/main/LICENSE
- Dataset FT QA: https://huggingface.co/datasets/insilicogen/llm-mutation-ft-qa
- Dataset RAFT QA: https://huggingface.co/datasets/insilicogen/llm-mutation-variant-qa
- Articulo asociado: Cho S. et al., "Domain Specialization of Open-Source Large Language Models for Cancer-Related Genetic Variant Interpretation: Contributions of Individual Training Components", *Diagnostics* (MDPI), en revision, 2026.
