# christianengel/layoutlm-document-qa-ONNX

## Resumen

`christianengel/layoutlm-document-qa-ONNX` es una exportación a ONNX del modelo `impira/layoutlm-document-qa`, un modelo LayoutLM (127,8 M de parámetros) especializado en question answering sobre documentos escaneados. El autor, christianengel, publica tres variantes de precisión (FP32, FP16 mixta e INT8 dinámica) con verificación de paridad frente a la referencia en PyTorch, orientadas a despliegue sin dependencia de PyTorch tanto en CPU como en CUDA.

El modelo resuelve la tarea de extracción de respuestas a preguntas formuladas sobre documentos con estructura visual (facturas, recibos, órdenes de compra, direcciones), combinando información textual y de posición de cada token mediante bounding boxes. Es relevante para pipelines de procesamiento documental donde el coste de inferencia y la portabilidad del runtime importan: el autor reporta aceleraciones de hasta 4,65x en GPU (RTX 3090) y 1,60x en CPU (Ryzen 9 5950X) frente a PyTorch FP32, con coincidencia exacta de span en las 8 muestras de validación.

La ficha describe un artefacto de despliegue, no un modelo nuevo: la arquitectura, el entrenamiento y las capacidades subyacentes son las de `impira/layoutlm-document-qa`. La información disponible se limita a la model card del repositorio ONNX, que no detalla composición del dataset de entrenamiento ni resultados de benchmarks estándar (MMLU, SQuAD, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LayoutLM (transformer tipo BERT con embeddings de layout 2D) |
| Parametros totales | 127,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de LayoutLM; la model card no lo explicita) |
| Tipos de cuantizacion | FP32, FP16 mixta, INT8 dinámica (QUInt8) |
| Idiomas soportados | no disponible (la model card no los especifica; el modelo base está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`, `onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `impira/layoutlm-document-qa` (revisión `beed3c4d02d8`), que a su vez es un LayoutLM base (127,8 M de parámetros) afinado para la tarea de document question answering: recibe `input_ids`, `bbox`, `attention_mask` y `token_type_ids`, y devuelve `start_logits` y `end_logits` para localizar el span de respuesta. La model card no aporta detalles sobre el corpus de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información correspondería al modelo base original.

La innovación técnica de este repositorio está en la exportación: la variante FP16 mixta mantiene `LayerNormalization`, `Softmax`, `Where` y las E/S del grafo en FP32, con nodos de cast ordenados topológicamente y verificación con `onnx.checker`. La variante INT8 dinámica excluye los pesos de la cabeza `qa_outputs` de la cuantización para preservar la precisión de los logits de span. El autor valida la paridad frente a PyTorch FP32 sobre 8 entradas estructuradas (facturas, recibos, órdenes de compra, direcciones) y 256 tokens: correlación de Pearson de logits mínima de 1,000000 (FP32), 0,999999 (FP16) y 0,982944 (INT8), con coincidencia exacta de span en 8/8 casos en las tres variantes.

## Capacidades

- Extracción de respuestas (span extraction) sobre documentos con layout: identifica el fragmento de texto que responde a una pregunta dada, usando texto y coordenadas de bounding box.
- Procesamiento de documentos estructurados: facturas, recibos, órdenes de compra, direcciones y formularios con campos posicionados.
- Inferencia sin PyTorch: ejecutable con `onnxruntime` en CPU y CUDA.
- Tres niveles de precisión intercambiables según el compromiso latencia/precisión/memoria.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta generación de texto libre: solo devuelve índices de inicio y fin del span.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Extracción de campos en facturación: dado un PDF renderizado con sus bounding boxes, formular preguntas como "¿cuál es el número de factura?" y obtener el span exacto; la variante FP16 en GPU (2,53 ms p50 a 256 tokens) permite procesar lotes grandes en paralelo.
- Automatización de cuentas por pagar: extraer importes, fechas y proveedores de recibos y órdenes de compra con la variante INT8 (128,5 MB) en servidores sin GPU, manteniendo coincidencia exacta de span en las pruebas del autor.
- Digitalización de formularios en el edge: desplegar `model_int8.onnx` en entornos con memoria limitada (128,5 MB de pesos) donde no se puede instalar PyTorch, usando únicamente `onnxruntime`.
- Enriquecimiento de pipelines OCR: encadenar un OCR que produzca texto y bounding boxes y usar este modelo para responder consultas puntuales sobre el documento, con la variante FP32 en CPU (58,84 ms p50) como opción de paridad exacta.
- Servicio de QA documental de baja latencia: servir `model_fp16.onnx` con `CUDAExecutionProvider` para consultas interactivas sobre documentos, aprovechando la aceleración de 4,65x frente a PyTorch.
- Validación cruzada en producción: comparar las salidas de las variantes FP32 y FP16 para detectar derivas numéricas en documentos nuevos antes de promover un cambio de precisión.
- Procesamiento por lotes en CPU sin dependencias pesadas: usar `model.onnx` en contenedores mínimos donde el tamaño de la imagen y la ausencia de PyTorch son requisitos, con un speedup de 1,60x frente a la referencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (8 entradas de QA documental estructurado, latencia p50 a 256 tokens, 100 ejecuciones tras warmup, Ryzen 9 5950X / RTX 3090):

| Runtime / archivo | Tamano | Pearson r (min) | Max abs diff | Span exacto | CPU p50 (256 tok) | RTX 3090 p50 (256 tok) | Speedup |
|---|---:|---:|---:|---:|---:|---:|---:|
| PyTorch FP32 (referencia) | 511,2 MB | 1,000000 | 0 | 8/8 | 94,04 ms | 11,77 ms | 1,00x |
| `onnx/model.onnx` (FP32) | 509,0 MB | 1,000000 | 6,8e-5 | 8/8 | 58,84 ms | 3,64 ms | 1,60x CPU / 3,23x GPU |
| `onnx/model_fp16.onnx` (FP16 mixta) | 254,8 MB | 0,999999 | 0,0135 | 8/8 | 79,17 ms | 2,53 ms | 4,65x GPU |
| `onnx/model_int8.onnx` (QUInt8 dinámica) | 128,5 MB | 0,982944 | 2,1948 | 8/8 | 77,26 ms | no disponible | 1,22x CPU (4x menor) |

No se han publicado resultados de benchmarks estándar (MMLU, SQuAD, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cualquiera de las variantes (pesos de 128,5 MB a 509 MB); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3090 (medida por el autor), así como cualquier GPU compatible con CUDA y `onnxruntime-gpu`; el modelo es lo bastante pequeño para GPUs de gama media y baja.
- Cabe en GPU consumer: sí, en todas las variantes, incluidas GPUs con 4 GB o menos.
- Despliegue: `onnxruntime` con `CUDAExecutionProvider` y `CPUExecutionProvider`; no requiere PyTorch en inferencia (solo el tokenizer de `transformers`).
- Latencia: 2,53 ms p50 en RTX 3090 con FP16 y 58,84 ms p50 en Ryzen 9 5950X con FP32 a 256 tokens.
- Recomendación del autor: FP16 en GPU, FP32 en CPU, INT8 cuando el tamaño es crítico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `christianengel/layoutlm-document-qa-ONNX` | 127,8 M | 512 tokens (LayoutLM) | ONNX (FP32/FP16/INT8) | MIT | Exportación verificada, sin PyTorch |
| `impira/layoutlm-document-qa` | 127,8 M | 512 tokens | PyTorch (safetensors/bin) | MIT | Modelo base de referencia |
| Otros modelos de document QA basados en LayoutLM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo generativo: solo extrae spans; no puede responder preguntas cuya respuesta no esté literalmente en el documento.
- La model card no documenta sesgos; al derivar de un modelo entrenado mayoritariamente en inglés, el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación estructural: al devolver siempre un span, puede seleccionar un fragmento incorrecto cuando la respuesta no existe en el documento; conviene añadir umbrales de confianza sobre los logits.
- La variante INT8 presenta una correlación de logits de 0,982944 y una diferencia absoluta máxima de 2,1948; aunque mantiene 8/8 de coincidencia exacta en las pruebas, requiere validación en el dominio propio antes de producción.
- La longitud de contexto de 512 tokens limita el tamaño del documento procesable por consulta; documentos largos requieren segmentación.
- Licencia MIT: permite uso comercial y modificación, con obligación de conservar el aviso de copyright; el modelo base también es MIT.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin adopción comunitaria verificable ni mantenimiento demostrado.
- La fecha de creación indicada (2026-12-06) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/christianengel/layoutlm-document-qa-ONNX
- Modelo base: https://huggingface.co/impira/layoutlm-document-qa
- ONNX Runtime: https://onnxruntime.ai/
- Documentación de LayoutLM en Transformers: https://huggingface.co/docs/transformers/model_doc/layoutlm
