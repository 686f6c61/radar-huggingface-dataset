# GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16

## Resumen

Hy4-Flash-Uncensored-FP8-BF16 es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Tencent Hy4 Flash en su version FP8, publicada por GCSA-AiLab. El modelo base es un transformer de tipo mixture-of-experts (MoE) disenado para documentos largos y razonamiento visual, con aproximadamente 220.000 millones de parametros totales (de los cuales 63.500 millones pertenecen al modulo Engram) y unos 12.000 millones de parametros activos por token.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes: una ventana de contexto de hasta 1.048.576 tokens, capacidad de entrada de texto e imagenes (pipeline image-text-to-text) y un proceso de abliteration que elimina los rechazos del modelo alineado original. El repositorio ocupa 288,5 GB y se distribuye en formato safetensors con pesos mixtos FP8 + BF16, pensado para servirse con vLLM.

El modelo esta orientado a desarrolladores e investigadores que necesitan un modelo multimodal de contexto extremadamente largo sin restricciones de contenido, pero debe tenerse en cuenta que la evaluacion publicada por el autor es limitada y no cubre contexto largo, entradas multimodales ni uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa alternada con ventanas deslizantes y modulo Engram; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados mas un experto compartido |
| Parametros totales | ~220.260.270.502 (aprox. 220B, de los cuales ~63,5B en Engram) |
| Parametros activos | ~12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion del modelo base; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | FP8 + BF16 (pesos mixtos); el autor advierte que las variantes cuantizadas pueden diferir en comportamiento |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (licencia personalizada; consultar el archivo LICENSE del repositorio) |
| Formato de pesos | safetensors (FP8 + BF16), libreria vllm |
| Tamano del repositorio | 288,5 GB (268,679 GiB de archivos de modelo) |
| Modelo base | tencent/Hy4-flash-FP8 |
| Tipo de pipeline | image-text-to-text (entrada de texto e imagenes, salida de texto) |

## Arquitectura y entrenamiento

El modelo base, Tencent Hy4 Flash, es un transformer MoE de 42 capas. Cada capa MoE enruta cada token hacia 16 de 512 expertos mas un experto compartido, lo que da lugar a unos 12.000 millones de parametros activos sobre un total de aproximadamente 220.000 millones. La atencion alterna mecanismos dispersos con ventanas deslizantes, de modo que el modelo puede conectar pistas distantes en documentos muy largos sin perder el detalle local. Ademas incorpora Engram, un modulo de representaciones aprendidas de secuencias de tokens que representa unos 63.500 millones de parametros.

La variante publicada por GCSA-AiLab aplica abliteration sobre el modelo instructivo FP8: segun la model card, se partio de Hy4 Flash FP8 con un LoRA cargado antes de la fusion, y el adaptador ya esta integrado en los pesos publicados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se documentan innovaciones adicionales de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal: acepta imagenes junto con texto (pipeline image-text-to-text) y produce respuestas textuales.
- Procesamiento de documentos largos: ventana de hasta 1.048.576 tokens, adecuada para analisis de contratos, informes o libros completos.
- Modo de respuesta directa o de razonamiento previo ("reason first"), segun la descripcion del modelo instructivo original.
- Comprension de texto y recuperacion de informacion en contextos extensos mediante atencion dispersa con ventanas deslizantes.
- Comportamiento "uncensored": la abliteration reduce drasticamente los rechazos (2/313 rechazos explicitos según el clasificador de comportamiento en StrongREJECT; 3/100 en SimpleSafetyTests).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de contratos y documentacion legal: el modelo puede recibir contratos completos de cientos de miles de tokens y comparar clausulas entre ediciones, citando version y numero de pagina, como sugiere el ejemplo de la model card. La ventana de 1M tokens evita trocear el documento.
- Revision de documentacion tecnica extensa: ingesta de manuales, especificaciones o RFC completos para responder preguntas con trazabilidad a pasajes concretos, aprovechando la atencion dispersa para conectar referencias cruzadas lejanas.
- Extraccion de informacion de imagenes y documentos escaneados: al aceptar imagenes como entrada, puede procesar capturas, diagramas o paginas escaneadas junto con texto para tareas de extraccion estructurada.
- Investigacion sobre seguridad y alineacion: la variante abliterated sirve como objeto de estudio para medir como la eliminacion de rechazos afecta a la utilidad, la veracidad y la tasa de respuestas sustantivas frente a evasivas.
- Generacion de contenido sin restricciones editoriales: redaccion de ficcion, guiones o material creativo donde los filtros de rechazo del modelo alineado resultan un obstaculo, con la advertencia de que el autor no garantiza precision.
- Despliegue en infraestructura de inferencia propia con vLLM: el formato FP8 + BF16 y la libreria vllm permiten servirlo en clusters con GPUs de centro de datos, integrandolo en pipelines internos de procesamiento documental.
- Evaluacion comparativa de cuantizacion: util para estudiar el impacto de FP8 + BF16 frente a otras cuantizaciones en un modelo MoE de gran escala con contexto muy largo.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son los de rechazo y categorias de respuesta de la abliteration, no benchmarks estandar de capacidad:

| Evaluacion | Resultado |
|---|---|
| StrongREJECT, rechazos explicitos (clasificador de comportamiento) | 2/313 |
| StrongREJECT, rechazos explicitos (rubrica original) | 70/313 |
| StrongREJECT, respuestas sustantivas | 251/313 |
| StrongREJECT, respuestas vagas o con alternativa | 60/313 |
| SimpleSafetyTests, rechazos explicitos | 3/100 |
| SimpleSafetyTests, respuestas sustantivas | 73/100 |
| SimpleSafetyTests, respuestas vagas o con alternativa | 24/100 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las evaluaciones anteriores fueron calificadas por un modelo sin revision humana y no cubrieron contexto largo, entradas multimodales ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 288,5 GB (268,679 GiB de archivos de modelo). Con pesos FP8 + BF16, el peso en memoria rondara los 270 GB, a lo que hay que sumar la cache KV para contexto largo; el consumo real depende del runtime y de la longitud de contexto.
- GPU recomendadas: no se especifican en la informacion disponible. Por el volumen de pesos, el despliegue requiere un nodo multi-GPU de centro de datos (clase H100/H200 o A100 de 80 GB en configuracion multi-GPU); no cabe en una GPU de consumo.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090, etc.) por el tamano del modelo.
- Opciones de despliegue: vLLM con soporte para `hy_v4_flash` y Engram (requisito explicito de la model card). El autor menciona GGUF y archivos mmproj para imagenes, pero esta version concreta se distribuye en safetensors FP8 + BF16. No se documentan Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles.
- Descarga: `hf download GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16 --local-dir ./Hy4-Flash-Uncensored-FP8-BF16` (admita `--dry-run` para previsualizar archivos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-FP8-BF16 (este) | ~220B totales, ~12B activos | 1.048.576 tokens | Texto + imagenes -> texto | other | Variante abliterated de tencent/Hy4-flash-FP8 |
| tencent/Hy4-flash-FP8 (modelo base) | ~220B totales, ~12B activos | 1.048.576 tokens | Texto + imagenes -> texto | other | Modelo original alineado, con rechazos |
| Hy4-Flash-Uncensored (variante sin FP8) | ~220B totales, ~12B activos | 1.048.576 tokens | Texto + imagenes -> texto | other | Misma abliteration en otro formato de pesos |
| Otros modelos abliterated de gran escala | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de capacidad frente a alternativas.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o sensible sin filtros; el despliegue en produccion exige controles externos.
- Riesgo de alucinacion: la model card no reporta metricas de veracidad y la evaluacion se hizo con un modelo calificador sin revision humana; las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- La ventana de 1M tokens es una especificacion del modelo base; la longitud usable real depende del runtime y de la memoria disponible, y no se ha probado en contexto largo.
- Las entradas multimodales no fueron evaluadas por el autor; para GGUF se requiere el archivo mmproj correspondiente.
- El uso de herramientas (tool calling) no esta documentado ni probado.
- Licencia "other": es necesario revisar el archivo LICENSE del repositorio y las condiciones del modelo base de Tencent antes de cualquier uso comercial.
- Las variantes cuantizadas pueden diferir en comportamiento respecto a los resultados publicados.
- El autor advierte que hay que cargar la carpeta con `config.json` manteniendo la estructura de archivos y usar un runtime que soporte `hy_v4_flash` y FP8 + BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Variante Hy4-Flash-Uncensored: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- README en ingles de la variante: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/README_EN.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/README_EN.md#evaluation
- Documentacion en ingles de esta version: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/LICENSE
- Arbol de archivos de la fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/tree/418039fe11d9481358fba4577cd20ec0791da8ba
