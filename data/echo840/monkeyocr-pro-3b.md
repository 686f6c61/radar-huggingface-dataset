# echo840/MonkeyOCR-pro-3B

## Resumen

MonkeyOCR-pro-3B es un modelo multimodal de tipo image-text-to-text especializado en analisis y extraccion de documentos (document parsing / OCR) desarrollado por el equipo de Zhang Li, Yuliang Liu y Xiang Bai, con codigo en el repositorio Yuliang-Liu/MonkeyOCR e identificador Hugging Face echo840/MonkeyOCR-pro-3B. Forma parte de la familia MonkeyOCR, que propone un paradigma de triplete Estructura-Reconocimiento-Relacion (SRR) para simplificar los pipelines modulares de OCR tradicionales sin recurrir a modelos multimodales gigantes para procesar paginas completas.

El modelo tiene 3.000 millones de parametros (indicados en el nombre) y esta disenado para procesar paginas de documentos complejos —texto, tablas, formulas y layout— en chino e ingles, devolviendo representaciones estructuradas. Su relevancia actual radica en que, segun la model card, alcanza el mejor rendimiento global en OmniDocBench tanto en documentos en ingles como en chino, superando a VLMs cerrados y de gran tamano como Gemini 2.0-Flash, Gemini 2.5-Pro, GPT-4o, Qwen2.5-VL-72B e InternVL3-78B, con una huella de parametros mucho menor.

El modelo se publica como pesos safetensors (tamano de repositorio 9,2 GB), usa la libreria monkeyocr y esta etiquetado para chino (zh) e ingles (en). Se acompana de un paper en arXiv (2506.05218) y de una version hermana mas ligera, MonkeyOCR-pro-1.2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM image-text-to-text con paradigma Structure-Recognition-Relation (SRR); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 3B (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 segun el badge del repositorio GitHub; campo de licencia en Hugging Face no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MonkeyOCR adopta un paradigma Structure-Recognition-Relation (SRR) triplet: en lugar de encadenar multiples herramientas especializadas (deteccion de layout, deteccion de lineas, motor OCR, reconstruccion de tablas...) como en los pipelines modulares clasicos, el modelo procesa la estructura del documento, reconoce el contenido y establece las relaciones entre elementos de forma integrada. Este enfoque, segun la model card, evita la ineficiencia computacional de emplear VLMs de gran escala para procesar paginas completas a resolucion alta.

Los detalles concretos de la arquitectura interna (tipo de encoder visual, backbone del LLM, numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada mas alla de la referencia al paper arXiv:2506.05218. Se mencionan como innovaciones destacables la eficiencia de inferencia (hasta ~1 pagina/s en una RTX 4090 para el modelo 3B) y la mejora de la version 1.2B frente al 3B en ciertos escenarios de velocidad, lo que sugiere una optimizacion fuerte del pipeline de inferencia.

## Capacidades

- OCR de documentos completos en chino e ingles con reconstruccion de layout.
- Reconocimiento de estructura de documentos: titulos, parrafos, tablas, formulas y relaciones entre elementos (paradigma SRR).
- Procesamiento image-text-to-text (pipeline oficial del repo).
- Extraccion de contenido estructurado apto para convertir PDF y escaneos a formatos legibles por maquina.
- Procesamiento por lotes de colecciones PDF (evaluado hasta 1.000 paginas en las tablas de velocidad de la model card).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni otros idiomas distintos de zh y en.

## Casos de uso

- Digitalizacion masiva de archivos PDF en chino e ingles: el modelo convierte lotes de cientos o miles de paginas en texto estructurado con ~1 pagina/s en una RTX 4090 y ~0,5 paginas/s en una RTX 3090, lo que lo hace viable para pipelines de digitalizacion de fondo con tarjetas consumer.
- Extraccion de tablas y formulas de literatura cientifica: el paradigma SRR preserva la relacion entre celdas, formulas y texto circundante, facilitando la carga en bases de datos o motores de busqueda.
- Pipelines de ingesta documental para RAG: al producir output estructurado con layout fiel, alimenta chunkers y embeddings con menos perdida de informacion que OCR plano.
- Automatizacion de flujos administrativos: procesamiento de contratos, formularios y expedientes en fondos documentales zh/en con un modelo de 3B desplegable on-premise (datos sensibles sin salida a APIs externas).
- Archivado de prensa y documentos historicos digitalizados: OCR en lote con rendimiento sostenido (0,68-0,72 paginas/s en 3090 para el modelo 3B en la variante VLM OCR).
- Generacion de datasets OCR etiquetados: uso del modelo para pre-anotar documentos y revision humana posterior, aprovechando su precision en benchmarks como OmniDocBench.

## Benchmarks y rendimiento

La model card destaca las siguientes afirmaciones comparativas (sin tablas numericas completas en el texto proporcionado):

- En OmniDocBench, MonkeyOCR-pro-3B obtiene el mejor rendimiento global en documentos en ingles y en chino, por delante de Gemini 2.0-Flash, Gemini 2.5-Pro, GPT-4o, Qwen2.5-VL-72B e InternVL3-78B.
- MonkeyOCR-pro-1.2B supera a MonkeyOCR-3B en un 7,4% en documentos en chino.
- MonkeyOCR-pro-1.2B es aproximadamente un 36% mas rapido que MonkeyOCR-pro-3B con ~1,6% de caida de rendimiento.
- En olmOCR-Bench, MonkeyOCR-pro-1.2B supera a Nanonets-OCR-3B en un 7,3%.

Rendimiento de inferencia (paginas/s) de MonkeyOCR-pro-3B, segun la model card:

| GPU | 50 pag. | 100 pag. | 300 pag. | 500 pag. | 1000 pag. |
|---|---|---|---|---|---|
| RTX 3090 | 0,492 | 0,484 | 0,497 | 0,492 | 0,496 |
| A6000 | 0,585 | 0,587 | 0,609 | 0,598 | 0,608 |
| H800 | 0,923 | 0,768 | 0,897 | 0,930 | 0,891 |
| RTX 4090 | 0,972 | 0,969 | 1,006 | 0,986 | 1,006 |

Velocidad VLM OCR (paginas/s) de MonkeyOCR-pro-3B, segun la model card (datos disponibles parcialmente):

| GPU | 50 pag. | 100 pag. | 300 pag. | 500 pag. | 1000 pag. |
|---|---|---|---|---|---|
| RTX 3090 | 0,705 | 0,680 | 0,711 | 0,700 | 0,724 |
| A6000 | 0,885 | 0,860 | 0,915 | 0,892 | 0,934 |
| H800 | 1,371 | 1,135 | 1,339 | 1,433 | no disponible |

Los valores numericos exactos de MMLU, HumanEval, GSM8K u otros benchmarks generales no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible como dato explicito; con 3B parametros en safetensors (~9,2 GB de repositorio, probablemente en bf16/fp16), cabe con holgura en GPUs de 24 GB y probablemente en GPUs de 16 GB segun el peso real.
- GPUs de referencia en la model card: RTX 3090, RTX 4090, A6000 y H800, todas dentro de la categoria consumer y profesional.
- Cabe en consumer GPU: si, segun las pruebas de velocidad publicadas en RTX 3090 y RTX 4090.
- Opciones de despliegue: la model card usa la libreria monkeyocr (inferencia nativa); no se documentan en la informacion disponible soportes de vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: ~1 pagina/s en RTX 4090, ~0,5 pagina/s en RTX 3090, ~0,6 en A6000 y ~0,9 en H800 para el flujo MonkeyOCR-pro-3B.
- Latencia: no disponible de forma explicita mas alla de las tasas de paginas/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OLMo/Doc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonkeyOCR-pro-3B | 3B | no disponible | Mejor en OmniDocBench (en/zh) segun la model card | Apache 2.0 (badge GitHub); HF no disponible | Hugging Face (echo840), ModelScope |
| MonkeyOCR-pro-1.2B | 1,2B | no disponible | ~36% mas rapido que 3B, ~1,6% menos; +7,3% sobre Nanonets-OCR-3B en olmOCR-Bench | no disponible | Hugging Face |
| Nanonets-OCR-3B | 3B | no disponible | Superado por MonkeyOCR-pro-1.2B en olmOCR-Bench (+7,3%) | no disponible | no disponible |
| Qwen2.5-VL-72B | 72B | no disponible | Superado por MonkeyOCR-pro-3B en OmniDocBench | no disponible | Hugging Face |
| InternVL3-78B | 78B | no disponible | Superado por MonkeyOCR-pro-3B en OmniDocBench | no disponible | Hugging Face |

Nota: los datos de contexto y licencias de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; no hay soporte documentado de otras lenguas.
- Alucinacion: como todo VLM, existe riesgo de halucinacion en documentos degradados o con tipografias raras; no hay datos de tasas de error disponibles.
- Licencia: la model card muestra badge Apache 2.0 (en el repositorio GitHub), pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Parametros y contexto: la longitud de contexto no esta especificada, lo que limita planificar procesamiento de paginas extremadamente densas sin pruebas previas.
- Despliegue: la model card solo documenta la libreria propia monkeyocr; no se especifican integraciones con vLLM, llama.cpp u otros servidores, por lo que la portabilidad puede requerir trabajo adicional.
- Datos de benchmarks: las metricas detalladas de ASR/OCR por conjunto de datos no estan en el texto disponible; las comparativas citadas son afirmaciones resumen del autor.
- Uso en produccion: velocidad inferior a 1 pagina/s en GPUs consumer (excepto 4090 que ronda 1 pagina/s); para volumenes grandes puede requerir GPUs profesionales o paralelizacion.

## Enlaces

- Hugging Face: https://huggingface.co/echo840/MonkeyOCR-pro-3B
- Repositorio GitHub: https://github.com/Yuliang-Liu/MonkeyOCR
- Paper arXiv: https://arxiv.org/abs/2506.05218
- Hugging Face (familia MonkeyOCR): https://huggingface.co/echo840/MonkeyOCR
- ModelScope: https://modelscope.cn/models/l1731396519/MonkeyOCR
- Demo publica: http://vlrlabmonkey.xyz:7685/
- Cuaderno/curso Openbayes: https://openbayes.com/console/public/tutorials/91ESrGvEvBq
- PDFs de evaluacion: https://drive.google.com/drive/folders/1geumlJmVY7UUKdr8324sYZ0FHSAElh7m?usp=sharing
