# DanKau/g2.5-multi-v1-onnx

## Resumen

DanKau/g2.5-multi-v1-onnx es una exportación a ONNX Runtime del modelo fastino/gliner2.5-multi-v1, un extractor de entidades (NER) de tipo zero-shot basado en una arquitectura de *boundary* (BoundaryExtractor) en lugar del clásico grid de spans. El modelo original lo desarrolla Fastino; esta versión lo redistribuye DanKau en formato ONNX con licencia Apache 2.0 heredada, lo que permite ejecutar la inferencia sin dependencia de PyTorch.

La relevancia de esta exportación es práctica: elimina la necesidad de cargar el stack de PyTorch en producción, reduce el peso del despliegue y ofrece una variante optimizada para GPU (`encoder_cuda.onnx`) con una mejora de velocidad de aproximadamente 1,3x respecto al encoder estándar. El repositorio ocupa 2,2 GB e incluye el encoder mDeBERTa-v3-base, la cabeza de frontera completa y la cabeza de clasificación.

El modelo resuelve el problema de la extracción de información estructurada zero-shot: dado un texto y un conjunto de etiquetas definidas en tiempo de inferencia, devuelve los spans de entidad correspondientes. Al estar basado en mDeBERTa-v3-base, hereda capacidades multilingües del encoder subyacente, aunque la model card no detalla la lista concreta de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder mDeBERTa-v3-base con cabeza de extracción por fronteras (BoundaryExtractor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el encoder base mDeBERTa-v3 es multilingüe, pero la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder_cuda.onnx`, `boundary.onnx`, `classifier.onnx`) más tokenizer en JSON |

## Arquitectura y entrenamiento

La arquitectura combina un encoder mDeBERTa-v3-base que procesa conjuntamente el prompt de esquema y el texto de entrada, con una cabeza de extracción por fronteras. A diferencia de los modelos GLiNER clásicos, que puntúan un grid de spans de anchura fija, esta variante predice directamente dónde empiezan y terminan las entidades, lo que elimina la necesidad de un `span_rep.onnx` y de un `count_embed.onnx`. La cabeza de frontera integra el encoder de fronteras, la cabeza de consulta (*query head*), el pool de candidatos y el scorer de pares; la cabeza de clasificación mantiene el contrato de GLiNER2: `Linear(768→1536) → ReLU → Linear(1536→1)`.

El prompt de inferencia es idéntico al de GLiNER2: `( [P] entities ( [E] label … ) ) [SEP_TEXT] <texto en minúsculas>`. Los estados de consulta se obtienen en las posiciones `[E]` y los estados de token en el primer sub-token de cada palabra (`token_pooling: "first"`). La cabeza de frontera devuelve `pair_logits` de forma `[1, n_labels, 192]`, `candidate_indices` de forma `[1, n_labels, 192, 2]` con índice final exclusivo, `candidate_valid` y `null_logits`. No se documentan en la información disponible los detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La exportación sí documenta dos adaptaciones técnicas: la sustitución de `torch.sort(..., stable=True)` por una clave que incorpora la posición, y la sustitución de `torch.eye` booleano por una comparación con `arange` para evitar kernels no soportados en ONNX Runtime. La verificación frente a PyTorch nativo reporta diferencias máximas de puntuación de 2,1e-05 y conjuntos de candidatos idénticos.

## Capacidades

- Extracción de entidades zero-shot: permite definir las etiquetas en tiempo de inferencia mediante el prompt de esquema, sin reentrenamiento.
- Token classification / information extraction: salida de spans con fronteras a nivel de palabra.
- Multilingüe por herencia del encoder mDeBERTa-v3-base, aunque sin lista explícita de idiomas en la model card.
- Manejo de solapamientos: el pool de candidatos incluye spans solapados de la misma etiqueta y se resuelve por puntuación y supresión de solapamientos.
- Inferencia sin PyTorch: ejecutable únicamente con ONNX Runtime.
- Variante optimizada para GPU con reescritura de las operaciones de posición relativa de DeBERTa.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Extracción de entidades en pipelines de datos no estructurados: procesar documentos, correos o informes y extraer campos como personas, organizaciones, fechas o importes definiendo las etiquetas en el prompt, sin entrenar un modelo específico.
- Procesamiento por lotes en servidores sin GPU ni PyTorch: al ser una exportación ONNX, se puede desplegar en entornos ligeros con ONNX Runtime, reduciendo dependencias y tiempo de arranque.
- Enriquecimiento de bases de datos y motores de búsqueda: extraer entidades de registros para poblar índices o metadatos de forma automática.
- Anonimización y cumplimiento normativo: detectar nombres, direcciones u otros identificadores personales en textos para su redacción previa antes de almacenarlos.
- Extracción de información en dominios especializados: definir esquemas de etiquetas propios (por ejemplo, términos legales o financieros) y aplicarlos sobre corpus nuevos sin reentrenamiento.
- Despliegue en GPU con latencia reducida: usar `encoder_cuda.onnx` en entornos con GPU para acelerar aproximadamente 1,3x el encoder respecto a la variante estándar.
- Integración en aplicaciones de escritorio o edge: el formato ONNX permite empaquetar el modelo en aplicaciones sin el peso del stack de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,2 GB, por lo que la inferencia en FP32 requiere del orden de varios GB de memoria, dependiendo del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: no se especifican; la variante `encoder_cuda.onnx` está pensada para ejecución en GPU, mientras que `encoder.onnx` es preferible en CPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible, aunque el tamaño del encoder (mDeBERTa-v3-base) sugiere que podría caber en GPUs de consumo con memoria suficiente.
- Opciones de despliegue: ONNX Runtime (CPU y GPU); el script `verify_gliner25_export.py` del tooling de exportación sirve como referencia ejecutable.
- Latencia y throughput: no disponibles; solo se documenta una mejora de aproximadamente 1,3x en GPU para `encoder_cuda.onnx` frente a `encoder.onnx`, y que esta variante es más lenta en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DanKau/g2.5-multi-v1-onnx | mDeBERTa-v3-base + boundary head | no disponible | Apache 2.0 | ONNX | Exportación sin PyTorch; variante GPU optimizada |
| fastino/gliner2.5-multi-v1 | mDeBERTa-v3-base + boundary head | no disponible | Apache 2.0 | PyTorch (safetensors) | Modelo base del que deriva esta exportación |
| GLiNER2 (exportaciones estándar) | mDeBERTa-v3-base + span grid | no disponible | Apache 2.0 | ONNX | Arquitectura de grid de spans; incluye `span_rep.onnx` y `count_embed.onnx` |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo ni del dataset de entrenamiento.
- Riesgo de alucinación de entidades: como extractor zero-shot, puede producir spans con puntuaciones altas para etiquetas mal definidas o ambiguas; se recomienda calibrar el umbral (`sigmoid(pair_logit) >= threshold`).
- El texto debe pasarse en minúsculas según el prompt documentado; un preprocesado incorrecto puede degradar la extracción.
- La lista de idiomas soportados no está documentada; el rendimiento multilingüe se infiere del encoder base, no de una evaluación publicada.
- La longitud máxima de contexto no está especificada en la información disponible.
- El pool de candidatos contiene spans solapados de la misma etiqueta de forma intencionada; es responsabilidad del integrador aplicar la supresión de solapamientos por etiqueta para replicar el comportamiento de referencia.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero requiere atribución a Fastino como autor original del modelo.
- Esta exportación redistribuye los mismos pesos en otra serialización; no aporta mejoras de precisión respecto al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanKau/g2.5-multi-v1-onnx
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Organización Fastino: https://huggingface.co/fastino
