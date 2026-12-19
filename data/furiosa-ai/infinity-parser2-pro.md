# furiosa-ai/Infinity-Parser2-Pro

## Resumen

Infinity-Parser2-Pro es un modelo vision-language de tipo image-text-to-text especializado en parsing y comprension de documentos, desarrollado por Furiosa AI (el repositorio apunta al proyecto INF-MLLM de infly-ai). Convierte imagenes de documentos —PDF, periodicos, tablas, graficos, formulas matematicas y quimicas— en Markdown estructurado, resolviendo el problema de extraer informacion fiable de documentos complejos con maquetacion variable.

El modelo parte de la arquitectura Qwen3.5 MoE (tag `qwen3_5_moe`) y cuenta con 35.107.181.936 parametros totales segun los metadatos del Hub, con un repositorio de 70,2 GB en formato safetensors. Se entrena sobre el dataset Infinity-Doc2-5M, con casi 5 millones de muestras de parsing documental, y emplea un esquema de reinforcement learning multitarea con recompensas verificables.

Su relevancia actual radica en que declara resultados estado del arte en olmOCR-Bench (87,6 %) y ParseBench (74,3 %), por delante de DeepSeek-OCR-2, PaddleOCR-VL-1.5 y MinerU2.5, y se publica bajo licencia Apache 2.0, lo que facilita su adopcion comercial en pipelines de digitalizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), vision-language image-text-to-text |
| Parametros totales | 35.107.181.936 (aprox. 35,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Infinity-Parser2-Pro es un modelo multimodal de arquitectura Mixture-of-Experts derivada de Qwen3.5, orientado a la tarea image-text-to-text. El modelo consolida en una unica arquitectura capacidades de parsing multimodal: analisis de layout, reconocimiento de tablas, parsing de graficos, reconocimiento de formulas matematicas y quimicas, document VQA y comprension multimodal general. No se detallan en la informacion disponible el numero de expertos, la dimension oculta ni la longitud de contexto nativa.

El entrenamiento se apoya en dos pilares descritos por el autor. Primero, un motor de datos sinteticos ampliado que cubre formatos de documento de maquetacion fija y flexible, con cerca de 5 millones de muestras de parsing diversas y una estrategia de muestreo adaptativo dinamico para equilibrar el aprendizaje multitarea. Segundo, un esquema de reinforcement learning multitarea con un sistema de recompensas verificables que permite cooptimizar simultaneamente parsing de documentos, parsing de elementos, parsing de graficos, parsing de formulas quimicas, document VQA y comprension multimodal general. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO clasico.

## Capacidades

- Generacion de texto y salida en Markdown estructurado a partir de imagenes de documentos.
- Parsing de documentos completos (PDF, periodicos, formularios) con analisis de layout.
- Reconocimiento y reconstruccion de tablas (evaluado en PubTabNet).
- Parsing de graficos y conversion de graficos a tabla (Chart2Table).
- Reconocimiento de formulas matematicas (evaluado en UniMERNet) y de formulas quimicas.
- Document VQA (preguntas y respuestas sobre el contenido del documento).
- Comprension multimodal general como capacidad secundaria del modelo.
- Capacidad conversacional declarada en los tags del Hub.
- Soporte multilingue con enfasis en ingles y chino.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos PDF: el modelo convierte paginas escaneadas en Markdown con estructura preservada, adecuado para proyectos de migracion de fondos documentales donde la fidelidad de layout y tablas es critica.
- Extraccion de tablas financieras: con 94,76 en PubTabNet (val), puede reconstruir tablas complejas de informes anuales o estados contables para alimentar bases de datos estructuradas.
- Procesamiento de literatura cientifica: el reconocimiento de formulas matematicas (97,7 en UniMERNet) y quimicas permite extraer ecuaciones y compuestos de articulos para indexacion o busqueda semantica.
- Analisis de graficos en informes: la capacidad Chart2Table convierte graficos de barras o lineas en tablas de datos, util para automatizar la extraccion de series temporales de informes corporativos.
- Atencion al cliente y automatizacion documental: el modelo puede procesar facturas, contratos o formularios enviados por usuarios y devolver su contenido estructurado en Markdown para su validacion posterior.
- Generacion de corpus para RAG: al producir Markdown limpio y estructurado, sirve como etapa previa de ingestión en pipelines de retrieval-augmented generation sobre documentacion tecnica o legal.
- Analisis de layout para sistemas de archivo: con evaluacion en DocLayNet y D4LA, puede segmentar regiones de pagina (titulos, columnas, figuras) para sistemas de gestion documental.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Tarea / Benchmark | Infinity-Parser2-Pro | Infinity-Parser2-Flash | PaddleOCR-VL-1.5 | DeepSeek-OCR-2 | MinerU2.5 | Gemini-3-Pro |
|---|---|---|---|---|---|---|
| olmOCR-bench | 87,6 | 86,0 | 78,5 | 76,3 | 75,2 | - |
| ParseBench | 74,3 | 72,2 | 66,0 | 41,2 | 45,9 | 69,1 |
| OmniDocBench-v1.6 | 93,95 | 91,98 | 94,87 | 90,17 | 92,98 | 92,85 |
| DocLayNet (mIoU) | 64,93 | 64,97 | 71,05 | 45,62 | 67,74 | - |
| D4LA (mIoU) | 52,41 | 46,05 | 50,21 | 33,03 | 51,62 | - |
| OmniDocBench-v1.5-Layout (mIoU) | 74,56 | 73,07 | 74,80 | 55,28 | 76,28 | - |
| OmniDocBench-v1.5-TextBlock | 95,05 | 94,31 | 94,97 | 84,13 | 86,00 | - |
| PubTabNet (val) | 94,76 | 92,41 | 84,60 | 89,53 | 89,07 | 91,40 |
| UniMERNet | 97,7 | 96,5 | 95,8 | 79,8 | 96,5 | 96,4 |

Notas: el autor marca con asterisco algunos valores de la tabla original (posiblemente resultados reproducidos o con condiciones distintas); no se detalla el significado en la informacion disponible. El throughput de la variante Flash se reporta como 1.624 tokens/s frente a 441 tokens/s del Infinity-Parser-7B anterior (3,68x). No se publican cifras de throughput para la variante Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 35,1 B de parametros totales y pesos safetensors de 70,2 GB en el repositorio, la inferencia en precision de 16 bits requeriria del orden de 70 GB de VRAM mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 35-40 GB y en 4 bits los 18-22 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamano, el despliegue en precision completa encaja en A100 80 GB, H100 80 GB o H200; en cuantizacion baja podria caber en GPUs consumer de 24 GB (RTX 4090) o 32 GB, sin datos oficiales que lo confirmen.
- Cabe en consumer GPU: no confirmado; solo seria viable con cuantizacion agresiva y no se publican pesos cuantizados.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del Hub. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.624 tokens/s para Infinity-Parser2-Flash (3,68x sobre Infinity-Parser-7B); para Pro no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | olmOCR-bench | ParseBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Infinity-Parser2-Pro | 35,1 B (MoE) | no disponible | 87,6 | 74,3 | Apache 2.0 | Hugging Face |
| Infinity-Parser2-Flash | no disponible | no disponible | 86,0 | 72,2 | no disponible en la info | Hugging Face |
| PaddleOCR-VL-1.5 | no disponible | no disponible | 78,5 | 66,0 | no disponible en la info | no disponible en la info |
| DeepSeek-OCR-2 | no disponible | no disponible | 76,3 | 41,2 | no disponible en la info | no disponible en la info |
| MinerU2.5 | no disponible | no disponible | 75,2 | 45,9 | no disponible en la info | no disponible en la info |
| Gemini-3-Pro | no disponible (propietario) | no disponible | - | 69,1 | propietaria | API |

Infinity-Parser2-Pro lidera en olmOCR-bench y ParseBench segun los datos del autor, mientras que PaddleOCR-VL-1.5 le supera en DocLayNet y OmniDocBench-v1.6, y MinerU2.5 en OmniDocBench-v1.5-Layout. La ventaja diferencial del modelo es la licencia Apache 2.0 combinada con el rendimiento en parsing integral.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos sinteticos y un corpus de documentos, puede heredar sesgos de las fuentes y de los generadores sinteticos.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en regiones de baja calidad, documentos degradados o layout atipico; no se publican tasas de error por tipo de documento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada; los idiomas declarados son ingles, chino y multilingue, sin garantias detalladas para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar las condiciones del dataset Infinity-Doc2-5M si se reentrena.
- Caveats para produccion: el repositorio ocupa 70,2 GB y el modelo tiene 35,1 B de parametros, lo que implica coste de inferencia elevado; no hay pesos cuantizados oficiales ni recetas de despliegue en vLLM/llama.cpp; los benchmarks son autoinformados por el autor y algunos valores llevan asterisco sin explicacion.
- El identificador del repositorio (furiosa-ai) difiere del autor citado en la model card (infly-ai); conviene verificar la procedencia antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/furiosa-ai/Infinity-Parser2-Pro
- Repositorio GitHub: https://github.com/infly-ai/INF-MLLM
- Dataset: https://huggingface.co/datasets/infly/Infinity-Doc2-5M
- Paper: https://arxiv.org/pdf/2607.07836
- Demo: https://huggingface.co/spaces/infly/Infinity-Parser2-Demo
- Variante Flash: https://huggingface.co/infly/Infinity-Parser2-Flash
- Variante Pro (referencia de la model card): https://huggingface.co/infly/Infinity-Parser2-Pro
