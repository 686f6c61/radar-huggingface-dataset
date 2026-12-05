# mriamah/hf_survey-feedback-actionability

## Resumen

hf_survey-feedback-actionability es un modelo de clasificación de texto obtenido mediante el ajuste fino de DistilBERT-base-uncased, publicado por el usuario mriamah en Hugging Face. Su tarea es binaria: determinar si una respuesta abierta de encuesta contiene retroalimentación accionable (una sugerencia, petición o mejora concreta) o no accionable (opinión general, elogio o experiencia personal sin propuesta de mejora). Se enmarca en el ámbito del análisis de negocio y la gestión de feedback cualitativo.

El modelo emplea la arquitectura DistilBERT, una versión destilada de BERT con 6 capas y 66.955.010 parámetros, lo que lo sitúa en la categoría de modelos ligeros y aptos para inferencia en CPU. La longitud de contexto heredada del modelo base es de 512 tokens, suficiente para respuestas de encuesta individuales.

Su relevancia actual es limitada y de carácter demostrativo: el autor lo presenta explícitamente como una prueba de concepto experimental y educativa, entrenada sobre un conjunto sintético de solo 100 respuestas. No debe confundirse con un sistema listo para producción; su interés radica en ilustrar un flujo de trabajo de NLP aplicado al análisis de encuestas con recursos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (compatible con cuantización estándar de transformers, pero no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. Sobre él se aplica una cabeza de clasificación de secuencias con dos etiquetas (0 = non_actionable, 1 = actionable). El ajuste fino se realizó con la librería Hugging Face Transformers, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, learning rate de 0.0001, scheduler lineal, batch size de 32 en entrenamiento y evaluación, semilla 42 y 10 épocas.

Los datos de entrenamiento consisten en un conjunto sintético de 100 respuestas de encuesta creadas por el autor, divididas en 80 para entrenamiento (80 %) y 20 para evaluación (20 %). Los ejemplos se diseñaron para representar feedback abierto típico de eventos de desarrollo profesional, conferencias, educación superior y organizaciones sin ánimo de lucro. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; tampoco se especifica el número de tokens de entrenamiento más allá del tamaño del dataset.

No se describen innovaciones técnicas destacables: se trata de un ajuste fino convencional de un modelo encoder pequeño sobre un dataset mínimo. El autor no menciona decodificación especulativa, atención lineal ni mecanismos híbridos.

## Capacidades

- Clasificación binaria de texto: distingue entre retroalimentación accionable y no accionable en respuestas abiertas de encuesta.
- Procesamiento de respuestas individuales o por lotes (batch analysis workflow), según indica la model card.
- Etiquetado con puntuaciones de confianza por clase, aunque el autor advierte que no garantizan corrección.
- Ámbito temático orientado a feedback de eventos, conferencias, educación superior y organizaciones sin ánimo de lucro.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidades multilingües no documentadas; el modelo base es uncased en inglés.

## Casos de uso

- Triaje de encuestas de eventos: clasificar por lotes las respuestas abiertas de asistentes a conferencias para separar las que contienen sugerencias concretas de las que solo expresan satisfacción, facilitando la revisión humana posterior.
- Priorización de feedback en educación superior: identificar entre las evaluaciones de curso las respuestas que proponen mejoras específicas (por ejemplo, cambiar el formato de evaluación) frente a opiniones generales.
- Análisis exploratorio en organizaciones sin ánimo de lucro: filtrar comentarios de voluntarios y beneficiarios para localizar peticiones de cambio operativo antes de una reunión de planificación.
- Prototipado de pipelines de NLP: servir como componente de demostración en proyectos de aprendizaje o portafolio que ilustren clasificación de texto con Transformers y Hugging Face.
- Enrutamiento preliminar de feedback: como primer filtro de bajo coste en CPU que derive las respuestas potencialmente accionables a un revisor humano o a un modelo mayor, dado su reducido tamaño (67 M de parámetros).
- Etiquetado asistido para construir datasets: usar las predicciones como sugerencias iniciales que un anotador humano corrige, acelerando la creación de corpus etiquetados de feedback accionable.
- Filtrado en cuadros de mando de experiencia de cliente: marcar automáticamente comentarios con peticiones concretas para alimentar informes de mejora continua, siempre con validación humana.

## Benchmarks y rendimiento

El model-index oficial del autor no contiene resultados (`results: []`). La model card sí reporta métricas de entrenamiento y evaluación sobre el split sintético:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion | Precision |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 3 | 0.0429 | 0.0409 | 1.0 |
| 2 | 6 | 0.0171 | 0.0176 | 1.0 |
| 3 | 9 | 0.0080 | 0.0084 | 1.0 |
| 4 | 12 | 0.0045 | 0.0058 | 1.0 |
| 5 | 15 | 0.0031 | 0.0054 | 1.0 |
| 6 | 18 | 0.0022 | 0.0060 | 1.0 |
| 7 | 21 | 0.0018 | 0.0066 | 1.0 |
| 8 | 24 | 0.0016 | 0.0070 | 1.0 |
| 9 | 27 | 0.0015 | 0.0072 | 1.0 |
| 10 | 30 | 0.0015 | 0.0072 | 1.0 |

La precisión de evaluación reportada es 1.0 (100 %) sobre 20 ejemplos sintéticos, con una pérdida de validación mínima de 0.0054 en la época 5. El propio autor advierte que estos resultados reflejan únicamente el conjunto sintético pequeño y no deben interpretarse como rendimiento esperado en datos reales. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67 M de parámetros, aproximadamente 268 MB de pesos) y alrededor de 70 MB en cuantización int8; el modelo completo con repositorio ocupa 1.1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona sin problema en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el hardware dedicado es innecesario.
- Cabe holgadamente en GPU de consumo e incluso en CPU; el pipeline de Hugging Face lo ejecuta en CPU con latencia de milisegundos por muestra.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (el tag endpoints_compatible lo indica), y exportación a ONNX; no se documenta soporte GGUF ni Ollama, aunque la conversión a llama.cpp sería posible por su tamaño.
- Latencia y throughput estimados: no disponibles de forma oficial; por su tamaño, se espera un throughput alto en lote sobre CPU y GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf_survey-feedback-actionability | 66,9 M | 512 tokens | Clasificación binaria de feedback accionable | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Análisis de sentimiento (positivo/negativo) | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base, requiere ajuste | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base, requiere ajuste | mit | Hugging Face |

La comparación con alternativas de la misma categoría (encoders pequeños para clasificación de texto) muestra que este modelo es el más ligero y especializado, pero también el menos validado: mientras que los modelos de sentimiento ampliamente usados se entrenan sobre decenas de miles de ejemplos, este lo hace sobre 100 muestras sintéticas. No se dispone de datos de rendimiento comparativo en benchmarks estándar para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Dataset de entrenamiento sintético y muy pequeño: 100 respuestas en total, 80 para entrenamiento y 20 para evaluación; no representa la diversidad de lenguaje, estilos ni temas de encuestas reales.
- Generalización no demostrada: la precisión del 100 % se obtuvo sobre el mismo conjunto sintético; el autor advierte explícitamente que no establece el rendimiento en datos reales.
- Sensibilidad al contexto: algunas respuestas requieren información adicional para decidir si son accionables.
- Subjetividad de la etiqueta: la frontera entre accionable y no accionable depende de los objetivos de cada organización.
- Revisión humana obligatoria: las predicciones deben tratarse como clasificaciones preliminares, no como decisiones finales.
- Las puntuaciones de confianza no garantizan corrección.
- Sesgos conocidos: no documentados por el autor; al entrenar sobre datos sintéticos, es probable que herede sesgos del modelo base y del diseño del dataset, pero no se cuantifican.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza.
- Idiomas: no se declaran idiomas soportados; el modelo base es uncased en inglés, por lo que el uso en castellano no está validado.
- Licencia apache-2.0: permite uso comercial, pero el autor lo presenta como prueba de concepto experimental y no como sistema listo para producción.
- No debe emplearse para sustituir el juicio humano ni como sistema de decisión en producción sin validación previa sobre datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mriamah/hf_survey-feedback-actionability
- Dataset asociado: https://huggingface.co/datasets/mriamah/survey-feedback-actionability
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de Transformers: https://huggingface.co/docs/transformers
