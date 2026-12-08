# mradermacher/visionOCR-3B-061125-GGUF

## Resumen

visionOCR-3B-061125-GGUF es la version cuantizada en formato GGUF del modelo visionOCR-3B-061125, publicado originalmente por prithivMLmods y convertido a GGUF por mradermacher. Se trata de un modelo multimodal de 3.085.938.688 parametros (aproximadamente 3B) disenado especificamente para tareas de reconocimiento optico de caracteres (OCR) en escenarios dificiles: recibos, facturas, escritura manuscrita desordenada y expresiones matematicas en LaTeX. Su relevancia radica en que empaqueta capacidades de vision-lenguaje en un tamano contenido que puede ejecutarse en hardware de consumo gracias a las cuantizaciones GGUF disponibles.

El modelo parte de una arquitectura transformers con capacidad conversacional y soporte para text-generation-inference, e incluye un componente multimodal (mmproj) que permite procesar imagenes junto con texto. Los pesos estan disponibles en un rango amplio de cuantizaciones que van desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que facilita su despliegue en entornos con recursos limitados.

La licencia Apache 2.0 y su enfoque especializado en OCR lo convierten en una opcion atractiva para pipelines de digitalizacion documental, automatizacion contable y extraccion de datos estructurados a partir de imagenes, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), conversacional |
| Parametros totales | 3.085.938.688 (aproximadamente 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de aproximadamente 3B parametros que combina un codificador visual con un decodificador de lenguaje, orientado a la transcripcion y comprension de documentos. La model card del modelo base no detalla la arquitectura interna exacta (tipo de vision encoder, mecanismo de atencion ni configuracion de capas), por lo que estos datos se consideran no disponibles en la informacion proporcionada.

El entrenamiento se apoya en varios datasets especializados: linxy/LaTeX_OCR para expresiones matematicas, mychen76/ds_receipts_v2_eval y mychen76/invoices-and-receipts_ocr_v1 para recibos y facturas, y prithivMLmods/Latex-KIE para extraccion de informacion clave en LaTeX. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion fue realizada por mradermacher con convert_type hf y quantize_version 2; no se generaron cuantizaciones con imatrix (weighted) en el momento de la publicacion.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Transcripcion de recibos y facturas con estructura tabular.
- OCR de escritura manuscrita desordenada (messy handwriting).
- Reconocimiento de expresiones matematicas y conversion a LaTeX.
- Extraccion de informacion clave (KIE) en documentos LaTeX.
- Generacion de texto conversacional multimodal (imagen + texto).
- Soporte de text-generation-inference y endpoints compatibles.
- Capacidades multilingues limitadas a ingles (en) y chino (zh).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede procesar imagenes de tickets y extraer campos estructurados (importes, fechas, conceptos) gracias a su entrenamiento especifico en datasets de recibos y facturas, integrandose en flujos contables automatizados.
- Automatizacion de la contabilidad de gastos: en una aplicacion movil, el usuario fotografia un recibo y el modelo transcribe los datos para registrarlos en un sistema de gestion de gastos, reduciendo la entrada manual.
- Conversion de apuntes manuscritos a texto digital: su capacidad de OCR sobre escritura desordenada permite transcribir notas de campo, formularios rellenados a mano o documentos historicos escaneados.
- Extraccion de formulas matematicas para publicacion cientifica: el modelo convierte imagenes de ecuaciones a LaTeX, util para editores de texto cientifico, plataformas educativas o repositorios de documentacion tecnica.
- Procesamiento de documentos en chino e ingles: empresas con operaciones en ambos mercados pueden usar el mismo modelo para digitalizar documentacion bilingue sin cambiar de pipeline.
- Despliegue en el borde (edge) o en local: gracias a las cuantizaciones Q4_K_S (1,9 GB) y Q4_K_M (2,0 GB), el modelo puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada de gama alta, permitiendo OCR privado sin enviar documentos a la nube.
- Integracion en pipelines de gestion documental: mediante llama.cpp u Ollama, el modelo puede formar parte de un sistema de archivo y clasificacion automatica de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para cuantizaciones Q4 (Q4_K_S 1,9 GB, Q4_K_M 2,0 GB) mas el mmproj (0,9-1,4 GB); aproximadamente 3,5-4 GB para Q8_0; aproximadamente 6,5-7 GB para f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI) y endpoints compatibles; el formato GGUF es directamente compatible con llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| visionOCR-3B-061125-GGUF | aproximadamente 3B | no disponible | en, zh | Apache 2.0 | GGUF |
| Qwen2.5-VL-3B | aproximadamente 3,75B | 32k (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| Florence-2-base | aproximadamente 0,23B | no disponible | en | MIT | safetensors |
| Donut (base) | aproximadamente 0,2B | no disponible | en | MIT | safetensors |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta ficha; verificar en sus respectivas model cards. visionOCR-3B se posiciona como un modelo especializado en OCR con soporte bilingue en y zh, mientras que alternativas como Florence-2 o Donut son mas ligeras pero con menor cobertura multilingue y sin cuantizaciones GGUF oficiales en el mismo repositorio.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion en la transcripcion de documentos con baja calidad de imagen, ruido o layouts poco habituales.
- No se han publicado benchmarks que permitan validar su rendimiento frente a alternativas; la evaluacion cualitativa queda a cargo del usuario.
- La model card del modelo base no detalla la longitud de contexto ni la arquitectura interna, lo que dificulta planificar despliegues con documentos muy largos.
- Las cuantizaciones de menor tamano (Q2_K, Q3_K_S) pueden degradar la calidad del OCR; se recomienda Q4_K_M o superior para produccion.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los datasets de entrenamiento (LaTeX_OCR, ds_receipts_v2_eval, invoices-and-receipts_ocr_v1, Latex-KIE) para usos comerciales especificos.
- El modelo esta pensado para OCR y generacion de texto multimodal; no se debe asumir soporte de tool calling ni de agentes sin validacion previa.
- No hay cuantizaciones imatrix disponibles en el momento de la publicacion, lo que puede limitar la calidad en tamanos reducidos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/visionOCR-3B-061125-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/visionOCR-3B-061125
- Pagina de descargas del autor: https://hf.tst.eu/model#visionOCR-3B-061125-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset LaTeX_OCR: https://huggingface.co/datasets/linxy/LaTeX_OCR
- Dataset ds_receipts_v2_eval: https://huggingface.co/datasets/mychen76/ds_receipts_v2_eval
- Dataset invoices-and-receipts_ocr_v1: https://huggingface.co/datasets/mychen76/invoices-and-receipts_ocr_v1
- Dataset Latex-KIE: https://huggingface.co/datasets/prithivMLmods/Latex-KIE
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
