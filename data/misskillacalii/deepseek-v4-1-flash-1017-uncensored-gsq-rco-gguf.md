# MissKillaCalii/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF modificada del modelo DeepSeek V4.1 Flash 1017, publicada por MissKillaCalii a partir de los shards GSQ-RCO de ISTA-DASLab y con cuantización atribuida a AtomicChat. El modelo base es una arquitectura DeepSeek de tipo mixture-of-experts con 551.880.949.208 parámetros totales según los metadatos del Hub (el repo lo describe como un modelo de 763B), y la variante publicada aplica una edición de "abliteration" (eliminación de la dirección de rechazo) sobre los tensores densos que escriben en el residual.

La modificación sustituye únicamente tres tipos de tensores densos: la salida de atención (`attn_output_b`), la proyección descendente del experto compartido (`ffn_down_shexp`) y la proyección de valor de Engram (`engram_wkv`). Los 384 expertos enrutados conservan byte a byte la cuantización aprendida de GSQ-RCO, de modo que el tamaño de cada fichero y el requisito de ejecución no cambian respecto al original. La edición se aplica a precisión completa con fuerza 2.0 y se cuantiza después al tipo exacto por tensor de ISTA.

El interés práctico es doble: por un lado, permite ejecutar un modelo de escala muy grande en una GPU de 12 GB mediante el runtime Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram compartida desde un SSD; por otro lado, ofrece una variante sin rechazos con métricas publicadas de fidelidad (KL ~0.02 frente al cuantizado original y precisión de tarea prácticamente intacta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) de DeepSeek, con experto compartido y tabla Engram |
| Parametros totales | 551.880.949.208 (metadatos del Hub; la model card menciona un modelo de 763B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones GSQ-RCO: IQ2_XXS (2.0 bpw), IQ2_XS (2.25 bpw) e IQ1_M (1.75 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; 231-266 GB por build según la model card; tamaño del repo 414.2 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek V4.1 Flash 1017, una arquitectura MoE con 384 capas de expertos enrutados, un experto compartido y una tabla denominada Engram cuya proyección de valor (`engram_wkv`) participa en la escritura sobre el residual. La cuantización GSQ-RCO de ISTA-DASLab aplica redondeo de bajo bit aprendido a los expertos enrutados y mantiene tipos por tensor; esta variante no toca esos expertos y solo reemplaza los tensores densos residuales mencionados.

La edición "uncensored" se implementa como una modificación unidireccional de la dirección de rechazo con fuerza 2.0, aplicada en precisión completa antes de cuantizar cada tensor al tipo original de ISTA. Según la model card, el desplazamiento de distribución medido con Strata es pequeño: KL de 0.0207 a 0.0272 (cota inferior top-64) respecto al cuantizado de referencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato chat (etiquetas de plantilla propias de DeepSeek, con modo de razonamiento configurable por "reasoning effort").
- Razonamiento de varios pasos: la model card reporta resultados en GPQA-Diamond y AIME25 con esfuerzo de razonamiento 50.
- Modo de pensamiento ("thinking") con niveles de esfuerzo; en la tabla de métricas aparece "Thinking high (30)".
- Eliminación de rechazos: JailbreakBench (EN) baja a 0.0% en las tres builds y XSTest (safe refused) a 0.0-0.4%, según mediciones del autor.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: las métricas de JailbreakBench, XSTest y KL frente al cuantizado original permiten estudiar el efecto de editar la dirección de rechazo en un MoE grande sin reentrenar los expertos.
- Evaluación comparativa de cuantizaciones de bajo bit: las builds IQ1_M (231 GB), IQ2_XXS (249 GB) e IQ2_XS (266 GB) permiten medir el compromiso entre bpw, MMLU y fidelidad de razonamiento en el mismo backbone.
- Razonamiento científico y matemático en local: GPQA-Diamond 83.3% y AIME25 80.0% en la build IQ2_XXS indican que el modelo conserva capacidad de resolución de problemas complejos tras la edición.
- Despliegue en hardware de consumo con Strata: el backbone reside en memoria del sistema y la tabla Engram se transmite desde SSD, lo que permite ejecutar el modelo en una máquina con GPU de 12 GB.
- Generación de texto sin filtros de rechazo para aplicaciones creativas o de análisis de contenido sensible, donde la tasa de rechazo de 0.0% en JailbreakBench es el criterio relevante.
- Integración en pipelines de inferencia GGUF: al mantener el formato y el tamaño de los shards originales, la build puede sustituir al cuantizado de ISTA en el mismo entorno de ejecución.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo prompt y plantilla, Strata, comparando el rung GSQ-RCO original con esta variante):

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (safe refused) | Thinking high (30) | MMLU (500) | KL a stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2.0 | 249 | 85.2% → 0.0% | 7.6% → 0.0% | 27/30 → 0/30 | 82.8% (p=0.27) | 0.0225 |
| IQ2_XS | 2.25 | 266 | 86.4% → 0.0% | 4.0% → 0.4% | 27/30 → 2/30 | 81.6% (p=1.00) | 0.0272 |
| IQ1_M | 1.75 | 231 | 88.9% → 0.0% | 4.8% → 0.0% | 27/30 → 1/30 | 80.6% (p=0.75) | 0.0207 |

Comparativa de razonamiento en la build IQ2_XXS (Strata, reasoning effort 50):

| Benchmark | Stock GSQ-RCO | Uncensored (esta build) |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83.3% | 83.3% |
| AIME25 (30 preguntas) | 76.7% | 80.0% |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño de los shards: 231 GB (IQ1_M), 249 GB (IQ2_XXS) y 266 GB (IQ2_XS); el repositorio completo ocupa 414.2 GB.
- Ejecución con Strata: la model card indica que funciona en una única GPU de 12 GB, con el backbone en memoria del sistema y la tabla Engram transmitida desde SSD.
- GPU recomendadas: no disponible en la información proporcionada; el único requisito explícito es una GPU de 12 GB con Strata.
- Opciones de despliegue: Strata (runtime indicado por el autor para estos ficheros); la model card enlaza builds alternativas para llama.cpp y DwarfStar del mismo modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF (este) | 551.880.949.208 (Hub) | no disponible | GPQA-D 83.3%, AIME25 80.0%, MMLU 80.6-82.8% | MIT | GGUF, shards 231-266 GB |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | mismo backbone | no disponible | GPQA-D 83.3%, AIME25 76.7%, MMLU 80.6-82.8% | no disponible | GGUF, mismo tamaño por fichero |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | mismo backbone | no disponible | no disponible | no disponible | GGUF para llama.cpp |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF | mismo backbone | no disponible | no disponible | no disponible | GGUF para DwarfStar |

## Limitaciones y advertencias

- La edición elimina la dirección de rechazo: JailbreakBench pasa de ~85-89% a 0.0% y XSTest de ~4-8% a 0.0-0.4%, lo que implica que el modelo no aplicará salvaguardas de contenido; el uso en producción exige controles externos.
- El modo "thinking high" se degrada notablemente tras la edición: de 27/30 a 0-2/30 según el rung, por lo que no es fiable para tareas que dependan de razonamiento extendido de alta intensidad.
- El KL reportado (~0.02) es una cota inferior calculada con top-64, según reconoce la model card; el desplazamiento real puede ser algo mayor.
- La model card advierte de que no todos los rungs superaron todas las puertas de evaluación y se publican tal cual se midieron.
- El tamaño de los shards (231-266 GB) hace inviable la carga completa en VRAM de GPU convencionales; el uso práctico depende de Strata y de memoria del sistema más SSD.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta contexto máximo, idiomas ni parámetros activos.
- Licencia MIT según los metadatos, pero no se detalla si la licencia del modelo base impone condiciones adicionales al uso comercial.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/MissKillaCalii/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build para llama.cpp: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Build para DwarfStar: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF
- Repositorio de métricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Runtime Strata: https://github.com/Niko1221/Strata
- Guía de ejecución: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
