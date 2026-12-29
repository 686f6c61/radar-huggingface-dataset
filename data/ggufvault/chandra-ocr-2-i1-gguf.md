# ggufvault/chandra-ocr-2-i1-GGUF

## Resumen

Chandra OCR 2 es un modelo multimodal de tipo imagen-texto a texto desarrollado por Datalab, orientado a la extraccion de contenido estructurado (Markdown, layout, tablas) a partir de imagenes de documentos y PDFs. Esta ficha cubre la cuantizacion GGUF publicada por ggufvault, que convierte el modelo base `datalab-to/chandra-ocr-2` en archivos `IQ4_XS` listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea una arquitectura `Qwen3_5ForConditionalGeneration` con aproximadamente 4.962 millones de parametros (5,30B segun la model card del cuantizador), lo que lo situa en la gama de modelos de vision-lenguaje de ~5B. Su relevancia actual radica en que ofrece resultados de OCR comparables a APIs propietarias (86,7% overall en las pruebas propias del autor frente a 85,8% de Chandra 2 y 72,0% de Mistral OCR API) manteniendo despliegue local.

La cuantizacion emplea iMatrix (perfil tensor-protected `kaggle_27b_q8`) calibrado sobre un corpus multimodal de OCR, GUI y graficos, con el objetivo de preservar el rendimiento en tareas de extraccion de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.962.050.048 (metadatos Hub); 5,30B segun model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con iMatrix (mmproj incluido); cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | no disponible en metadatos; benchmark multilingue del modelo base cita 43 idiomas |
| Licencia | openrail |
| Formato de pesos | GGUF (multimodal con mmproj) |

## Arquitectura y entrenamiento

El modelo es una variante de `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo vision-lenguaje con encoder de vision y decoder de lenguaje, disenado para tareas de imagen-texto a texto. El repositorio cuantizado incluye el proyector multimodal (`mmproj`) necesario para procesar imagenes en llama.cpp.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO: no disponible). La cuantizacion iMatrix se calibro sobre el corpus `vlm_multimodal` (mezcla de VLM OCR/GUI/Chart Probes, Bartowski v5 y teknium/OpenHermes-2.5), con el perfil `kaggle_27b_q8` para proteger tensores sensibles. El chat template emplea ChatML (Qwen, "thinking-ready"), copiado del modelo base.

## Capacidades

- Extraccion de texto y estructura a partir de imagenes de documentos y PDFs, con salida en Markdown.
- Analisis de layout: tablas, encabezados y pies de pagina, columnas multiples y texto pequeno en documentos largos.
- Analisis de graficos y grounding por coordenadas.
- Dialogo multimodal conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Soporte multilingue: el modelo base reporta benchmarks en 43 idiomas.
- Compatible con plantilla ChatML "thinking-ready" (etiquetas think) del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos historicos y escaneos antiguos: el modelo obtiene 51,1 en "Old Scans" y 89,1 en "Old Scans Math" en los benchmarks del autor, lo que lo hace adecuado para proyectos de digitalizacion patrimonial ejecutados en local sin enviar documentos a APIs externas.
- Conversion de facturas y formularios a Markdown estructurado: la salida en Markdown con separacion de tablas (92,1 en la categoria Tables) permite integrar los datos extraidos en pipelines contables.
- Procesamiento de articulos cientificos: 86,9 en ArXiv permite convertir PDFs de investigacion a texto con estructura conservada para indexacion o busqueda posterior (RAG).
- Analisis de informes con graficos: la calibracion especifica en "Chart Probes" y el soporte de grounding por coordenadas facilitan extraer valores y referencias de graficos en documentacion financiera o tecnica.
- OCR de documentos multilingues en local: el modelo base evalua 43 idiomas (por ejemplo 85,1% en catalan o 94,8% en aleman segun la tabla multilingue), adecuado para entornos con requisitos de privacidad como administraciones publicas.
- Extraccion de tablas de documentos tecnicos con columnas multiples: 82,1 en "Multi column" permite procesar periodicos, catalogos y manuales sin preprocesado de segmentacion.
- Integracion en aplicaciones de escritorio con LM Studio u Open WebUI: el formato GGUF IQ4_XS cabe en equipos con GPU consumer, permitiendo un asistente de lectura de documentos completamente offline.

## Benchmarks y rendimiento

Los datos proceden de la tabla del modelo base (pre-cuantizacion), copiada por el cuantizador. No hay resultados especificos de la version IQ4_XS.

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers/Footers | Multi column | Long tiny text | Base | Overall |
|---|---|---|---|---|---|---|---|---|---|
| Datalab API | 90,4 | 90,2 | 90,7 | 54,6 | 91,6 | 83,7 | 92,3 | 99,9 | 86,7 ± 0,8 |
| Chandra 2 | 86,9 | 89,1 | 92,1 | 51,1 | 91,4 | 82,1 | 93,7 | 99,9 | 85,8 ± 0,8 |
| dots.ocr 1.5 | 85,9 | 85,5 | 90,7 | 48,2 | 94,0 | 85,3 | 81,6 | 99,7 | 83,9 |
| Chandra 1 | 82,2 | 80,3 | 88,0 | 50,4 | 90,8 | 81,2 | 92,3 | 99,9 | 83,1 ± 0,9 |
| olmOCR 2 | 83,0 | 82,3 | 84,9 | 47,7 | 96,1 | 83,7 | 81,9 | 99,6 | 82,4 |
| Mistral OCR API | 77,2 | 67,5 | 60,6 | 29,3 | 93,6 | 71,3 | 77,1 | 99,4 | 72,0 ± 1,1 |

Resultados multilingues parciales (modelo base, porcentaje de precision):

| Idioma | Datalab API | Chandra 2 | Chandra 1 | Gemini 2.5 Flash | GPT-5 Mini |
|---|---|---|---|---|---|
| ar | 67,6% | 68,4% | 34,0% | 84,4% | 55,6% |
| bn | 85,1% | 72,8% | 45,6% | 55,3% | 23,3% |
| ca | 88,7% | 85,1% | 84,2% | 88,0% | 78,5% |
| cs | 88,2% | 85,3% | 84,7% | 79,1% | 78,8% |
| da | 90,1% | 91,1% | 88,4% | 86,0% | 87,7% |
| de | 93,8% | 94,8% | 83,0% | no mostrado | no mostrado |

## Requisitos de hardware

- VRAM estimada: el repo IQ4_XS ocupa 3,5 GB, por lo que la inferencia completa (pesos + mmproj + overhead de contexto) requiere aproximadamente 4-6 GB de VRAM segun longitud de contexto y resolucion de imagen.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090).
- GPU de datacenter: no se publican requisitos especificos; el modelo de 5B en IQ4_XS puede ejecutarse en A100, H100 o L4 sin problemas, aunque estaria sobredimensionado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas citadas en la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Overall benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chandra OCR 2 (base) | ~5B | 85,8 | openrail | Hugging Face (datalab-to/chandra-ocr-2) |
| Chandra OCR 2 IQ4_XS (este repo) | ~5B (cuantizado) | no disponible (pre-cuantizacion 85,8) | openrail | Hugging Face (ggufvault) |
| olmOCR 2 | no disponible | 82,4 | no disponible | Hugging Face / repo olmocr |
| dots.ocr 1.5 | no disponible | 83,9 | no disponible | repo dots.ocr |
| Mistral OCR API | no disponible (servicio) | 72,0 | comercial (API) | API |
| Qwen 3 VL 8B | 8B | 64,6 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks corresponden al modelo base sin cuantizar; no hay evaluacion publicada del archivo IQ4_XS, por lo que puede existir degradacion en tareas de OCR fino (texto pequeno, tablas densas).
- Riesgo de alucinacion en documentos con degradacion severa (escaneos de baja calidad, manuscritos): los modelos VLM tienden a completar texto ausente.
- La licencia openrail incluye condiciones de uso que deben revisarse antes de uso comercial y de redistribucion de derivados.
- Longitud de contexto no documentada: no se puede garantizar el procesamiento de paginas muy densas o documentos de multiples paginas sin segmentar.
- Idioma: aunque el modelo base reporta 43 idiomas, los porcentajes de precision varian ampliamente (por ejemplo 34-68% en arabe frente a 83-95% en aleman), por lo que no es fiable para todos los idiomas por igual.
- La cuantizacion IQ4_XS es un formato de 4 bits; para maximo rendimiento en produccion OCR se recomienda considerar las versiones Q5_K_M o Q6_K del repo `ggufvault/chandra-ocr-2-GGUF`.
- No hay informacion sobre tool calling ni uso en agentes; no debe asumirse soporte.

## Enlaces

- Repo GGUF IQ4_XS: https://huggingface.co/ggufvault/chandra-ocr-2-i1-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Repo de cuantizaciones K-quant estaticas: https://huggingface.co/ggufvault/chandra-ocr-2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmark del modelo base: https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/bench.png
- Imagen de benchmark multilingue: https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/multilingual.png
