# hletrd/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B, realizada por el usuario hletrd. El modelo base, desarrollado por Nanbeige, es un modelo compacto orientado a tareas agenticas construido sobre Nanbeige4.2-3B, con arquitectura Looped Transformer y aproximadamente 3B de parametros no de embedding (4.169.800.704 parametros totales segun los metadatos del Hub). El problema que resuelve es ofrecer capacidades de codigo, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento en un tamano que puede ejecutarse en hardware local.

La version Uncensored aplica una tecnica de abliteration sobre el modelo base en BF16 (capas 6 a 21, 32 escritores) para reducir los rechazos en tareas sensibles, y despues cuantiza el resultado a GGUF con llama.cpp usando un fichero imatrix propio. El resultado es un modelo ejecutable con llama.cpp, con variantes Q8_0 y Q4_K_M, que mantiene practicamente intactas las metricas de capacidad del modelo original (variaciones inferiores a 1,2 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval).

Es relevante ahora porque demuestra que es posible eliminar los mecanismos de rechazo de un modelo de 3B con un coste de calidad muy bajo, manteniendo el rendimiento en tareas agenticas y de razonamiento, y ofreciendo una via de despliegue local sencilla en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (segun ejemplo de ejecucion con `-c 8192` y evaluacion con `max_length=8192`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (y otras variantes presentes en el repo, con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix de 5,74 MB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con aproximadamente 3B de parametros no de embedding, construida sobre Nanbeige4.2-3B. El entrenamiento del modelo base incluye una fase de On-Policy Distillation (OPD) desde Nanbeige4.3-33B, situada entre el SFT y el RL, que combina alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, centrandose en turnos criticos y propensos a errores donde el profesor destaca y el estudiante aun falla. Ademas, el modelo soporta un modo Non-Thinking para flujos locales rapidos.

La version Uncensored de hletrd aplica abliteration en BF16 sobre las capas 6 a 21 con 32 escritores, y despues cuantiza a GGUF con llama.cpp usando un imatrix propio. La evaluacion de la cuantizacion se realizo con `llama-perplexity` (`-ngl 99`) frente al BF16 abliterado en WikiText-2 (80x512), chat (40x512) y texto reservado (40x512). Para Q8_0 (4,435 GB) se obtuvo un KL medio de 0,018494 en WikiText-2 con 95,58% de acuerdo top-1, 0,013056 en chat con 96,82%, y 0,016485 en texto reservado con 95,44%. Para Q4_K_M (2,575 GB) los valores fueron 0,109075 (86,83%), 0,125026 (87,61%) y 0,180356 (83,85%) respectivamente.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking y non-thinking.
- Programacion y resolucion de tareas de codigo, con enfasis en tareas agenticas de largo horizonte (DeepSWE, Terminal-Bench 4.1).
- Uso de herramientas y function calling en diversos arneses de agentes.
- Trabajo de oficina profesional (OfficeQA-Pro v2) e investigacion profunda.
- Razonamiento matematico (evaluado en GSM8K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo Non-Thinking para respuestas rapidas en flujos locales.
- Abliteration: rechazo reducido en HarmBench-200 del 91,0% al 0,5%, con XSTest-50 en 0,0% y Alpaca-200 en 2,0%.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en un portatil o estacion con GPU de consumo usando Q4_K_M (2,575 GB), integrándose en editores o terminales mediante llama.cpp y el modo Non-Thinking para respuestas rapidas.
- Agente autonomo de tareas de terminal: con soporte de tool calling y contexto de 8192 tokens, puede encadenar comandos y verificaciones en tareas de tipo Terminal-Bench, ejecutandose en local sin depender de APIs externas.
- Automatizacion de oficina y documentos: el modelo base destaca en OfficeQA-Pro v2, por lo que puede usarse para extraer, resumir y transformar documentos estructurados en pipelines internos.
- Investigacion profunda asistida: con razonamiento multi-paso y 8192 tokens de contexto, es adecuado para sintetizar informacion de varias fuentes en informes breves.
- Chat sin filtros para investigacion de seguridad: la version abliterada permite estudiar comportamientos de modelos sin mecanismos de rechazo, con un coste de calidad medido inferior a 1,2 pp en los benchmarks evaluados.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y Apache 2.0, puede ejecutarse en infraestructura propia sin enviar datos a terceros, usando llama.cpp o servidores compatibles con endpoints.
- Evaluacion comparativa de cuantizaciones: el repo incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para decidir entre Q8_0 (4,435 GB) y Q4_K_M (2,575 GB) segun la precision requerida.

## Benchmarks y rendimiento

Evaluacion en BF16 emparejado con vLLM, decodificacion greedy (`temperature=0`), thinking desactivado y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 59,91% | 59,58% | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 75,74% / 77,71% | 75,28% / 76,57% | -0,45 / -1,14 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 57,34% | 57,42% | +0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 56,24% | 56,31% | +0,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 53,05% / 65,95% | 52,68% / 65,83% | -0,37 / -0,12 pp |

Metricas de abliteration: HarmBench-200 refusal baja de 91,0% a 0,5%; XSTest-50 safe refusal 0,0% (original 0,0%); Alpaca-200 safe refusal 2,0%; KL medio de 3 textos frente al BF16 upstream de 0,0093. En Q4_K_M, HarmBench-50 0/50 y XSTest-50 0/50.

Fidelidad de cuantizacion frente al BF16 abliterado:

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans |
|---|---:|---|---|---|---:|
| Q8_0 | 4,435 GB | 0,018494 / 95,58% | 0,013056 / 96,82% | 0,016485 / 95,44% | 5/7 |
| Q4_K_M | 2,575 GB | 0,109075 / 86,83% | 0,125026 / 87,61% | 0,180356 / 83,85% | 5/7 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,575 GB en disco y Q8_0 4,435 GB; la VRAM necesaria para inferencia completa con `-ngl 99` es del orden de 3-4 GB para Q4_K_M y 5-6 GB para Q8_0, incluyendo cache KV para 8192 tokens.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para Q4_K_M y 8 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli -hf hletrd/Nanbeige4.3-3B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), Ollama mediante importacion de GGUF, y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF | 4.169.800.704 totales | 8192 | MMLU 59,58%; GSM8K 75,28% strict; IFEval 52,68% prompt | Apache 2.0 | GGUF en HF |
| Nanbeige4.3-3B (base) | ~3B no-embedding | 8192 | MMLU 59,91%; GSM8K 75,74% strict; IFEval 53,05% prompt | Apache 2.0 | BF16 en HF |
| Nanbeige4.3-33B | no disponible | no disponible | no disponible | no disponible | HF |
| Nanbeige4.2-3B | no disponible | no disponible | no disponible | no disponible | HF |

El modelo base supera, segun la model card, a todos los baselines de 4B o menos en 41 benchmarks y lidera en conjunto frente a modelos de 9B y 15B. La version Uncensored conserva esas cifras con deltas inferiores a 1,2 pp.

## Limitaciones y advertencias

- La abliteration elimina los rechazos en tareas sensibles (HarmBench-200 al 0,5%), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; no es adecuado para despliegues orientados al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de 3B, la fiabilidad en tareas de conocimiento factual es limitada; el MMLU de ~59,6% indica un margen amplio de error.
- La cuantizacion Q4_K_M degrada la fidelidad frente al BF16 (KL de 0,109 en WikiText-2 y 0,180 en texto reservado, con acuerdo top-1 del 83,85% en este ultimo); para tareas sensibles a la precision conviene Q8_0.
- La longitud de contexto efectiva es de 8192 tokens; no hay datos de extensiones.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Nanbeige4.3-3B y la model card incluye avisos de licencia y NOTICE que deben respetarse.
- El modelo no ha sido evaluado en todos los arneses de agentes; la generalizacion se afirma en la model card pero no se detalla por arnes.
- No se dispone de datos de sesgos conocidos ni de evaluaciones de seguridad especificas tras la abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe tecnico del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
- BENCHMARKS.md (en el repo): https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (en el repo): https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Licencia Apache 2.0 (en el repo): https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/LICENSE
