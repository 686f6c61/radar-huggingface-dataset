# mradermacher/Nanonets-OCR2-3B-GGUF

## Resumen

Nanonets-OCR2-3B-GGUF es la version cuantizada en formato GGUF del modelo Nanonets-OCR2-3B, un modelo multimodal de tipo image-to-text especializado en OCR, conversion de PDF a Markdown y respuesta visual a preguntas (VQA). El trabajo de cuantizacion lo realiza mradermacher, un autor conocido en el ecosistema de Hugging Face por distribuir versiones GGUF de modelos populares para su uso en llama.cpp y entornos de inferencia local.

El modelo base cuenta con aproximadamente 3.086 millones de parametros (3B) y esta disenado para extraer texto estructurado de imagenes y documentos, incluyendo tablas, formulas y contenido multilingue. Su relevancia actual radica en que permite ejecutar tareas de OCR avanzado y comprension de documentos en hardware de consumo, algo historicamente reservado a modelos mucho mas grandes o a servicios en la nube.

Esta ficha se centra en la version GGUF distribuida por mradermacher, que ofrece un amplio abanico de cuantizaciones (desde Q2_K hasta f16) junto con el fichero mmproj necesario para el procesamiento de imagenes en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-to-text basado en transformer, segun metadatos del pipeline) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas mmproj en Q8_0 y f16 |
| Idiomas soportados | multilingue (sin listado detallado) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero mmproj separado para el componente multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Nanonets-OCR2-3B en la documentacion proporcionada. Los metadatos indican que se trata de un modelo multimodal de tipo image-to-text con pipeline de transformers, orientado a tareas de OCR, conversion de PDF a Markdown y VQA. El modelo cuenta con aproximadamente 3,09 mil millones de parametros.

La version distribuida por mradermacher es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) del modelo original, generada con herramientas de conversion a GGUF. Se ofrece tambien una variante con cuantizacion ponderada/imatrix en un repositorio separado (Nanonets-OCR2-3B-i1-GGUF), que suele ofrecer mejor calidad por bit en cuantizaciones bajas. No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos.
- Conversion de PDF a Markdown, preservando estructura de documentos.
- Respuesta visual a preguntas (VQA) sobre imagenes.
- Procesamiento multilingue (sin listado especifico de idiomas).
- Generacion de texto conversacional (etiqueta conversational en el Hub).
- Procesamiento de imagenes mediante el fichero mmproj complementario en llama.cpp.
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se ha documentado soporte explicito de tool calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos empresariales: el modelo convierte PDFs escaneados a Markdown estructurado, facilitando la indexacion y busqueda en sistemas de gestion documental. Su tamano de 3B permite ejecutarlo en servidores modestos o incluso en equipos de sobremesa.
- Extraccion de tablas y formularios: en flujos de contabilidad o logistica, el modelo puede procesar facturas y albaranes para extraer campos estructurados, aprovechando su capacidad de VQA y conversion a Markdown.
- Pipeline de RAG sobre documentos: integrado en un sistema de recuperacion aumentada, el modelo transforma PDFs corporativos en texto limpio que despues se indexa en una base vectorial, mejorando la calidad de las respuestas del sistema.
- Accesibilidad y lectura asistida: aplicaciones que convierten imagenes de libros o carteles en texto legible para personas con discapacidad visual, ejecutandose localmente sin enviar datos a la nube.
- Procesamiento de documentos multilingues: gracias a su soporte multilingue, resulta adecuado para digitalizar archivos con contenido en varios idiomas, como contratos internacionales o documentacion tecnica.
- Analisis de capturas y graficos: el modelo puede responder preguntas sobre graficos o imagenes tecnicas (VQA), util en herramientas de analisis de informes o en la verificacion de dashboards.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable con llama.cpp, permite procesar documentos sensibles (medicos, legales) en infraestructura propia sin conexion a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin contar el mmproj ni el contexto):
  - Q2_K (~1,4 GB): cabe en GPUs de 4 GB o incluso en CPU con RAM suficiente.
  - Q4_K_M (~2,0 GB, recomendada): adecuada para GPUs de 6-8 GB.
  - Q8_0 (~3,4 GB): requiere al menos 6 GB de VRAM para el modelo, mas margen para contexto y mmproj.
  - f16 (~6,3 GB): requiere GPU de 8-10 GB o mas.
- El fichero mmproj anade entre 0,9 GB (Q8_0) y 1,4 GB (f16) adicionales para el procesamiento de imagenes.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor velocidad; A100/H100 no son necesarias dado el tamano reducido del modelo.
- Cabe en GPUs de consumo: si, practicamente cualquier GPU moderna con 8 GB o mas puede ejecutar la cuantizacion Q4_K_M junto con el mmproj.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y potencialmente otros runners compatibles con GGUF. Para el modelo original en formato transformers, vLLM o TGI serian opciones, aunque no se mencionan en la documentacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanonets-OCR2-3B (GGUF, mradermacher) | ~3,09B | no disponible | OCR, PDF a Markdown, VQA | no disponible | Hugging Face (GGUF) |
| Nanonets-OCR2-3B (original) | ~3,09B | no disponible | OCR, PDF a Markdown, VQA | no disponible | Hugging Face |
| Alternativas OCR/VQA de ~3B | no disponible | no disponible | OCR/VQA | no disponible | no disponible |

No se dispone de informacion suficiente en la documentacion proporcionada para establecer una comparativa detallada con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- La licencia del modelo no esta especificada en la informacion disponible; antes de un uso comercial es imprescindible consultar la model card del modelo base (nanonets/Nanonets-OCR2-3B) para conocer las condiciones exactas.
- Al ser una cuantizacion, las versiones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad del OCR y la fidelidad del texto extraido; se recomienda Q4_K_M o superior para produccion.
- El modelo esta especializado en tareas OCR/VQA; su uso como modelo conversacional general puede dar resultados pobres comparado con modelos de proposito general del mismo tamano.
- Riesgo de alucinacion en la transcripcion de documentos con baja resolucion, texto manuscrito o tipografias inusuales.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos extensos.
- El soporte multilingue esta declarado pero no se detalla la lista de idiomas ni la calidad por idioma.
- El componente visual requiere cargar el fichero mmproj de forma separada en llama.cpp; olvidarlo impide el procesamiento de imagenes.
- El repositorio ocupa 30,1 GB en total debido a la multiplicidad de cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanonets-OCR2-3B-GGUF
- Modelo base: https://huggingface.co/nanonets/Nanonets-OCR2-3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Nanonets-OCR2-3B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Nanonets-OCR2-3B-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
