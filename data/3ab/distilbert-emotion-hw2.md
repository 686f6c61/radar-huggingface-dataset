# 3AB/distilbert-emotion-hw2

## Resumen

DistilBERT emotion hw2 es un modelo de clasificación de emociones en inglés obtenido por ajuste fino (fine-tuning) de `distilbert-base-uncased`. Lo desarrolla el usuario 3AB como trabajo práctico de la asignatura «Fundamentos de inteligencia artificial» (según la model card, segunda tarea de laboratorio). Resuelve una tarea de clasificación de texto en seis clases de emoción: sadness, joy, love, anger, fear y surprise, sobre textos cortos en inglés.

El modelo parte de DistilBERT, una destilación de BERT-base con 6 capas y unos 66,9 millones de parámetros, por lo que es muy ligero y apto para inferencia en CPU o GPU de gama baja. El ajuste se realizó con 16.000 muestras de entrenamiento, 2.000 de validación y 2.000 de prueba, learning rate 5e-5, weight decay 0,01, 2 épocas, batch size 8 y semilla 42, sobre una GPU NVIDIA A10.

Es relevante como ejemplo de pipeline de clasificación de emociones de bajo coste y de las metodologías comparadas en el trabajo (extracción de características con regresión logística, random forest y SVM, frente a ajuste fino con búsqueda de hiperparámetros). No obstante, se trata de un modelo académico, con licencia no especificada y solo 29 descargas, por lo que no debe considerarse un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (6 clases de emoción) |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder de 6 capas obtenido por destilación de BERT-base, con una cabeza de clasificación de 6 etiquetas sobre la representación del token CLS. El ajuste fino se realizó sobre un conjunto de 20.000 muestras en total (16.000 de entrenamiento, 2.000 de validación y 2.000 de prueba), con 2 épocas, learning rate 5e-5, weight decay 0,01, batch size 8 y semilla 42, sobre una GPU NVIDIA A10.

La model card describe dos enfoques de transferencia: extracción de características (CLS de la última capa con regresión logística, random forest y SVM lineal, incluyendo exploración de hiperparámetros del random forest) y ajuste fino con cuatro experimentos de variables controladas, muestreo aleatorio y optimización bayesiana mediante procesos gaussianos. La selección final se hizo por F1 ponderado en validación entre once configuraciones de ajuste fino; la optimización bayesiana no superó al mejor modelo original. No se documenta el dataset de origen ni si hubo RLHF o DPO (no aplica a una tarea de clasificación).

## Capacidades

- Clasificación de texto corto en inglés en seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida de etiqueta y puntuación de confianza mediante `pipeline("text-classification")` de transformers.
- Inferencia ligera: 66,9 millones de parámetros, apta para CPU y GPU de gama baja.
- Compatible con text-embeddings-inference y endpoints según los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüismo limitado al inglés (entrenado y evaluado en inglés).
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Moderación de comunidades en inglés: clasificar comentarios cortos en emociones negativas (anger, fear, sadness) para priorizar revisiones humanas, gracias a su bajo coste de inferencia.
- Análisis de sentimiento emocional en encuestas: procesar respuestas abiertas breves y agregar distribuciones de emociones por segmento.
- Enrutamiento de tickets de soporte: detectar enfado o frustración en el primer mensaje del usuario y derivar a atención prioritaria.
- Etiquetado automático de reseñas de producto: asignar una emoción dominante a reseñas cortas para análisis de mercado.
- Filtrado previo en pipelines de datos: preclasificar grandes volúmenes de textos cortos en CPU antes de pasarlos a modelos mayores.
- Docencia y experimentación: servir como referencia reproducible de ajuste fino de DistilBERT y comparación de métodos de transferencia en cursos de IA.
- Investigación de sesgos: analizar cómo un modelo pequeño distribuye emociones en distintos subconjuntos de texto.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Dataset | Accuracy | Weighted F1 |
|---|---:|---:|
| Validación | 94,30 % | 94,29 % |
| Test | 93,35 % | 93,32 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,27 GB de pesos (66,9 M de parámetros), más overhead de activaciones; en la práctica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se hizo en una NVIDIA A10. Para inferencia basta una GTX 1650, RTX 3060 o superior, o incluso CPU.
- Cabe en GPU de consumo: sí, en todas las GPU consumer actuales y en CPU.
- Opciones de despliegue: transformers (`pipeline`), text-embeddings-inference, endpoints compatibles, y exportación a ONNX o cuantización posterior (no documentada en la model card).
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, sin cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3AB/distilbert-emotion-hw2 | 66,9 M | no disponible | 6 emociones, inglés | no disponible | Hugging Face (29 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Sentimiento binario, inglés | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 tokens | 6 emociones, inglés | Apache 2.0 (modelo base) | Hugging Face, muy popular |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | 7 emociones, inglés | MIT (según repositorio) | Hugging Face, muy popular |

Los datos de licencia y contexto de los modelos comparables corresponden a sus repositorios públicos y no a la model card de este modelo; verificar antes de uso comercial.

## Limitaciones y advertencias

- Modelo académico: creado para una tarea de curso, con solo 29 descargas y 1 like; no hay evidencia de validación externa.
- Licencia no especificada: no se puede asumir uso comercial permitido; contactar con el autor o consultar el repositorio antes de cualquier despliegue productivo.
- Solo inglés: no soporta castellano ni otros idiomas; los textos en otros idiomas producirán predicciones poco fiables.
- Textos cortos: el entrenamiento se realizó sobre textos breves; el rendimiento en documentos largos no está documentado.
- Riesgo de alucinación no aplica como tal (es clasificación), pero sí de etiquetas erróneas y de confianza mal calibrada fuera de la distribución de entrenamiento.
- Sesgos: no se documenta análisis de sesgos por género, raza o dominio; el dataset de origen no se especifica.
- Sin información sobre cuantización ni formatos alternativos (GGUF, ONNX) publicados.
- No apto para decisiones sensibles (salud mental, moderación automatizada sin revisión humana) sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3AB/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text embeddings inference: https://huggingface.co/docs/text-embeddings-inference
