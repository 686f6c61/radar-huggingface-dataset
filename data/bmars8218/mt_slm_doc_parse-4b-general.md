# bmars8218/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario bmars8218, especializado en el parseo de documentos. Recibe una imagen de una pagina y una instruccion de parseo, y devuelve el contenido de esa pagina en Markdown: las tablas como HTML con celdas combinadas, las ecuaciones como LaTeX, los graficos como tablas de datos en Markdown y los encabezados y pies de pagina como comentarios HTML. Es, por tanto, un modelo image-text-to-text orientado a la conversion fiel de documentos a formatos estructurados y legibles por maquina.

El modelo mantiene intacta la arquitectura y la configuracion del Qwen3.5-4B original: conserva los mismos nombres y formas de tensor y los pesos en safetensors en bf16. El ajuste se realizo con LoRA de rango 64 y alpha 128 sobre las capas lineales del modelo de lenguaje, y posteriormente se fusiono en los pesos base; la torre de vision no se modifico. Con 4.659.865.088 parametros, se situa en el rango de los 4B, lo que lo hace manejable en infraestructura de gama media.

Su relevancia actual radica en la creciente necesidad de pipelines de ingestion documental (facturas, informes, articulos cientificos, formularios) que conviertan PDFs o imagenes en texto estructurado con tablas y formulas preservadas. El modelo forma parte del ecosistema "Microtensor" y del arena `doc_parse-4b-general`, y sus mismos pesos sirven tambien para el sistema completo de ese arena (separacion y clasificacion, extraccion de esquemas con citas y localizacion de texto citado en la pagina). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen/Qwen3.5-4B; configuracion sin cambios respecto al base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806ef`, Apache 2.0) y conserva exactamente su configuracion, nombres y formas de tensor. Se trata de un modelo multimodal con torre de vision y modelo de lenguaje, entrenado para tareas image-text-to-text. El ajuste se aplico mediante LoRA con rango 64 y alpha 128 sobre las capas lineales del modelo de lenguaje, y los adaptadores se fusionaron posteriormente en los pesos base. La torre de vision quedo sin modificar. El resultado se publica en safetensors en bf16.

Los datos de entrenamiento corresponden al conjunto de estudio publico del arena, `microtensor-io/doc-parse-4b-general`, cuyas licencias por fila se detallan en su archivo LICENSES.md. El prompt utilizado es el prompt crudo del arena, con el modo de razonamiento desactivado (thinking off). El repositorio incluye un directorio `training/` con el registro del entrenamiento, que no forma parte de la evaluacion del modelo. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Parseo de documentos: convierte una imagen de pagina en Markdown estructurado.
- Tablas: las representa como HTML, incluyendo celdas combinadas.
- Ecuaciones: las convierte a LaTeX.
- Graficos: los transforma en tablas de datos en Markdown.
- Encabezados y pies de pagina: los emite como comentarios HTML.
- Sistema completo del arena: los mismos pesos sirven para separacion y clasificacion de paginas, extraccion de esquemas con citas y localizacion de texto citado en la pagina.
- Entrada multimodal: procesa imagenes junto con una instruccion de texto (pipeline image-text-to-text).
- Conversacional: etiquetado como modelo conversacional en el Hub.
- Modo de razonamiento: el entrenamiento se realizo con thinking off (etiquetas think desactivadas).
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras capacidades especiales: vision integrada mediante la torre del modelo base; audio no disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen de cada pagina y devuelve el contenido en Markdown con las tablas como HTML, lo que permite extraer lineas de detalle, importes y celdas combinadas de forma estructurada para sistemas de contabilidad.
- Conversion de articulos cientificos a Markdown: al transformar las ecuaciones a LaTeX y los graficos en tablas de datos, facilita la reutilizacion del contenido en repositorios de documentacion o en sistemas de recuperacion aumentada (RAG).
- Ingestion documental para RAG: el Markdown estructurado que genera preserva tablas y formulas, lo que mejora la calidad de los fragmentos indexados frente a una extraccion de texto plano.
- Extraccion de esquemas con citas: los mismos pesos sirven para el sistema del arena que extrae campos estructurados y localiza el texto citado en la pagina, util para validacion y auditoria de datos extraidos.
- Separacion y clasificacion de paginas: el modelo puede participar en el pipeline del arena que divide documentos y clasifica cada pagina antes del parseo, adecuado para lotes heterogeneos de PDFs.
- Procesamiento de formularios e informes corporativos: la representacion de encabezados y pies como comentarios HTML permite conservar metadatos de pagina sin contaminar el contenido principal.
- Construccion de corpus de entrenamiento: la conversion fiel de documentos a Markdown con tablas y formulas resulta util para generar datasets de alta calidad a partir de fuentes PDF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.659.865.088 parametros en bf16, los pesos ocupan aproximadamente 9,3 GB (tamano del repositorio); se recomienda reservar VRAM adicional para el procesamiento de imagenes, el contexto y los estados de atencion. En cuantizaciones de 8 bits o 4 bits (no documentadas por el autor) el peso se reduciria aproximadamente a la mitad o a una cuarta parte, respectivamente.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090 o RTX A6000 para inferencia en una sola GPU.
- GPU de consumo: cabe en GPUs consumer con 16-24 GB de VRAM (RTX 4090, RTX 4080, RTX 3090) en bf16, siempre que se ajuste el contexto y el tamano de imagen; en GPUs de 8-12 GB seria necesario recurrir a cuantizacion, no documentada por el autor.
- Opciones de despliegue: carga mediante `AutoModelForImageTextToText` de Transformers; para servidores de inferencia de alto rendimiento, vLLM o TGI si soportan la arquitectura Qwen3.5; llama.cpp u Ollama solo si se generan pesos GGUF, que no se distribuyen en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | 4,66B | no disponible | Parseo de documentos a Markdown (imagen a texto) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en parseo de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3.5-4B es el referente directo: comparte arquitectura y pesos, pero no esta especializado en parseo documental. No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con otros modelos de parseo de documentos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B, puede heredar los sesgos del modelo base, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: en tareas de parseo, el modelo puede omitir contenido, inventar filas de tablas o malinterpretar estructuras complejas; se recomienda validacion en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el rendimiento fuera del dominio de documentos del arena puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias por fila detalladas en el LICENSES.md del dataset `microtensor-io/doc-parse-4b-general`, que conviene revisar antes de un uso comercial.
- Modelo con muy poca traccion: 2 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- El autor no documenta cuantizaciones ni pesos GGUF, lo que limita el despliegue en hardware de gama baja.
- El modo de razonamiento esta desactivado en el entrenamiento (thinking off); no debe esperarse un modo de razonamiento extendido.
- El directorio `training/` del repositorio no forma parte del modelo evaluado y no debe cargarse para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bmars8218/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
- Paper, blog, repositorio o demo: no disponible
