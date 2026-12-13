# flintglass/Gemma-4-E4B-PrismDiff

## Resumen

Gemma-4-E4B-PrismDiff es un ajuste fino supervisado (SFT con LoRA de rango 64) del modelo google/gemma-4-e4b-it, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Su proposito es muy concreto: la revision automatizada de pull requests (PR) de codigo con alta precision y baja tasa de falsos positivos, incluyendo la categorizacion de errores en ocho clases. El modelo se entrena exclusivamente sobre el corpus sintetico flintglass/PrismDiff-Hard-Corpus, compuesto por pares contrafactuales de diffs de PR verificados por ejecucion en 14 dominios de ingenieria distintos.

El modelo parte de una arquitectura Gemma 4 con 7.941.100.832 parametros totales (segun los safetensors del repositorio de 15,9 GB), lo que lo situa en la categoria de modelos de ~8B. La propuesta de valor no esta en el tamano sino en la especializacion: segun la model card, el ajuste mejora la precision por pares del 56,40% al 84,40% frente al modelo base sin ajustar, reduce la tasa de falsos positivos en casos benignos dificiles del 17,20% al 2,40% y baja el consumo medio de tokens por respuesta de 80,3 a 61,1.

Es relevante ahora porque demuestra que un modelo de ~8B ajustado de forma especifica supera a modelos frontier mucho mayores (GPT-OSS-120B, DeepSeek-V3.2, Qwen3.8-27B) en esta tarea concreta de revision de diffs, con un coste de inferencia mucho menor. El modelo esta pensado exclusivamente para ingles y para generacion de texto conversacional orientada a analisis de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4); ajuste fino LoRA SFT (r=64) sobre google/gemma-4-e4b-it |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repositorio separado (flintglass/Gemma-4-E4B-PrismDiff-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA con rango 64 y supervision completa (SFT) sobre el checkpoint google/gemma-4-e4b-it, un transformer decoder-only de la familia Gemma 4 con aproximadamente 7,94 mil millones de parametros. No se especifica en la informacion disponible si el modelo base emplea mezcla de expertos (MoE) ni detalles sobre atencion lineal u otras innovaciones arquitectonicas internas. Los pesos publicados estan en BF16 y el repositorio ocupa 15,9 GB.

El entrenamiento se realizo exclusivamente sobre el dataset flintglass/PrismDiff-Hard-Corpus, un corpus 100% sintetico de diffs de PR contrafactuales verificados por ejecucion, distribuidos en 14 dominios de ingenieria de entrenamiento. El corpus fue sintetizado por un pipeline dual de modelos (openai/gpt-oss-120b y google/gemma-4-26b-a4b-it) bajo licencia Apache-2.0. Los splits de entrenamiento, validacion y test usan dominios de ingenieria estrictamente disjuntos y diffs unicos. El checkpoint seleccionado (Epoca 2) se eligio estrictamente sobre validation.jsonl (300 pares en 2 dominios disjuntos, con mejor precision por pares de validacion del 83,67%). No se indica en la informacion disponible si hubo RLHF o DPO adicionales.

## Capacidades

- Revision automatizada de pull requests: analisis de diffs de codigo (git diff) para detectar errores introducidos.
- Deteccion de bugs con enfoque contrafactual: comparacion de pares de diffs para determinar cual introduce un defecto.
- Categorizacion de errores en 8 clases (8-class bug categorization).
- Generacion de texto conversacional orientada a analisis de codigo.
- Respuestas concisas: consumo medio de 61,1 tokens por respuesta en la evaluacion.
- Capacidad multilingue limitada al ingles.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision o audio en la informacion proporcionada.

## Casos de uso

- Revision automatizada en pipelines de CI/CD: el modelo puede analizar el diff de cada PR antes del merge y emitir un veredicto de bug/no-bug con baja tasa de falsos positivos (2,40% en casos benignos dificiles), lo que reduce el ruido de revisiones manuales.
- Deteccion de regresiones en revision de codigo: dado un par de diffs contrafactuales, el modelo identifica cual introduce el defecto, util para validar correcciones y comparar ramas.
- Triaje y categorizacion de incidencias: clasifica el tipo de error en una de ocho clases, lo que permite enrutar automaticamente los PR hacia los revisores o equipos adecuados.
- Pre-filtrado de PRs en repositorios grandes: al consumir pocos tokens por respuesta (61,1 de media), puede procesar grandes volumenes de diffs con coste de inferencia bajo.
- Asistente de revision para equipos de desarrollo: integrado en un bot de revision que comenta en el PR con el diagnostico del modelo, en ingles.
- Evaluacion comparativa de calidad de codigo: uso del modelo como juez especializado para medir si un cambio mejora o empeora el comportamiento del codigo en dominios de ingenieria concretos.
- Despliegue en infraestructura propia: al ser Apache-2.0 y de ~8B, puede ejecutarse en servidores propios sin dependencia de APIs externas.

## Benchmarks y rendimiento

Evaluacion sobre PrismDiff-Hard (hard_test, n = 500 pares contrafactuales / 1.000 diffs de PR, 4 dominios no vistos), con temperature=0.0 y max_tokens=384, segun la model card:

| Modelo | Precision por pares ↑ | F1 de bugs ↑ | FPR en benignos dificiles ↓ | Recall de bugs ↑ | Precision de categoria 8 clases ↑ | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismDiff (Epoca 2) | 84,40% | 91,53% | 2,40% | 86,40% | 81,80% | 61,1 |
| google/gemma-4-e4b-it (base sin ajustar) | 56,40% | 76,50% | 17,20% | 72,60% | 56,80% | 80,3 |
| Gemma-4-31B-IT | 53,80% | 75,88% | 26,60% | 77,40% | 63,40% | 96,6 |
| Qwen3.8-27B | 51,80% | 76,49% | 35,00% | 83,60% | 66,00% | 113,1 |
| Qwen3.6-35B-A3B | 50,40% | 74,88% | 35,00% | 80,80% | 63,00% | 135,6 |
| GPT-OSS-120B | 47,00% | 74,62% | 41,80% | 84,40% | 63,80% | 145,8 |
| DeepSeek-V3.2 | 39,20% | 73,12% | 53,40% | 88,40% | 72,00% | 76,4 |

Nota: los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus, mientras que el modelo ajustado fue entrenado sobre el mismo. Los splits usan dominios disjuntos, pero todos fueron sintetizados por el mismo pipeline dual de modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7,94B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB.
- Cuantizaciones GGUF: disponibles en el repositorio flintglass/Gemma-4-E4B-PrismDiff-GGUF; permiten reducir el requisito de VRAM por debajo de 16 GB segun el nivel de cuantizacion (no se detallan los niveles exactos en la informacion disponible).
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con concurrencia; RTX 4090 (24 GB) para BF16 en una sola GPU.
- GPU de consumo: cabe en RTX 4090 en BF16; en tarjetas con menos VRAM (RTX 3090, 4080, etc.) sera necesario usar GGUF cuantizado.
- Opciones de despliegue: llama.cpp u Ollama mediante los GGUF publicados; vLLM o TGI para safetensors en BF16 (no confirmado explicitamente en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada; el dato de 61,1 tokens medios por respuesta sugiere respuestas cortas y por tanto latencias bajas en hardware adecuado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (PrismDiff-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismDiff | ~7,94B | no disponible | 84,40% | Apache-2.0 | Hugging Face + demo |
| google/gemma-4-e4b-it (base) | ~7,94B | no disponible | 56,40% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | 53,80% | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 51,80% | no disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B (aprox.) | no disponible | 47,00% | no disponible en la informacion | no disponible |

La comparativa se limita a la tarea especifica de revision de diffs; los modelos mayores no fueron ajustados para esta tarea, por lo que la ventaja del modelo de Flintglass refleja principalmente la especializacion del ajuste fino.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Corpus de entrenamiento 100% sintetico generado por un pipeline dual de modelos; aunque los diffs estan verificados por ejecucion, puede existir sesgo de distribucion hacia los dominios y estilos de codigo representados en el corpus.
- Los splits de entrenamiento, validacion y test usan dominios disjuntos, pero todos provienen del mismo pipeline de sintesis, lo que puede inflar el rendimiento respecto a codigo real de produccion.
- Riesgo de alucinacion en la deteccion de bugs: el modelo puede reportar defectos inexistentes o pasar por alto errores fuera de las ocho clases contempladas.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion para diffs muy extensos.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it.
- No se ha publicado informacion sobre sesgos especificos, comportamiento con tool calling ni capacidades de agente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDiff
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDiff-GGUF
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
