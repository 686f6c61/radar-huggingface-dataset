# flintglass/Gemma-4-E4B-PrismParse-Clean-GGUF

## Resumen

Gemma-4-E4B-PrismParse-Clean-GGUF es la versión cuantizada en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismParse-Clean, un ajuste fino de google/gemma-4-e4b-it orientado específicamente a OCR y parseo de documentos. Lo desarrolla Flintglass Labs y se distribuye bajo licencia Apache-2.0. El repositorio incluye tres cuantizaciones verificadas para llama.cpp (Q4_K_M, Q5_K_M y Q8_0) junto con el proyector de visión mmproj en F16, lo que permite ejecutar el modelo multimodal en entornos locales.

El modelo resuelve el problema de la extracción estructurada de información a partir de imágenes de documentos: tablas financieras, gráficos convertidos a tablas, facturas y recibos, documentos estructurados y fórmulas matemáticas en LaTeX. Según la model card, el ajuste fino se entrenó sobre el corpus flintglass/PrismParse-Clean-Corpus, sin usar los conjuntos CROHME, DocVQA ni CORD, lo que reduce el riesgo de contaminación por benchmarks conocidos.

La relevancia de esta ficha radica en el salto de rendimiento declarado frente al modelo base: en el conjunto de test multi-documento (n=500) pasa de 77,33% a 99,89% de similitud de caracteres (CharSim) y de 88,41% a 99,80% de F1 por tokens (TokF1). El modelo cuenta con 7.463.013.674 parámetros totales y una ventana de contexto que no se detalla en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de google/gemma-4-e4b-it; no se detalla la arquitectura interna en la información disponible |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0 (GGUF); proyector de visión mmproj en F16; pesos completos en BF16 en el repositorio base |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y mmproj GGUF; BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-e4b-it, un modelo multimodal de tipo image-text-to-text. La información proporcionada no detalla la arquitectura interna (número de capas, mecanismo de atención, configuración del encoder visual), por lo que estos datos se consideran no disponibles. El repositorio GGUF incluye un proyector de visión independiente (mmproj-Gemma-4-E4B-PrismParse-Clean-F16.gguf), lo que confirma que el pipeline procesa imágenes además de texto.

El entrenamiento se realizó sobre el dataset flintglass/PrismParse-Clean-Corpus, con una selección de checkpoint basada estrictamente en el conjunto de validación (n=750, val loss 0,006); se eligió la época 1. La model card indica explícitamente que el corpus excluye CROHME, DocVQA y CORD. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos son no disponibles. La evaluación se realizó con decodificación greedy idéntica (temperature=0.0, enable_thinking=False y el mismo prompt de sistema de OCR) tanto en el modelo base como en el ajustado.

## Capacidades

- OCR de documentos: extracción de texto a partir de imágenes, con conversión a Markdown estructurado.
- Parseo de tablas financieras: reconstrucción de tablas numéricas con alta fidelidad de caracteres y tokens.
- Conversión de gráficos a tablas (chart_to_table): transformación de gráficos visuales en representaciones tabulares.
- Procesamiento de facturas y recibos (invoice_receipt): extracción estructurada de datos de documentos comerciales.
- Reconocimiento de fórmulas matemáticas en LaTeX (latex_math): transcripción de expresiones matemáticas a código LaTeX.
- Procesamiento de documentos estructurados (structured_doc): extracción de contenido de documentos con estructura compleja.
- Entrada multimodal imagen-texto: el pipeline image-text-to-text permite combinar instrucciones textuales con imágenes.
- Modo conversacional: el tag conversational indica soporte de diálogo multi-turno.
- Compatibilidad con endpoints: el tag endpoints_compatible sugiere integración con infraestructuras de inferencia compatibles.

No se menciona en la información disponible soporte de tool calling, function calling, agentes autónomos, audio ni un modo de razonamiento extendido (thinking mode); de hecho, la evaluación se realizó con enable_thinking=False.

## Casos de uso

- Digitalización de archivos financieros: el modelo convierte imágenes de tablas financieras en tablas estructuradas con un 99,85% de CharSim y un 99,96% de TokF1 en el conjunto de test, lo que lo hace adecuado para pipelines de extracción contable y auditoría documental.
- Automatización de cuentas por pagar: procesamiento de facturas y recibos con un 99,99% de CharSim y TokF1, permitiendo extraer importes, fechas y proveedores de imágenes de documentos comerciales sin intervención manual.
- Conversión de gráficos de informes a datos tabulares: la categoría chart_to_table alcanza un 99,97% de CharSim y un 99,85% de TokF1, útil para transformar gráficos de dashboards o publicaciones en datasets reutilizables.
- Extracción de fórmulas científicas: la transcripción de expresiones matemáticas a LaTeX (97,29% de CharSim y 94,49% de TokF1 en el conjunto de matemáticas) sirve para digitalizar apuntes, artículos y libros técnicos.
- Procesamiento de documentos administrativos estructurados: con un 99,97% de CharSim y un 99,91% de TokF1 en structured_doc, es adecuado para extraer datos de formularios, contratos y expedientes.
- Despliegue local de OCR con llama.cpp: las cuantizaciones Q4_K_M, Q5_K_M y Q8_0 junto con el mmproj F16 permiten ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, manteniendo el pipeline de visión.
- Integración en sistemas de gestión documental: al ser compatible con endpoints y con el formato GGUF, puede incorporarse a servicios de ingesta que necesiten convertir imágenes de documentos en Markdown estructurado antes de indexarlas.

## Benchmarks y rendimiento

Los resultados declarados en la model card se midieron sobre el checkpoint BF16 fusionado, antes de la cuantización GGUF, con decodificación greedy idéntica entre modelos.

Resumen global (test_multi n=500 + latex_math/test n=250):

| Modelo | Multi-Doc CharSim | Multi-Doc TokF1 | Math CharSim (n=250) | Math TokF1 (n=250) |
|---|---:|---:|---:|---:|
| google/gemma-4-e4b-it (base) | 77,33% | 88,41% | 83,22% | 68,72% |
| flintglass/Gemma-4-E4B-PrismParse-Clean | 99,89% | 99,80% | 97,29% | 94,49% |
| Delta frente al base | +22,56 pts | +11,39 pts | +14,07 pts | +25,77 pts |

Desglose por categoría (test_multi, n=500):

| Categoría | n | Base CharSim / TokF1 | PrismParse-Clean CharSim / TokF1 | Delta |
|---|---:|---:|---:|---:|
| chart_to_table | 123 | 45,90% / 77,50% | 99,97% / 99,85% | +54,07 pts / +22,35 pts |
| financial_table | 123 | 81,93% / 88,66% | 99,85% / 99,96% | +17,92 pts / +11,30 pts |
| invoice_receipt | 122 | 86,94% / 93,64% | 99,99% / 99,99% | +13,05 pts / +6,35 pts |
| latex_math | 9 | 87,69% / 76,46% | 96,79% / 92,62% | +9,10 pts / +16,16 pts |
| structured_doc | 123 | 93,89% / 94,76% | 99,97% / 99,91% | +6,08 pts / +5,15 pts |

Referencias VLM sin ajuste sobre test_multi (n=500, JSON guardado 49ca1997):

| Modelo | Multi-Doc CharSim | Multi-Doc TokF1 |
|---|---:|---:|
| Gemma-4-31B-IT (referencia OpenRouter) | 88,26% | 95,50% |
| Qwen3.8-27B (referencia OpenRouter) | 87,30% | 95,46% |
| Gemma-4-26B-A4B-IT (referencia OpenRouter) | 83,21% | 92,99% |
| Qwen3-VL-8B-Instruct (referencia OpenRouter) | 81,76% | 91,83% |

La model card señala que Gemma-4-31B-IT generó el contenido Markdown subyacente antes del renderizado programático. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.463.013.674 parámetros, las cuantizaciones Q4_K_M, Q5_K_M y Q8_0 ocupan aproximadamente entre 4 y 8 GB para los pesos del modelo, más el proyector de visión en F16. El tamaño del repositorio es de 20,0 GB, que incluye todas las cuantizaciones y el mmproj.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del modelo, una GPU consumer de gama alta (RTX 4090, 24 GB) o profesional (A100, H100) puede alojar cualquiera de las cuantizaciones con margen para el contexto y el encoder visual.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más de VRAM para Q4_K_M; no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extensión entornos compatibles con GGUF como Ollama o servidores basados en llama.cpp. El tag endpoints_compatible sugiere integración con infraestructuras de endpoints. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OCR (test_multi, CharSim / TokF1) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| flintglass/Gemma-4-E4B-PrismParse-Clean-GGUF | 7.463.013.674 | no disponible | 99,89% / 99,80% (BF16 fusionado) | Apache-2.0 | GGUF en Hugging Face |
| Gemma-4-31B-IT (referencia) | no disponible | no disponible | 88,26% / 95,50% | no disponible | referencia vía OpenRouter |
| Qwen3.8-27B (referencia) | no disponible | no disponible | 87,30% / 95,46% | no disponible | referencia vía OpenRouter |
| Qwen3-VL-8B-Instruct (referencia) | no disponible | no disponible | 81,76% / 91,83% | no disponible | referencia vía OpenRouter |

Los datos de la comparativa proceden de la model card y corresponden a referencias sin ajuste evaluadas sobre test_multi (n=500). No se dispone de información sobre contexto, licencia ni parámetros de los modelos de referencia más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse únicamente en inglés, el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido no presente en la imagen, especialmente en documentos con baja calidad visual o estructuras atípicas; los benchmarks declarados no cubren estos escenarios.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de inglés y no se especifica la longitud de contexto, lo que impide garantizar el procesamiento de documentos muy extensos.
- Restricciones de licencia: la licencia es Apache-2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it, cuyos términos no se detallan en la información disponible.
- Caveat de cuantización: los resultados de benchmarks se midieron sobre el checkpoint BF16 fusionado antes de la cuantización; el rendimiento de las versiones Q4_K_M, Q5_K_M y Q8_0 puede diferir y no se reporta.
- Madurez del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día, lo que limita la validación independiente por parte de la comunidad.
- Dependencia del prompt de sistema: la evaluación usó un prompt de sistema de OCR idéntico y decodificación greedy; el comportamiento puede variar con otras configuraciones de muestreo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse-Clean-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse-Clean
- Dataset de entrenamiento: flintglass/PrismParse-Clean-Corpus (referenciado en la model card; no se proporciona URL directa)
- Modelo original: google/gemma-4-e4b-it (referenciado en la model card; no se proporciona URL directa)
- llama.cpp: no se proporciona enlace en la información disponible
- Paper, blog o demo: no disponibles
