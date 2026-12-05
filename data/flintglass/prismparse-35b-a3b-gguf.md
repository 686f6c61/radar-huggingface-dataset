# flintglass/PrismParse-35B-A3B-GGUF

## Resumen

PrismParse-35B-A3B es un modelo de lenguaje y vision (VLM) especializado en OCR y extraccion estructurada de documentos, desarrollado por el usuario flintglass. La version aqui descrita es la cuantizacion GGUF del modelo base, publicada para su uso con llama.cpp y Ollama. El modelo parte de una arquitectura Mixture of Experts (MoE) derivada de Qwen3.5-35B-A3B, con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite velocidad de inferencia de un modelo de 3B pese al tamano total.

El modelo resuelve el problema de la digitalizacion y estructuración de documentos: extraccion de campos de facturas, tablas, formulas manuscritas y texto impreso, con salida en JSON estricto. Segun la model card, alcanza un 90,56% de media en cinco benchmarks (una mejora de 34,71 puntos), un 86,55% de F1 en celdas de tabla en PubTabNet, un 100% de JSON valido en CORD y facturas, y un 97,99% en LaTeX manuscrito.

Es relevante ahora porque combina un rendimiento alto en tareas de parsing documental con un coste de inferencia propio de un modelo de 3B activos, lo que lo hace viable en portatiles y GPUs de consumo. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (VLM) derivado de Qwen3.5-35B-A3B, con proyector de vision mmproj |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3.000 millones (3B-Active) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M; proyector de vision en F16 (mmproj-F16) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre una columna vertebral MoE de tipo Qwen3.5-35B-A3B, con unos 34.660 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incorpora un proyector de vision nativo en FP16 (mmproj-F16) que se distribuye como archivo separado y es obligatorio junto con cualquier cuantizacion del backbone. La arquitectura combina procesamiento de imagen y texto para tareas de image-text-to-text.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card indica que el modelo base es flintglass/PrismParse-35B-A3B y que la licencia Apache-2.0 se hereda tanto de Qwen/Qwen3.5-35B-A3B como del modelo base. Las cuantizaciones fueron verificadas con llama-mtmd-cli sobre imagenes de facturas renderizadas antes de su publicacion.

## Capacidades

- OCR de documentos: extraccion de texto impreso desde imagenes de documentos.
- Parsing estructurado: generacion de JSON estricto a partir de facturas y documentos CORD (100% de JSON valido segun la model card).
- Extraccion de tablas: reconocimiento y estructuración de celdas de tabla (86,55% de F1 en PubTabNet).
- Reconversion de formulas manuscritas a LaTeX (97,99% segun la model card).
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Capacidades multilingues, con soporte declarado de ingles y otros idiomas.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Digitalizacion de facturas: el modelo recibe la imagen de una factura y devuelve un objeto JSON estricto con campos y lineas de detalle, lo que permite integrarlo directamente en un ERP o pipeline contable sin postprocesado de formato.
- Extraccion de tablas de informes: a partir de capturas o escaneos de tablas, reconstruye la estructura de celdas con un F1 alto en PubTabNet, util para migrar datos tabulares a hojas de calculo o bases de datos.
- Procesamiento de documentos manuscritos: convierte formulas y anotaciones manuscritas a LaTeX, adecuado para digitalizar apuntes cientificos o material academico.
- Despliegue en portatil o GPU de consumo: gracias a los 3B parametros activos y a las cuantizaciones Q4_K_M (~21 GB) y Q5_K_M (~25 GB), puede ejecutarse en local con llama.cpp u Ollama para tareas de OCR sin depender de la nube.
- Pipeline de ingestion documental: integrado mediante llama-mtmd-cli o la API compatible de llama.cpp, puede formar parte de un flujo automatizado que procese lotes de imagenes y emita JSON validado.
- Extraccion de campos en atencion al cliente o back office: dado un escaneo de un documento de identidad o un formulario, el modelo devuelve los campos estructurados para su validacion automatica.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Media de 5 benchmarks | 90,56% (+34,71 puntos) |
| PubTabNet (F1 en celdas de tabla) | 86,55% (#1 historico segun la model card) |
| CORD (JSON valido) | 100% |
| Facturas (JSON valido) | 100% |
| LaTeX manuscrito | 97,99% |

No se detallan en la informacion disponible los resultados individuales de los cinco benchmarks que componen la media ni las comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21 GB para Q4_K_M y unos 25 GB para Q5_K_M, mas el proyector de vision F16.
- GPU recomendadas: A100, H100 o GPUs profesionales con 24 GB o mas; en consumer, RTX 4090 (24 GB) puede alojar Q4_K_M y, con margen ajustado, Q5_K_M.
- Cabe en GPU de consumo de gama alta con 24 GB; en GPUs de 16 GB no cabe la cuantizacion completa y requeriria offloading a CPU/RAM.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli), Ollama y endpoints compatibles con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card afirma velocidad de un modelo de 3B activos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismParse-35B-A3B (GGUF) | 34,66B totales / ~3B activos | no disponible | OCR y parsing documental VLM | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-35B-A3B (base) | 35B totales / ~3B activos | no disponible | LLM/VLM generalista | Apache-2.0 (segun herencia) | Hugging Face |
| Alternativas OCR/VLM de proposito general | no disponible | no disponible | OCR generico | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No se documentan en la informacion disponible sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos generativos; en extraccion de campos conviene validar el JSON contra un esquema antes de usarlo en produccion.
- La longitud de contexto no esta especificada, lo que limita la planificacion para documentos muy extensos o multiples paginas.
- El soporte de idiomas se declara como ingles y multilingue, sin detalle de cobertura ni calidad por idioma; el castellano no se confirma explicitamente.
- La cuantizacion GGUF puede degradar la precision respecto al modelo BF16 original, especialmente en tareas de OCR fino y tablas densas.
- Requiere el archivo mmproj-F16 junto con la cuantizacion; sin el, la funcionalidad de vision no esta disponible.
- Licencia Apache-2.0, que permite uso comercial, pero se hereda de los modelos base y conviene revisar sus terminos.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para flujos agenticos.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismParse-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismParse-35B-A3B
- Coleccion de cuantizaciones GGUF: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo de referencia Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
