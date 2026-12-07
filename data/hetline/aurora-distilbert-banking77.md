# hetline/aurora-distilbert-banking77

## Resumen

aurora-distilbert-banking77 es un modelo de clasificación de texto publicado en Hugging Face por el usuario hetline, derivado de la arquitectura DistilBERT y presumiblemente ajustado sobre el conjunto de datos Banking77, un corpus de referencia para la clasificación de intenciones en el dominio bancario. El modelo cuenta con 67.012.685 parámetros totales almacenados en formato safetensors y un repositorio de aproximadamente 0,3 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y GPU de consumo.

La relevancia de este tipo de modelo radica en su utilidad como componente de clasificación de intenciones dentro de asistentes conversacionales y sistemas de enrutamiento de consultas en el sector financiero. DistilBERT, presentado en el paper arXiv:1910.09700, es una versión destilada de BERT que reduce el número de capas y parámetros manteniendo una fracción elevada del rendimiento del modelo original, lo que abarata el despliegue en producción.

No obstante, la información pública disponible es muy limitada: la model card es la plantilla automática de Hugging Face sin rellenar, no se declara licencia, idiomas soportados, datos de entrenamiento ni resultados de evaluación. Cualquier evaluación rigurosa del modelo requiere inspección directa de los pesos y validación empírica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (destilación de BERT, 6 capas según la arquitectura de referencia; confirmación no disponible en la model card) |
| Parametros totales | 67.012.685 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la arquitectura DistilBERT de referencia admite 512 tokens, sin confirmación en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio es DistilBERT, un transformer encoder de tipo BERT destilado mediante knowledge distillation, descrito en el paper arXiv:1910.09700. DistilBERT reduce el número de capas respecto a BERT-base y elimina la tarea de predicción de la siguiente frase durante el preentrenamiento, lo que se traduce en un modelo más pequeño y rápido con una pérdida moderada de rendimiento en tareas downstream. El recuento de 67.012.685 parámetros es coherente con una cabeza de clasificación sobre un encoder de este tipo, aunque la model card no detalla la dimensión oculta ni el número exacto de capas.

No se dispone de información sobre el procedimiento de ajuste fino: la model card no especifica el dataset exacto empleado, el número de épocas, la tasa de aprendizaje, la composición del corpus ni si se aplicaron técnicas de aumento de datos o balanceo de clases. El nombre del repositorio sugiere un ajuste sobre Banking77, un conjunto de 13.083 consultas de clientes bancarios etiquetadas con 77 intenciones, pero esta correspondencia no está confirmada documentalmente. Tampoco se documenta ningún proceso de RLHF, DPO ni innovación técnica adicional.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, orientado a asignar una etiqueta o conjunto de etiquetas a una secuencia de entrada.
- Clasificación de intenciones en dominio bancario: por el nombre del repositorio, se espera que distinga entre las 77 intenciones de Banking77, aunque no hay confirmación en la model card.
- Extracción de embeddings de texto: la etiqueta text-embeddings-inference sugiere compatibilidad con despliegues de inferencia de embeddings, si bien la cabeza de clasificación condiciona el uso directo.
- Integración con transformers: el modelo es cargable mediante la librería transformers y compatible con endpoints de Hugging Face.
- Compatibilidad con text-embeddings-inference: permite su despliegue en infraestructuras de inferencia optimizadas para embeddings.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.

## Casos de uso

- Enrutamiento de consultas en atención al cliente bancaria: el modelo puede clasificar cada mensaje entrante en una de las intenciones predefinidas y dirigirlo al departamento o flujo automatizado correspondiente, aprovechando su tamaño reducido para responder con baja latencia.
- Etiquetado automático de tickets de soporte: integrado en un pipeline de preprocesado, permite categorizar grandes volúmenes de tickets históricos para análisis de tendencias y priorización, sin coste elevado de cómputo.
- Clasificación de intenciones en chatbots conversacionales: como componente de un sistema de diálogo, identifica la intención del usuario antes de invocar la lógica de negocio o una respuesta predefinida.
- Filtrado y moderación de consultas: puede emplearse para detectar categorías de consulta no admitidas o fuera de alcance y derivarlas a revisión humana.
- Análisis de voz del cliente: clasificando encuestas y reseñas en categorías temáticas para agregar métricas de satisfacción por tipo de incidencia.
- Prototipado rápido y experimentación: al ocupar 0,3 GB y requerir recursos modestos, es adecuado para pruebas de concepto en entornos con GPU de consumo o incluso CPU.
- Servicio de embeddings para búsqueda semántica: si se utiliza la salida del encoder sin la cabeza de clasificación, puede alimentar índices vectoriales para recuperación de documentación bancaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de exactitud, F1, precisión ni recall sobre Banking77 ni sobre ningún otro conjunto de evaluación, y no se dispone de comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67 millones de parámetros, aproximadamente 268 MB de pesos), y en torno a 70 MB en cuantización de 8 bits; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutar el modelo con holgura, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repositorio).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hetline/aurora-distilbert-banking77 | 67.012.685 | no disponible | Clasificación de texto | no disponible | Hugging Face |
| distilbert-base-uncased | 66.955.010 | 512 tokens | Clasificación / embeddings | Apache 2.0 | Hugging Face |
| bert-base-uncased | 109.482.240 | 512 tokens | Clasificación / embeddings | Apache 2.0 | Hugging Face |
| Modelos ajustados a Banking77 en el Hub | variable | 512 tokens | Clasificación de intenciones | variable | Hugging Face |

La comparación con distilbert-base-uncased es la más directa por arquitectura y tamaño; la diferencia de parámetros (aproximadamente 57.000) corresponde a la cabeza de clasificación añadida. Frente a bert-base-uncased, el modelo es un 39 % más pequeño. No se dispone de datos de rendimiento para comparar la calidad de la clasificación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no declararse el corpus de entrenamiento, no es posible evaluar sesgos de género, origen o dominio.
- Riesgo de alucinación: bajo en sentido estricto, ya que es un modelo de clasificación y no generativo; sin embargo, puede asignar etiquetas incorrectas con alta confianza en entradas ambiguas o fuera de distribución.
- Limitaciones de contexto e idioma: no se declara la longitud máxima de entrada ni los idiomas soportados; si el ajuste se realizó sobre Banking77, el dominio estaría restringido a consultas bancarias en inglés.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido; se recomienda contactar con el autor antes de un despliegue en producción.
- Falta de documentación: la model card es la plantilla automática sin rellenar, sin información sobre datos, hiperparámetros ni evaluación, lo que dificulta la reproducibilidad.
- Ausencia de validación externa: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso o validación por parte de la comunidad.
- Fecha de creación futura: el repositorio figura creado el 2026-12-06, lo que puede indicar un error de metadatos o una publicación programada; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hetline/aurora-distilbert-banking77
- Paper de DistilBERT: https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
