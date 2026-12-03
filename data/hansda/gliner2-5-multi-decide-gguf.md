# Hansda/GLiNER2.5-multi-Decide-GGUF

## Resumen

GLiNER2.5-multi-Decide-GGUF es la conversión al formato GGUF del modelo fastino/GLiNER2.5-multi-Decide, un modelo de clasificación zero-shot y extracción de información estructurada desarrollado por Fastino. Se trata de un encoder mDeBERTa-v3 de aproximadamente 287 millones de parámetros que puntúa etiquetas proporcionadas por el usuario a partir de estados de marcadores contextuales, e incorpora cabezas de extracción de esquemas (schema extraction heads) para tareas de NER y extracción de registros.

Este repositorio, publicado por el usuario Hansda, no es un modelo nuevo sino una cuantización del original en distintos formatos K-quant (Q2_K, Q3_K, Q4_K, Q6_K, Q8_0) que permiten ejecutar la inferencia en CPU mediante el runtime gliner.cpp. Resulta relevante porque democratiza el despliegue de un modelo de extracción de información multilingüe en entornos sin GPU, con ficheros que van desde los 139 MB hasta los 342 MB.

La conversión aplica la cuantización K-quant únicamente a 73 tensores del encoder elegibles, mientras que las cabezas de esquema, los embeddings de atención relativa y los parámetros de normalización conservan la precisión original, lo que busca preservar la calidad en las tareas de extracción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder mDeBERTa-v3 con cabezas de extracción de esquemas |
| Parámetros totales | 287.355.159 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K, Q4_K, Q6_K, Q8_0 (y conversión F32 de referencia) |
| Idiomas soportados | multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (334 tensores por fichero) |

## Arquitectura y entrenamiento

El modelo base emplea un encoder mDeBERTa-v3, un transformer bidireccional preentrenado de forma multilingüe con atención desenredada (disentangled attention). Sobre este encoder, GLiNER2.5 incorpora cabezas de clasificación y extracción que permiten puntuar etiquetas arbitrarias definidas por el usuario en tiempo de inferencia, así como extraer spans de entidades y registros estructurados según un esquema proporcionado. El modelo no genera texto libre: emite puntuaciones sobre las etiquetas o esquemas que recibe.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión tampoco documenta innovaciones de entrenamiento del modelo original. La aportación técnica de este repositorio es la cuantización selectiva: solo 73 tensores del encoder se cuantizan con un único formato de bloque K-quant, mientras que el resto de tensores mantiene la precisión de origen, y se incluye un parche de carga (gliner-quant-loader.patch) para el runtime gliner.cpp que habilita estos formatos.

## Capacidades

- Clasificación zero-shot de texto con etiquetas definidas por el usuario en tiempo de inferencia.
- Extracción de entidades (entity spans) sobre texto multilingüe.
- Extracción de registros estructurados según esquemas soportados (record extraction).
- Clasificación de intenciones (intent classification), demostrada con etiquetas como refund_request, order_status u other.
- Procesamiento multilingüe, con validación en inglés, español, francés, árabe y chino.
- Ejecución en CPU mediante gliner.cpp sin necesidad de GPU.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso: es un modelo discriminativo de clasificación y extracción.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puntúa etiquetas como "refund_request", "order_status" u "other" sobre el texto del cliente, permitiendo enrutar automáticamente las solicitudes en un sistema de atención al cliente sin entrenamiento adicional.
- Extracción de entidades en documentos multilingües: dado un texto en español, francés o árabe, el modelo localiza spans de personas, organizaciones o fechas definidos como etiquetas, útil para pipelines de digitalización documental.
- Enriquecimiento de metadatos en bases de datos: la extracción de registros según esquema permite poblar campos estructurados a partir de texto no estructurado en procesos ETL.
- Moderación y triaje de contenido: la clasificación zero-shot con etiquetas personalizadas permite categorizar mensajes entrantes en un servicio de mensajería sin reentrenar el modelo.
- Procesamiento en el borde o en servidores sin GPU: al ejecutarse con gliner.cpp en CPU y ocupar entre 139 MB y 342 MB según cuantización, es viable en contenedores ligeros o dispositivos con recursos limitados.
- Análisis de encuestas y formularios abiertos: clasificación de respuestas de texto libre en categorías predefinidas para su agregación estadística.
- Despliegue en pipelines de CI/CD para validación semántica: clasificación de mensajes de commit o descripciones de pull requests con etiquetas de proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card incluye únicamente una validación de humo (smoke test) sobre cinco peticiones de reembolso en inglés, español, francés, árabe y chino, comparando la etiqueta de mayor puntuación con la referencia de Transformers/PyTorch:

| Variante | Acuerdo en etiqueta superior |
|---|---|
| Q4_K | 5/5 |
| Q6_K | 5/5 |
| Q3_K | 5/5 |
| Q2_K | 4/5 |
| Q8_0 | 5/5 |

Se trata de una cobertura de prueba mínima, no de una evaluación sistemática.

## Requisitos de hardware

- VRAM: no aplica para la inferencia con gliner.cpp, que está diseñada para CPU. El fichero mayor (Q8_0) ocupa 342.564.320 bytes (unos 327 MB).
- GPU recomendadas: no se especifican; al ser un modelo de 287 millones de parámetros, cabría en cualquier GPU de consumo, pero el runtime documentado es CPU.
- Cabe en GPU de consumo: sí, por tamaño (menos de 400 MB de pesos), aunque la ruta de despliegue validada es CPU.
- Opciones de despliegue: gliner.cpp en la revisión 26fa8e2a71fd41290a1019d5d721c5aa058f5576 con el parche gliner-quant-loader.patch aplicado, compilado con CMake. El comando de ejemplo es gliner-classify con los parámetros --model, --task, --labels y --text.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNER2.5-multi-Decide-GGUF (este) | 287 M | no disponible | Clasificación zero-shot y extracción | Apache-2.0 | GGUF en HF |
| fastino/GLiNER2.5-multi-Decide | 287 M | no disponible | Clasificación zero-shot y extracción | Apache-2.0 | Pesos originales en HF |
| Otros modelos GLiNER de la familia | no disponible | no disponible | Extracción de entidades zero-shot | no disponible | no disponible |

La comparación con alternativas de la misma categoría (por ejemplo, otros modelos GLiNER o clasificadores zero-shot basados en encoders) no está documentada en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite tool calling; solo puntúa etiquetas y extrae spans o registros.
- La validación publicada es un smoke test de cinco ejemplos por variante; no hay evidencia de rendimiento sistemático ni de robustez en dominios diversos.
- Q2_K mostró un fallo de acuerdo (4/5) en la prueba de humo, por lo que se recomienda Q4_K o Q8_0 para producción.
- Los ficheros Q3_K_S y Q4_K_S del sidebar usan nombres de compatibilidad para las builds Q3_K y Q4_K; conviene verificar el SHA-256 antes de desplegar.
- Requiere un runtime específico (gliner.cpp en una revisión concreta más un parche), lo que limita la portabilidad frente a runtimes estándar como llama.cpp u Ollama.
- Los idiomas soportados no están enumerados en la información disponible; la validación cubre solo cinco idiomas.
- Riesgo de sesgo y alucinación: no documentado en la información disponible; al ser un clasificador, el riesgo se manifiesta como etiquetas incorrectas o spans espurios.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse también la licencia del runtime gliner.cpp incluida en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hansda/GLiNER2.5-multi-Decide-GGUF
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-multi-Decide/tree/36e46e4c94b7307e8bd59b23b6dfa36519a23269
- Descarga Q3_K: https://huggingface.co/Hansda/GLiNER2.5-multi-Decide-GGUF/resolve/main/GLiNER2.5-multi-Decide-Q3_K.gguf?download=true
- Descarga Q4_K: https://huggingface.co/Hansda/GLiNER2.5-multi-Decide-GGUF/resolve/main/GLiNER2.5-multi-Decide-Q4_K.gguf?download=true
- Runtime gliner.cpp (revisión probada): https://github.com/sandrohanea/gliner.cpp/tree/26fa8e2a71fd41290a1019d5d721c5aa058f5576
- Uso de extracción de entidades en gliner.cpp: https://github.com/sandrohanea/gliner.cpp/tree/26fa8e2a71fd41290a1019d5d721c5aa058f5576#extract-entity-spans
