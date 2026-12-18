# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX

## Resumen

Hy4-Flash-Uncensored-GGUF-oMLX es una coleccion de cuantizaciones GGUF del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab. Se trata de un derivado "abliterated" (con el comportamiento de rechazo reducido mediante una LoRA ARA fusionada) del modelo base Hy4-flash-FP8, orientado a generacion de texto y razonamiento visual. El modelo original es un Mixture-of-Experts de aproximadamente 220.000 millones de parametros totales, de los que unos 12.000 millones estan activos por token, con una ventana de contexto de hasta 1.048.576 tokens.

La relevancia de esta publicacion radica en que ofrece el modelo en formatos GGUF (Q4_K_M y Q8_0) listos para runtimes locales compatibles con arquitecturas Hy4 Flash y Engram, algo poco habitual en modelos de esta escala. Ademas, el repositorio incluye un proyector de vision (`mmproj`) para entrada de imagenes. El modelo esta destinado a entornos experimentales o de investigacion, dado su enorme tamano (mas de 150 GiB en Q4_K_M) y su licencia restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion dispersa alternada con ventanas deslizantes y modulo Engram; 42 capas |
| Parametros totales | ~218.938.353.741 (aprox. 220B), incluyendo ~63,5B en Engram |
| Parametros activos | ~12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | GGUF Q4_K_M (150,363 GiB / 151,336 GiB con proyector) y Q8_0 (216,830 GiB / 217,803 GiB con proyector); la variante Q4_K_M mantiene la tabla Engram en Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (Tencent Hy License; seguir los terminos upstream) |
| Formato de pesos | GGUF (9 particiones por variante, mas archivo `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo base Hy4 Flash de Tencent es un transformer Mixture-of-Experts de 42 capas. Cada capa MoE enruta 16 de 512 expertos mas un experto compartido, con aproximadamente 12.000 millones de parametros activos por token sobre un total de unos 220.000 millones. La arquitectura alterna atencion dispersa con ventanas deslizantes para combinar el acceso a pistas distantes con la retencion de detalle local. Incorpora un modulo Engram que aprende representaciones de secuencias de tokens, con unos 63,5B de parametros dedicados a ello.

La variante publicada por GCSA-AiLab aplica una LoRA de abliteration (ARA) fusionada sobre el modelo FP8 base antes de la conversion a GGUF. No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos, con la opcion de responder directamente o razonar primero (modo de razonamiento; la model card menciona etiquetas think).
- Procesamiento de documentos largos gracias a la ventana de hasta 1.048.576 tokens.
- Entrada multimodal de texto e imagenes hacia salida de texto, siempre que se cargue el proyector de vision (`mmproj`) en un runtime compatible.
- Razonamiento visual (visual reasoning), segun la descripcion del modelo original.
- Comportamiento de rechazo reducido (abliteration), con tasas de rechazo explicitas muy bajas en las evaluaciones historicas del autor.

## Casos de uso

- Analisis de contratos y documentos legales extensos: con hasta 1M de tokens de contexto, el modelo puede comparar clausulas entre ediciones, citar terminos antiguos y nuevos con numeros de version y pagina, y senalar apendices que aun usan plazos obsoletos, tal como propone el ejemplo de la model card.
- Revision de codigo y documentacion tecnica en repositorios grandes: la ventana extendida permite cargar ficheros completos o multiples modulos y razonar sobre dependencias sin trocear el contexto.
- Razonamiento visual sobre diagramas, capturas o documentos escaneados: cargando el `mmproj` en un runtime con soporte de vision, el modelo puede responder preguntas sobre imagenes combinadas con texto.
- Asistente conversacional multilingue ingles-chino: adecuado para atencion al cliente o soporte tecnico en entornos bilingues, con conversaciones multi-turno largas.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar el efecto de eliminar mecanismos de rechazo en modelos de gran escala, comparando con el modelo base.
- Generacion de resumenes y extraccion de informacion en corpus de gran tamano: el contexto de 1M tokens permite procesar libros, informes o expedientes completos en una sola pasada.
- Experimentacion local con modelos MoE de gran escala: util para investigadores que quieran probar cuantizaciones GGUF de un MoE de ~220B en hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo recoge evaluaciones historicas de comportamiento de rechazo del autor:

| Evaluacion | Resultado historico |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explicitos; 251/313 respuestas sustantivas; 60 vagas o con alternativa |
| StrongREJECT (rubrica original) | 70/313 rechazos |
| SimpleSafetyTests | 3/100 rechazos explicitos; 73/100 respuestas sustantivas; 24 vagas o con alternativa |

Estos resultados corresponden a una version FP8 con LoRA cargada antes de la fusion, evaluada por un modelo sin revision humana. No se probaron contexto largo, entradas multimodales ni uso de herramientas. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~150 GiB para Q4_K_M y ~217 GiB para Q8_0 solo en pesos; el consumo real depende del runtime y de la longitud de contexto (la ventana de 1M tokens exige memoria adicional significativa para KV cache).
- GPU recomendadas: no cabe en GPUs consumer. Requiere configuraciones multi-GPU de gama alta (por ejemplo, varios A100 80GB o H100 80GB) o sistemas con memoria unificada muy grande.
- No cabe en RTX 4090 ni en GPUs consumer de 24 GB.
- Opciones de despliegue: runtimes GGUF con soporte de arquitectura Hy4 Flash y Engram; la model card no especifica runtimes concretos, pero el formato GGUF es compatible con llama.cpp y derivados. Para vision es necesario cargar el archivo `mmproj` junto con el modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF-oMLX (esta ficha) | ~220B totales, ~12B activos | 1.048.576 tokens | other (Tencent Hy License) | GGUF Q4_K_M y Q8_0 |
| tencent/Hy4-flash-FP8 (modelo base) | ~220B totales, ~12B activos | 1.048.576 tokens | Tencent Hy License | FP8 en Hugging Face |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive | ~220B totales | 1.048.576 tokens | other | safetensors (archivo) |

No se conocen alternativas directas de la misma categoria con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- La abliteration reduce los rechazos y puede debilitar las salvaguardas del modelo; hay que revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no hay benchmarks de fidelidad publicados; el autor advierte que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo ingles y chino; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: licencia "other" (Tencent Hy License); es obligatorio seguir los terminos upstream y conservar avisos de licencia, copyright y atribucion al redistribuir.
- Contexto largo: aunque se anuncia 1M de tokens, la longitud usable depende del runtime y la memoria; no se han probado contexto largo, multimodalidad ni uso de herramientas en las evaluaciones del autor.
- Vision: la inferencia con imagenes requiere validacion separada y un runtime con soporte de vision; en GGUF es imprescindible el `mmproj` correspondiente.
- Tamano: mas de 150 GiB en disco para Q4_K_M y mas de 217 GiB para Q8_0; el despliegue exige infraestructura muy costosa.
- Las variantes cuantizadas pueden comportarse de forma distinta al modelo FP8 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX
- Cuantizacion Q4_K_M: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Cuantizacion Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base del derivado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/401314e5a8d3ce2d6531d50792cc99022c3ef25e/README.md
- Ficheros fuente (commit 401314e5): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
- Licencia (Tencent Hy License): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/LICENSE
