# andreaslpz/Qwen3-4B-Instruct-2507-heretic

## Resumen

Qwen3-4B-Instruct-2507-heretic es una variante "decensored" (abliterated) del modelo Qwen3-4B-Instruct-2507 desarrollado por Alibaba Qwen, publicada por el usuario andreaslpz. El modelo base es un transformer causal de 4.022 millones de parametros (3.6B no-embedding) con 36 capas y una longitud de contexto nativa de 262.144 tokens, entrenado en modo no-thinking. La modificacion aplica una tecnica de ablation de direcciones en el espacio de activaciones para eliminar el comportamiento de rechazo (refusals) del modelo original.

La intervencion se realizo con Heretic v2.1.0, una herramienta de codigo abierto que automatiza el proceso de abliteration mediante Arbitrary-Rank Ablation (ARA). Segun la model card, el resultado reduce los rechazos de 100/100 en el modelo original a 5/100 en esta variante, con una divergencia KL de 0,0870 respecto al original. La ablacion se aplica en las capas 17 a 25, preservando el comportamiento util con un peso de 0,8952.

Este modelo es relevante para desarrolladores e investigadores que necesitan un modelo de 4B con contexto muy largo (256K) y sin las restricciones de rechazo del modelo alineado original, manteniendo la licencia Apache 2.0 y la reproducibilidad del proceso de modificacion. El repo ocupa 8,1 GB en safetensors y acumula 282 descargas desde su creacion en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3), GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar via transformers/vLLM/SGLang) |
| Idiomas soportados | no disponible (el modelo base declara cobertura multilingue con mejoras en conocimiento long-tail, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal decoder-only de 36 capas con Grouped Query Attention (32 cabezas de query, 8 de key/value) y 3.6B parametros no-embedding. Fue entrenado en dos fases (pretraining y post-training) por Alibaba Qwen, con mejoras declaradas en instruction following, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, asi como en cobertura de conocimiento long-tail multilingue. El modelo opera exclusivamente en modo no-thinking y no genera bloques con etiquetas think.

La variante heretic aplica Arbitrary-Rank Ablation (ARA) sobre las activaciones internas del modelo para suprimir la direccion asociada al comportamiento de rechazo. Los parametros de la ablacion son: start_layer_index 17, end_layer_index 25, preserve_good_behavior_weight 0,8952, steer_bad_behavior_weight 0,0319, overcorrect_relative_weight 0,8202 y neighbor_count 11. El proceso es reproducible mediante los scripts incluidos en el directorio `reproduce` del repositorio, generado con Heretic v2.1.0.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento logico y matemático: el modelo base reporta mejoras sustanciales en AIME25, HMMT25 y ZebraLogic respecto a la version anterior.
- Generacion de codigo en multiples lenguajes (LiveCodeBench v6, MultiPL-E, Aider-Polyglot en el modelo base).
- Tool calling y function calling: soporte declarado en el modelo base (BFCL-v3, TAU1/TAU2).
- Capacidades de agente y razonamiento multi-paso (TAU-Retail, TAU-Airline, TAU-Telecom).
- Capacidades multilingues con mejoras en conocimiento long-tail (MultiIF, MMLU-ProX, INCLUDE, PolyMATH en el modelo base).
- Modo no-thinking exclusivamente: no genera bloques con etiquetas think.
- Comportamiento decensored: reduccion de rechazos de 100/100 a 5/100 segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262K tokens) sin rechazar consultas legitimas que el modelo alineado podria declinar por precaucion excesiva, manteniendo la calidad conversacional del base.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generacion de tests, refactorizacion y revision de codigo, con la ventaja de no bloquear peticiones tecnicas que el modelo alineado podria rechazar por falsos positivos.
- Procesamiento de documentos largos: analisis de contratos, informes o bases de codigo de hasta 256K tokens en una sola pasada, aprovechando la ventana de contexto nativa sin necesidad de chunking.
- Investigacion en seguridad y alineacion: estudio del efecto de la abliteration sobre el comportamiento del modelo, comparando respuestas con el original y midiendo la divergencia KL (0,0870) y la tasa de rechazos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo que el modelo alineado podria rechazar por temas sensibles, con la calidad de escritura creativa del base (Creative Writing v3: 83,5 en el original).
- Asistente de agentes autonomos: uso como motor de decision en pipelines multi-paso (retail, airline, telecom) donde los rechazos del modelo alineado interrumpirian el flujo del agente.
- Despliegue en hardware consumer: al ser un modelo de 4B, puede ejecutarse en GPUs de consumo con cuantizacion, adecuado para prototipos y entornos de desarrollo local.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Qwen3-4B-Instruct-2507. La model card de la variante heretic solo reporta metricas de la modificacion (refusals y KL divergence).

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | - | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | - | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

Metricas de la modificacion heretic:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Refusals | 5/100 | 100/100 |
| KL divergence | 0,0870 | 0 (por definicion) |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 8 GB para los pesos (4.022M parametros x 2 bytes) mas overhead de KV cache. En cuantizacion 8-bit, unos 4-5 GB; en 4-bit, unos 2,5-3 GB.
- GPU recomendadas: A100 40GB/80GB, H100 para despliegue en produccion con contexto largo; RTX 4090 (24 GB) para inferencia en FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8-bit.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y tarjetas con 12 GB o mas usando cuantizacion 4-bit u 8-bit. El contexto de 256K requiere KV cache considerable, por lo que contextos muy largos pueden necesitar mas VRAM o tecnicas de gestion de cache.
- Opciones de despliegue: vLLM >= 0.8.5, SGLang >= 0.4.6.post1, transformers >= 4.51.0, text-generation-inference (TGI), llama.cpp/Ollama mediante conversion a GGUF (no incluida en el repo).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-heretic | 4,0B | 262.144 | Apache 2.0 | Variante abliterated, 5/100 refusals, KL 0,0870 |
| Qwen3-4B-Instruct-2507 | 4,0B | 262.144 | Apache 2.0 | Modelo base alineado, 100/100 refusals |
| Qwen3-30B-A3B Non-Thinking | 30B totales (3B activos, MoE) | no disponible | Apache 2.0 | Mayor capacidad en algunos benchmarks, mayor requisito de VRAM |
| GPT-4.1-nano | no disponible | no disponible | Propietaria | Referencia comercial; inferior en la mayoria de benchmarks del base |

## Limitaciones y advertencias

- La abliteration elimina parcialmente el comportamiento de rechazo (5/100 rechazos residuales), lo que puede producir respuestas a solicitudes que el modelo original declinaria; requiere filtros de seguridad externos en produccion.
- La divergencia KL de 0,0870 respecto al original indica que la distribucion de salida se ha alterado; puede haber degradacion sutil en calidad o coherencia no medida en los benchmarks publicados.
- Los benchmarks publicados corresponden al modelo base, no a la variante heretic; el rendimiento real de esta variante en tareas estandar no esta documentado.
- Riesgo de alucinacion inherente a modelos de 4B; el modelo base reporta GPQA de 62,0 y MMLU-Pro de 69,6, con margen de mejora frente a modelos mayores.
- El modelo solo opera en modo no-thinking; no genera cadenas de razonamiento explicitas con etiquetas think.
- Idiomas soportados no listados explicitamente; la cobertura multilingue se infiere del modelo base pero no esta garantizada en la variante modificada.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion heretic no ha pasado por un proceso de evaluacion de seguridad; el despliegue en produccion requiere auditoria propia.
- El proceso de ablacion se aplica en capas 17-25; efectos en capas fuera de ese rango no estan documentados.
- Repositorio con 0 likes y 282 descargas: ecosistema de validacion limitado, sin reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andreaslpz/Qwen3-4B-Instruct-2507-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Heretic project: https://heretic-project.org
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
