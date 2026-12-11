# gravitee-io/gliner4j-gliner2-privacy-filter-PII-multi

## Resumen

GLiNER4j ONNX — GLiNER2 PII (42 labels) es una exportación a formato ONNX del modelo fastino/gliner2-privacy-filter-PII-multi, publicada por gravitee-io dentro del proyecto GLiNER4j. Su propósito es permitir la inferencia de un modelo GLiNER2 de reconocimiento de entidades nombradas (NER) especializado en detección de información personal identificable (PII) desde aplicaciones Java, utilizando ONNX Runtime como motor de ejecución. El modelo base es un GLiNER2 de Fastino, y esta exportación lo empaqueta en grafos ONNX autocontenidos y fusionados para las tareas de NER y clasificación.

El modelo resuelve un problema concreto: desplegar detección de PII en entornos JVM sin depender de Python ni de PyTorch en producción. Al estar exportado a ONNX con variantes FP32, FP16 e INT8, permite elegir entre precisión máxima y huella reducida (de ~1,1 GB a ~350 MB) según las restricciones de memoria y latencia del despliegue. La arquitectura subyacente es un transformer encoder con representación de spans y una cabeza de scoring count-aware para NER, con un tamaño oculto de 768 y una anchura máxima de span de 8 tokens.

La relevancia actual del modelo radica en la creciente necesidad de filtrado de PII en pipelines de datos, registros de aplicaciones y sistemas de atención al cliente, donde el cumplimiento normativo (RGPD) exige detectar y enmascarar datos personales antes de que se persistan o se envíen a terceros. La integración nativa con Java y ONNX Runtime lo hace adecuado para arquitecturas empresariales basadas en JVM, y la licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con representacion de spans y cabeza de scoring count-aware (NER); encoder + cabeza MLP para clasificacion |
| Parametros totales | no disponible (tamano del repo: 8,6 GB, incluye todas las variantes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, INT8 (QUInt8, per-channel) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); tokenizer en formato HuggingFace (tokenizer.json) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GLiNER2, que combina un transformer encoder con una representacion de spans y una cabeza de scoring count-aware para la tarea de NER. La configuracion publicada indica un tamano oculto de 768, una anchura maxima de span de 8 tokens, un maximo de 20 entidades por tipo (max count) y un modo de span SpanMarkerV0 con token pooling de tipo "first". La exportacion ONNX fusiona en tiempo de exportacion el encoder y las cabezas de tarea en dos grafos autocontenidos: `ner_full.onnx` (encoder + representacion de spans + cabeza de scoring) y `classifier_full.onnx` (encoder + cabeza MLP de clasificacion). Los modulos intermedios separados no se publican.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta exportacion no detalla el proceso de entrenamiento del modelo original de Fastino; solo se indica que es una exportacion ONNX del modelo fastino/gliner2-privacy-filter-PII-multi. La innovacion tecnica destacable de esta publicacion es el empaquetado en grafos ONNX fusionados y optimizados para CPU, con variantes de cuantizacion que reducen el tamano hasta un 70% (INT8) manteniendo la funcionalidad de extraccion de entidades con puntuaciones de confianza y soporte de descripciones de entidad por llamada.

## Capacidades

- Reconocimiento de entidades nombradas (NER) especializado en PII: extrae spans de entidades tipadas con puntuaciones de confianza para 42 tipos de PII (el conjunto completo se documenta en la model card del modelo base).
- Soporte de descripciones de entidad: permite definir entidades mediante descripciones textuales, lo que mejora la precision y permite anadir tipos de entidad personalizados sin reentrenar el modelo.
- Overrides por llamada: las definiciones de entidad pueden modificarse en cada invocacion sin recargar el modelo.
- Clasificacion de texto: el grafo `classifier_full.onnx` incluye una cabeza MLP de clasificacion, aunque la model card no detalla las etiquetas de clasificacion disponibles.
- Inferencia en Java via ONNX Runtime: integracion nativa con la libreria GLiNER4j, sin dependencia de Python en produccion.
- Multilingue: no disponible; el modelo declara unicamente ingles (en).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Filtrado de PII en registros de aplicaciones: el modelo puede procesar lineas de log y extraer emails, telefonos, IBANs, numeros de tarjeta y claves API antes de que se persistan en sistemas de observabilidad, reduciendo el riesgo de exposicion de datos personales en logs.
- Enmascaramiento en pipelines de datos: integrado en un job Java (por ejemplo, con Spring Batch o Kafka Streams), el modelo detecta y anonimiza PII en flujos de datos antes de enviarlos a almacenes analiticos o a terceros.
- Cumplimiento del RGPD en atencion al cliente: en un sistema de ticketing o chat, el modelo identifica datos personales en los mensajes entrantes para aplicar politicas de retencion o redaccion automatica antes de almacenar la conversacion.
- Prevencion de fugas en APIs: como paso previo a la serializacion de respuestas, el modelo puede detectar PII en el texto generado o en los datos de usuario y bloquear o redactar la respuesta si se detecta una entidad sensible.
- Procesamiento de documentos en entornos JVM: extraccion de entidades PII de contratos, facturas o formularios en aplicaciones Java empresariales, usando la variante INT8 para despliegues con memoria limitada.
- Deteccion de secretos y credenciales: el modelo soporta etiquetas como API key, lo que permite usarlo como capa de deteccion de credenciales expuestas en repositorios o en texto libre, complementando escaneres de secretos.
- Clasificacion de contenido sensible: usando el grafo de clasificacion, se puede etiquetar texto como contenedor de PII o no, como paso previo a una revision manual o a un pipeline de redaccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de tamano en disco: FP32 ~1,1 GB, FP16 ~588 MB, INT8 ~350 MB. La memoria en tiempo de ejecucion depende del grafo y del lote; para CPU, el consumo es de RAM del proceso, no de VRAM.
- GPU recomendadas: no disponible. El modelo esta exportado para ONNX Runtime y la model card menciona una variante optimizada para CPU (`onnx_optimized_cpu/`), lo que sugiere un enfoque principal de despliegue en CPU.
- Cabe en GPU consumer: si, dado el tamano de los grafos (350 MB–1,1 GB), cabe en GPUs consumer con suficiente memoria, aunque no se documentan requisitos especificos.
- Opciones de despliegue: ONNX Runtime (integrado via la libreria GLiNER4j en Java); la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| gravitee-io/gliner4j-gliner2-privacy-filter-PII-multi (este) | no disponible | no disponible | en | Apache 2.0 | ONNX | Exportacion Java/ONNX Runtime de GLiNER2 PII, 42 etiquetas |
| fastino/gliner2-privacy-filter-PII-multi (modelo base) | no disponible | no disponible | en | Apache 2.0 (segun este repo) | safetensors / transformers | Modelo original en Python/PyTorch |
| Modelos NER genericos (p. ej. spaCy, BERT-NER) | variable | variable | multi/en | variable | variable | No especializados en PII; requieren etiquetas predefinidas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado y puede degradar la deteccion.
- Cobertura de etiquetas: aunque se mencionan 42 tipos de PII, la lista completa no se incluye en esta model card; es necesario consultar la model card del modelo base para conocer las etiquetas exactas.
- Riesgo de alucinacion y falsos positivos: como todo modelo NER, puede generar detecciones erroneas o perder entidades; en un contexto de cumplimiento normativo, conviene combinarlo con reglas deterministas y revision humana.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento, no detallados.
- Limitaciones de contexto: la longitud maxima de contexto no se especifica; la configuracion indica un maximo de span de 8 tokens y un max count de 20, lo que limita la granularidad de entidades largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Caveat de produccion: la exportacion ONNX fusiona los grafos y no publica los modulos intermedios, lo que limita la inspeccion y el ajuste fino del modelo; las variantes cuantizadas pueden perder precision respecto a FP32.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion temprana y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravitee-io/gliner4j-gliner2-privacy-filter-PII-multi
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Etiquetas soportadas del modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi#supported-labels
- Proyecto GLiNER4j: https://github.com/gravitee-io/GLiNER4j
- ONNX Runtime: https://onnxruntime.ai/
