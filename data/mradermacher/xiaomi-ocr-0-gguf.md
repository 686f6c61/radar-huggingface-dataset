# mradermacher/Xiaomi-OCR-0-GGUF

## Resumen

Xiaomi-OCR-0 es un modelo vision-language multimodal especializado en OCR y comprension de documentos, desarrollado por Xiaomi Research (etiqueta `xiaomi` y `seerray` en el repo). Este repositorio concreto, `mradermacher/Xiaomi-OCR-0-GGUF`, es una recuantizacion en formato GGUF del modelo original `xiaomi-research/Xiaomi-OCR-0`, publicada por el usuario mradermacher para permitir su ejecucion en entornos locales con llama.cpp y derivados.

El modelo resuelve tareas de extraccion de texto y comprension de documentos: OCR, parsing de documentos, visual question answering y extraccion de informacion clave (key information extraction). Cuenta con aproximadamente 772,8 millones de parametros en el checkpoint original, lo que lo situa en la categoria de modelos pequenos capaces de ejecutarse en GPU de consumo.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas desde Q2_K (0,5 GB) hasta f16 (1,7 GB), ademas de los ficheros mmproj necesarios para el soporte multimodal. La licencia Apache 2.0 facilita su uso comercial, y el pipeline declarado es `visual-question-answering`. El modelo esta etiquetado unicamente para ingles (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model multimodal (detalles de la arquitectura no disponibles) |
| Parametros totales | 772.845.888 (~772,8 M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mas mmproj en Q8_0 y f16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (recuantizacion de safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `xiaomi-research/Xiaomi-OCR-0`. Los metadatos indican que es un vision-language model multimodal con 772,8 millones de parametros, orientado a OCR, parsing de documentos y visual question answering. El dataset de entrenamiento declarado es `custom-ocr-centric-corpus`, un corpus centrado en OCR de elaboracion propia. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio GGUF incluye ficheros `mmproj` (multi-modal projection), lo que confirma que el modelo combina un codificador visual con un modelo de lenguaje para procesar imagenes de documentos y responder preguntas sobre ellas. mradermacher indica que las cuantizaciones con imatrix/weighted no estaban disponibles en el momento de la publicacion, por lo que solo se ofrecen cuantizaciones estaticas.

## Capacidades

- OCR y extraccion de texto a partir de imagenes de documentos.
- Parsing y comprension de documentos (document parsing, document understanding).
- Visual question answering sobre imagenes de documentos.
- Extraccion de informacion clave (key information extraction).
- Procesamiento multimodal (entrada de imagen y texto).
- Generacion de texto conversacional en ingles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer texto y campos clave de imagenes de facturas, integrándose en un pipeline de contabilidad automatizada gracias a sus capacidades de key information extraction.
- Procesamiento de formularios escaneados: uso de visual question answering para responder preguntas concretas sobre campos de un formulario sin necesidad de OCR completo previo.
- Indexacion de archivos documentales: extraccion de texto de PDFs e imagenes escaneadas para alimentar un motor de busqueda o un sistema RAG.
- Clasificacion y enrutado de documentos: preguntas del tipo "que tipo de documento es este" o "cual es la fecha de emision" para dirigir documentos a departamentos concretos.
- Extraccion de datos de tickets en dispositivos locales: las cuantizaciones Q4_K_M (0,6 GB) permiten ejecutar el modelo en portatiles sin GPU dedicada con llama.cpp.
- Automatizacion de revision documental en back-office: verificacion de datos extraidos frente a registros internos mediante consultas visuales sobre el documento original.
- Prototipado de asistentes de lectura de documentos: integracion en aplicaciones de escritorio o moviles con cuantizaciones pequenas (Q2_K, Q3_K) para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB para cuantizaciones Q2_K a Q8_0, y 1,7 GB para f16, mas el fichero mmproj (0,2-0,3 GB) necesario para el soporte multimodal.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para un modelo de ~773 M de parametros.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) mediante los ficheros GGUF; el modelo base puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (OCR/document understanding multimodal de tamano pequeno) con modelos como Qwen2-VL-2B o Florence-2, pero no se aportan datos que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Xiaomi-OCR-0 (esta ficha) | ~772,8 M | No disponible | Apache 2.0 | Si (mradermacher) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de OCR y document understanding no puede verificarse con datos objetivos.
- Riesgo de alucinacion en la extraccion de campos: como todo modelo generativo, puede inventar texto o valores no presentes en la imagen, especialmente con cuantizaciones agresivas (Q2_K, Q3_K).
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; mradermacher recomienda Q4_K_S o Q4_K_M para uso general y Q8_0 para maxima calidad.
- No hay cuantizaciones imatrix/weighted disponibles, lo que puede afectar a la calidad de las cuantizaciones bajas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base `xiaomi-research/Xiaomi-OCR-0` por si hubiera condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento en produccion.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos o multipagina.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Xiaomi-OCR-0-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Xiaomi-OCR-0-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
