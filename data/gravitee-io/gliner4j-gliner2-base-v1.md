# gravitee-io/gliner4j-gliner2-base-v1

## Resumen

GLiNER4j ONNX — GLiNER2 Base es una exportación a formato ONNX del modelo fastino/gliner2-base-v1, empaquetada por gravitee-io para su uso en inferencia Java a través de ONNX Runtime. Forma parte del proyecto GLiNER4j, una biblioteca Java que permite ejecutar tareas de reconocimiento de entidades nombradas (NER) y clasificación de texto sin depender de un stack Python en producción.

El modelo resuelve dos tareas concretas: extracción de entidades tipadas con puntuaciones de confianza y clasificación de texto multi-etiqueta. Ambas admiten descripciones de entidades o etiquetas por llamada, lo que permite ajustar el comportamiento sin recargar el modelo. La arquitectura subyacente es un encoder transformer con cabeza de scoring consciente del conteo para NER y una cabeza MLP para clasificación, con un tamaño oculto de 768 y un ancho máximo de span de 8.

Su relevancia radica en el empaquetado: ofrece tres variantes de precisión (FP32, FP16 e INT8) con grafos ONNX fusionados y autocontenidos, lo que facilita el despliegue en entornos JVM con ONNX Runtime. La licencia Apache 2.0 y el soporte de cuantización dinámica INT8 lo hacen adecuado para servicios de extracción de información en producción con requisitos moderados de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeza de span (NER) y cabeza MLP (clasificación), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, INT8 dinámica (QUInt8, per-channel) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) |
| Tamano oculto | 768 |
| Ancho maximo de span | 8 |
| Max count | 20 |
| Span mode | SpanMarkerV0 |
| Token pooling | first |
| Tamano del repo | 7.9 GB (incluye todas las variantes) |
| Variante FP32 | ~830 MB |
| Variante FP16 | ~416 MB (~50% menor) |
| Variante INT8 | ~208 MB (~75% menor) |

## Arquitectura y entrenamiento

El modelo original es fastino/gliner2-base-v1, un modelo de la familia GLiNER2 orientado a extracción de información zero-shot. La exportación a ONNX fusiona el encoder transformer con las cabezas de tarea en dos grafos independientes y autocontenidos: `ner_full.onnx` (encoder + representación de span + cabeza de scoring consciente del conteo) y `classifier_full.onnx` (encoder + cabeza MLP de clasificación). Los módulos intermedios separados no se publican.

La configuración técnica incluye un tamaño oculto de 768, un ancho máximo de span de 8 tokens, un máximo de 20 entidades o etiquetas por llamada y modo SpanMarkerV0 con token pooling de tipo "first". El export se realiza con opset 17 de ONNX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Tampoco se detalla si el modelo base incorpora innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de entidades nombradas (NER): extracción de spans de entidad tipados con puntuaciones de confianza.
- Clasificación de texto multi-etiqueta con puntuaciones de confianza por etiqueta.
- Descripciones de entidades y etiquetas por llamada, lo que permite personalizar el comportamiento sin recargar el modelo.
- Overrides por llamada de las definiciones de entidades o etiquetas.
- Inferencia en Java mediante ONNX Runtime a través de la biblioteca GLiNER4j.
- Tres variantes de precisión seleccionables en tiempo de carga (FP32, FP16, INT8).
- Soporte de grafos optimizados para CPU (`onnx_optimized_cpu/`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento documental: el modelo identifica personas, organizaciones, ubicaciones y otras entidades tipadas en texto en inglés, con puntuaciones de confianza que permiten filtrar resultados por umbral antes de persistirlos.
- Clasificación de tickets de soporte: con etiquetas multi-etiqueta y descripciones por llamada, se pueden asignar categorías como "facturación", "bug" o "consulta" a cada mensaje sin reentrenar el modelo.
- Moderación y enrutamiento de contenido: la clasificación multi-etiqueta permite etiquetar textos con varias categorías simultáneamente y derivar cada caso al flujo adecuado.
- Enriquecimiento de bases de datos y CRM: extracción de entidades de correos y notas para poblar campos estructurados, aprovechando la variante INT8 para reducir huella de memoria en servicios JVM.
- Anonimización y cumplimiento normativo: detección de nombres de personas y organizaciones para su enmascaramiento previo a almacenamiento o compartición de datos.
- Servicios backend en Java sin dependencia de Python: integración directa en aplicaciones Spring o microservicios JVM mediante GLiNER4j y ONNX Runtime, evitando un servicio de inferencia separado en Python.
- Procesamiento por lotes en CPU: la variante INT8 dinámica y los grafos optimizados para CPU permiten ejecutar extracción de entidades en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se requieren GPU; el modelo está pensado para inferencia en CPU mediante ONNX Runtime. En caso de usar GPU, la variante FP32 ocupa ~830 MB, la FP16 ~416 MB y la INT8 ~208 MB en memoria.
- GPU recomendadas: no disponible (el empaquetado está orientado a CPU con ONNX Runtime).
- Cabe en GPU consumer: sí, cualquiera de las variantes cabe holgadamente en GPUs consumer, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (principal, vía GLiNER4j en Java), grafos optimizados para CPU incluidos en `onnx_optimized_cpu/`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Formato |
|---|---|---|---|---|---|
| gravitee-io/gliner4j-gliner2-base-v1 | no disponible (hidden 768) | no disponible | NER + clasificación | Apache 2.0 | ONNX |
| fastino/gliner2-base-v1 | no disponible | no disponible | NER + clasificación | Apache 2.0 (según modelo base) | safetensors/PyTorch |
| Otros modelos GLiNER de la familia | no disponible | no disponible | NER zero-shot | varía | PyTorch/ONNX |

La comparativa se limita al modelo base del que deriva esta exportación; no se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- El modelo está orientado a NER y clasificación de texto; no es un modelo generativo y no admite tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación de entidades: como todo modelo de extracción, puede generar spans con puntuaciones de confianza que no correspondan a entidades reales; se recomienda aplicar umbrales de confianza.
- El ancho máximo de span es de 8 tokens, lo que limita la extracción de entidades compuestas largas.
- Máximo de 20 entidades o etiquetas por llamada.
- La longitud de contexto no está documentada en la información disponible; conviene validar el comportamiento con textos largos antes de usarlo en producción.
- El repositorio incluye todas las variantes (7.9 GB); se recomienda descargar solo la variante necesaria con `--include`.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base fastino/gliner2-base-v1.
- Al ser una exportación ONNX, puede haber diferencias numéricas menores respecto al modelo original en PyTorch, especialmente en la variante INT8.
- No se documentan sesgos específicos del modelo en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/gravitee-io/gliner4j-gliner2-base-v1
- Modelo base: https://huggingface.co/fastino/gliner2-base-v1
- Proyecto GLiNER4j: https://github.com/gravitee-io/GLiNER4j
- ONNX Runtime: https://onnxruntime.ai/
