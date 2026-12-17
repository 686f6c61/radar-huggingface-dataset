# hf-intelligence-index/ticket-pii-tagger

## Resumen

`ticket-pii-tagger` es un modelo de etiquetado de tokens (token classification) basado en una arquitectura BERT pequeña, concretamente un fine-tuning de `nreimers/MiniLM-L6-H384-uncased`. Lo desarrolla el usuario `hf-intelligence-index` y está diseñado para detectar y etiquetar datos personales (PII) en tickets de soporte al cliente: nombres, correos electrónicos, teléfonos, IBAN, direcciones postales e identificadores de pedido.

El modelo resuelve un problema concreto de cumplimiento y privacidad: antes de almacenar, analizar o enviar tickets a otros sistemas, es necesario localizar y enmascarar la información personal que contienen. Al estar construido sobre MiniLM-L6 (22,5 millones de parámetros), es muy ligero y puede ejecutarse en CPU, lo que lo hace adecuado para procesar volúmenes altos de tickets en pipelines de preprocesado.

Su relevancia radica en su especialización: frente a modelos NER genéricos, incorpora etiquetas específicas del dominio de soporte (`ORDER_ID`, `IBAN`) y está entrenado con tickets reales del helpdesk del autor. La longitud de contexto es de 512 tokens, suficiente para tickets individuales, y la licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L6-H384-uncased), transformer encoder |
| Parametros totales | 22.570.381 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion dinamica via transformers/ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `nreimers/MiniLM-L6-H384-uncased`, un transformer encoder de 6 capas con dimensión oculta 384, derivado de MiniLM. La tarea es token classification con esquema BIO (`B-`, `I-` y `O`), con seis etiquetas: `NAME`, `EMAIL`, `PHONE`, `IBAN`, `ADDRESS` y `ORDER_ID`. La salida se puede agregar por entidad mediante `aggregation_strategy` en el pipeline de transformers.

Según la model card, el entrenamiento se realizó con tickets del helpdesk del propio autor ("trained on tickets from our helpdesk"). No se especifican el número de ejemplos, la composición del dataset, la duración del entrenamiento, hiperparámetros ni si hubo técnicas de aumento de datos o validación cruzada. Tampoco se documenta el uso de RLHF/DPO (no aplica en un modelo de clasificación) ni innovaciones técnicas adicionales más allá del fine-tuning estándar.

## Capacidades

- Etiquetado de entidades nombradas (NER) orientado a PII en texto en inglés.
- Detección de seis tipos de entidad: `NAME`, `EMAIL`, `PHONE`, `IBAN`, `ADDRESS` y `ORDER_ID`.
- Esquema BIO con tokens `B-`, `I-` y `O`, compatible con `pipeline("token-classification")` de transformers.
- Agregación de entidades mediante `aggregation_strategy` (por ejemplo, `"first"`).
- Procesamiento de secuencias de hasta 512 tokens.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, solo etiquetas por token.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Enmascarado de PII antes de almacenar tickets: el modelo se ejecuta sobre cada ticket entrante y sustituye las entidades detectadas por placeholders antes de persistirlas en la base de datos, reduciendo el riesgo de exposición de datos personales.
- Cumplimiento RGPD en pipelines de soporte: permite auditar y anonimizar tickets históricos de forma masiva, identificando nombres, correos, teléfonos, IBAN y direcciones en textos ya almacenados.
- Preprocesado para análisis de sentimiento o clasificación de tickets: al eliminar PII primero, los modelos posteriores de clasificación o resumen trabajan sobre texto anonimizado sin filtrar datos personales a terceros.
- Extracción de identificadores de pedido: la etiqueta `ORDER_ID` permite recuperar números de pedido o reserva de tickets para enlazarlos con sistemas de gestión de pedidos.
- Enrutado automático de tickets: detectar si un ticket contiene IBAN o datos bancarios permite redirigirlo a un flujo con controles de seguridad adicionales.
- Detección de datos sensibles en correos o formularios: el modelo puede aplicarse a cualquier texto corto en inglés (correos de cliente, formularios web) para marcar campos que requieran tratamiento especial.
- Anonimización previa a evaluación con modelos externos: antes de enviar tickets a APIs de terceros, se ejecuta el tagger para redactar la PII y cumplir con acuerdos de tratamiento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1-0,3 GB en fp32 (22,5 M de parámetros); menos de 0,1 GB con cuantización a int8.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: `transformers` (pipeline de token-classification), exportación a ONNX, y despliegue en servidores de inferencia compatibles con modelos de transformers (por ejemplo, TGI o endpoints compatibles). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo (6 capas, 384 de dimensión oculta) y el contexto máximo de 512 tokens, se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ticket-pii-tagger` | 22,5 M | 512 | NER de PII en tickets (6 etiquetas) | apache-2.0 | Hugging Face |
| `dslim/bert-base-NER` | ~110 M | 512 | NER genérico (PER, LOC, ORG, MISC) | apache-2.0 | Hugging Face |
| `Jean-Baptiste/roberta-large-ner-english` | ~355 M | 512 | NER genérico en inglés | apache-2.0 | Hugging Face |
| `nreimers/MiniLM-L6-H384-uncased` (base) | 22,5 M | 512 | Modelo base sin fine-tuning de NER | apache-2.0 | Hugging Face |

Frente a los NER genéricos, `ticket-pii-tagger` es mucho más pequeño y está especializado en el dominio de tickets de soporte, con etiquetas específicas como `IBAN` y `ORDER_ID` que los modelos genéricos no cubren. La contrapartida es que solo funciona en inglés y no se han publicado métricas que permitan comparar su precisión con alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- Contexto limitado a 512 tokens: tickets más largos deben dividirse, con riesgo de perder entidades en los límites.
- No se han publicado métricas de evaluación (precisión, recall, F1), por lo que no es posible valorar su fiabilidad antes de desplegarlo.
- Riesgo de alucinación de entidades: como todo modelo NER, puede etiquetar falsos positivos (por ejemplo, confundir un número de pedido con un teléfono) o perder entidades poco frecuentes.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni posibles sesgos en nombres, direcciones o formatos de IBAN.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y la ausencia de garantías.
- Modelo con 0 descargas y 0 likes en el Hub: no hay evidencia de uso en producción ni de validación por la comunidad.
- La model card menciona que está entrenado con tickets "de nuestro helpdesk", sin especificar volumen ni calidad de los datos, lo que dificulta evaluar su generalización a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/ticket-pii-tagger
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Documentación de token classification en transformers: https://huggingface.co/docs/transformers/tasks/token_classification
