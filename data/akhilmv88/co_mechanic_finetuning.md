# akhilmv88/Co_Mechanic_finetuning

## Resumen

Co-Mechanic es un modelo de clasificación de texto en inglés desarrollado por el usuario akhilmv88, consistente en un ajuste fino (fine-tuning) de distilbert-base-uncased sobre un corpus sintético de 4.000 quejas de conductores. El modelo resuelve una tarea cerrada de clasificación en 10 categorías de averías automovilísticas (batería descargada, fuga de líquido de frenos, desgaste de embrague, pinchazo, sobrecalentamiento, fallo de bujía, motor de arranque, pastillas de freno desgastadas, amortiguadores desgastados y nivel bajo de gas del aire acondicionado). Forma parte de la aplicación Co-Mechanic, que emplea la predicción para ofrecer pasos de resolución, una posible reparación, el nivel de urgencia y el tipo de mecánico al que acudir.

Se trata de un modelo encoder-only de 66,96 millones de parámetros, con una ventana de contexto heredada de DistilBERT (512 tokens), publicado bajo licencia Apache 2.0 y orientado exclusivamente al inglés. Su relevancia es acotada: no compite en capacidades generales, sino que ilustra un caso de uso vertical muy concreto (diagnóstico automovilístico) con un pipeline de clasificación trivial de desplegar mediante la librería transformers.

El modelo se creó y actualizó el 4 de diciembre de 2026, no acumula descargas ni likes y su repositorio ocupa 0,3 GB. Es, por tanto, un artefacto experimental o de nicho más que un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilación de BERT) |
| Parametros totales | 66.961.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización dinámica estándar de PyTorch) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de distilbert-base-uncased, un transformer encoder-only de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. La cabeza de clasificación se reconfiguró para 10 etiquetas, sustituyendo la salida binaria original de distilbert-base-uncased. No hay innovaciones arquitectónicas propias: se trata de un fine-tuning de clasificación supervisada estándar.

Los datos de entrenamiento son 4.000 quejas en inglés generadas a partir de plantillas, con aumento de datos mediante sinónimos, eliminación de palabras e introducción de erratas, divididas en un 85/15 para entrenamiento y prueba. No se menciona el uso de RLHF, DPO ni un corpus humano real de validación. La precisión reportada en el conjunto de prueba generado es del 99,50 % (macro F1 99,50 %), y del 100,00 % sobre 30 quejas escritas a mano no vistas. Estas cifras deben interpretarse con cautela: proceden de un conjunto sintético con la misma distribución que el entrenamiento y de una muestra manual de solo 30 ejemplos, por lo que no son indicativas de rendimiento en producción.

## Capacidades

- Clasificación de texto en inglés en 10 clases cerradas de averías automovilísticas.
- Predicción de etiqueta única con puntuaciones de confianza (top_k configurable).
- Integración directa con el pipeline `text-classification` de transformers.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Diagnóstico preliminar en una app de asistencia al conductor: el modelo recibe la descripción textual del problema y devuelve la categoría de avería más probable, que la aplicación traduce en pasos de resolución y nivel de urgencia.
- Triaje de urgencia en un chat de soporte: al clasificar la queja en categorías como OVERHEATING o BRAKE_FLUID_LEAK, el sistema puede priorizar la conversación y recomendar asistencia inmediata frente a casos menores.
- Enrutamiento a talleres especializados: la etiqueta predicha permite derivar al usuario al tipo de mecánico adecuado (frenos, motor, suspensión, climatización) sin intervención humana.
- Enriquecimiento de tickets de soporte: clasificar automáticamente las descripciones entrantes para etiquetar y agrupar incidencias en un CRM o sistema de ticketing.
- Filtro previo en un asistente conversacional: usar la clasificación como primer paso antes de invocar un modelo generativo más grande, reduciendo coste y latencia en consultas sencillas.
- Prototipado y demostración de pipelines de clasificación vertical: sirve como ejemplo reproducible de fine-tuning de DistilBERT para dominios específicos con presupuesto computacional mínimo.
- Análisis de opiniones o reseñas de talleres: clasificar quejas de clientes en categorías de avería para agregar estadísticas de incidencias frecuentes.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Test generado (15 % de 4.000, sintético) | Accuracy | 99,50 % |
| Test generado (15 % de 4.000, sintético) | Macro F1 | 99,50 % |
| Test manual (30 quejas no vistas) | Accuracy | 100,00 % |

No se han publicado comparaciones con otros modelos ni resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,96 M de parámetros, ~268 MB de pesos) y en torno a 300-500 MB con overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GTX 1650 cubren el caso sin problema. En CPU, la inferencia es viable en milisegundos por muestra.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde (Raspberry Pi, móviles de gama alta) tras cuantización.
- Opciones de despliegue: pipeline de transformers, TorchServe, ONNX Runtime, TGI (con soporte de clasificación), FastAPI con transformers, o exportación a ONNX para entornos ligeros. llama.cpp y Ollama no aplican (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera un throughput de miles de muestras por segundo en GPU y de cientos en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-Mechanic (este modelo) | 66,96 M | 512 tokens | Clasificación 10 clases automoción | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,96 M | 512 tokens | Modelo base (MLM + clasificación binaria) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 514 tokens | Modelo base generalista | MIT | Hugging Face |

No se dispone de comparaciones de rendimiento con alternativas específicas de clasificación automovilística en la información proporcionada. La comparación anterior es estructural (tamaño, contexto, licencia), no de calidad.

## Limitaciones y advertencias

- Entrenado exclusivamente con quejas sintéticas generadas por plantillas; el vocabulario y la redacción reales de los conductores pueden reducir drásticamente la precisión.
- La evaluación se realizó sobre un test sintético con la misma distribución que el entrenamiento y sobre solo 30 ejemplos manuales, lo que infla las métricas reportadas y no garantiza generalización.
- No sustituye una inspección presencial, especialmente en casos de frenos o sobrecalentamiento, según advierte el propio autor.
- Solo admite inglés; no hay soporte multilingüe ni para variantes dialectales.
- Contexto limitado a 512 tokens, suficiente para quejas breves pero no para descripciones extensas o conversaciones multi-turno.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea con alta confianza en entradas fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y sin auditoría independiente.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción ni de robustez frente a datos reales.
- Las etiquetas son un conjunto cerrado de 10 clases; cualquier avería fuera de ese catálogo se clasificará erróneamente en una de ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilmv88/Co_Mechanic_finetuning
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación del pipeline de clasificación de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
