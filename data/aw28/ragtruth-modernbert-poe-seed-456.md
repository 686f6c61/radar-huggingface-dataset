# aw28/ragtruth-modernbert-poe-seed-456

## Resumen

`aw28/ragtruth-modernbert-poe-seed-456` es un modelo de clasificación de tokens (token-classification) basado en la arquitectura ModernBERT, publicado en Hugging Face por el usuario `aw28`. El identificador sugiere que se trata de un ajuste fino orientado a la detección de alucinaciones o fidelidad en contextos de generación aumentada por recuperación (RAG), probablemente entrenado sobre el conjunto de datos RAGTruth, con una variante de prompt/seed concreta (seed 456). No obstante, la model card no aporta confirmación explícita de esta hipótesis.

El modelo cuenta con 149.606.402 parámetros en pesos completos y un tamaño de repositorio de 0,6 GB, lo que es coherente con un encoder ModernBERT de tamaño base (~149M parámetros). Está etiquetado con `transformers`, `safetensors`, `modernbert`, `token-classification` y `endpoints_compatible`, lo que indica que puede desplegarse directamente mediante la librería Transformers y potencialmente en Inference Endpoints.

La relevancia de este modelo es limitada y experimental: se trata de un checkpoint de investigación con 0 descargas y 0 likes, sin licencia declarada ni documentación técnica. Resulta útil como referencia para quienes trabajan en evaluación de fidelidad de respuestas RAG, pero no debe considerarse un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, un encoder transformer de la familia BERT con mejoras como RoPE (rotary positional embeddings), atención con ventana deslizante combinada con atención global, y capas de normalización más eficientes. El número de parámetros (149,6M) encaja con la variante base de ModernBERT. La tarea declarada es `token-classification`, es decir, etiquetado a nivel de token, típico de tareas como NER, detección de spans o clasificación de fragmentos de texto.

No se dispone de información sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder de clasificación). El nombre del checkpoint (`ragtruth-modernbert-poe-seed-456`) sugiere un ajuste fino sobre RAGTruth con alguna variante de prompting o ensemble (PoE, posiblemente "product of experts") y una semilla concreta, pero no hay documentación que lo confirme. Tampoco se detallan hiperparámetros, régimen de precisión ni infraestructura de entrenamiento.

## Capacidades

- Clasificación de tokens a nivel de secuencia, adecuada para tareas de etiquetado tipo NER o detección de spans.
- Presumible detección de fragmentos no fieles o alucinaciones en respuestas generadas en contextos RAG (no confirmado en la model card).
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se declara modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Evaluación de fidelidad en pipelines RAG: el modelo puede etiquetar tokens o spans de una respuesta generada para señalar fragmentos que no están respaldados por el contexto recuperado, integrándose como paso de post-procesado en un sistema de control de calidad.
- Detección de alucinaciones en resúmenes automáticos: aplicar el clasificador sobre resúmenes generados para marcar oraciones o fragmentos sospechosos antes de publicarlos.
- Anotación asistida de datasets: usar el modelo para pre-etiquetar corpus de entrenamiento en tareas de verificación de hechos o atribución de fuentes, reduciendo el coste de anotación manual.
- Filtrado de respuestas en asistentes conversacionales: como componente de un clasificador en cascada que descarte respuestas con baja fidelidad antes de mostrarlas al usuario.
- Investigación en atribución de citas: identificar qué tokens de una respuesta están respaldados por pasajes concretos del contexto, útil en estudios sobre atribución y verificabilidad.
- Benchmarking interno de modelos generativos: emplear el clasificador como métrica auxiliar para comparar la tasa de alucinación de distintos LLM en un mismo conjunto de prompts RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (149,6M parámetros × 4 bytes) y en torno a 0,3 GB en fp16/bf16. Con cuantización a 8 bits bajaría a ~0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: Transformers (pipeline `token-classification`), y potencialmente ONNX Runtime o cuantización dinámica mediante `bitsandbytes` o `optimum`. No se declara compatibilidad con vLLM, llama.cpp ni Ollama (no son adecuados para un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de 149M en GPU consumer se espera latencia de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aw28/ragtruth-modernbert-poe-seed-456 | 149,6M | no disponible | token-classification | no disponible | Hugging Face (0 descargas) |
| answerdotai/ModernBERT-base | ~149M | 8192 tokens | encoder base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110M | 512 tokens | encoder base (MLM) | Apache 2.0 | Hugging Face |
| roberta-base | ~125M | 512 tokens | encoder base (MLM) | MIT | Hugging Face |

La comparativa se basa en el tamaño y la arquitectura declarada; no hay datos de rendimiento del checkpoint `aw28/ragtruth-modernbert-poe-seed-456` que permitan comparar métricas de tarea con los modelos de referencia.

## Limitaciones y advertencias

- La model card está generada automáticamente y no contiene información sustantiva: no hay descripción de uso previsto, sesgos, datos de entrenamiento ni evaluación.
- No se declara licencia, lo que impide determinar si su uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- Al ser un checkpoint de investigación con 0 descargas y 0 likes, no ha sido validado por la comunidad y su calidad es incierta.
- El nombre sugiere un ajuste específico sobre RAGTruth con una semilla concreta; el rendimiento puede variar sustancialmente respecto a otras semillas o configuraciones, y no hay evidencia de robustez fuera de ese dominio.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento o conversación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la clasificación de spans, sin métricas publicadas que lo cuantifiquen.
- La longitud de contexto efectiva no está documentada; aunque ModernBERT soporta hasta 8192 tokens en su versión base, no se confirma que este ajuste preserve esa ventana.

## Enlaces

- Hugging Face: https://huggingface.co/aw28/ragtruth-modernbert-poe-seed-456
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Documentación de ModernBERT (referencia de arquitectura, no vinculada oficialmente al checkpoint): https://huggingface.co/docs/transformers/model_doc/modernbert
