# IteraCompute/granite-docling-v2-2b-MXFP4

## Resumen

IteraCompute/granite-docling-v2-2b-MXFP4 es una cuantizacion en formato OCP MXFP4 (W4A16, compressed-tensors) del modelo multimodal ibm-granite/granite-docling-v2-2b de IBM, publicada por IteraCompute. El modelo base es un modelo de vision-lenguaje especializado en conversion de documentos a DocLang: dado un documento (imagen de pagina) produce DocLang, el formato de marcado de Docling que captura estructura, tablas en OTSL, formulas en LaTeX y bounding boxes.

La relevancia de esta version es la compresion de pesos: pasa de 5,00 GiB en BF16 a 3,35 GiB (una reduccion del 33,1%), lo que permite desplegar el modelo en GPUs consumer de gama media y en GPUs de borde, ademas de servidores Ampere/Hopper mediante vLLM con kernels Marlin W4A16 y en AMD ROCm. La cuantizacion se aplica unicamente a las matrices FFN del backbone de texto (72 matrices), manteniendo en BF16 nativo el encoder de vision (27 capas), los conectores DeepStack, los bloques de atencion y las 3 cabezas de decodificacion especulativa MTP.

El modelo conserva las capacidades del original: 12 idiomas, parsing de tablas, formulas y layout, y decodificacion especulativa de 3 tokens. Esta ficha documenta la build cuantizada; los detalles del modelo base se indican como tales cuando la informacion procede de la model card del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + backbone de texto) con cabezas MTP de decodificacion especulativa; cuantizacion W4A16 sobre FFN del backbone de texto |
| Parametros totales | no disponible (el nombre del repo indica 2b, dato no verificado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, compressed-tensors), bloques de 32 elementos con escala E8M0; pesos de vision, atencion, MTP y embeddings en BF16 nativo |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base combina un encoder de vision de 27 capas (892,9 MiB en BF16) con conectores DeepStack y un backbone de texto de 24 capas. Esta build cuantizada mantiene integramente en BF16 el encoder de vision, los conectores, los 24 bloques de self-attention (480,0 MiB), las 3 cabezas MTP de decodificacion especulativa (396,1 MiB) y los embeddings mas lm_head (1.045,3 MiB), lo que suma 2,75 GiB en BF16 nativo. Solo se cuantizan las 72 matrices FFN del backbone de texto (gate, up y down proj de las 24 capas), que pasan a MXFP4.

La cuantizacion usa busqueda de escala E8M0 por bloque: para cada bloque de 32 elementos se evaluan tres candidatos de exponente potencia de dos (floor(log2(amax/6)) con desplazamientos -1, 0 y +1) y se elige el que minimiza el error cuadratico de reconstruccion. El resultado reportado es un SQNR medio de 19,029 dB con minimo de 18,85 dB. La build se genero desde el commit fijado 1188de9c73d1944d15bbd03ea8691fffe9d1ac09 del modelo base, con validacion estructural previa y sumas SHA256 publicadas. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF/DPO); la model card de la cuantizacion no los reproduce.

## Capacidades

- Conversion de documentos a DocLang: parsing de estructura de pagina, secciones, parrafos y orden de lectura.
- Extraccion de tablas en formato OTSL.
- Reconocimiento de formulas matematicas en LaTeX.
- Deteccion de layout con bounding boxes de 512x512.
- OCR y parsing de documentos en 12 idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Decodificacion especulativa con 3 cabezas MTP para acelerar la generacion.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos corporativos: procesar lotes de PDFs escaneados y convertirlos a DocLang estructurado para indexacion posterior; el modelo maneja layout, tablas y formulas en una sola pasada y el peso reducido (3,35 GiB) permite ejecutarlo en estaciones de trabajo con GPU consumer.
- Extraccion de tablas financieras: convertir tablas de informes anuales a OTSL preservando la estructura de filas y columnas, lo que facilita su conversion posterior a CSV o bases de datos sin post-procesado heuristico.
- Conversion de literatura cientifica: extraer formulas en LaTeX y secciones de papers para alimentar repositorios de conocimiento o pipelines de revision bibliografica, gracias al soporte de formulas y a los 12 idiomas.
- Pipeline RAG sobre documentos: usar el modelo como etapa de parsing en un sistema de recuperacion aumentada, generando DocLang que se trocea y embebe; el contexto de 12 idiomas cubre corpus multilingues.
- Despliegue en el borde o en equipos de oficina: servir el modelo con vLLM en una RTX 4060/4090 o en una RTX 5090 con kernels Marlin W4A16, procesando documentos localmente sin enviar datos sensibles a la nube.
- Procesamiento masivo en servidores: desplegar en A100, L40S o H100 con vLLM Marlin W4A16 para alto throughput por lotes, o en AMD Instinct con ROCm, aprovechando la reduccion de VRAM para aumentar la concurrencia.
- Normalizacion de documentos multilingues: unificar contratos o formularios en espanol, aleman, frances, arabe o japones a un formato estructurado comun para sistemas de gestion documental.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Content 1-NED (modelo base, 20.502 paginas) | 95,8% |
| SQNR medio FFN (esta build MXFP4) | 19,029 dB |
| SQNR minimo FFN (esta build MXFP4) | 18,85 dB |
| SQNR medio FFN (build NVFP4 hermana) | 20,466 dB |
| Tamano de safetensors BF16 (base) | 5,00 GiB (5,37 GB) |
| Tamano de safetensors MXFP4 (esta build) | 3,35 GiB (3,59 GB) |
| Tamano de safetensors NVFP4 (build hermana) | 3,38 GiB (3,63 GB) |
| Reduccion de VRAM frente a BF16 | -33,1% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la cifra de 1-NED corresponde al modelo base segun la model card de la cuantizacion y no se ha re-evaluado en esta build.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,35 GiB solo de pesos en MXFP4; con overhead de runtime y cache KV, un despliegue practico requiere del orden de 4-8 GB de VRAM, segun la model card.
- GPUs consumer compatibles: RTX 3060, 4060, 4090, 5070 y 5090 (Blackwell y Ada/Ampere con kernels Marlin W4A16).
- Servidores: A100, L40S y H100 mediante vLLM con Marlin W4A16; tambien AMD Instinct con ROCm.
- Cabe en GPU consumer: si, en tarjetas de 4-8 GB o superiores.
- Opciones de despliegue: vLLM (libreria declarada) y Transformers; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa con 3 cabezas MTP del modelo base esta disenada para acelerar la generacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/granite-docling-v2-2b-MXFP4 (esta build) | no disponible (nombre indica 2b) | no disponible | MXFP4, 3,35 GiB | Apache 2.0 | Compatible Blackwell, RTX 30/40, Hopper Marlin y ROCm; SQNR 19,029 dB |
| IteraCompute/granite-docling-v2-2b-NVFP4 | no disponible (nombre indica 2b) | no disponible | NVFP4, 3,38 GiB | Apache 2.0 | Solo Blackwell (group_size=16); SQNR 20,466 dB |
| ibm-granite/granite-docling-v2-2b (base) | no disponible (nombre indica 2b) | no disponible | BF16, 5,00 GiB | Apache 2.0 | Referencia de calidad; requiere 8-16 GB+ de VRAM |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de parsing de documentos de la competencia (por ejemplo, alternativas OCR o VLM genericas); se indica como no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision en las FFN del backbone de texto (SQNR medio 19,029 dB, minimo 18,85 dB); puede degradar ligeramente la fidelidad en tareas sensibles a matices, aunque vision, atencion y MTP se conservan en BF16.
- El modelo esta especializado en conversion de documentos a DocLang; no es un modelo de proposito general y su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en OCR y parsing: el modelo puede generar texto o estructuras que no aparecen en la imagen; conviene validar la salida en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo derivado de un base de IBM, hereda los sesgos de sus datos de entrenamiento, no documentados aqui.
- Longitud de contexto: no disponible; documentos muy largos o de muchas paginas pueden requerir troceado previo.
- Licencia Apache 2.0, permisiva para uso comercial, pero se recomienda verificar los terminos del modelo base y de los datos de entrenamiento originales.
- El formato MXFP4 requiere kernels compatibles (vLLM con compressed-tensors y Marlin W4A16); otros runtimes pueden no soportarlo o caer a rutas mas lentas.
- El modelo se publico con fecha 2026-12-11 y cuenta con muy pocas descargas (47) y ningun like en el momento de la consulta; la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/granite-docling-v2-2b-MXFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Build hermana NVFP4: https://huggingface.co/IteraCompute/granite-docling-v2-2b-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
