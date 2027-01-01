# ggufvault/OCRia-1-GGUF

## Resumen

OCRia-1-GGUF es la version cuantizada en formato GGUF de OCRia-1, un modelo multimodal de vision y lenguaje especializado en OCR, analisis de documentos, extraccion de tablas y graficos, y conversion de PDF a Markdown. Lo desarrolla el equipo de LlamaIndex y esta cuantizado por el usuario ggufvault. El modelo base pertenece a la familia Qwen3.5-4B y usa la arquitectura Qwen3_5ForConditionalGeneration, con 4.841.450.496 parametros segun los metadatos del Hub y 5,17 mil millones segun la model card.

El modelo resuelve el problema del parseo de documentos complejos en local: permite convertir paginas escaneadas, tablas y graficos en Markdown estructurado sin depender de APIs externas, y esta empaquetado para ejecutarse con llama.cpp, Ollama o LM Studio. Es relevante ahora porque compite entre los modelos open-weight de su categoria en los benchmarks de documentos ParseBench 1 y ParseBench 2, donde el modelo base ocupa el primer puesto entre modelos de pesos abiertos.

La cuantizacion estatica incluida (Q6_K, Q5_K_M y Q4_K_M) y la proyeccion multimodal mmproj permiten ejecutar un modelo de ~5.17B en GPU de consumo, algo practico para pipelines de ingestao documental, RAG y automatizacion de back office.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 4.841.450.496 segun metadatos del Hub; 5,17B segun la model card |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M en este repo; IQ4_NL, IQ4_XS, IQ3_M y otras iQuants en ggufvault/OCRia-1-i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp, con mmproj para vision); safetensors en el modelo base llamaindex/OCRia-1 |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Modelo base | llamaindex/OCRia-1 |
| Lineage | Qwen/Qwen3.5-4B |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repo | 12,2 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con --jinja |
| Tokens de parada | im_end e im_start |
| Corpus de calibracion | vlm_multimodal (probes OCR/GUI/chart, Bartowski v5 y teknum/OpenHermes-2.5) |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de tipo image-text-to-text basado en el backbone Qwen3.5-4B (arquitectura Qwen3_5ForConditionalGeneration), con un proyector de vision mmproj que permite introducir imagenes junto a texto en la conversacion. La plantilla de chat es ChatML, preparada para el modo de razonamiento de la familia Qwen, con etiquetas think internas y soporte de llamadas a herramientas mediante bloques de tool_call.

El modelo fue entrenado por LlamaIndex para tareas de OCR y parseo documental, con foco en la conversion de PDFs a Markdown, la deteccion de layout, la extraccion de tablas y la lectura de graficos. El repositorio GGUF no incluye detalles sobre la composicion del dataset de entrenamiento ni sobre si se aplicaron fases de RLHF o DPO; solo se documenta el corpus de calibracion usado durante la cuantizacion. Las fichas de cuantizacion indican que se empleo un mix vlm_multimodal orientado a promts de OCR, analisis de graficos y grounding de coordenadas.

La cuantizacion estatica con llama.cpp se acompaña de un fichero mmproj necesario para las capacidades de vision; las variantes iQuant ponderadas (IQ4_NL, IQ4_XS, IQ3_M) se publican en un repositorio aparte.

## Capacidades

- Extraccion de texto por OCR sobre imagenes y paginas escaneadas.
- Conversion de PDF y documentos a Markdown estructurado.
- Parseo de documentos con deteccion de layout.
- Extraccion y reconstruccion de tablas.
- Analisis y lectura de graficos.
- Grounding visual con coordenadas (coordinate grounding).
- Dialogo multimodal multi-turno.
- Soporte de tool calling / function calling con bloques tool_call.
- Plantilla ChatML compatible con modo de razonamiento (etiquetas think).
- Capacidad conversacional definida en los tags del modelo.
- Multilingue: solo ingles segun el campo language.

## Casos de uso

- Ingesta documental para RAG: convertir PDFs, contratos y memorandos escaneados a Markdown limpio y estructurado para indexarlos en un vector store, aprovechando la calidad de parseo que muestra en ParseBench 1 y ParseBench 2.
- Digitalizacion de facturas y formularios: extraer campos y tablas de imagenes en un flujo local sin enviar datos a APIs de terceros, usando las variantes Q4_K_M o Q5_K_M en GPU de consumo.
- Analisis de informes financieros: leer graficos y tablas de informes trimestrales y devolver el contenido como tablas Markdown para su volcado a hojas de calculo.
- Automatizacion de back office con agentes: integrar el modelo en un agente con tool calling que encadene la lectura de un documento con la llamada a una herramienta de registro o de consulta a base de datos.
- Digitalizacion de documentacion cientifica y tecnica: pasar articulos y manuales escaneados a Markdown con tablas y formulas para posterior procesado por LLMs de texto.
- Flujo de OCR verificado con interfaz grafica: usar el grounding de coordenadas para resaltar en la imagen original las regiones reconocidas y permitir revision humana en aplicaciones de escritorio con Open WebUI, LM Studio o Jan.
- Procesamiento documental offline en entorno regulado: ejecutar con Ollama o llama.cpp en estaciones de trabajo locales para documentos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card del repositorio GGUF recoge los resultados del modelo base antes de la cuantizacion, extraidos de la ficha de llamaindex/OCRia-1:

| Benchmark | Dimensiones | Paginas | OCRia-1 | Ranking | Ranking abierto |
|---|---:|---:|---:|---:|---:|
| ParseBench 2 | 6 | 4.317 | 85,24 | 7 de 61 | 1 de 23 |
| ParseBench 1 | 5 | 2.078 | 84,65 | 2 de 158 | 1 de 53 |

Comparativa de parseo documental publicada junto a la ficha:

| Modelo | olmOCR-bench | PulseBench-Tab | fr-bench-pdf2md |
|---|---:|---:|---:|
| Infinity-Parser2-Pro (35B) | 90,2 | 82 | 54,9 |
| LightOnOCR-3-4B | 90,1 | 82 | 71,4 |
| olmOCR-2 (7B) | 83,1 | 80 | 56,9 |
| Chandra-OCR-2 (4B) | 89,4 | 80 | 65,5 |
| dots.mocr (3B) | 87,4 | 82 | 56,8 |
| Surya OCR 2 (0,7B) | 85,4 | 71 | 50,9 |
| LightOnOCR-2-1B | 88,1 | 81 | 53,5 |
| Mistral OCR 4.1 | 80,3 | 75 | 54,1 |
| OCRia-1 (4B) | 90,5 | 84 | 72,1 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M, alrededor de 3-4 GB para los pesos, mas la proyeccion multimodal mmproj y la cache KV; con Q5_K_M, aproximadamente 4-5 GB; con Q6_K, alrededor de 5-6 GB. Estas cifras son estimaciones a partir del numero de parametros, no aparecen publicadas en la informacion disponible.
- GPU recomendadas: RTX 4090, RTX 3090 o GPU con 8-12 GB de VRAM para las variantes cuantizadas; A100, H100 o L40S para mayor concurrencia y throughput.
- GPU de consumo: si cabe en GPU de consumo como RTX 4070, RTX 4080, RTX 4090 y tarjetas de 8 GB o mas con las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y mmproj.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | ParseBench / olmOCR-bench | Licencia | Disponibilidad |
|---|---:|---|---|---|
| OCRia-1 (base) | ~4,8B / 5,17B segun fuente | ParseBench 2: 85,24; ParseBench 1: 84,65; olmOCR-bench: 90,5 | other | open-weight en Hugging Face |
| LightOnOCR-3-4B | 4B | olmOCR-bench: 90,1 | no disponible | open-weight |
| Chandra-OCR-2 (4B) | 4B | olmOCR-bench: 89,4 | no disponible | open-weight |
| dots.mocr (3B) | 3B | olmOCR-bench: 87,4 | no disponible | open-weight |
| olmOCR-2 (7B) | 7B | olmOCR-bench: 83,1 | no disponible | open-weight |
| Mistral OCR 4.1 | no disponible | olmOCR-bench: 80,3 | no disponible | API propiedad del proveedor |

La longitud de contexto de estas alternativas no esta disponible en la informacion proporcionada. En PulseBench-Tab y fr-bench-pdf2md, OCRia-1 lidera la tabla publicada en su ficha con 84 y 72,1 respectivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma explicita; como todo modelo multimodal de OCR, puede inventar texto en zonas de baja legibilidad. No hay datos de evaluacion de alucinacion en la ficha.
- Idioma: el modelo declara solo ingles, por lo que el rendimiento en documentos en castellano u otros idiomas no esta validado.
- Contexto: la longitud de contexto no aparece publicada, un dato necesario para dimensionar documentos largos en produccion.
- Licencia: la licencia es "other" y no se especifican los terminos de uso comercial; es necesario revisar el fichero de licencia del modelo base llamaindex/OCRia-1 antes de un despliegue comercial.
- Parametros: hay una discrepancia entre los 4.841.450.496 de los metadatos del Hub y los 5,17B de la model card; conviene verificar el recuento real antes de dimensionar infraestructura.
- Cuantizacion: los benchmarks publicados corresponden al modelo base sin cuantizar; las versiones Q4_K_M, Q5_K_M y Q6_K pueden presentar degradaciones no medidas.
- Vision: requiere el fichero proyector mmproj junto con el GGUF; no funciona solo con el modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OCRia-1-GGUF
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Variantes iQuant: https://huggingface.co/ggufvault/OCRia-1-i1-GGUF
- Lineage Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset ParseBench 1: https://huggingface.co/datasets/llamaindex/ParseBench
- Dataset ParseBench 2: https://huggingface.co/datasets/llamaindex/ParseBench-2
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault
