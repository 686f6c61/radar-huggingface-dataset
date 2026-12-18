# flintglass/Gemma-4-26B-A4B-PrismPromQL

## Resumen

Gemma-4-26B-A4B-PrismPromQL es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Su especialidad es la generacion de consultas PromQL para Prometheus, orientada a equipos de SRE, observabilidad y DevOps. El adaptador se entrena exclusivamente sobre el corpus sintetico flintglass/PrismPromQL-Hard-Corpus, con tareas verificadas mediante ejecucion real contra bases de datos de series temporales (TSDB).

La relevancia del modelo radica en la mejora medida sobre el modelo base en la tarea especifica: segun la model card, el All-Pass@1 pasa del 20,40 % al 83,20 % en el conjunto hard_test (n=500 tareas, 2.000 evaluaciones en TSDB en vivo), con una tasa de validez sintactica del 100 % segun el parser oficial en Rust promql-parser. Ademas, reduce la longitud media de salida de 264,3 a 62,6 tokens, lo que abarata la inferencia en produccion.

Al tratarse de un adaptador LoRA y no de un modelo completo, su despliegue requiere cargar el modelo base (26B parametros totales, 4B activos por ser una arquitectura MoE) y aplicar el adaptador mediante PEFT. Existe tambien una version GGUF Q4_K_M publicada por el mismo autor para inferencia local con Ollama, llama.cpp o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), adaptador LoRA sobre google/gemma-4-26b-a4b-it |
| Parametros totales | 26B (modelo base); tamano del adaptador no disponible |
| Parametros activos | 4B (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador PEFT en safetensors; version GGUF Q4_K_M publicada aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en el repositorio Gemma-4-26B-A4B-PrismPromQL-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el checkpoint instruct google/gemma-4-26b-a4b-it, un transformer con arquitectura Mixture-of-Experts de 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador se distribuye en formato PEFT y se carga superpuesto al modelo base en bfloat16 mediante transformers y peft.

El entrenamiento se realizo exclusivamente sobre el dataset sintetico flintglass/PrismPromQL-Hard-Corpus, compuesto por tareas PromQL verificadas por ejecucion contra instancias de Prometheus. Los conjuntos train, validation y hard_test son disjuntos. El mejor checkpoint reportado corresponde a la epoca 2, seleccionado estrictamente por validacion (81,67 % en validacion). No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card destaca el caracter "execution-verified" del entrenamiento, es decir, las respuestas se validaron ejecutandolas contra TSDB reales en lugar de evaluarse solo por coincidencia textual.

## Capacidades

- Generacion de consultas PromQL para Prometheus, con validacion sintactica contra el parser oficial promql-parser (100 % de tasa de validez reportada).
- Generacion de consultas de alerta y de grabacion (alerting y recording rules) orientadas a entornos de observabilidad.
- Razonamiento sobre metricas de series temporales y seleccion de funciones PromQL adecuadas al esquema de metricas.
- Reduccion de verbosidad: salidas medias de 62,6 tokens frente a 264,3 del modelo base, lo que favorece respuestas concisas y directamente utilizables.
- Capacidades heredadas del modelo base Gemma-4-26B-A4B-IT (generacion de texto, codigo, razonamiento general), aunque el ajuste esta especializado en PromQL y no se documentan evaluaciones en otras tareas.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: solo ingles documentado.

## Casos de uso

- Generacion automatica de alertas de Prometheus: el modelo traduce descripciones en lenguaje natural de sintomas (por ejemplo, "latencia p99 superior a 500 ms en el servicio de pagos") a expresiones PromQL validas, aprovechando la tasa de validez sintactica del 100 % y la verificacion por ejecucion del entrenamiento.
- Asistentes para SRE en guardias: integrado en un chatbot interno que sugiere consultas para diagnosticar incidentes a partir del esquema de metricas del cluster, reduciendo el tiempo de escritura manual de PromQL.
- Generacion de recording rules en pipelines de observabilidad: el adaptador puede insertarse en un flujo de CI/CD que valide las reglas generadas con promtool antes de desplegarlas, gracias a la verificacion de ejecucion contra TSDB.
- Migracion y refactorizacion de dashboards: conversion de consultas heredadas o mal formadas a PromQL canonico y conciso, con salidas de 62,6 tokens de media que simplifican la revision humana.
- Documentacion y explicacion de metricas: generacion de consultas de ejemplo a partir de la documentacion de un exporter o de un catalogo de metricas, util para onboarding de equipos.
- Evaluacion comparativa de modelos en tareas de observabilidad: el corpus hard_test y las metricas publicadas (All-Pass@1, 4/4 Exec Pass) sirven como banco de pruebas para medir la calidad de otros modelos en PromQL.
- Despliegue local en entornos aislados: la version GGUF Q4_K_M permite ejecutar el modelo con Ollama o llama.cpp en maquinas sin acceso a la nube, algo relevante en entornos de infraestructura critica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismPromQL hard_test (n=500 tareas, 2.000 evaluaciones en TSDB en vivo, temperature=0.0, 0 errores de API):

| Modelo | All-Pass@1 | PromQL valido | 4/4 Exec Pass | Snapshot Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismPromQL (26B-A4B) | 83,20 % | 100,00 % | 83,20 % | 84,30 % | 62,6 |
| Gemma-4-31B-IT (Frontier) | 68,00 % | 96,40 % | 68,00 % | 69,45 % | 61,6 |
| Qwen3.8-27B (Frontier) | 56,20 % | 86,40 % | 56,20 % | 56,90 % | 56,4 |
| Qwen3.6-35B-A3B (Frontier) | 54,80 % | 78,80 % | 54,80 % | 55,85 % | 55,6 |
| DeepSeek-V3.2 (Frontier) | 47,40 % | 87,60 % | 47,40 % | 49,10 % | 61,8 |
| GPT-OSS-120B (Frontier) | 42,80 % | 51,00 % | 42,80 % | 43,10 % | 423,1 |
| google/gemma-4-26b-a4b-it (Base) | 20,40 % | 26,00 % | 20,40 % | 20,40 % | 264,3 |

Mejora del adaptador sobre su modelo base: +62,80 puntos en All-Pass@1, +74 puntos en tasa de validez PromQL y una reduccion del 76,3 % en tokens de salida. El mejor checkpoint (epoca 2) alcanza 81,67 % en el conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo MoE de 26B totales y 4B activos, la carga completa en bfloat16 requiere del orden de 52 GB de VRAM (26B x 2 bytes) mas el adaptador; no se publican cifras oficiales.
- Con cuantizacion GGUF Q4_K_M (repositorio Gemma-4-26B-A4B-PrismPromQL-GGUF), el peso se reduce aproximadamente a 15-16 GB, lo que permitiria ejecutarlo en GPUs de 24 GB como la RTX 4090, aunque el dato exacto no esta disponible en la informacion proporcionada.
- GPU recomendadas para el modelo completo en bfloat16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se documentan requisitos oficiales.
- Opciones de despliegue: transformers + peft (ruta oficial documentada), llama.cpp, Ollama y LM Studio mediante la version GGUF. vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-26B-A4B-PrismPromQL | 26B totales / 4B activos + LoRA | Especializado en PromQL | 83,20 % | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| google/gemma-4-26b-a4b-it | 26B totales / 4B activos | Generalista (modelo base) | 20,40 % | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | Generalista frontier | 68,00 % | No disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | Generalista frontier | 56,20 % | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B | Generalista frontier | 42,80 % | No disponible en la informacion | No disponible |

La comparativa debe interpretarse con cautela: los modelos frontier se evaluaron sin ajuste especifico en PromQL, por lo que la ventaja del adaptador refleja la especializacion en la tarea mas que una superioridad general. No se dispone de otros adaptadores PromQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos y en ingles; el rendimiento en consultas PromQL descritas en castellano u otros idiomas no esta documentado.
- La model card advierte explicitamente de validar las consultas de alerta y grabacion generadas contra las metricas reales de Prometheus antes de usarlas en produccion.
- Riesgo de alucinacion de nombres de metricas o etiquetas no presentes en el esquema real del entorno; el adaptador no tiene acceso al catalogo de metricas salvo que se le proporcione en el prompt.
- Al ser un adaptador LoRA, no es un modelo autonomo: requiere descargar y cargar el modelo base google/gemma-4-26b-a4b-it, con los requisitos de hardware y la licencia que este imponga.
- El modelo base Gemma puede tener terminos de uso adicionales; la informacion proporcionada solo indica Apache-2.0 para el adaptador y el dataset, sin detallar la licencia del modelo base.
- No hay datos publicados sobre longitud de contexto, soporte de tool calling, sesgos o comportamiento fuera del dominio PromQL.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- El tamano del repositorio es de 0,1 GB, coherente con un adaptador LoRA; no incluye los pesos completos del modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPromQL
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPromQL-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
