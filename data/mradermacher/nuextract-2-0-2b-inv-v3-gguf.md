# mradermacher/NuExtract-2.0-2B-INV-V3-GGUF

## Resumen

NuExtract-2.0-2B-INV-V3-GGUF es la version cuantizada en formato GGUF del modelo NuExtract-2.0-2B-INV-V3, desarrollado originalmente por NhatNam214 y convertido a GGUF por mradermacher. Se trata de un modelo de aproximadamente 1.540 millones de parametros (1.543.714.304 exactos segun los safetensors del modelo base) especializado en extraccion de informacion estructurada, derivado de la familia NuExtract y afinado mediante SFT (supervised fine-tuning) con la libreria TRL. La variante "INV" sugiere una version orientada a extraccion de inventario o datos estructurados a partir de texto.

El modelo resuelve el problema de convertir texto no estructurado en representaciones estructuradas (JSON, campos definidos por plantilla) de forma fiable y ligera, lo que lo hace adecuado para pipelines de procesamiento documental donde no se puede asumir el coste de un modelo grande. Su tamano de ~2B parametros permite ejecutarlo en hardware de consumo con cuantizaciones de 4 bits, manteniendo una huella de disco de entre 0,8 y 3,2 GB segun la cuantizacion.

La relevancia actual de esta ficha radica en que ofrece una via practica para desplegar extraccion estructurada en local mediante llama.cpp u Ollama, con soporte multimodal (se incluyen archivos mmproj para procesamiento de vision) y una licencia que, si bien no se especifica en la informacion disponible, debe verificarse en el modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de NuExtract-2.0-2B; detalles de atencion no disponibles) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para vision |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 16,3 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base NuExtract-2.0-2B-INV-V3 es un transformer de ~1,54B parametros afinado mediante SFT con TRL, segun indican las etiquetas de la model card (`generated_from_trainer`, `sft`, `trl`). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La presencia de archivos mmproj en la version GGUF indica que el modelo incorpora un componente multimodal (vision), aunque la model card no detalla la arquitectura del encoder visual.

La innovacion principal de esta publicacion es la cuantizacion estatica realizada por mradermacher, que permite ejecutar el modelo en llama.cpp y herramientas compatibles. El autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion, por lo que todas las variantes son estaticas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de informacion estructurada a partir de texto no estructurado, presumiblemente con salida en JSON o plantillas definidas por el usuario (funcion principal del modelo NuExtract).
- Procesamiento multimodal: los archivos mmproj permiten el uso de imagenes como entrada en llama.cpp, lo que habilita extraccion desde documentos escaneados o capturas.
- Generacion de texto conversacional (etiqueta `conversational` en los tags).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo puede recibir el texto OCR de una factura y devolver un JSON con campos como proveedor, fecha, importe e IVA, aprovechando su especializacion en extraccion estructurada y su bajo coste de inferencia.
- Procesamiento de curriculum vitae: convertir CV en texto libre a un esquema estructurado (nombre, experiencia, formacion, habilidades) para alimentar un ATS, con la ventaja de poder ejecutarse en local y mantener los datos personales dentro de la infraestructura.
- Digitalizacion de inventarios: dada la variante "INV", el modelo puede extraer listados de productos, cantidades y referencias desde documentos o imagenes, usando los archivos mmproj para entrada visual.
- Enriquecimiento de tickets de soporte: extraer categoria, prioridad y entidades (producto, version, error) de correos o mensajes de clientes para clasificacion automatica en un helpdesk.
- Pipeline de ingestion documental en llama.cpp: integrar el modelo GGUF Q4_K_M (1,1 GB) en un servicio de extraccion por lotes que procese miles de documentos al dia en CPU o GPU de gama media.
- Extraccion desde imagenes en entornos con requisitos de privacidad: al ejecutarse en local con Ollama o llama.cpp, permite procesar documentos sensibles sin enviarlos a APIs externas.
- Prototipado rapido de esquemas de extraccion: usar las distintas cuantizaciones (desde Q2_K de 0,8 GB hasta Q8_0 de 1,7 GB) para comparar calidad y velocidad antes de fijar una version en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M (1,1 GB de pesos) mas overhead de contexto; alrededor de 2 GB con Q8_0 (1,7 GB); unos 4 GB con f16 (3,2 GB).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos profesionales, A100 o H100 no son necesarias pero funcionaran con throughput muy alto.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican `endpoints_compatible`. Para vision, usar los archivos mmproj junto con el GGUF principal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con un modelo de ~1,5B en Q4_K_M se espera una latencia baja en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NuExtract-2.0-2B-INV-V3-GGUF (este) | ~1,54B | No disponible | No disponible | GGUF | Especializado en extraccion, multimodal |
| NuExtract-2.0-2B (base) | ~1,54B | No disponible | No disponible | safetensors | Version sin cuantizar del mismo modelo |
| Modelos de extraccion de ~2B alternativos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad de extraccion.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base NhatNam214/NuExtract-2.0-2B-INV-V3 antes de desplegarlo en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en la extraccion; se recomienda validacion posterior con esquemas (por ejemplo, JSON Schema) y reglas de negocio.
- Cuantizaciones estaticas: el autor indica que no hay cuantizaciones ponderadas/imatrix, por lo que las versiones de baja precision (Q2_K, Q3_K) pueden perder calidad de forma mas acusada que sus equivalentes imatrix.
- Contexto no documentado: se desconoce la ventana de contexto maxima, lo que limita la planificacion para documentos largos.
- Modelo con muy pocas descargas (32) y cero likes: no hay evidencia comunitaria de robustez en produccion.
- El repo incluye todas las cuantizaciones (16,3 GB); descargar solo el archivo GGUF necesario para evitar consumo innecesario de disco.
- No se documentan sesgos especificos, pero al entrenarse presumiblemente con datos en ingles puede heredar sesgos culturales y linguisticos de esos corpus.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/NuExtract-2.0-2B-INV-V3-GGUF
- Modelo base: https://huggingface.co/NhatNam214/NuExtract-2.0-2B-INV-V3
- Pagina de descargas del autor: https://hf.tst.eu/model#NuExtract-2.0-2B-INV-V3-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
