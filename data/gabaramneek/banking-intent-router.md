# gabaramneek/banking-intent-router

## Resumen

banking-intent-router es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased sobre un conjunto de datos no especificado, presumiblemente orientado a la clasificación de intenciones en el dominio bancario. Lo publica el usuario gabaramneek en Hugging Face bajo licencia Apache 2.0. El modelo resuelve la tarea de asignar una etiqueta de intención a una consulta de texto, lo que lo hace adecuado como componente de enrutamiento en sistemas conversacionales de banca.

Se trata de un transformer encoder de tipo DistilBERT, una versión destilada de BERT-base que reduce el número de capas a 6 y conserva el vocabulario y la arquitectura de atención original. Con 67.012.685 parámetros y un tamaño de repositorio de 0,8 GB en formato safetensors, es un modelo ligero pensado para inferencia de baja latencia y despliegue en CPU o GPU de gama baja.

La relevancia de esta ficha es limitada: la model card está generada automáticamente y no documenta el dataset, las etiquetas, los idiomas ni los casos de uso previstos. Los únicos datos objetivos disponibles son la accuracy de validación (0,7562) y la pérdida de validación (1,5736) tras 3 épocas, además de los hiperparámetros de entrenamiento. Cualquier evaluación adicional debe realizarse por cuenta del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parámetros totales | 67.012.685 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base soporta hasta 512 tokens de entrada) |
| Tipos de cuantización | no disponible (compatible con cuantización dinámica de PyTorch y con text-embeddings-inference) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el dataset de fine-tuning no se documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta de 768, destilado por Knowledge Distillation a partir de BERT-base. Sobre esa base se añade una cabeza de clasificación de secuencias para text-classification. El fine-tuning se realizó con el Trainer de Hugging Face durante 3 épocas, con learning rate 2e-5, batch size de 32 en entrenamiento y evaluación, semilla 42, optimizador AdamW torch fused con betas (0,9; 0,999) y epsilon 1e-8, y scheduler lineal. El número total de pasos registrado es 939 (313 por época), lo que implica un conjunto de entrenamiento de aproximadamente 10.016 ejemplos si el batch size efectivo fue de 32 sin acumulación.

No se documenta la composición del dataset, el número de etiquetas, el idioma de los datos ni si hubo aumento de datos o validación cruzada. Tampoco se indica si se aplicó alguna técnica de regularización adicional más allá del weight decay implícito del optimizador. La evolución de la pérdida de validación (2,7398 en época 1, 1,8271 en época 2, 1,5736 en época 3) sugiere que el modelo aún estaba mejorando al final del entrenamiento, pero sin datos posteriores no puede confirmarse convergencia ni sobreajuste.

## Capacidades

- Clasificación de texto: asigna una etiqueta de intención a una secuencia de entrada, presumiblemente en el dominio bancario según el nombre del modelo.
- Inferencia de baja latencia: al ser un encoder de 6 capas y 67 M de parámetros, es adecuado para entornos con requisitos estrictos de tiempo de respuesta.
- Compatibilidad con text-embeddings-inference y endpoints_compatible, según los tags del repositorio.
- No soporta tool calling ni function calling: es un modelo de clasificación, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el modelo base es uncased en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en un chatbot bancario: el modelo clasifica la intención del usuario (por ejemplo, consulta de saldo, bloqueo de tarjeta, reclamación) y deriva la conversación al flujo o agente correspondiente. Su tamaño reducido permite ejecutarlo en cada turno sin penalizar la latencia.
- Triaje de tickets de soporte: integrado en un pipeline de atención al cliente, asigna una categoría a cada mensaje entrante para priorizar y enrutar al equipo adecuado.
- Preclasificación en sistemas de gestión documental: etiqueta correos o formularios bancarios antes de pasarlos a modelos más grandes o a revisión humana.
- Filtrado y moderación de consultas: detecta intenciones sensibles o fuera de alcance antes de que lleguen a un modelo generativo, reduciendo costes y riesgos.
- Clasificación por lotes en procesos batch: al ser ligero, puede procesar grandes volúmenes de texto en CPU en pipelines de analítica de conversaciones.
- Componente de un sistema híbrido: actúa como primer clasificador y solo las consultas de baja confianza se derivan a un modelo mayor, optimizando el coste computacional.
- Despliegue en entornos con recursos limitados: cabe en CPU y en GPUs de gama baja, lo que permite ejecutarlo en el borde o en contenedores pequeños.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados. Los únicos datos declarados por el autor son los de validación durante el entrenamiento:

| Métrica | Valor |
|---|---|
| Loss (validación, época 3) | 1,5736 |
| Accuracy (validación, época 3) | 0,7562 |
| Loss (validación, época 2) | 1,8271 |
| Accuracy (validación, época 2) | 0,7266 |
| Loss (validación, época 1) | 2,7398 |
| Accuracy (validación, época 1) | 0,5828 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. La accuracy de 0,7562 corresponde al conjunto de validación del propio autor y no es directamente comparable con resultados de terceros sin conocer la distribución de etiquetas ni el dataset.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (67 M parámetros × 4 bytes), más activaciones y overhead del runtime.
- VRAM estimada en fp16: aproximadamente 135 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y también en CPU.
- GPUs recomendadas: no requiere GPU dedicada; para alto throughput se puede usar T4, L4, A10 o A100, pero el modelo no las aprovecha de forma significativa.
- Opciones de despliegue: transformers con pipeline de text-classification, text-embeddings-inference (según tags), ONNX Runtime, y cuantización dinámica de PyTorch para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en CPU moderna para secuencias cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banking-intent-router | 67 M | hasta 512 tokens (base) | Clasificación de intenciones | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | hasta 512 tokens | Modelo base, sin fine-tuning | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | hasta 512 tokens | Modelo base, sin fine-tuning | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | hasta 512 tokens | Modelo base, sin fine-tuning | MIT | Hugging Face |

No se dispone de resultados de benchmarks comparables para banking-intent-router frente a alternativas específicas de clasificación de intenciones bancarias, por lo que la comparativa se limita a parámetros, contexto y licencia. No hay datos de rendimiento que permitan afirmar superioridad o inferioridad frente a otros clasificadores del mismo dominio.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset, las etiquetas ni el proceso de anotación, lo que impide evaluar la calidad y representatividad de los datos de entrenamiento.
- La accuracy de validación (0,7562) es moderada y corresponde a un único split; no hay validación cruzada ni métricas por clase, por lo que el rendimiento en clases minoritarias es desconocido.
- Riesgo de sesgos: al no documentarse la procedencia de los datos, no puede descartarse sesgo demográfico, geográfico o lingüístico en las etiquetas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea con alta confianza en entradas fuera de distribución.
- Idiomas: el modelo base es uncased en inglés; el soporte de otros idiomas no está documentado y probablemente sea limitado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- No hay información sobre el número de etiquetas ni sobre el esquema de intenciones, lo que dificulta su reutilización directa sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Para producción se recomienda evaluar el modelo sobre un conjunto propio etiquetado y considerar un reentrenamiento con datos del dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/gabaramneek/banking-intent-router
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
