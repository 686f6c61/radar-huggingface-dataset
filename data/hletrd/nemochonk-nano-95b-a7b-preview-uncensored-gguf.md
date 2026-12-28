# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una cuantizacion en formato GGUF para llama.cpp del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (con las capas de rechazo eliminadas) del modelo Mistral 5 Nano Preview de Mistral AI, desarrollado conjuntamente con NVIDIA en el marco de la Nemotron Coalition. Se trata de un modelo de lenguaje de arquitectura de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y 6,7B parametros activos, disenado para ofrecer capacidades de nivel frontera con un coste de inferencia bajo en produccion de alto volumen.

El modelo base destaca por su ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) y un esfuerzo de razonamiento configurable (low, high, max). Esta version GGUF permite ejecutarlo en llama.cpp con distintos niveles de cuantizacion, desde IQ1_S (21,53 GB) hasta MXFP4_MOE (53,38 GB), facilitando su despliegue en GPU de 32 GB, 48 GB u 80 GB. La variante uncensored modifica el comportamiento de rechazo del modelo original, con una perdida acotada de rendimiento en benchmarks estandar (por ejemplo, -1,82 puntos porcentuales en MMLU).

La relevancia actual radica en la combinacion de un modelo MoE de 95B con 6,7B activos, contexto de 1M tokens y cuantizaciones optimizadas con imatrix, lo que lo hace viable para despliegues locales y en una sola GPU H100/H200 manteniendo capacidades de razonamiento y agenticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; modelo base Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens en el modelo base; hasta 256K en cuantizaciones GGUF segun memoria disponible |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base; no se detalla la lista) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | GGUF (shards de 1 o 2 archivos; repo de 246,4 GB en total) |
| Tokenizer | n4-v6 (vocabulario de ~262k) |
| Modalidades | Texto e imagen de entrada, texto de salida (segun modelo base) |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B parametros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El modelo base, Mistral 5 Nano Preview, fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition, y utiliza precision MXFP4. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La variante Uncensored aplica una modificacion de tipo "abliterated" que elimina las capas de rechazo del modelo original. Esta cuantizacion GGUF se ha generado para llama.cpp a partir del commit `b53157c9e7`, utilizando imatrix, y requiere llama.cpp b13445 o posterior. La generacion se controla mediante una plantilla de chat (`chat_template.jinja`) que debe pasarse con `--jinja` y `--chat-template-file`, y el parametro `reasoning_effort` admite los valores low, high (por defecto) y max. La model card menciona etiquetas think para el modo de razonamiento, y recomienda cerrar el bloque de pensamiento en las evaluaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1M tokens en el modelo base).
- Razonamiento configurable en tres niveles (low, high, max) para equilibrar latencia y precision.
- Capacidades de codigo y matematicas (evaluadas en GSM8K y HumanEval no aparece en la informacion disponible; GSM8K si).
- Entrada multimodal de texto e imagen (segun el modelo base; no se confirma explicitamente que el GGUF conserve la vision).
- Soporte multilingue en aproximadamente 50 idiomas.
- Modo de razonamiento con etiquetas think, controlado mediante `reasoning_effort`.
- Flujos agenticos y de varios pasos habilitados por la ventana de contexto larga.
- Compatibilidad con llama.cpp (`llama-server`), plantilla Jinja y endpoints compatibles.
- No se menciona explicitamente tool calling o function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con hasta 256K tokens de contexto en las cuantizaciones GGUF, el modelo puede mantener conversaciones multi-turno extensas y consultar historiales largos sin perder el hilo, con un coste por token bajo gracias a los 6,7B parametros activos.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de desarrollo mediante llama-server y la plantilla de chat incluida, aprovechando el modo de razonamiento max para tareas de depuracion o refactorizacion compleja.
- Analisis de documentos largos: la ventana de 1M tokens del modelo base permite resumir, extraer informacion o responder preguntas sobre contratos, informes o libros completos en una sola pasada.
- Asistentes de investigacion: el razonamiento configurable en tres niveles permite usar el nivel low para consultas rapidas y max para sintesis complejas, reduciendo el tiempo de respuesta en tareas sencillas.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2_XXS (28,2 GB) e IQ3_XXS (40,6 GB) permiten ejecutar el modelo en GPU de 32 GB o 48 GB consumer, con perdidas de fidelidad medibles en la tabla de KL.
- Flujos agenticos de varios pasos: la combinacion de contexto largo y esfuerzo de razonamiento alto permite descomponer tareas en subtareas y mantener el estado de la conversacion durante sesiones prolongadas.
- Traduccion multilingue: el soporte de aproximadamente 50 idiomas del modelo base lo hace adecuado para traduccion y localizacion en produccion.
- Investigacion sobre modelos sin rechazo: la variante Uncensored permite estudiar el comportamiento de un MoE frontera sin filtros de contenido, con benchmarks comparativos frente al modelo base.

## Benchmarks y rendimiento

Resultados del modelo Uncensored en cuantizacion MXFP4_MOE (decodificacion greedy, `temperature=0`, `reasoning_effort="low"`, max_length=8192) frente al modelo base:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Fidelidad de cuantizacion frente a MXFP4 nativo + BF16 GGUF (WikiText-2, Mistral v15 chat y texto reservado; `llama-perplexity`, 160 ventanas de 512 tokens):

| Cuantizacion | Tamano | Mean KL | Top-1 | Archivos |
|---|---:|---:|---:|---|
| MXFP4_MOE | 53,38 GB | 0,04279 | 91,78% | 2 shards |
| Q3_K_XL | 45,53 GB | 0,06522 | 89,81% | 2 shards |
| IQ3_XXS | 40,60 GB | 0,09622 | 87,75% | 1 archivo |
| IQ2_XS | 32,44 GB | 0,35171 | 76,59% | 1 archivo |
| IQ2_XXS | 28,21 GB | 0,53645 | 71,01% | 1 archivo |
| IQ1_M | 24,74 GB | 0,83815 | 64,46% | 1 archivo |
| IQ1_S | 21,53 GB | 1,13719 | 58,99% | 1 archivo |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: 21,5 GB (IQ1_S), 24,7 GB (IQ1_M), 28,2 GB (IQ2_XXS), 32,4 GB (IQ2_XS), 40,6 GB (IQ3_XXS), 45,5 GB (Q3_K_XL), 53,4 GB (MXFP4_MOE), mas cache KV y 1 GB de buffers.
- Recomendaciones de la model card: 32 GB para IQ2_XXS con contexto de 256K; 48 GB para Q3_K_XL con 128K; 80 GB (H100) o superior para MXFP4_MOE con 256K.
- El modelo base requiere 1x H100 o 1x H200 en FP8; las cuantizaciones GGUF permiten ejecutarlo en GPU consumer de 32 GB y 48 GB segun el archivo.
- Opciones de despliegue: llama.cpp b13445 o posterior (`llama-server` con `--jinja --chat-template-file chat_template.jinja -ngl 99 -fit off -c 8192`). No se mencionan otros motores de despliegue en la informacion disponible.
- Latencia y throughput: no disponibles. La model card del modelo base indica que los 6,7B parametros activos mantienen bajo el coste de inferencia a alto volumen.
- Tamano total del repositorio: 246,4 GB, con archivos fragmentados en shards segun cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (GGUF) | 95,2B / 6,7B | Hasta 256K en GGUF (1M en base) | MMLU 81,61%; GSM8K 92,65% (MXFP4_MOE) | Mistral 5 Ecosystem Open-Weight License | GGUF en llama.cpp; repo de 246,4 GB |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M | MMLU 83,43%; GSM8K 93,86% | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo original) |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (no GGUF) | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base de esta cuantizacion) |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La variante Uncensored elimina las capas de rechazo, con lo que el modelo puede generar contenido inapropiado o danino; no cuenta con filtros de seguridad del modelo original.
- Perdida de rendimiento frente al modelo base: -1,82 pp en MMLU, -9,78 pp en GSM8K (metrica Flex) y -0,92 pp en IFEval (prompt strict).
- Las cuantizaciones agresivas (IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) degradan considerablemente la fidelidad: Mean KL de 0,35 a 1,14 y Top-1 de 76,6% a 59,0%. No son adecuadas para tareas sensibles a la precision.
- La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset, por lo que no se pueden evaluar sesgos de datos con precision.
- El modelo no esta disenado para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana (segun la model card del modelo base).
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso; se recomienda revisar `LICENSE.md` y `NOTICE` antes de uso comercial.
- El GUF requiere llama.cpp b13445 o posterior y la plantilla de chat Jinja para detener correctamente la generacion.
- No se confirma explicitamente que las capacidades de vision del modelo base se conserven en esta cuantizacion GGUF.
- El modelo base es una Preview y puede cambiar; esta cuantizacion esta anclada al commit `b53157c9e7`.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base (no GGUF): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored/tree/b53157c9e731c8bd3d59392923aa0ae01c658dd0
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Licencia: `LICENSE.md` (en el repositorio del modelo)
- Aviso legal: `NOTICE` (en el repositorio del modelo)
- Benchmarks: `BENCHMARKS.md` (en el repositorio del modelo)
- Datos de precision: `accuracy-by-size.csv` (en el repositorio del modelo)
- Plantilla de chat: `chat_template.jinja` (en el repositorio del modelo)
