# ehzawad/chandra-ocr-2-GGUF

## Resumen

chandra-ocr-2-GGUF es una cuantizacion en formato GGUF del modelo datalab-to/chandra-ocr-2, un modelo de vision-lenguaje especializado en OCR de documentos (image-text-to-text) con soporte principal para bengali e ingles. La ficha corresponde al repositorio publicado por el usuario ehzawad en Hugging Face, que convierte los pesos originales a GGUF para su uso con llama.cpp y entornos compatibles, incluyendo cuantizacion con imatrix.

El modelo base cuenta con aproximadamente 4.962 millones de parametros (cerca de 5B), lo que lo situa en la gama de modelos de vision-lenguaje de tamano medio, adecuados para despliegue en GPU de consumo o servidores modestos cuando se cuantizan. La relevancia actual radica en la necesidad de pipelines de digitalizacion de documentos en bengali, un idioma con relativamente pocos modelos OCR de calidad, y en la posibilidad de ejecutar el modelo localmente sin depender de APIs externas.

El repositorio esta marcado como gated (acceso restringido), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es OpenRAIL, con las restricciones de uso asociadas a este tipo de licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de vision-lenguaje image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 4.962.050.048 (~4,96B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (variantes concretas no detalladas en la informacion proporcionada) |
| Idiomas soportados | Multilingue, con soporte principal de bengali (bn) e ingles (en) |
| Licencia | OpenRAIL |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | datalab-to/chandra-ocr-2 |
| Tamano del repositorio | 4,8 GB |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base datalab-to/chandra-ocr-2 mas alla de su naturaleza de modelo de vision-lenguaje para image-text-to-text. El repositorio GGUF deriva de ese modelo base y ha sido cuantizado mediante llama.cpp con imatrix, una tecnica que ajusta la cuantizacion usando una matriz de importancia calculada sobre datos de calibracion, lo que permite reducir el tamano de los pesos manteniendo mejor la calidad en las capas mas sensibles.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. Toda esta informacion debe consultarse en la model card del modelo base datalab-to/chandra-ocr-2, que no forma parte de la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, con pipeline image-text-to-text.
- Soporte principal de bengali (bn) e ingles (en), con etiqueta multilingue.
- Generacion de texto a partir de imagenes de documentos (transcripcion y descripcion).
- Ejecucion local mediante llama.cpp y entornos compatibles con GGUF.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Formato conversacional (tag conversational).
- No se dispone de informacion sobre tool calling, function calling, capacidades de agentes, modo de razonamiento (thinking) ni soporte de audio.

## Casos de uso

- Digitalizacion de documentos en bengali: el modelo puede transcribir imagenes de documentos en bengali a texto, un caso de uso poco cubierto por modelos OCR genericos y relevante para administraciones, archivos y empresas en Bangladesh o comunidades bengaliparlantes.
- Procesamiento de formularios y facturas bilingues bengali-ingles: al soportar ambos idiomas, es adecuado para documentos que mezclan texto en bengali e ingles, comunes en entornos administrativos y comerciales.
- Pipelines de OCR en local sin API externa: al estar en formato GGUF, puede desplegarse con llama.cpp en servidores propios, evitando el envio de documentos sensibles a servicios en la nube.
- Extraccion de texto para busqueda e indexacion: integrado en un pipeline de ingestion documental, el modelo convierte imagenes de documentos en texto indexable para motores de busqueda o sistemas RAG.
- Digitalizacion de archivos historicos: para bibliotecas y archivos con fondos en bengali, el modelo permite convertir escaneos en texto procesable, siempre que la calidad de la imagen sea adecuada.
- Prototipado en GPU de consumo: con ~5B de parametros en GGUF cuantizado, es viable ejecutarlo en GPUs de consumo para pruebas y desarrollo de aplicaciones OCR antes de escalar a produccion.
- Validacion de calidad OCR en entornos de investigacion: util para comparar resultados de OCR en bengali frente a otros modelos y para estudiar el rendimiento de cuantizaciones imatrix en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,8 GB en GGUF, por lo que la VRAM necesaria depende de la cuantizacion concreta descargada; como referencia, una cuantizacion de ~4-5 GB requiere al menos 6-8 GB de VRAM para inferencia comoda con contexto moderado. No se dispone de cifras exactas por variante.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo (~5B en GGUF), es plausible su ejecucion en GPUs de consumo de gama media-alta, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si en funcion de la cuantizacion, pero no se dispone de confirmacion en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), entornos compatibles con GGUF y endpoints de Hugging Face (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base datalab-to/chandra-ocr-2 seria el punto de comparacion natural (mismos parametros, sin cuantizar), pero no se han proporcionado sus metricas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ehzawad/chandra-ocr-2-GGUF | ~4,96B | No disponible | OpenRAIL | GGUF | Cuantizacion imatrix del modelo base |
| datalab-to/chandra-ocr-2 | ~4,96B (base) | No disponible | No disponible | No disponible | Modelo base original |
| Alternativas OCR multilingues | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede afectar a la automatizacion de pipelines.
- Licencia OpenRAIL: impone restricciones de uso (uso responsable) que deben revisarse antes de un despliegue comercial; no es una licencia permisiva sin condiciones.
- Cuantizacion: al tratarse de una version GGUF cuantizada, puede haber perdida de precision frente al modelo base, especialmente en cuantizaciones agresivas; no se dispone de evaluacion comparativa.
- Idiomas: el soporte se centra en bengali e ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo generativo de vision-lenguaje, puede producir texto inexistente o incorrecto en documentos de baja calidad o con tipografias complejas; no se dispone de tasas de error publicadas.
- Contexto: no se dispone de la longitud de contexto, lo que limita la planificacion de documentos largos.
- Repositorio con 0 descargas y 0 likes en el momento de la informacion: es un repositorio reciente y sin validacion comunitaria, por lo que conviene verificar la calidad de la cuantizacion antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ehzawad/chandra-ocr-2-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
