# hf-index-slots/vlm-doc-extract-r05d88657

## Resumen

El modelo `vlm-doc-extract-r05d88657`, publicado por el usuario `hf-index-slots`, es un modelo de vision-lenguaje afinado a partir de Qwen2.5-VL-3B-Instruct para una tarea muy concreta: la extraccion estructurada de campos de albaranes (delivery notes) a partir de imagenes de documentos. El modelo resuelve el problema de convertir documentos en papel o escaneados en JSON estructurado con nueve campos definidos, eliminando la necesidad de plantillas o heuristicas de OCR.

El repositorio contiene el modelo fusionado completo en formato safetensors (7,5 GB), no un adaptador, e incluye el codificador de vision. Con 3.754.622.976 parametros totales, es un modelo compacto de 3B que puede desplegarse en hardware relativamente modesto, lo que lo hace interesante para pipelines de digitalizacion documental en produccion.

Su relevancia actual es acotada: se trata de un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados, y con un conjunto de campos especifico de un dataset concreto (albaranes de camiones planos). Es util como referencia para entender como se construye un extractor de campos de documento a partir de un VLM de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL (transformers, `qwen2_5_vl`) |
| Parametros totales | 3.754.622.976 (incluye el codificador de vision) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo publica safetensors en precision completa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado completo, no adaptador) |
| Resolucion de entrada | Paginas a resolucion original preservada (`max_pixels` 3.000.000) |
| Libreria y version | transformers 5.27.0 (`AutoProcessor`, `AutoModelForImageTextToText`) |
| Pipeline | image-text-to-text |
| Prompts esperados | `Extract the delivery note fields as JSON.` |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-VL-3B-Instruct, una arquitectura vision-lenguaje que combina un codificador de vision con un modelo de lenguaje autoregresivo. El repositorio publica el modelo fusionado, de modo que no es necesario aplicar un adaptador LoRA o similar en tiempo de carga. El procesador que se distribuye preserva la resolucion original de las paginas hasta un limite de 3.000.000 de pixeles, lo que permite manejar albaranes con texto pequeno y tablas densas.

El entrenamiento consistio en aprendizaje supervisado para la extraccion de JSON en una sola linea sobre escaneos etiquetados de albaranes de camiones planos. La model card no detalla el volumen de datos, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El prompt esperado es literal (`Extract the delivery note fields as JSON.`) y la salida es un unico objeto JSON con los campos `delivery_note_number`, `date`, `supplier`, `recipient`, `po_reference`, `packages`, `gross_weight_kg`, `carrier` y `line_items`.

## Capacidades

- Extraccion estructurada de campos de albaranes: devuelve un objeto JSON con los nueve campos definidos en el dataset de entrenamiento.
- Comprension de documentos escaneados a resolucion original, con soporte para texto pequeno y tablas de lineas de pedido (`line_items`).
- Generacion de texto conversacional heredada del modelo base Qwen2.5-VL-3B-Instruct, aunque la model card solo documenta la tarea de extraccion.
- Uso via `AutoProcessor` y `AutoModelForImageTextToText` en transformers 5.27.0.
- Compatibilidad declarada con text-generation-inference y endpoints (segun los tags del repositorio).
- No se documenta soporte de tool calling, modo de razonamiento extendido, audio ni otras capacidades especificas en la informacion disponible.

## Casos de uso

- Digitalizacion de archivo de albaranes: procesar lotes de escaneos historicos y obtener un JSON por documento con los campos contables necesarios (numero de albaran, fecha, proveedor, destinatario, peso bruto, transportista) para su carga en un ERP.
- Conciliacion de pedidos: comparar el `po_reference` del albaran con las ordenes de compra abiertas y marcar discrepancias en la interfaz de facturacion.
- Automatizacion de recepcion en almacen: capturar con movil o escaner un albaran a pie de muelle y crear automaticamente el documento de entrada con los `line_items` extraidos.
- Control de peso y envios: validar el `gross_weight_kg` y el numero de `packages` frente a los datos de la guia del `carrier` para detectar errores de facturacion.
- Pipeline de auditoria documental: extraer los campos de una muestra de albaranes y guardarlos en una base de datos para trazabilidad y busqueda full-text por proveedor o fecha.
- Extraccion como preprocesado en un flujo mas amplio: usar el JSON de salida como entrada de un segundo modelo o regla de negocio que genere asientos contables o notificaciones.
- Prueba de concepto de un VLM de 3B como extractor documental: por su tamano, sirve para validar la viabilidad de un despliegue on-premise antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio publica pesos en precision completa (7,5 GB). En bf16/fp16 se situa en torno a 7,5 GB de pesos mas activaciones, por lo que se recomienda un minimo de 12 GB de VRAM con imagenes a resolucion completa (`max_pixels` 3.000.000).
- Con cuantizacion a 8 bits (si se genera mediante llama.cpp o AWQ/GPTQ) el modelo caberia en torno a 4-5 GB, apto para GPUs consumer de 8-12 GB; en 4 bits seria viable en GPUs de 6-8 GB, aunque la model card no publica conversiones cuantizadas.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para lotes grandes; RTX 4090 (24 GB) para inferencia en bf16 con margen amplio; RTX 4080/3090 (12-24 GB) viable en bf16 con margen ajustado.
- Opciones de despliegue: transformers 5.27.0 (`AutoModelForImageTextToText`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/vlm-doc-extract-r05d88657` | 3,75 B | No disponible | No publicado | Apache 2.0 | HF, 0 descargas |
| Qwen2.5-VL-3B-Instruct (base) | 3,75 B | No disponible en este documento | Generico multimodal | Apache 2.0 | HF oficial |
| Modelos OCR-documentales especializados (p. ej. Donut, LayoutLM) | Menor | N/A | Especificos de tarea | Variada | HF |

No se dispone de resultados de benchmarks publicados para este modelo que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Tarea muy acotada: solo extrae los nueve campos del conjunto de albaranes de camiones planos con el que se entreno; no se ha verificado su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: al generar JSON, puede inventar valores para campos no presentes en el documento (fechas, pesos, numeros de albaran) si la imagen es ilegible o el formato difiere del visto en entrenamiento.
- Idioma: no se declara lista de idiomas; la model card esta en ingles y el prompt esperado es en ingles. No hay evidencia de comportamiento en castellano.
- Datos de entrenamiento no documentados: no se conoce el volumen, la composicion ni si hubo limpieza de sesgos.
- License Apache 2.0 permite uso comercial, pero el origen de los datos de entrenamiento y las imagenes de albaranes no esta documentado, lo que es un riesgo en cuanto a privacidad y derechos de terceros.
- No se publican benchmarks ni resultados de evaluacion, por lo que no hay evidencia cuantitativa de la calidad de la extraccion.
- Requiere transformers 5.27.0, version concreta; la integracion con otros entornos (vLLM, llama.cpp) no esta documentada y habria que convertir el peso y el processor.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo dia, sin historial de mantenimiento.
- La salida JSON en una sola linea puede fallar si el documento contiene campos con caracteres especiales o multilinea; en produccion conviene validar el JSON y aplicar reintentos o fallback.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/vlm-doc-extract-r05d88657
- Modelo base de referencia (Qwen2.5-VL-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Documentacion de transformers para `AutoModelForImageTextToText`: https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl
