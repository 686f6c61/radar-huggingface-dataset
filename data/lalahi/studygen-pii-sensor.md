# lalahi/studygen-pii-sensor

## Resumen

`studygen-pii-sensor` es un modelo de clasificación de tokens (token classification) desarrollado por el usuario `lalahi`, obtenido mediante ajuste fino de `answerdotai/ModernBERT-base`. Su propósito declarado, deducible del nombre y de la tarea configurada en el Hub, es la detección de información personal identificable (PII) en texto, etiquetando fragmentos concretos de una secuencia.

El modelo se publica con licencia Apache 2.0 y formato safetensors, con 149.611.785 parámetros de pesos completos y un tamaño de repositorio de 1,8 GB. La model card es la generada automáticamente por el Trainer de Hugging Face y no incluye descripción funcional, composición del dataset ni resultados de evaluación, por lo que la mayor parte de los detalles operativos figuran como no disponibles.

Su relevancia es limitada pero concreta: se trata de un ajuste fino ligero de un encoder moderno (ModernBERT) orientado a una tarea de etiquetado secuencial, un patrón habitual para filtros de privacidad y anonimización en pipelines de datos. Al estar basado en ModernBERT, hereda una arquitectura encoder con atención de contexto largo, adecuada para clasificar documentos completos en una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.611.785 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de ModernBERT-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT que incorpora mejoras sobre BERT clásico como rotatory positional embeddings (RoPE), atención con flash-attention y un contexto de entrenamiento ampliado. La tarea configurada en el Hub es `token-classification`, lo que implica una cabeza de clasificación por token sobre las representaciones del encoder.

Los hiperparámetros declarados en la model card son: learning rate de 5e-05, batch de entrenamiento de 32, batch de evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 2 épocas y precisión mixta nativa (AMP). El dataset de entrenamiento aparece como "None" en la model card, por lo que no se dispone de información sobre volumen de datos, composición, etiquetas ni si hubo técnicas de aumento o validación. Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de tokens a nivel de secuencia: asigna una etiqueta a cada token de entrada, típico de tareas de NER y detección de PII.
- Detección de entidades en texto: por el nombre y la tarea, orientado a localizar fragmentos de información personal identificable, aunque el conjunto exacto de etiquetas no está documentado.
- Procesamiento de documentos largos: al derivar de ModernBERT, está diseñado para manejar secuencias más largas que los encoders BERT convencionales.
- Integración con la librería `transformers` mediante `pipeline("token-classification")`.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se declaran capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Anonimización previa a almacenamiento: pasar documentos por el pipeline de token-classification y sustituir los spans etiquetados como PII por marcadores antes de persistir datos en un data lake.
- Filtrado de conjuntos de datos de entrenamiento: aplicar el modelo sobre corpus antes de publicarlos o reutilizarlos, para reducir la presencia de datos personales en datasets de terceros.
- Cumplimiento normativo en pipelines de ingesta: usar el modelo como paso de inspección en flujos ETL que deban verificar que los registros no contienen identificadores personales antes de llegar a sistemas analíticos.
- Enmascarado en registros de aplicaciones: procesar logs y trazas de texto libre para ocultar nombres, correos o identificadores antes de enviarlos a plataformas de observabilidad.
- Preprocesado para LLM: ejecutar el modelo sobre prompts o documentos de contexto antes de pasarlos a un modelo generativo, de modo que se evite exponer PII a servicios externos.
- Etiquetado asistido en revisión humana: generar propuestas de spans PII que un revisor valide, acelerando la construcción de datasets anotados propios.
- Clasificación por lotes en CPU: al ser un encoder de 150 millones de parámetros, puede ejecutarse en CPU para volúmenes moderados sin depender de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada para `studygen-pii-sensor` con la lista `results` vacía, y la sección "Training results" del README está en blanco.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 600 MB para los 149,6 millones de parámetros, más el overhead de activaciones según la longitud de secuencia.
- VRAM estimada en FP16/BF16: aproximadamente 300 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precisión reducida; tarjetas como RTX 3060, RTX 4090, A100 o H100 son más que suficientes y el modelo no las aprovechará por completo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, servidores de inferencia compatibles con modelos de `transformers` (por ejemplo, TGI o endpoints del Hub) y exportación a ONNX para despliegue en CPU.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| studygen-pii-sensor | 149,6 M | no disponible | token-classification (PII) | Apache 2.0 | Hub de Hugging Face |
| answerdotai/ModernBERT-base | ~149 M | contexto ampliado (heredado) | encoder base, sin cabeza de tarea | Apache 2.0 | Hub de Hugging Face |
| Modelos NER/PII basados en BERT-base | ~110 M | 512 tokens típicos | token-classification | variable según autor | Hub de Hugging Face |

La comparación directa con otros detectores de PII no está disponible porque no se han publicado métricas de evaluación de este modelo. Frente a su modelo base, la diferencia es la cabeza de clasificación de tokens añadida durante el ajuste fino; frente a detectores basados en BERT-base, la ventaja potencial es el contexto más largo de ModernBERT, aunque no hay datos que cuantifiquen la mejora.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, las etiquetas utilizadas ni el esquema de anotación, lo que impide conocer qué tipos de PII detecta realmente.
- No hay métricas de evaluación publicadas (precisión, recall, F1), por lo que no es posible valorar su fiabilidad en producción.
- Riesgo de alucinación de etiquetas: como cualquier clasificador de tokens, puede marcar falsos positivos o pasar por alto entidades no representadas en el conjunto de entrenamiento.
- Idiomas soportados no disponibles; el comportamiento multilingüe es incierto.
- Sesgos desconocidos: al no documentarse la composición del corpus de entrenamiento, no se pueden evaluar sesgos por dominio, idioma o tipo de entidad.
- El modelo tiene 16 descargas y 2 likes en el Hub, lo que indica un uso muy limitado y ausencia de validación comunitaria.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de documentación y de evaluación desaconseja su uso en producción sin una validación propia sobre datos representativos.
- El repositorio ocupa 1,8 GB para 149,6 millones de parámetros, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints del Trainer) más allá de los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lalahi/studygen-pii-sensor
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
