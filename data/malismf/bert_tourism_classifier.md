# malismf/bert_tourism_classifier

## Resumen

`malismf/bert_tourism_classifier` es un modelo de clasificación de texto basado en la arquitectura BERT, publicado en Hugging Face por el usuario malismf. Por el nombre del identificador, está orientado a la clasificación de textos del ámbito turístico, aunque la model card no documenta ni el dominio exacto, ni las etiquetas de salida, ni el conjunto de datos de entrenamiento utilizado. El repositorio contiene únicamente pesos en formato safetensors (29.194.394 parámetros, aproximadamente 0,1 GB), lo que sitúa al modelo en la categoría de BERT-base (un encoder de ~110 millones de parámetros en su versión estándar; este checkpoint concreto declara 29,2 millones, un tamaño inferior al de BERT-base canónico).

La relevancia de este modelo es limitada y muy acotada: se trata de un checkpoint de clasificación de dominio específico, con cero descargas y cero likes en el momento de la consulta, y sin model card sustantiva (la tarjeta es la plantilla autogenerada por Hugging Face, con todos los campos marcados como "[More Information Needed]"). No dispone de licencia declarada, ni de idiomas especificados, ni de métricas de evaluación publicadas.

En la práctica, debe tratarse como un artefacto experimental o de uso interno del autor, no como un modelo listo para producción. Cualquier evaluador que lo considere debe auditar primero los pesos y el tokenizador, y asumir que la información disponible es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, text-classification); variante exacta no disponible |
| Parametros totales | 29.194.394 (según safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos BERT suelen limitarse a 512 tokens, pero no está confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors (presumiblemente fp32 o fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es BERT, un transformer encoder bidireccional con atención completa, diseñado originalmente para preentrenamiento enmascarado (MLM) y ajuste fino en tareas de clasificación mediante una cabeza lineal sobre el token `[CLS]`. El número de parámetros declarado (29,2 M) es notablemente inferior al de BERT-base (~110 M) y algo superior al de BERT-mini o DistilBERT, lo que sugiere una variante reducida o un modelo destilado, aunque esta hipótesis no puede confirmarse con la información disponible.

No hay datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset turístico, el régimen de precisión (fp32, fp16, bf16) ni si se aplicaron técnicas de aumento de datos o ajuste fino con RLHF/DPO (improbable en un clasificador). La model card no incluye hiperparámetros, curvas de entrenamiento ni detalles de preprocesado. Tampoco se documenta si el checkpoint parte de un BERT multilingüe, de un modelo en castellano o de un BERT en inglés.

## Capacidades

- Clasificación de texto (pipeline `text-classification`): el modelo está diseñado para asignar una etiqueta a una secuencia de entrada, presumiblemente relacionada con el dominio turístico.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el idioma de entrenamiento no está declarado.
- No se documenta ningún modo especial (thinking mode, visión, audio, etc.).
- El número de etiquetas de salida y su significado no están especificados en la model card.

## Casos de uso

- Clasificación de reseñas turísticas: si el modelo fue entrenado con reseñas de hoteles, restaurantes o destinos, podría usarse para etiquetar polaridad o temática; sin embargo, la ausencia de documentación sobre las etiquetas impide confirmar esta aplicación sin una auditoría previa del checkpoint.
- Enrutado de consultas en un motor de búsqueda de viajes: un clasificador de dominio turístico puede servir para dirigir consultas de usuarios hacia categorías (alojamiento, transporte, actividades), siempre que el conjunto de etiquetas coincida con las necesidades del sistema.
- Moderación o filtrado de contenido en plataformas de viajes: clasificación de textos de usuarios para detectar categorías relevantes, con la advertencia de que no hay métricas de precisión publicadas.
- Etiquetado automático de corpus para investigación: útil como herramienta de anotación asistida en estudios de NLP turístico, aceptando el riesgo de sesgo no documentado.
- Prototipado rápido con `transformers`: al ser un checkpoint pequeño (~0,1 GB) y en safetensors, se puede cargar en entornos con poca memoria para experimentar con la pipeline de clasificación.
- Integración en un servicio de inferencia ligero (por ejemplo, Text Embeddings Inference o endpoints compatibles, según los tags del repo): adecuado para despliegues de baja latencia en CPU si el modelo es pequeño, aunque no se han publicado cifras de throughput.
- Baseline interno para comparar con clasificadores propios: sirve como referencia mínima antes de entrenar un modelo específico con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~29 M de parámetros, la inferencia en fp32 requiere aproximadamente 0,12 GB de pesos, más activaciones; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes, una RTX 3060/4090 o una A100/H100 aportarían margen, pero no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (según los tags `text-embeddings-inference` y `endpoints_compatible`), y potencialmente ONNX Runtime si se exporta. No se documenta soporte de llama.cpp ni Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| malismf/bert_tourism_classifier | 29,2 M | no disponible | Clasificación de texto (turismo) | no disponible | Hugging Face, 0 descargas |
| bert-base-uncased | ~110 M | 512 tokens | Clasificación/generación de representaciones | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased | ~66 M | 512 tokens | Clasificación | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base | ~125 M | 512 tokens | Clasificación | MIT | Hugging Face, ampliamente usado |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparación se limita a tamaño, licencia y disponibilidad. Los tres alternativos tienen licencias permisivas y comunidades consolidadas, mientras que el modelo evaluado carece de licencia declarada.

## Limitaciones y advertencias

- Model card autogenerada: todos los campos relevantes (autoría, datos, evaluación, sesgos) están marcados como "[More Information Needed]".
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el uso en producción conlleva riesgo legal.
- Idiomas no especificados: se desconoce si el modelo funciona en castellano, inglés o ambos.
- Sin métricas de evaluación: no hay forma de conocer la precisión, el recall ni el F1 del clasificador.
- Riesgo de alucinación: bajo en sentido estricto (es un clasificador, no un generador), pero puede producir etiquetas incorrectas con alta confianza si el dominio de entrada difiere del de entrenamiento.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos de género, origen o tipo de establecimiento turístico.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-12-09): el repositorio parece un artefacto de prueba o un placeholder; conviene verificar la integridad de los pesos antes de cualquier uso.
- No apto para producción sin auditoría previa: se recomienda validar el tokenizador, el número de etiquetas y el comportamiento en un conjunto de validación propio.

## Enlaces

- Hugging Face: https://huggingface.co/malismf/bert_tourism_classifier
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Documentación de la pipeline de clasificación de texto de transformers: https://huggingface.co/docs/transformers/main/en/tasks/sequence_classification
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
