# encoder-lab/aviation-en-e5-small-onnx-q8

## Resumen

`encoder-lab/aviation-en-e5-small-onnx-q8` es un modelo de embeddings de frases derivado de la familia E5-small de `intfloat`, exportado a formato ONNX y cuantizado a 8 bits. Lo publica el usuario `encoder-lab`, que por el identificador y el sufijo `aviation-en` parece haberlo adaptado o especializado al dominio de la aviación en inglés, aunque la model card no aporta ningún detalle al respecto. El repositorio no tiene descargas ni "likes" y se creó el 1 de enero de 2027.

La relevancia de este tipo de artefacto es práctica: un modelo de embeddings pequeño, en ONNX y cuantizado a Q8, está pensado para búsqueda semántica y recuperación de información en entornos con recursos limitados (CPU, edge, contenedores pequeños) sin necesidad de GPU. Al ser un encoder bidireccional de tipo BERT-small, permite indexar y consultar corpus de forma económica comparado con modelos de embedding grandes o con modelos generativos.

La información pública disponible es mínima: la model card solo contiene la línea de licencia MIT. No se han publicado métricas, composición de datos ni detalles del proceso de cuantización, por lo que buena parte de los campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Transformer (familia E5-small, base BERT-small) y exportación ONNX; detalles exactos no disponibles |
| Parametros totales | no disponible (la referencia E5-small tiene del orden de 118 M, pero no confirmado para este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la referencia E5-small admite 512 tokens, no confirmado aquí) |
| Tipos de cuantizacion | Q8 (int8) en ONNX, según el nombre del repositorio |
| Idiomas soportados | no disponible (el sufijo del nombre sugiere inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado a 8 bits) |

## Arquitectura y entrenamiento

El nombre del repositorio indica que el modelo parte de E5-small, un encoder bidireccional de tipo Transformer entrenado para producir embeddings de frases. La variante publicada está exportada a ONNX y cuantizada a 8 bits, lo que reduce el tamaño en disco y permite inferencia en CPU con operadores optimizados (por ejemplo, mediante ONNX Runtime). No se dispone de información sobre el procedimiento de cuantización (estática o dinámica), la calibración ni la pérdida de precisión asociada.

Tampoco se documenta el entrenamiento: no hay datos sobre el corpus utilizado, si hubo fine-tuning específico sobre textos de aviación en inglés, ni si se aplicaron técnicas de entrenamiento contrastivo con negativos duros. La model card únicamente declara la licencia MIT.

## Capacidades

- Generación de embeddings de frases y documentos cortos (modelo de encoder, no generativo).
- Búsqueda semántica y recuperación de información (retrieval) mediante similitud vectorial.
- Clustering y deduplicación de textos.
- Clasificación de textos mediante clasificadores entrenados sobre embeddings.
- Inferencia en CPU gracias al formato ONNX y a la cuantización Q8.
- Soporte de tool calling: no disponible (no aplica a un encoder).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el nombre sugiere inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica en documentación aeronáutica: indexar manuales, directivas y boletines en inglés y recuperar fragmentos relevantes por similitud vectorial. El modelo es adecuado por su pequeño tamaño y su ejecución en CPU.
- Asistente de consulta sobre regulación aérea en un intranet: ingerir normativa (por ejemplo, documentos de una autoridad de aviación) y responder con los pasajes más cercanos, evitando costes de GPU.
- Deduplicación de informes de mantenimiento: calcular embeddings de registros históricos y agrupar textos casi idénticos para reducir ruido en bases de datos operativas.
- Enrutado de tickets de soporte en una aerolínea: clasificar incidencias por similitud con prototipos etiquetados previamente, sin necesidad de entrenar un modelo grande.
- RAG ligero en entornos embebidos: servir un pipeline de recuperación en un dispositivo con CPU (por ejemplo, un PC de cabina o un contenedor sin GPU) donde un modelo generativo no cabría.
- Filtrado previo en pipelines de datos: usar el modelo como primera etapa de recuperación antes de pasar los candidatos a un reranker o a un LLM mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, un modelo de ~118 M de parámetros en int8 ocuparía del orden de 130-160 MB de memoria, aunque no está confirmado por el autor.
- GPU recomendadas: no disponibles; el artefacto está pensado para CPU con ONNX Runtime.
- Cabida en GPU de consumo: sí, en cualquier GPU con más de ~1 GB de memoria, siempre que se ejecute mediante un runtime ONNX.
- Opciones de despliegue: ONNX Runtime, servicios compatibles con ONNX (por ejemplo, infraestructura de inferencia propia), integraciones con librerías de embeddings que acepten ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `encoder-lab/aviation-en-e5-small-onnx-q8` | no disponible | no disponible | MIT | ONNX Q8 | Pública en Hugging Face, sin descargas |
| `intfloat/multilingual-e5-small` | ~118 M | 512 tokens | MIT | safetensors, ONNX | Ampliamente utilizada |
| `intfloat/e5-small-v2` | ~33 M | 512 tokens | MIT | safetensors | Ampliamente utilizada |
| `BAAI/bge-small-en-v1.5` | ~33 M | 512 tokens | MIT | safetensors | Ampliamente utilizada |

Nota: los datos de los modelos de referencia se incluyen a título orientativo; el autor de este repositorio no ha publicado comparativas ni métricas propias.

## Limitaciones y advertencias

- La model card solo declara la licencia; no hay información sobre datos de entrenamiento ni sesgos conocidos.
- Riesgo de alucinación en el sentido habitual no aplica (es un encoder), pero sí existe riesgo de recuperar pasajes irrelevantes si el dominio no está bien representado.
- No se documenta la cobertura lingüística ni la longitud máxima de secuencia; se recomienda validar con textos propios.
- La cuantización Q8 puede degradar ligeramente la calidad de los embeddings frente a la versión en punto flotante; no hay métricas que cuantifiquen esa pérdida.
- El repositorio no tiene descargas ni "likes" y carece de documentación técnica: conviene tratarlo como un artefacto experimental hasta validarlo.
- Licencia MIT permite uso comercial, pero no se especifican condiciones adicionales del autor ni del modelo base.
- No se indica si el nombre `aviation-en` implica fine-tuning real o solo un cambio de nombre; conviene verificar con una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/encoder-lab/aviation-en-e5-small-onnx-q8
