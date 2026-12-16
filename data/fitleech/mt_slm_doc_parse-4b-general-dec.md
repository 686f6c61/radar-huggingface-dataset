# fitleech/mt_slm_doc_parse-4b-general-dec

## Resumen

`fitleech/mt_slm_doc_parse-4b-general-dec` es un ajuste fino (fine-tuning) del modelo multimodal Qwen3.5-4B orientado a la conversion de imagenes de paginas de documento a Markdown estructurado, incluyendo encabezados, orden de lectura, tablas, ecuaciones en LaTeX y graficos convertidos a tablas. Lo desarrolla el usuario fitleech y se publica en Hugging Face bajo licencia Apache-2.0.

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e8) y aplica LoRA sobre las capas de lenguaje, dejando el torre de vision sin modificar; posteriormente los adaptadores se fusionan en pesos bf16, por lo que conserva la misma arquitectura y configuracion que el modelo base. Ademas de la tarea principal de parsing de paginas, cubre otras etapas de un pipeline documental: dividir un fichero en documentos, rellenar un JSON Schema con valores citados y localizar citas textuales.

El modelo tiene 4.659.865.088 parametros y un repositorio de 18,7 GB. Es relevante para equipos que necesitan extraer informacion estructurada de PDFs escaneados o imagenes de documentos sin depender de servicios externos, con un modelo de ~4B parametros desplegable en hardware moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B con LoRA fusionado en capas de lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e8) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 18,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer multimodal con torre de vision y capas de lenguaje. El ajuste se realizo con LoRA exclusivamente sobre las capas de lenguaje, sin tocar la torre de vision, y los adaptadores se fusionaron en pesos bf16. Esto implica que la configuracion y el contrato de entrada/salida son identicos a los del modelo base.

Los datos de entrenamiento provienen de "r1b continued", con 1.450 pasos adicionales sobre un tercer conjunto sintetico de formularios y muestras de etapa del "compact-harness". No se detalla el numero total de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La tarea objetivo es la conversion de una pagina de documento a Markdown y la ejecucion de etapas auxiliares de un pipeline documental.

## Capacidades

- Conversion de imagenes de paginas de documento a Markdown estructurado.
- Deteccion y preservacion de encabezados y orden de lectura.
- Extraccion de tablas a formato Markdown.
- Reconocimiento de ecuaciones y su serializacion en LaTeX.
- Conversion de graficos a tablas.
- Division de un fichero en documentos individuales (etapa de pipeline).
- Relleno de un JSON Schema con valores citados extraidos del documento.
- Localizacion de citas textuales dentro de la pagina.
- Capacidad conversacional (tag `conversational`).
- Soporte OCR implicito en la tarea de parsing.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo recibe la imagen de cada pagina escaneada y devuelve Markdown con encabezados y orden de lectura, lo que permite indexar el contenido en un buscador o base documental sin OCR tradicional.
- Extraccion de datos de formularios: usando la etapa de relleno de JSON Schema, se puede alimentar una imagen de formulario y un esquema para obtener valores estructurados con citas, util en procesos de onboarding o gestion de expedientes.
- Procesamiento de articulos cientificos: la conversion de ecuaciones a LaTeX y de graficos a tablas facilita la reutilizacion del contenido en repositorios tecnicos o pipelines de publicacion.
- Pipelines RAG sobre PDFs: las etapas de division en documentos y localizacion de citas permiten trocear un PDF multipagina y recuperar fragmentos exactos con trazabilidad de la fuente.
- Automatizacion de facturas y albaranes: la extraccion de tablas a Markdown y el relleno de esquemas JSON encajan con la contabilidad automatizada de pequenas empresas.
- Revision de contratos: la localizacion de citas textuales permite senalar clausulas concretas en un documento escaneado y devolver su ubicacion para revision humana.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de ~4B parametros con licencia Apache-2.0, puede ejecutarse en infraestructura propia sin enviar documentos sensibles a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66B parametros x 2 bytes), mas overhead de activaciones y torre de vision; en la practica se recomienda reservar 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos, mas overhead; cabe en GPUs de 8-12 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 3 GB de pesos; cabe en GPUs consumer de 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para desarrollo y despliegue en bf16; RTX 3090/4080 (16-24 GB) para bf16 o 8 bits; RTX 3060/4060 (8-12 GB) solo con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada en el modelo), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fitleech/mt_slm_doc_parse-4b-general-dec | 4,66B | no disponible | Parsing de documentos a Markdown | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Multimodal general | Apache-2.0 | Hugging Face |
| Otros modelos de document parsing de ~4B | no disponible | no disponible | Parsing de documentos | no disponible | no disponible |

El modelo base Qwen3.5-4B es la referencia directa: misma arquitectura, mismo tamano y misma licencia, pero sin el ajuste especifico para parsing documental, por lo que no cubre las etapas de JSON Schema ni localizacion de citas de forma nativa. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas especializadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Riesgo de alucinacion: relevante en tareas de extraccion de valores y citas; conviene validar los campos extraidos contra el documento original.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no impone restricciones adicionales conocidas.
- El ajuste LoRA se aplico solo a las capas de lenguaje; la torre de vision no se reentreno, por lo que la calidad en imagenes degradadas o dominios visuales muy distintos al de entrenamiento puede resentirse.
- Los datos de entrenamiento son sinteticos (tercer conjunto de formularios sinteticos y muestras de etapa), lo que puede limitar la generalizacion a documentos reales con ruido, sellos o caligrafia.
- El modelo tiene muy poca traccion en el Hub (2 descargas, 0 likes), por lo que no hay validacion comunitaria ni reportes de produccion.
- No se documentan tasas de error por tipo de documento ni umbrales de confianza; en produccion se recomienda incluir revision humana o validacion por esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fitleech/mt_slm_doc_parse-4b-general-dec
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
