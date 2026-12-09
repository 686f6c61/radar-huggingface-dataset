# janmejaypandya/akshar-setu-gujarati-ocr

## Resumen

Akshar Setu Gujarati OCR es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto impreso en gujarati, desarrollado por janmejaypandya como parte del proyecto Akshar Setu. Se trata de un fine-tuning del modelo base `bodhan-ai/indic-ocr`, orientado a convertir imagenes de documentos impresos en gujarati a texto Unicode legible por maquina, con el objetivo de digitalizar y preservar libros, literatura y documentos historicos en ese idioma.

El modelo se distribuye bajo licencia Apache 2.0, con un tamano de repositorio de 1,9 GB en formato safetensors, y esta etiquetado para la tarea de image-to-text. La model card es marcadamente incompleta en lo que respecta a detalles tecnicos: no especifica arquitectura, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento, limitandose a indicar que se trata de un fine-tuning con datos propios del proyecto.

Su relevancia actual radica en la escasez relativa de herramientas OCR de calidad para lenguajes indic, y en particular para gujarati, un idioma con aproximadamente 55 millones de hablantes. El modelo se presenta como una pieza de infraestructura para proyectos de archivo digital y busqueda sobre colecciones documentales, aunque su adopcion en produccion requiere validacion empirica previa dada la ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de bodhan-ai/indic-ocr; arquitectura no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gujarati (guj); otros idiomas no establecidos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,9 GB |
| Tarea (pipeline) | image-to-text |
| Modelo base | bodhan-ai/indic-ocr |
| Fecha de creacion | 2026-10-19 |
| Ultima actualizacion | 2026-10-23 |
| Descargas | 31 |
| Likes | 1 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura subyacente. Se sabe que el modelo es un fine-tuning de `bodhan-ai/indic-ocr`, un checkpoint orientado a OCR de lenguajes indic, pero el autor no especifica si se trata de un encoder visual con decoder autorregresivo, un modelo tipo TrOCR, Donut o alguna variante similar. Tampoco se detallan el numero de parametros, la resolucion de entrada de imagen ni el mecanismo de tokenizacion del texto gujarati.

Respecto al entrenamiento, la model card indica que se utilizaron datos OCR propios del proyecto Akshar Setu, consistentes en imagenes de documentos emparejadas con sus transcripciones de referencia. El proyecto explora reconocimiento a nivel de palabra y de linea para investigar el efecto de la segmentacion de entrada y del volumen de datos en el rendimiento. No se proporcionan el numero de ejemplos, la composicion del dataset, las proporciones de los splits, el optimizador, la tasa de aprendizaje, el numero de epocas ni el hardware empleado; la propia model card incluye una lista de estos campos como pendientes de documentar. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Reconocimiento de texto impreso en gujarati a partir de imagenes de documentos, con salida en Unicode.
- Procesamiento a nivel de palabra y de linea, segun la segmentacion empleada en el entrenamiento.
- Conversion de documentos escaneados en texto buscable para archivos digitales.
- Integracion en pipelines de procesamiento documental mediante la tarea image-to-text.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del gujarati.
- No se documentan modos especiales como thinking, vision general o audio.

## Casos de uso

- Digitalizacion de libros en gujarati: el modelo convierte paginas escaneadas en texto Unicode editable, lo que permite crear ediciones digitales y corpus textuales a partir de obras impresas dificiles de encontrar en formato electronico.
- Creacion de archivos buscables: aplicado sobre colecciones de documentos historicos y literatura, permite indexar el contenido y habilitar busqueda full-text sobre materiales previamente solo consultables en papel.
- Extraccion de texto en pipelines de gestion documental: integrado como etapa OCR dentro de flujos automatizados de ingestion, el modelo transforma imagenes en texto estructurado para su posterior procesamiento o almacenamiento.
- Preservacion de patrimonio linguistico: instituciones culturales pueden emplear el modelo para transcribir publicaciones periodicas, revistas y manuscritos impresos en gujarati, contribuyendo a la conservacion de la herencia literaria.
- Investigacion en OCR para lenguajes indic: el checkpoint sirve como punto de partida para experimentos de fine-tuning adicional, comparacion de estrategias de segmentacion o evaluacion de metricas CER y WER.
- Prototipado de aplicaciones de lectura asistida: desarrolladores pueden construir herramientas que extraigan texto de fotografias de documentos gujarati para su traduccion, resumen o sintesis de voz, siempre con revision humana posterior.
- Automatizacion de tareas administrativas: transcripcion de formularios, certificados y documentos oficiales impresos en gujarati, con verificacion manual dado el caracter no garantizado de la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card propone el uso de Character Error Rate (CER), Word Error Rate (WER) y Exact Match Accuracy como metricas de evaluacion, pero no incluye valores numericos para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al desconocerse el numero de parametros; el repositorio de 1,9 GB en safetensors sugiere un modelo de tamanio moderado que podria caber en GPUs de consumo con cuantizacion.
- GPU recomendadas: no disponibles; dado el perfil de la tarea OCR, una GPU con al menos 8-16 GB de VRAM seria un punto de partida razonable, pero no confirmado por el autor.
- Compatibilidad con GPU de consumo: probable segun el tamano del checkpoint, pero no verificada ni documentada.
- Opciones de despliegue: no se especifican; al ser un modelo de image-to-text, requeriria un runtime compatible con la arquitectura del checkpoint base (no confirmado si soporta vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akshar Setu Gujarati OCR | no disponible | no disponible | gujarati | Apache 2.0 | Hugging Face (31 descargas) |
| bodhan-ai/indic-ocr (base) | no disponible | no disponible | indic (multiple) | no disponible | Hugging Face |
| TrOCR (Microsoft) | ~334M (base) | no aplica (OCR) | ingles principalmente | MIT | Hugging Face |
| Tesseract (OCR clasico) | no aplica | no aplica | mas de 100 idiomas, incluido gujarati | Apache 2.0 | Repositorio open source |

La comparacion cuantitativa con alternativas no es posible al no publicarse metricas de rendimiento. Frente a Tesseract, el modelo ofrece potencialmente mejor precision en gujarati impreso gracias al fine-tuning especifico, pero carece de la madurez, documentacion y soporte multilingue de la herramienta clasica. Frente al modelo base de bodhan-ai, la ventaja declarada es la especializacion en gujarati, sin datos que la cuantifiquen.

## Limitaciones y advertencias

- La calidad del reconocimiento depende de la resolucion de imagen, la fuente tipografica y la calidad del documento; paginas borrosas, inclinadas, con ruido o danadas reducen el rendimiento.
- Las conjunciones consonantales, signos vocalicos, puntuacion y caracteres poco frecuentes del gujarati pueden reconocerse incorrectamente.
- No se ha establecido el rendimiento sobre texto manuscrito.
- No se ha establecido el rendimiento sobre idiomas distintos del gujarati.
- Las predicciones pueden requerir correccion de pruebas antes de su publicacion o uso en archivos.
- La model card no documenta sesgos conocidos ni datos de evaluacion, lo que impide valorar su comportamiento en dominios especificos.
- Riesgo de alucinacion: en tareas OCR, el modelo puede generar texto plausible pero incorrecto en zonas de baja legibilidad; se recomienda verificacion humana en contextos legales, historicos o academicos.
- La licencia Apache 2.0 permite uso comercial, pero los documentos de origen y los datos de entrenamiento deben utilizarse respetando sus licencias y derechos de autor aplicables.
- El modelo se ofrece para fines de investigacion y desarrollo; el rendimiento puede variar entre tipos de documento, fuentes e imagenes.
- La documentacion tecnica es incompleta (arquitectura, parametros, dataset y evaluacion sin especificar), lo que dificulta la reproducibilidad y la evaluacion de riesgos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janmejaypandya/akshar-setu-gujarati-ocr
- Modelo base: https://huggingface.co/bodhan-ai/indic-ocr
