# flintglass/Gemma-4-26B-A4B-PrismDiff

## Resumen

Gemma-4-26B-A4B-PrismDiff es un ajuste fino mediante LoRA SFT (rango 32) del modelo google/gemma-4-26b-a4b-it, desarrollado por Flintglass Labs. Está entrenado exclusivamente sobre el corpus sintético flintglass/PrismDiff-Hard-Corpus para una tarea muy concreta: revision automatizada de pull requests con alta precision y baja tasa de falsos positivos, junto con categorizacion de bugs en 8 clases. El modelo parte de una arquitectura Gemma 4 con mezcla de expertos (MoE), segun indica la nomenclatura A4B del identificador.

La relevancia del modelo es acotada pero clara: no pretende ser un asistente generalista, sino un revisor de diffs de git especializado. En la evaluacion publicada por el autor sobre su propio conjunto hard_test (500 pares contrafactuales, 1.000 diffs, 4 dominios no vistos), el ajuste mejora al modelo base en 22 puntos de precision por pares y reduce el FPR sobre casos benignos dificiles del 19,60% al 0,80%, manteniendo una longitud media de respuesta de 58,6 tokens frente a los 104,2 del base. Los pesos se distribuyen en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF en un repositorio separado.

El alcance del recuento de parametros no esta verificado segun los metadatos de Hugging Face, por lo que no se infiere tamano efectivo ni requisitos de VRAM a partir del nombre. El repositorio ocupa 51,6 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (Gemma 4, segun el identificador A4B del modelo base) |
| Parametros totales | no disponible (alcance del recuento sin verificar) |
| Parametros activos | no disponible (el identificador sugiere esquema MoE, sin cifra confirmada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio principal; GGUF en repositorio separado (niveles no especificados) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de rango 32 sobre google/gemma-4-26b-a4b-it, un modelo de la familia Gemma 4 con atencion por mezcla de expertos segun la convencion de nombres del autor del modelo base. No se detalla en la informacion disponible la composicion interna de la arquitectura (numero de capas, dimension oculta, numero de expertos, mecanismo de atencion), por lo que esos datos quedan como no disponibles. Los pesos finales se publican fusionados en BF16.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismDiff-Hard-Corpus, un dataset 100% sintetico de diffs de pull request contrafactuales verificados por ejecucion, distribuidos en 14 dominios de ingenieria durante el entrenamiento. El checkpoint seleccionado corresponde a la epoca 1, elegido sobre validation.jsonl (300 pares en 2 dominios disjuntos, mejor precision por pares de validacion del 80,67%). El corpus fue generado por un pipeline dual de dos modelos (openai/gpt-oss-120b y google/gemma-4-26b-a4b-it) con verificacion de ejecucion, y los splits de train, validation y hard_test usan dominios de ingenieria estrictamente disjuntos y diffs unicos. No se menciona uso de RLHF ni DPO.

## Capacidades

- Revision automatizada de diffs de git y pull requests, con enfasis en baja tasa de falsos positivos sobre cambios benignos dificiles.
- Deteccion de bugs en codigo introducido por un diff.
- Categorizacion de bugs en 8 clases predefinidas.
- Razonamiento contrafactual sobre pares de diffs (comparacion entre una version con bug y su variante corregida).
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Respuestas compactas: media de 58,6 tokens por salida en la evaluacion publicada.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo se integra como paso de validacion que recibe el diff y devuelve un veredicto con categoria de bug, aprovechando su FPR del 0,80% sobre casos benignos para no bloquear merges validos.
- Triaje de incidencias en repositorios: dado un diff sospechoso, clasifica el tipo de defecto en una de las 8 categorias para enrutarlo al equipo correspondiente.
- Pre-commit hooks asistidos: por su baja longitud de respuesta (58,6 tokens de media), encaja en ganchos de pre-commit con latencia y coste de tokens reducidos frente al modelo base.
- Deteccion de regresiones en refactorizaciones: el entrenamiento con pares contrafactuales permite comparar una version candidata con su variante corregida y senalar que cambio introduce el defecto.
- Filtrado de ruido en revisiones masivas: en lotes de cientos de diffs, el modelo descarta cambios benignos con alta precision y deja solo los candidatos a revision humana.
- Auditoria de codigo generado por IA: revision de diffs producidos por asistentes automaticos antes de su integracion, usando el corpus de entrenamiento orientado a errores sutiles.
- Evaluacion comparativa de pipelines de revision: como referencia especializada para medir si un revisor generalista (por ejemplo, GPT-OSS-120B o DeepSeek-V3.2) supera o no a un modelo pequeno ajustado en esta tarea concreta.

## Benchmarks y rendimiento

Evaluacion sobre PrismDiff-Hard (hard_test, n = 500 pares contrafactuales / 1.000 diffs, 4 dominios no vistos), temperature=0.0, max_tokens=384, segun los JSON de evaluacion del autor:

| Modelo | Precision por pares | F1 de bugs | FPR en benignos dificiles | Recall de bugs | Precision 8 clases | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismDiff (epoca 1) | 80,80% | 89,35% | 0,80% | 81,40% | 78,20% | 58,6 |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 58,80% | 77,46% | 19,60% | 75,60% | 61,60% | 104,2 |
| Gemma-4-31B-IT | 53,80% | 75,88% | 26,60% | 77,40% | 63,40% | 96,6 |
| Qwen3.8-27B | 51,80% | 76,49% | 35,00% | 83,60% | 66,00% | 113,1 |
| Qwen3.6-35B-A3B | 50,40% | 74,88% | 35,00% | 80,80% | 63,00% | 135,6 |
| GPT-OSS-120B | 47,00% | 74,62% | 41,80% | 84,40% | 63,80% | 145,8 |
| DeepSeek-V3.2 | 39,20% | 73,12% | 53,40% | 88,40% | 72,00% | 76,4 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio principal ocupa 51,6 GB en BF16, lo que da una referencia de orden de magnitud para pesos sin cuantizar, pero el recuento de parametros no esta verificado y no se infiere el tamano efectivo a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; las cuantizaciones GGUF del repositorio flintglass/Gemma-4-26B-A4B-PrismDiff-GGUF son la via prevista para reducir requisitos, pero no se detallan niveles ni tamanos.
- Opciones de despliegue: llama.cpp u Ollama a traves de los GGUF publicados; vLLM o TGI no confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles; como referencia indirecta, la salida media de 58,6 tokens por peticion reduce el coste de decodificacion frente a los 104,2 tokens del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (PrismDiff-Hard) | FPR benignos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismDiff | no disponible | no disponible | 80,80% | 0,80% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it | no disponible | no disponible | 58,80% | 19,60% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 53,80% | 26,60% | no disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | no disponible (MoE, A3B) | no disponible | 50,40% | 35,00% | no disponible en la informacion | Hugging Face |
| GPT-OSS-120B | no disponible | no disponible | 47,00% | 41,80% | no disponible en la informacion | Hugging Face |

La comparacion se limita al benchmark propio del autor; no hay datos de benchmarks generalistas que permitan situar el modelo frente a alternativas fuera de esta tarea.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta entrenado solo para revision de diffs y categorizacion de bugs; su rendimiento en tareas generales de codigo o conversacion no esta documentado y probablemente sea inferior al del modelo base.
- Corpus 100% sintetico: todos los splits fueron generados por el mismo pipeline dual (gpt-oss-120b + gemma-4-26b-a4b-it), lo que puede introducir sesgos de distribucion respecto a diffs reales de repositorios en produccion.
- Evaluacion propia: los benchmarks proceden del autor del modelo sobre su propio conjunto; no hay validacion independiente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; en tareas de revision de codigo, una clasificacion erronea puede derivar en falsos negativos con impacto en produccion.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar el manejo de diffs muy extensos.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26b-a4b-it, cuyos terminos no se detallan en la informacion proporcionada.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDiff
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDiff-GGUF
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
