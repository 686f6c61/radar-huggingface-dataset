# mradermacher/Uzhi-OCR-Luma-3.1-GGUF

## Resumen

Uzhi-OCR-Luma-3.1 es un modelo de vision-lenguaje especializado en OCR y parseo de documentos, desarrollado por Uzhi-AI. Su tarea principal es convertir imagenes de documentos (incluidos PDFs escaneados) en Markdown estructurado, con soporte explicito para reconstruccion de tablas y estructura documental. La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otros runners compatibles con GGUF.

El modelo base cuenta con aproximadamente 752 millones de parametros (dato real de los pesos en safetensors), lo que lo situa en la categoria de modelos pequenos y eficientes para tareas de vision documental. Emplea una arquitectura descrita por el autor como "adaptive-hybrid" y esta etiquetado como vision-language-model. Su licencia Apache 2.0 facilita el uso comercial sin restricciones significativas.

La relevancia actual de esta ficha radica en que ofrece una alternativa ligera y desplegable localmente para pipelines de digitalizacion documental, extraccion de tablas y conversion PDF-a-Markdown, tareas donde modelos mucho mayores resultan sobredimensionados. El repo GGUF ocupa 7,8 GB e incluye cuantizaciones desde Q2_K hasta f16, ademas de los ficheros mmproj necesarios para el procesamiento multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptive-hybrid (vision-language model; detalles internos no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del autor clasifica el modelo como "adaptive-hybrid" y vision-language-model, orientado a OCR, document-parsing, pdf-to-markdown y table-structure. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la naturaleza exacta del componente hibrido (por ejemplo, si combina atencion local/global o modulos de vision con un decoder de lenguaje).

El modelo base esta etiquetado con omnidocbench, lo que sugiere que su evaluacion o entrenamiento se apoya en dicho benchmark de parseo documental, aunque no se aportan cifras. La cuantizacion GGUF realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf) e incluye los ficheros mmproj necesarios para el codificador visual. No se han publicado imatrix ni cuantizaciones ponderadas por el autor de la cuantizacion.

## Capacidades

- Conversion de imagenes de documentos y PDFs a Markdown estructurado.
- Parseo de estructura documental: secciones, titulos y jerarquia.
- Reconstruccion de tablas (table-structure) a partir de imagenes.
- Procesamiento multimodal: entrada de imagen mas texto (vision-language).
- Soporte bilingue ingles y chino.
- Compatible con vLLM segun las etiquetas del autor (para el modelo base; en GGUF depende del runner).
- Conversacional (tag conversational) y compatible con endpoints.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen del documento y devuelve Markdown con las lineas de detalle y totales, lo que permite alimentar un ERP sin definir plantillas por proveedor.
- Extraccion de tablas financieras: a partir de capturas de balances o informes, reconstruye la tabla en Markdown para su volcado a hojas de calculo o bases de datos.
- Conversion de PDFs escaneados a Markdown para bases de conocimiento: integrado en un pipeline previo a un RAG, normaliza documentos tecnicos y manuales a texto estructurado.
- Procesamiento de documentacion cientifica: extrae titulos, secciones y tablas de articulos en PDF para indexacion o revision asistida.
- Digitalizacion de archivos administrativos bilingues (en/zh): adecuado para organismos o empresas que manejan documentacion en ingles y chino, gracias a su soporte explicito de ambos idiomas.
- Despliegue en local o en el edge: con cuantizaciones de 0,5-0,9 GB puede ejecutarse en portatiles o servidores modestos para OCR por lotes sin depender de APIs externas.
- Preprocesado en pipelines de CI/CD documental: al ser un modelo pequeno y con licencia Apache 2.0, puede incorporarse a flujos automatizados de validacion y conversion de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta omnidocbench, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de metricas de OCR o parseo documental.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB con cuantizaciones Q2_K a Q8_0; en torno a 1,6 GB con f16. Hay que sumar el fichero mmproj (0,2-0,3 GB) para el procesamiento de imagen.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM libre es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, etc.) e incluso en equipos integrados con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base esta etiquetado como compatible con vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (OCR/document parsing) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en la transcripcion de texto o en la reconstruccion de tablas, especialmente con documentos de baja calidad o layouts complejos.
- No se dispone de informacion sobre sesgos del modelo base.
- La longitud de contexto no esta publicada, lo que dificulta planificar el procesamiento de documentos muy largos o multipagina.
- Las cuantizaciones Q2_K y Q3_K pueden degradar la precision del OCR; se recomienda Q4_K_M o superior para produccion.
- Las cuantizaciones son estaticas: no hay versiones imatrix, que suelen ofrecer mejor calidad por tamano.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de un uso comercial a gran escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uzhi-OCR-Luma-3.1-GGUF
- Modelo base: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Uzhi-OCR-Luma-3.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
