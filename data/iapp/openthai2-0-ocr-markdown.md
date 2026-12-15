# iapp/OpenThai2.0-OCR-Markdown

## Resumen

OpenThai2.0-OCR-Markdown es un modelo de vision-lenguaje especializado en conversion de paginas de documentos tailandeses e ingleses a Markdown, con tablas representadas como HTML. Lo desarrolla iApp Technology (bajo la marca OpenThai, anteriormente OpenThaiGPT) y se presenta como un fine-tune de 0,6B parametros sobre NVIDIA Nemotron 3.5 Parse, del que hereda la pila de inferencia, las cajas de layout, las clases de bloque y el orden de lectura. La model card del repositorio lo identifica internamente como OpenThai2.2-OCR-Markdown-20261127, aunque el identificador del Hub mantiene la nomenclatura 2.0.

El modelo resuelve un problema concreto: la digitalizacion fiable de documentos tailandeses con estructura compleja (tablas, encabezados, formulas) y de fotografias de movil con perspectiva o inclinacion, un escenario donde los OCR genericos pierden precision por la segmentacion de palabras del tailandes, que no usa espacios. Con 630.800.504 parametros y un repositorio de 7,8 GB, esta disenado para despliegue en produccion con vLLM y decodificacion especulativa DFlash2, lo que reduce el tiempo por pagina a 0,51 s en una H100.

Su relevancia actual radica en que compite directamente con Typhoon OCR V2 0.8B en el nicho de OCR tailandes, con ventajas declaradas de +6,0 puntos en documentos con tablas y +5,5 en texto impreso, siendo un 3,4x mas rapido en inferencia pagina a pagina. La licencia OpenMDW 1.1 y la disponibilidad de pesos en safetensors y ONNX facilitan su integracion en pipelines documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron Parse (transformer vision-lenguaje, image-text-to-text) con cabeza de borrador especulativo DFlash2 |
| Parametros totales | 630.800.504 (aproximadamente 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 16384`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors, ONNX |
| Modelo base | nvidia/Nemotron-3.5-Parse |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 7,8 GB |
| Descargas | 150.367 |
| Likes | 72 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de NVIDIA Nemotron 3.5 Parse, un modelo vision-lenguaje de tipo image-text-to-text orientado a parsing de documentos. La arquitectura subyacente es un transformer multimodal que procesa una imagen de pagina y genera una secuencia estructurada que incluye el Markdown del documento, las cajas delimitadoras de cada bloque, su clase y el orden de lectura. Sobre esta base, iApp anade un cabezal de borrador especulativo DFlash2 (block drafter de NVIDIA, 32 tokens) que acelera la decodificacion sin alterar la precision: segun la model card, el texto tailandes obtiene 90,35 con drafting frente a 90,15 sin el.

El entrenamiento se realizo en dos fases visibles. La version 2.1 se entreno sobre documentos tailandeses e ingleses; la 2.2 anadio 9.000 fotografias simuladas de movil con perspectiva pronunciada y pantallas fotografiadas, lo que elevo la puntuacion en MDPBench de 82,5 a 86,1 cuando se activan los pasos opcionales de orientacion y enderezado. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que el modelo conserva la pila de servicio de Parse, incluyendo la clase `DocumentParser` del paquete `nemotron_parse`.

## Capacidades

- Conversion de paginas de documentos a Markdown con tablas en HTML (con `rowspan` y `colspan`) y formulas en notacion `$$...$$`.
- Extraccion de layout: devuelve cajas delimitadoras y clase de bloque para cada elemento, en orden de lectura.
- Procesamiento de documentos tailandeses e ingleses, con enfasis en la segmentacion correcta del tailandes.
- Manejo de fotografias de movil mediante dos pasos opcionales desactivados por defecto: orientacion automatica de paginas giradas o invertidas (modelo auxiliar OpenThai2.2-OCR-Text, 8 MB) y enderezado de fotos curvadas o inclinadas (UVDoc ONNX, 32 MB).
- Decodificacion especulativa con DFlash2 para acelerar la inferencia (hasta 3x segun la model card).
- Soporte de modo conversacional (`conversational` en los tags) a traves de la interfaz de chat de vLLM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general fuera de OCR ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos administrativos tailandeses: el modelo convierte lotes de PDFs escaneados a Markdown estructurado con tablas HTML, manteniendo el orden de lectura y las cajas de bloque, lo que permite indexar el contenido en un motor de busqueda o en un RAG sin post-procesado manual.
- Extraccion de tablas financieras y contables: al emitir tablas como HTML con `rowspan` y `colspan`, el resultado se puede parsear directamente con librerias como BeautifulSoup o pandas, evitando la perdida de estructura tipica de los OCR que devuelven texto plano.
- Procesamiento de facturas y formularios en movil: con los pasos opcionales de orientacion y enderezado activados, el modelo tolera fotos tomadas en angulo o con el telefono girado, un escenario habitual en aplicaciones de captura documental para pequenas empresas.
- Pipeline de ingestion documental en produccion: el despliegue con vLLM y DFlash2 alcanza 0,51 s por pagina en una H100 y 2,35 s para 16 paginas en paralelo, lo que permite procesar volumenes de miles de paginas al dia con una sola GPU.
- Cumplimiento normativo y auditoria documental: la extraccion de bloques con clase y orden de lectura facilita la trazabilidad de donde aparecia cada clausula en el documento original, util para revisiones legales o regulatorias en tailandes.
- Traduccion asistida de documentacion tecnica: al preservar la estructura Markdown y las formulas, el texto extraido se puede pasar a un modelo de traduccion o a un LLM sin perder el formato de tablas y ecuaciones.
- Digitalizacion de material educativo: la combinacion de texto tailandes, tablas y formulas permite reconstruir apuntes y libros de texto en Markdown para plataformas de e-learning.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan con Typhoon OCR V2 0.8B sobre las mismas paginas y el mismo metodo de puntuacion.

| Benchmark | OpenThai2.2 0.6B | Typhoon OCR V2 0.8B | Resultado |
|---|---|---|---|
| Documentos tailandeses con tablas | 95,0 | 89,0 | Victoria, +6,0 |
| Texto impreso tailandes (12 conjuntos) | 90,55 | 85,06 | Victoria, +5,5 |
| ThaiOCRBench tables | 67,9 | 67,9 | Empate |
| Fotos de movil (MDPBench) | 86,1 | 84,7 | Empate |
| Fotos solo tailandesas | 84,4 | 81,0 | Empate |
| Paginas fallidas | 0 de 2.270 | No disponible | No disponible |
| Velocidad, una pagina a la vez | 0,51 s | 1,71 s | 3,4x mas rapido |
| Velocidad, 16 paginas a la vez | 2,35 s | 4,70 s | 2,0x mas rapido |
| olmOCR-bench | 72,4 | 81,7 | Desventaja |
| OmniDocBench v1.6 | 77,9 | 89,4 | Desventaja |
| SEA-DocBench (error por pagina) | 0,124 | 0,108 | Desventaja |

Los intervalos de confianza al 95% declarados por el autor son: +2,8 a +9,8 en documentos con tablas, +4,0 a +7,1 en texto tailandes, -3,9 a +4,1 en ThaiOCRBench tables, -0,9 a +3,6 en MDPBench y -0,1 a +6,8 en fotos tailandesas. Las mediciones de velocidad se realizaron en una H100 con servidores nuevos alternados, con borrador DFlash2 de 32 tokens para este modelo y cabeza EAGLE-3 de 3 tokens para Typhoon.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la informacion disponible. Con 0,6B parametros en precision bf16, el peso ronda 1,2-1,3 GB, mas la cache KV y el procesador de vision; el ejemplo de servicio fija `--max-model-len 16384` y `--limit-mm-per-prompt '{"image":1}'`.
- GPU recomendadas: la model card reporta mediciones en H100; no se indican otras GPU validadas.
- GPU de consumo: no se documenta compatibilidad con GPU consumer en la informacion disponible.
- Opciones de despliegue: vLLM (Linux; en Windows bajo WSL2) con `--trust-remote-code`; para DFlash2 se requiere vLLM 0.34.0 o una build con soporte nativo de Nemotron Parse y DFlash2. El paquete `nemotron_parse` incluye el cliente `DocumentParser`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,51 s por pagina en una H100 con DFlash2 (frente a 1,5 s con la cabeza de borrador integrada y 2,6 s sin drafting); 2,35 s para 16 paginas en paralelo. Los pasos opcionales de orientacion y enderezado anaden aproximadamente 0,7 s y 0,45 s de CPU respectivamente para una foto de 12 megapixeles.
- Nota de despliegue: la model card advierte de no incluir la palabra "dflash" en la ruta de la carpeta del modelo, porque vLLM deduce el metodo de borrador a partir de la ruta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos clave |
|---|---|---|---|---|---|
| OpenThai2.2-OCR-Markdown | 0,6B | No disponible (ejemplo con 16384) | OCR tailandes/ingles a Markdown con tablas HTML | OpenMDW 1.1 | 95,0 en documentos con tablas; 0,51 s/pagina en H100 |
| Typhoon OCR V2 0.8B | 0,8B | No disponible | OCR tailandes/ingles | No disponible en la informacion proporcionada | 89,0 en documentos con tablas; 81,7 en olmOCR-bench; 1,71 s/pagina |
| NVIDIA Nemotron 3.5 Parse | No disponible | No disponible | Parsing de documentos (modelo base) | No disponible en la informacion proporcionada | Modelo base del que hereda arquitectura y pila de servicio |

La comparativa muestra un intercambio claro: OpenThai2.2 gana en documentos tailandeses con tablas y en velocidad, mientras Typhoon OCR V2 0.8B lidera en ingles, formulas y benchmarks de documentos generales (olmOCR-bench, OmniDocBench, SEA-DocBench).

## Limitaciones y advertencias

- Las formulas son el punto debil declarado del modelo: 77,9 en OmniDocBench v1.6 frente a 89,4 de Typhoon OCR V2 0.8B.
- El rendimiento en ingles y en documentos con muchas formulas queda por detras del competidor directo, segun los propios datos del autor.
- La cobertura linguistica se limita a tailandes e ingles; no se documenta soporte para otras lenguas.
- Los pasos de orientacion y enderezado de fotos estan desactivados por defecto y requieren modelos auxiliares adicionales (OpenThai2.2-OCR-Text y UVDoc ONNX) y dependencias extra (`onnxruntime`, `opencv-python-headless`, `pyclipper`).
- Las builds de vLLM con soporte nativo devuelven el caracter tailandes "am" como dos caracteres; `DocumentParser` lo recompone con `standard_output=True` (valor por defecto), por lo que usar el cliente directamente sin ese paso puede producir errores de normalizacion.
- La licencia OpenMDW 1.1 es una licencia "other" con nombre propio; conviene revisar sus terminos antes de uso comercial, ya que no se detallan en la informacion disponible.
- El modelo requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo personalizado del repositorio.
- No se han publicado datos sobre sesgos, tasas de alucinacion en texto generado ni comportamiento fuera del dominio de documentos.
- La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de posibles sesgos de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iapp/OpenThai2.0-OCR-Markdown
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Guia de ejecucion en ingles: https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion en tailandes: https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion en chino: https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- Modelo auxiliar para orientacion: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo auxiliar de enderezado (UVDoc ONNX): https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
- Referencia arXiv citada en los tags: arxiv:2611.27494
