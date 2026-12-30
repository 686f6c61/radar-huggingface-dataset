# mradermacher/DT-OCR-1.0-GGUF

## Resumen
DT-OCR-1.0-GGUF es la version cuantizada en formato GGUF del modelo inclusionAI/DT-OCR-1.0, un modelo especializado en reconocimiento optico de caracteres (OCR) y parseo de documentos con capacidades de reconocimiento de tablas y de formulas. La cuantizacion la ha realizado mradermacher, un autor habitual de conversiones GGUF para llama.cpp, a partir de los pesos originales publicados por inclusionAI bajo licencia Apache 2.0.

El modelo original cuenta con 752.393.024 parametros (aproximadamente 752 millones) y esta etiquetado como basado en la familia Qwen 3.5. Su proposito es convertir imagenes de documentos en texto estructurado, incluyendo tablas y expresiones matematicas, un caso de uso critico para pipelines de digitalizacion, extraccion de datos y automatizacion documental.

La relevancia de esta version reside en que permite ejecutar el modelo en infraestructura modestia mediante llama.cpp y sus derivados, con cuantizaciones desde 0,5 GB (Q2_K) hasta 1,6 GB (f16), lo que facilita su despliegue en GPU de consumo o incluso en CPU. El repositorio ocupa 7,8 GB en total al incluir todos los archivos cuantizados y los complementos multimodales mmproj.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiquetado como qwen3.5 (transformer multimodal con componente de vision) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers |

## Arquitectura y entrenamiento
El modelo base inclusionAI/DT-OCR-1.0 esta etiquetado en el Hub como perteneciente a la familia Qwen 3.5, lo que sugiere una arquitectura transformer multimodal con un codificador de vision acoplado al modelo de lenguaje, necesario para procesar imagenes de documentos. La presencia de archivos mmproj (multi-modal projection) en la cuantizacion confirma que el modelo combina un componente visual y uno textual.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de su especializacion en tareas de OCR, reconocimiento de tablas y de formulas. Esta cuantizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas sin weighted/imatrix disponibles por el momento.

## Capacidades
- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parseo de documentos a texto estructurado.
- Reconocimiento de tablas, preservando su estructura.
- Reconocimiento de formulas y expresiones matematicas.
- Procesamiento multimodal imagen-texto (requiere archivo mmproj).
- Conversacion multi-turno (etiqueta conversational).
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Idiomas: ingles y chino.

## Casos de uso
- Digitalizacion de facturas y recibos: el modelo extrae texto, importes y estructura de tablas de imagenes de facturas, adecuado por su especializacion en reconocimiento de tablas.
- Extraccion de datos de formularios: convertir formularios escaneados a texto estructurado para alimentar bases de datos o sistemas ERP.
- Procesamiento de articulos cientificos: reconocimiento de formulas matematicas y tablas de resultados en PDFs convertidos a imagen, util para construir corpus cientificos.
- Automatizacion de archivo documental: OCR por lotes en infraestructura con GPU de consumo gracias a las cuantizaciones de 0,5-0,9 GB.
- Extraccion de tablas financieras: recuperar tablas de balances o informes en imagen y exportarlas a CSV o JSON.
- Integracion en pipelines RAG: indexar documentos escaneados convirtiendolos a texto para sistemas de recuperacion aumentada.
- Despliegue en local via llama.cpp/Ollama: ejecucion en portatiles o servidores sin GPU dedicada usando las cuantizaciones mas pequenas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: desde aproximadamente 0,5 GB con Q2_K/Q3_K_S hasta 1,6 GB con f16, mas el complemento mmproj (0,2-0,3 GB).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; cabe en RTX 3050, RTX 4060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, incluso en GPUs integradas con suficiente memoria compartida o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj (por ejemplo, servidores de inferencia basados en llama.cpp). Para el modelo base en transformers, los runtimes habituales de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DT-OCR-1.0-GGUF (este) | 752M | No disponible | Apache 2.0 | GGUF en Hugging Face |
| inclusionAI/DT-OCR-1.0 | 752M | No disponible | Apache 2.0 | Pesos originales en Transformers |
| Modelos OCR tipo Donut/TrOCR | Variable | Variable | Variable | No comparable directamente por falta de datos |

No se dispone de datos de rendimiento para realizar una comparativa cuantitativa con alternativas de OCR especializadas.

## Limitaciones y advertencias
- Solo soporta ingles y chino; no hay soporte declarado de espanol, lo que limita su uso en documentos en castellano.
- No se han publicado benchmarks que permitan validar su precision frente a alternativas.
- Riesgo de alucinacion en la transcripcion de texto y formulas, especialmente con cuantizaciones agresivas como Q2_K.
- Las cuantizaciones estaticas no incluyen versiones weighted/imatrix, lo que puede afectar la calidad en comparacion con cuantizaciones especificas.
- Requiere el archivo mmproj correspondiente para funcionar con imagenes; sin el, el modelo no procesa entrada visual.
- No se conoce la longitud de contexto; documentos muy largos o imagenes de alta resolucion pueden exceder la ventana.
- Licencia Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso correspondientes.

## Enlaces
- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/DT-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Pagina de overview: https://hf.tst.eu/model#DT-OCR-1.0-GGUF
- Referencia de uso GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
