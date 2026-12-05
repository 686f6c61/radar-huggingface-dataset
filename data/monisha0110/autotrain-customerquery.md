# Monisha0110/autotrain-customerquery

## Resumen

Monisha0110/autotrain-customerquery es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de google-bert/bert-base-uncased con la plataforma AutoTrain de Hugging Face. El autor lo ha entrenado para una tarea de clasificación de consultas de clientes ("customer query"), presumiblemente para enrutar o etiquetar mensajes de atención al cliente. Se publica como un artefacto experimental de AutoTrain, sin model card descriptiva más allá de las métricas de validación.

Arquitectura: BERT base (transformer encoder bidireccional) con una cabeza de clasificación de secuencias. Cuenta con 109.486.854 parámetros totales, coherentes con bert-base-uncased más la capa de clasificación. El repositorio ocupa 1,3 GB, lo que incluye pesos en safetensors y posibles checkpoints intermedios.

Su relevancia es limitada: las métricas de validación publicadas son muy bajas (accuracy 0,333; f1_macro 0,083), lo que sugiere un entrenamiento con muy pocos datos o mal configurado. No debe considerarse un modelo listo para producción, sino un ejemplo de pipeline AutoTrain o un punto de partida para reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (BERT base) con cabeza de clasificación |
| Parametros totales | 109.486.854 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización a int8/fp16 vía herramientas estándar) |
| Idiomas soportados | no disponible (el modelo base es principalmente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google-bert/bert-base-uncased, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado con objetivos de masked language modeling y next sentence prediction sobre corpus en inglés. Sobre esa base se añade una cabeza de clasificación de secuencias y se ajusta mediante AutoTrain para la tarea de clasificación de consultas de clientes.

No se dispone de información sobre el dataset de ajuste fino, el número de ejemplos, la composición de las clases ni la configuración de entrenamiento (épocas, learning rate, batch size). Tampoco se documenta el uso de técnicas de regularización o balanceo de clases. Las métricas de validación publicadas (loss 1,665; accuracy 0,333; f1_macro 0,083) indican un ajuste deficiente, probablemente por un conjunto de datos muy reducido o desbalanceado.

## Capacidades

- Clasificación de texto de secuencias cortas (hasta 512 tokens) en categorías predefinidas por el autor.
- Etiquetado de consultas de clientes, presumiblemente para enrutamiento o triaje.
- Compatible con el pipeline `text-classification` de transformers.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (tags `text-embeddings-inference`, `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo "thinking".
- Capacidades multilingües no documentadas; el modelo base está entrenado principalmente en inglés.

## Casos de uso

- Prototipado de clasificación de consultas de atención al cliente: sirve como plantilla para reentrenar con un dataset propio etiquetado, dado que las métricas actuales no permiten uso directo.
- Enrutamiento de tickets en un helpdesk: una vez reentrenado con datos reales, podría clasificar mensajes entrantes por categoría (facturación, soporte técnico, reclamaciones) y derivarlos al equipo adecuado.
- Etiquetado automático de correos o formularios web: clasificación de texto corto en inglés con latencia baja en CPU.
- Filtrado de spam o consultas no válidas: clasificación binaria o multiclase de mensajes entrantes.
- Análisis de sentimiento o temática en encuestas: ajuste fino adicional sobre el mismo backbone para tareas afines.
- Base para experimentos de AutoTrain: ejemplo reproducible de pipeline de clasificación con BERT base para formación o comparación de configuraciones.
- Extracción de embeddings de frases: aunque no es un modelo de embeddings dedicado, la salida del encoder puede usarse para similitud semántica tras un ajuste adecuado.

## Benchmarks y rendimiento

Métricas de validación publicadas en la model card (conjunto de validación no documentado):

| Metrica | Valor |
|---|---|
| Loss | 1,6648 |
| Accuracy | 0,3333 |
| F1 macro | 0,0833 |
| F1 micro | 0,3333 |
| F1 weighted | 0,1667 |
| Precision macro | 0,0556 |
| Precision micro | 0,3333 |
| Precision weighted | 0,1111 |
| Recall macro | 0,1667 |
| Recall micro | 0,3333 |
| Recall weighted | 0,3333 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Las métricas anteriores corresponden únicamente al conjunto de validación interno del autor y no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (109 M parámetros × 4 bytes), unos 0,2 GB en fp16 y menos de 0,15 GB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, T4, A10, A100 o H100 son más que suficientes. También funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU y Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference (TEI), Hugging Face Inference Endpoints, ONNX Runtime, TorchScript. No es compatible con vLLM ni llama.cpp (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU se esperan decenas de milisegundos por secuencia corta, y en GPU miles de secuencias por segundo con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monisha0110/autotrain-customerquery | 109,5 M | 512 | Clasificación de texto | no disponible | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 | Masked LM / base para fine-tuning | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 | Masked LM / base para fine-tuning | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | Masked LM / base para fine-tuning | MIT | Hugging Face |

Frente a los modelos base, este artefacto no aporta ventajas documentadas: las métricas de validación son inferiores a las esperables de un ajuste fino correcto, y carece de model card, licencia e idiomas declarados. Para producción conviene partir de bert-base-uncased, distilbert-base-uncased o roberta-base y reentrenar con un dataset propio bien etiquetado.

## Limitaciones y advertencias

- Métricas de validación muy bajas (accuracy 0,333; f1_macro 0,083): el modelo no es fiable para clasificación real sin reentrenamiento.
- Sin model card descriptiva: se desconoce el dataset, las clases, el número de ejemplos y la configuración de entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base es Apache 2.0, pero el ajuste fino no especifica términos.
- Idiomas no declarados: el modelo base está entrenado principalmente en inglés; el rendimiento en castellano no está garantizado.
- Contexto limitado a 512 tokens: no apto para documentos largos sin truncado o segmentación.
- Riesgo de sesgos heredados del corpus de preentrenamiento de bert-base-uncased (sesgos de género, raza, etc.).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza.
- No apto para producción sin una evaluación exhaustiva con datos propios y un ajuste fino adicional.
- Repositorio de 1,3 GB para un modelo de 109 M parámetros: probablemente incluye checkpoints intermedios o logs de TensorBoard, lo que aumenta el tamaño de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Monisha0110/autotrain-customerquery
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Documentación de AutoTrain: https://huggingface.co/docs/autotrain
- Documentación de transformers (text-classification): https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
