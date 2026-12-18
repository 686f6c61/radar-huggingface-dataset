# AngieJoya/NER-Roberta-16

## Resumen

NER-Roberta-16 es un modelo de clasificación de tokens (token-classification) publicado en Hugging Face por el usuario AngieJoya. A pesar del nombre comercial, los metadatos del Hub indican que la arquitectura subyacente es XLM-RoBERTa, un transformer encoder multilingüe preentrenado, sobre el que se ha realizado un ajuste fino para una tarea de reconocimiento de entidades nombradas (NER). El checkpoint contiene 558.850.057 parámetros (aproximadamente 559 millones), lo que coincide con la configuración base de XLM-RoBERTa.

El modelo se distribuye en formato safetensors dentro de la librería transformers y es compatible con los endpoints de inferencia del Hub. El repositorio ocupa 2,3 GB, un tamaño coherente con pesos en precisión completa o mixta para un encoder de este tamaño. La model card está generada automáticamente y no contiene información sustantiva sobre datos de entrenamiento, etiquetas NER, idiomas o licencia, por lo que la mayor parte de los detalles operativos debe considerarse no disponible.

Su relevancia práctica es limitada pero concreta: se trata de un checkpoint de NER listo para cargar con `AutoModelForTokenClassification`, útil como punto de partida o como extractor de entidades en pipelines de procesamiento de texto en español o multilingüe, siempre que se valide empíricamente su calidad dado que no hay métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, según tags del Hub) |
| Parametros totales | 558.850.057 (~559 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | No disponible (XLM-RoBERTa es multilingüe por diseño, pero el modelo no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer encoder de tipo XLM-RoBERTa, según la etiqueta `xlm-roberta` presente en los metadatos del Hub. XLM-RoBERTa es un modelo basado en RoBERTa preentrenado de forma multilingüe sobre datos de CommonCrawl en más de cien idiomas, con atención bidireccional y sin componente decoder. El checkpoint tiene una cabeza de clasificación de tokens añadida, típica de las tareas de NER (etiquetado BIO de entidades como persona, organización, localización, etc.).

No hay información disponible sobre el procedimiento de ajuste fino: ni el dataset utilizado, ni el número de épocas, ni los hiperparámetros, ni si se aplicó algún esquema de etiquetado concreto. Tampoco se documenta el número de tokens de entrenamiento ni la composición del corpus. La model card es la plantilla por defecto de Hugging Face sin rellenar, por lo que no se puede confirmar si el ajuste se realizó sobre un corpus en español, multilingüe o de dominio específico.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas (NER): el pipeline declarado es `token-classification`.
- Extracción de entidades en texto plano, siempre que el checkpoint haya sido ajustado con un esquema de etiquetas coherente (no documentado).
- Procesamiento multilingüe potencial, heredado del preentrenamiento de XLM-RoBERTa, aunque no confirmado para este ajuste concreto.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- No hay información sobre el conjunto de etiquetas NER entrenadas.

## Casos de uso

- Extracción de entidades en documentos administrativos: el modelo puede etiquetar nombres de personas, organizaciones y localizaciones en textos legales o formularios, integrándose en un pipeline de `transformers` con `pipeline("token-classification")` para preprocesar expedientes antes de un sistema de gestión documental.
- Anonimización de datos personales: al detectar entidades de tipo persona o ubicación, puede usarse como primer paso para enmascarar información sensible en textos antes de almacenarlos o compartirlos, siempre que se valide la tasa de recall del checkpoint.
- Indexación semántica de noticias: extraer entidades de titulares y cuerpos de noticia para construir índices de personas y organizaciones que alimenten un buscador o un sistema de recomendación temática.
- Enriquecimiento de bases de datos CRM: procesar correos y notas de clientes para poblar campos estructurados de empresa, contacto y localización de forma automática.
- Análisis de contratos y facturas: localizar razones sociales, importes asociados a entidades y direcciones en documentos financieros para alimentar sistemas de contabilidad o auditoría.
- Preetiquetado para anotación humana: usar el modelo como etiquetador inicial en una herramienta de anotación (por ejemplo, Label Studio o Prodigy) para reducir el esfuerzo manual en la construcción de un corpus NER propio.
- Filtrado de menciones en redes sociales: detectar entidades en publicaciones para monitorización de marca o análisis de opinión, con la cautela de que el dominio informal puede degradar el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (F1, precisión, recall) ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (559 M × 4 bytes), más activaciones y overhead, lo que sitúa el consumo práctico en torno a 3-4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB para pesos, con un consumo práctico de 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1660, RTX 3050, RTX 3060 y superiores.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, servidores de inferencia compatibles con transformers (TGI, endpoints del Hub), y exportación a ONNX para despliegue en CPU. No hay GGUF publicado en el repositorio.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones. En una GPU moderna, un encoder de 559 M procesa secuencias de 512 tokens en decenas de milisegundos por lote pequeño, pero es una estimación orientativa no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AngieJoya/NER-Roberta-16 | ~559 M | No disponible (512 típico en XLM-R) | Token classification (NER) | No disponible | Hugging Face |
| xlm-roberta-base | ~278 M | 512 | Preentrenamiento multilingüe (base para fine-tuning) | MIT | Hugging Face |
| xlm-roberta-large | ~560 M | 512 | Preentrenamiento multilingüe (base para fine-tuning) | MIT | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | ~125 M | 512 | Preentrenamiento en español (base para fine-tuning) | Apache 2.0 | Hugging Face |

La comparación más directa es con `xlm-roberta-large`, que tiene un número de parámetros casi idéntico (~560 M) y es la base sobre la que probablemente se ha ajustado este checkpoint. La diferencia clave es que `NER-Roberta-16` está ajustado para NER, mientras que `xlm-roberta-large` es un modelo base sin cabeza de clasificación. No hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el esquema de etiquetas, el dominio de entrenamiento ni el idioma objetivo, lo que impide saber qué entidades detecta y con qué fiabilidad.
- No hay métricas publicadas (F1, precisión, recall), por lo que no se puede evaluar su calidad sin una validación propia sobre un conjunto etiquetado.
- La licencia no está declarada; su uso comercial es incierto y requiere contactar con el autor o asumir el riesgo legal.
- El nombre "NER-Roberta-16" sugiere un ajuste específico (posiblemente 16 etiquetas o 16 clases), pero no hay confirmación; podría no cubrir el conjunto de entidades que necesita un caso de uso concreto.
- Al ser un modelo encoder de clasificación de tokens, no genera texto ni mantiene conversaciones; no es adecuado para tareas generativas.
- Riesgo de alucinación bajo en el sentido generativo, pero riesgo de falsos positivos y falsos negativos en la detección de entidades, especialmente en dominios distintos al de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; se recomienda tratarlo como un checkpoint experimental.
- La fecha de creación en el Hub (2026-12-18) es posterior a la fecha actual en muchos contextos, lo que puede indicar un artefacto de metadatos o un error de registro; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AngieJoya/NER-Roberta-16
- Paper de XLM-RoBERTa (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Documentación de XLM-RoBERTa en transformers: https://huggingface.co/docs/transformers/model_doc/xlm-roberta
- Documentación de token classification en transformers: https://huggingface.co/docs/transformers/tasks/token_classification
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
