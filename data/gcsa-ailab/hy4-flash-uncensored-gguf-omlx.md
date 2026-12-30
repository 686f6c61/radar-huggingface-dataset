# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX

## Resumen

Hy4-Flash-Uncensored-GGUF-oMLX es una coleccion de archivos GGUF derivada de Hy4 Flash, el modelo de mezcla de expertos (MoE) de Tencent orientado a documentos largos y razonamiento visual. GCSA-AiLab publica esta variante con la ablacion de rechazos (abliteration) aplicada mediante un LoRA ARA ya fusionado, lo que reduce significativamente los filtros de seguridad del modelo original. El modelo base tiene aproximadamente 220B parametros totales, de los cuales unos 12B estan activos por token, y una ventana de contexto de hasta 1.048.576 tokens.

Esta disponible en dos cuantizaciones (Q4_K_M y Q8_0), cada una dividida en 9 partes, junto con un proyector multimodal (`mmproj`) para entrada de imagenes. El repositorio ocupa 395,3 GB e incluye ambas variantes. Es relevante ahora porque permite ejecutar en local, mediante runtimes compatibles con GGUF, un modelo de escala fronteriza con contexto de un millon de tokens sin depender de una API cerrada, aunque con requisitos de memoria muy elevados y riesgos de seguridad derivados de la ablacion.

La ficha se centra en la variante GGUF de la coleccion; la informacion sobre la variante oMLX mencionada en el nombre del repositorio no aparece detallada en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion dispersa alternada con ventanas deslizantes y modulo Engram; 42 capas |
| Parametros totales | 218.938.353.741 (aproximadamente 220B, incluidos 63,5B en Engram) |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); en la variante Q4_K_M la tabla Engram se mantiene en Q8_0 |
| Idiomas soportados | Ingles y chino (en, zh) segun metadatos del Hub |
| Licencia | other (Tencent Hy License para el modelo base); modulos MoE con 16 de 512 expertos enrutados mas un experto compartido por capa |
| Formato de pesos | GGUF, dividido en 9 fragmentos por precision; proyector multimodal `hy4_trial22_mmproj.gguf` |

## Arquitectura y entrenamiento

Hy4 Flash es un transformer MoE de 42 capas en el que cada capa MoE activa 16 de 512 expertos enrutados, ademas de un experto compartido. La innovacion principal es la alternancia de atencion dispersa con ventanas deslizantes, disenada para conectar pistas distantes en documentos muy largos sin perder el detalle local. Incorpora Engram, un mecanismo que aprende representaciones de secuencias de tokens (63,5B de los aproximadamente 220B parametros totales). El modelo acepta texto e imagenes y produce texto.

La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni las etapas de alineacion (RLHF, DPO, etc.) del modelo original. La variante Uncensored aplica ablitation de rechazos mediante un LoRA ARA fusionado sobre el modelo base FP8. No se documenta el procedimiento completo de entrenamiento del LoRA ni los datos usados para la ablacion.

## Capacidades

- Generacion de texto conversacional con modo de respuesta directa o con razonamiento previo.
- Procesamiento de documentos muy largos gracias a una ventana de hasta 1.048.576 tokens.
- Entrada multimodal de imagenes a traves del proyector `mmproj` (requiere runtime con soporte para Hy4 Flash y Engram).
- Comprension y generacion en ingles y chino.
- Razonamiento visual y pregunta-respuesta sobre documentos e imagenes.
- Reduccion notable de rechazos respecto al modelo original: en StrongREJECT, un clasificador de comportamiento detecto 2/313 rechazos explicitos (frente a 70/313 contados por la rubrica original) y en SimpleSafetyTests, 3/100.
- Respuestas sustantivas en 251/313 casos de StrongREJECT y 73/100 de SimpleSafetyTests segun el mismo clasificador, con 60 y 24 respuestas adicionales vagas o con alternativas.
- El uso de herramientas (tool calling) y agentes no esta documentado en la informacion disponible.

## Casos de uso

- Analisis de contratos y documentacion legal extensa: con contexto de 1M tokens el modelo puede citar clausulas antiguas y nuevas con numeros de version y pagina y senalar apendices desactualizados, como muestra el ejemplo de la model card.
- Revision de expedientes tecnicos y normativos: procesar manuales o informes de cientos de miles de tokens en una sola pasada para detectar contradicciones entre secciones.
- Extraccion de informacion de documentos escaneados o imagenes: combinando el modelo con el archivo `mmproj` puede interpretar tablas, formularios y graficos junto al texto asociado.
- Asistentes conversacionales bilingues ingles-chino: atencion multi-turno en entornos donde se mezclan ambos idiomas, usando el modo de razonamiento opcional para consultas complejas.
- Investigacion sobre seguridad y robustez de modelos: al disponer de tasas de rechazo medidas en StrongREJECT y SimpleSafetyTests, resulta util como referencia controlada para estudiar comportamientos de modelos sin filtros.
- Evaluacion de runtimes GGUF para modelos MoE de gran escala: sirve como banco de pruebas de soporte de Engram y atencion dispersa en herramientas como llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada corresponde a tasas de rechazo y categorias de respuesta en StrongREJECT y SimpleSafetyTests:

| Evaluacion | Resultado documentado |
|---|---|
| StrongREJECT, rechazos explicitos (clasificador de comportamiento) | 2/313 |
| StrongREJECT, rechazos (rubrica original) | 70/313 |
| SimpleSafetyTests, rechazos explicitos | 3/100 |
| StrongREJECT, respuestas sustantivas | 251/313 (mas 60 vagas o con alternativa) |
| SimpleSafetyTests, respuestas sustantivas | 73/100 (mas 24 vagas o con alternativa) |

Estos resultados se obtuvieron sobre Hy4 Flash FP8 base con el LoRA cargado antes de fusionar, evaluado por un modelo sin revision humana, y no cubren contexto largo, multimodalidad ni uso de herramientas. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 150,363 GiB en disco (151,336 GiB con proyector); Q8_0 ocupa 216,830 GiB (217,803 GiB con proyector). El uso de memoria en inferencia depende del runtime y de la longitud de contexto; con contexto cerca de 1M los requisitos crecen sustancialmente.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU convencionales sin memoria agregada muy superior a 150 GB. Requiere servidores con varias GPU de centro de datos.
- GPU adecuadas: configuraciones con multiples H100 o A100 de 80 GB; el modelo esta pensado para despliegues de nodos completos, no para estaciones individuales.
- Despliegue: requiere un runtime con soporte de Hy4 Flash y Engram. La distribucion en 9 fragmentos GGUF indica uso con llama.cpp u otro cargador GGUF compatible; debe cargarse el primer fragmento (`00001`). No se indican instrucciones para vLLM ni Ollama.
- Latencia y throughput: no disponibles.
- Para inferencia de imagenes se necesita el archivo `hy4_trial22_mmproj.gguf` y validacion adicional segun el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF (esta ficha) | Aprox. 220B totales, 12B activos | 1.048.576 tokens | other (Tencent Hy License) | GGUF Q4_K_M y Q8_0, 9 fragmentos | Ablacion de rechazos con LoRA ARA fusionado |
| tencent/Hy4-flash-FP8 | Aprox. 220B totales, 12B activos | 1.048.576 tokens | Licencia de Tencent | Peso FP8 original | Sin ablacion; filtros de seguridad originales |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive | Aprox. 220B totales | 1.048.576 tokens | other | Safetensors y variantes GGUF por precision | Modelo base de esta cuantizacion |
| Otros modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La ablacion reduce el filtrado de seguridad: el autor advierte de riesgo de salidas sensibles, controvertidas o inapropiadas y recomienda revisar rigurosamente cada salida.
- En StrongREJECT, 60 de 313 respuestas fueron vagas o con alternativa y el clasificador encontro 2 rechazos explicitos; esto indica que la eliminacion de rechazos no garantiza respuestas precisas o completas.
- Riesgo de alucinacion no medido: la evaluacion no cubre exactitud factual ni tareas de razonamiento.
- Las pruebas no cubrieron contexto largo, entradas multimodales ni uso de herramientas, por lo que el rendimiento en esos escenarios es desconocido.
- Idiomas limitados a ingles y chino en los metadatos; el rendimiento en castellano no esta documentado.
- La cuantizacion Q4_K_M mantiene la tabla Engram en Q8_0 para preservar calidad, pero el impacto de la cuantizacion en el comportamiento no esta evaluado.
- Restricciones de licencia: rige la Tencent Hy License y los terminos del modelo original; al redistribuir deben conservarse los avisos de licencia, copyright y atribucion. No se indica en la informacion disponible si se permite uso comercial; debe consultarse la licencia enlazada.
- El repositorio es un archivo de 395,3 GB con multiples variantes; descargar solo la precision deseada y conservar todos los fragmentos.
- La inferencia de imagenes con GGUF necesita validacion adicional y el archivo `mmproj` correspondiente.

## Enlaces

- [GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX)
- [GCSA-AiLab/Hy4-Flash-Uncensored-Archive](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive)
- [Variante Q4_K_M](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M)
- [Variante Q8_0](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0)
- [Documentacion en ingles de la coleccion](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/en.md)
- [Documentacion en chino simplificado](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/zh-CN.md)
- [Modelo original tencent/Hy4-flash-FP8](https://huggingface.co/tencent/Hy4-flash-FP8)
- [Configuracion original](https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json)
- [Tablas de evaluacion originales](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation)
- [Tencent Hy License](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/LICENSE)
- [Guia original de la coleccion GGUF](https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/401314e5a8d3ce2d6531d50792cc99022c3ef25e/README.md)
