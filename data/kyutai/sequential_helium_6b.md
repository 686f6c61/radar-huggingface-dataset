# kyutai/Sequential_Helium_6B

## Resumen

Sequential_Helium_6B es un modelo de lenguaje causal decoder-only de 6.295.916.544 parametros desarrollado por Kyutai, disenado como parte de un estudio de investigacion para comparar el preentrenamiento secuencial (con datos ordenados temporalmente) frente al preentrenamiento estandar con datos mezclados aleatoriamente (shuffled). El objetivo es medir como el orden temporal de los datos de entrenamiento afecta la capacidad del modelo para retener hechos y reducir la confusion cronologica.

La arquitectura deriva de Helium 2B, escalada a 6B, y se entreno sobre 2,5 billones de tokens procedentes de Common Crawl preprocesados con la libreria dactory. El repositorio incluye multiples checkpoints intermedios por ano (de 2020 a 2025) tanto en variante secuencial como shuffled, lo que permite analizar la evolucion temporal del conocimiento del modelo. Es relevante ahora porque introduce una metodologia y un benchmark (KairosQA, con mas de 7.000 preguntas temporalmente ancladas) para estudiar la temporalidad en LLMs, un aspecto poco explorado en la literatura.

Es un modelo base sin SFT ni RLHF, orientado a investigacion sobre dinamica de modelos base y temporalidad, no a uso directo en produccion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), derivada de Helium 2B escalada |
| Parametros totales | 6.295.916.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en bfloat16; repo de 264,4 GB) |
| Idiomas soportados | Ingles (tag de la model card); la seccion Model Details lista 23 idiomas europeos (bulgaro, checo, danes, aleman, griego, ingles, espanol, estonio, finlandes, frances, irlandes, croata, hungaro, italiano, lituano, leton, maltes, neerlandes, polaco, portugues, rumano, eslovaco, esloveno, sueco) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only cuya arquitectura parte de Helium 2B y se escala a 6B parametros. Se entreno con 2,5 billones de tokens procedentes de Common Crawl, preprocesados mediante la libreria dactory de Kyutai. La innovacion principal no esta en la arquitectura sino en la metodologia de entrenamiento: el checkpoint principal se entreno con datos ordenados temporalmente (secuencial), y se comparan variantes shuffled equivalentes en numero de tokens para aislar el efecto del orden.

El repositorio expone checkpoints intermedios por corte temporal: sequential_2024 (2,2T tokens, cutoff 2024), sequential_2023 (1,9T, cutoff 2023), sequential_2022 (1,6T, cutoff 2022), sequential_2021 (1,2T, cutoff 2021) y sequential_2020 (0,9T, cutoff 2020), todos con fecha minima 2018 y sin shuffled. Ademas incluye shuffle_eq_2020, shuffle_eq_2024 y shuffle_eq_2025 como contrapartes aleatorizadas. Para los checkpoints secuenciales se ofrecen variantes "non-cooldown" extraidas sin la fase de decaimiento del learning rate. No se menciona RLHF, DPO ni SFT: es un modelo puramente preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base).
- Razonamiento y conocimiento general evaluado mediante OLMES (MMLU, ARC, OpenBookQA, CommonSenseQA, PIQA, SIQA, HellaSwag, WinoGrande, BoolQA).
- Mejora en factualidad sobre conocimiento reciente gracias al preentrenamiento secuencial, medida con el benchmark KairosQA.
- Capacidad de analisis temporal: checkpoints por ano que permiten estudiar la asociacion de hechos con periodos concretos.
- Soporte multilingue segun la model card (23 idiomas europeos), aunque el tag del Hub solo declara ingles.
- No soporta tool calling, function calling, agentes ni modo thinking de forma nativa (es un modelo base sin instrucciones).
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre temporalidad en LLMs: comparar checkpoints secuenciales frente a shuffled para medir como el orden de los datos afecta la retencion de hechos y la confusion cronologica, usando KairosQA y el codigo de evaluacion de Kyutai.
- Estudio de dinamica de modelos base: analizar la evolucion del conocimiento a lo largo del entrenamiento (de 0,9T a 2,5T tokens) con los checkpoints intermedios por ano.
- Punto de partida para fine-tuning: al ser un modelo base de 6B con licencia CC-BY-SA-4.0, sirve como base para SFT o RLHF en tareas especificas de dominio tras el ajuste correspondiente.
- Evaluacion de metodologias de preentrenamiento: usar las variantes non-cooldown y shuffled como grupo de control en experimentos academicos sobre curricula de datos.
- Generacion de texto en ingles en entornos de investigacion: completado de texto y evaluacion de perplejidad sin necesidad de alineamiento.
- Analisis de sesgos y factualidad cronologica: estudiar si el modelo asocia correctamente hechos a fechas concretas, relevante para auditorias de modelos temporales.
- Benchmarking academico: reproducir los resultados OLMES publicados y comparar con otros modelos base de tamano similar.

## Benchmarks y rendimiento

Resultados en ingles tras 2,5T tokens de entrenamiento (OLMES):

| Benchmark | Sequential-Helium 6B | Shuffled-Helium 6B |
|---|---|---|
| MMLU | 59,2 | 56,9 |
| ARC E | 87,7 | 86,6 |
| ARC C | 74,6 | 72,3 |
| OBQA | 74,0 | 72,8 |
| CSQA | 73,6 | 74,2 |
| PIQA | 79,9 | 80,3 |
| SIQA | 66,9 | 67,6 |
| HS | 78,9 | 81,2 |
| WG | 73,2 | 73,3 |
| BoolQA | 84,0 | 83,7 |
| OLMES | 77,0 | 77,0 |

La model card indica que el modelo secuencial obtiene mejores resultados en KairosQA (conocimiento mas actualizado), pero no se publican las cifras concretas de KairosQA en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 12,6 GB solo para pesos (6,3B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB.
- En cuantizacion de 8 bits: aproximadamente 6,3 GB de pesos; en 4 bits, aproximadamente 3,2 GB (los tipos de cuantizacion no estan documentados en la model card, pero son aplicables via llama.cpp/GGUF o similar).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 con margen, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (soporte nativo, text-generation-inference segun tags del Hub); llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el repo completo ocupa 264,4 GB por incluir multiples checkpoints; descargar solo el checkpoint principal reduce sustancialmente el espacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sequential_Helium_6B | 6,3B | no disponible | CC-BY-SA-4.0 | Base, preentrenamiento secuencial, investigacion temporal |
| Shuffled-Helium 6B | 6,3B | no disponible | CC-BY-SA-4.0 | Mismo modelo con datos mezclados; OLMES 77,0 |
| Helium 2B (kyutai/helium-1-2b) | ~2B | no disponible | no disponible | Arquitectura base de la que deriva |

No se dispone en la informacion proporcionada de comparativas con otros modelos de 6-7B (por ejemplo, de la familia Llama o Mistral); no disponible.

## Limitaciones y advertencias

- Es un modelo base sin SFT ni RLHF: no responde bien a prompts directos ni a interacciones tipo chat sin ajuste previo.
- Puede generar contenido sesgado, incorrecto o danoso; la model card recomienda no usarlo en aplicaciones downstream sin alineamiento riguroso (SFT/RLHF) y mitigacion de riesgos.
- El tag del Hub declara solo ingles, aunque la model card lista 23 idiomas europeos; no debe usarse en idiomas fuera de los entrenados.
- Rendimiento general potencialmente inferior al de modelos estado del arte, segun la propia model card, por su orientacion a investigacion.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia (copyleft).
- Longitud de contexto no documentada: limita el diseno de aplicaciones que requieran ventanas largas.
- Riesgo de confusion cronologica y alucinacion de hechos, precisamente el fenomeno que el modelo estudia; los checkpoints por ano pueden tener conocimiento desactualizado segun su cutoff.
- El repo de 264,4 GB incluye muchos checkpoints; hay que seleccionar el subfolder adecuado para evitar descargas innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kyutai/Sequential_Helium_6B
- Dataset KairosQA: https://huggingface.co/datasets/kyutai/KairosQA
- Codigo de evaluacion Kairos: https://github.com/kyutai-labs/kairos
- Libreria dactory: https://github.com/kyutai-labs/dactory
- Modelo base Helium 2B: https://huggingface.co/kyutai/helium-1-2b
- Paper (arXiv): https://arxiv.org/abs/2605.22769
