# MAIN-Lab/qwen3-0.6b-distill-qwen3-8b

## Resumen

El modelo `MAIN-Lab/qwen3-0.6b-distill-qwen3-8b` es un destilado de Qwen3-8B sobre Qwen3-0.6B, desarrollado por MAIN Lab como parte de su serie de benchmarks (Benchmark #009). No es un modelo generativo de propósito general, sino un clasificador de texto que reproduce el juicio del profesor Qwen3-8B sobre cuatro tareas concretas de clasificación: análisis de sentimiento, categorización de temas de noticias, detección de emociones y clasificación de tipos de pregunta. El estudiante nunca vio etiquetas gold: aprendió únicamente de las respuestas del profesor sobre 12.000 textos sin etiquetar.

La relevancia del modelo reside en su relación coste-rendimiento: con 596 millones de parámetros (13,7 veces menos que el profesor) y 1,1 GB de memoria en inferencia, alcanza o supera al profesor en tres de las cuatro tareas, con un tiempo de respuesta de 22 ms por consulta en una T4 frente a los 183 ms del 8B. La destilación se realizó con GPUs gratuitas de Kaggle (2× T4) en unas 2,7 horas de GPU, lo que demuestra que es posible comprimir capacidades específicas de un modelo grande con recursos mínimos.

El modelo mantiene tres de las cuatro habilidades según una regla fijada antes del entrenamiento (estar a menos de 2 puntos del profesor o no mostrar diferencia significativa con McNemar p > 0,05). La cuarta habilidad, sentimiento, se perdió con una caída de 4 puntos respecto al profesor. Es importante subrayar que se trata de destilación de tareas, no de una compresión general del modelo: las capacidades de razonamiento y conocimiento almacenado no se transfirieron a este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), clasificación mediante logits del siguiente token |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; la model card menciona bfloat16 para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamaño del repositorio | 2,4 GB |
| Pipeline | text-classification |
| Tareas soportadas | sentiment, topic, emotion, qtype |
| Memoria en inferencia | 1,1 GB |
| Latencia por respuesta (T4) | 22 ms |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y se somete a un ajuste fino completo (full fine-tune) con los embeddings congelados. La clasificación no se realiza con una cabeza dedicada, sino leyendo los logits del siguiente token correspondientes a los tokens de cada etiqueta, usando los prompts few-shot bloqueados en `prompts.json`. El profesor es Qwen3-8B en fp16 y sin modo de razonamiento (no thinking), que puntuó cada clase sobre 12.000 textos sin etiquetar (3.000 por habilidad).

La función de pérdida combina una divergencia KL con temperatura T=2 entre las distribuciones del profesor y del estudiante sobre los tokens de clase, más un término de entropía cruzada de peso 0,2 sobre la clase predicha por el profesor. Se entrenó durante 3 épocas con learning rate 3e-5 en fp16 sobre 2× T4, con un coste total aproximado de 2,7 horas de GPU. No se usaron etiquetas gold en ningún momento del entrenamiento; los conjuntos de test oficiales (SST-2, AG News, dair-ai/emotion, TREC vía SetFit/TREC-QC) solo se emplearon para evaluación.

## Capacidades

- Clasificación de sentimiento (positivo/negativo) sobre textos tipo SST-2.
- Clasificación de temas de noticias (AG News): mundo, deportes, negocios, ciencia y tecnología.
- Detección de emociones (dair-ai/emotion): tristeza, alegría, amor, enfado, miedo y sorpresa.
- Clasificación de tipo de pregunta (TREC): descripción, entidad, numérica, humana, localización y abreviatura.
- Inferencia mediante lectura de logits del siguiente token, no mediante generación de texto libre.
- Requiere el uso de los prompts few-shot exactos de `prompts.json` para un funcionamiento correcto.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de código.
- Capacidades multilingües: no disponible (la model card no especifica idiomas; los tests son en inglés).

## Casos de uso

- Moderación de comentarios en foros y redes: clasificación rápida de sentimiento y emoción por comentario con 22 ms de latencia en T4, adecuada para filtrado en tiempo real a gran volumen.
- Enrutamiento de tickets de soporte: la clasificación de tipo de pregunta (TREC) permite dirigir consultas a colas especializadas (entidad, numérica, localización) sin coste de un modelo grande.
- Etiquetado automático de noticias: categorización de titulares y cuerpos en las cuatro clases de AG News para pipelines de agregación de contenido.
- Análisis de opiniones de producto: detección de sentimiento positivo/negativo sobre reseñas a escala, con la salvedad de que la habilidad de sentimiento es la que peor retuvo respecto al profesor.
- Monitorización de salud mental en texto: clasificación de emociones en mensajes de usuarios para sistemas de alerta temprana, con la advertencia de que la emoción es difícil para todos los modelos de esta comparativa (el profesor acierta un 50 %).
- Preetiquetado para anotación humana: uso del modelo como primer paso de etiquetado en proyectos de NLP, reduciendo el trabajo manual antes de la revisión por anotadores.
- Clasificación en dispositivos con recursos limitados: con 1,1 GB de memoria y 596 M de parámetros, cabe en GPUs de consumo y en entornos de borde para tareas de clasificación de texto en streaming.

## Benchmarks y rendimiento

Resultados sobre conjuntos de test oficiales, según la model card:

| Test (conjunto oficial) | Qwen3-8B | 8B en 4-bit | 0.6B antes | Este modelo | ¿Retenido? |
|---|---|---|---|---|---|
| Sentimiento (SST-2, 872) | 94,0 | 93,1 | 88,2 | 90,0 | no (−4,0) |
| Tema de noticias (AG News, 1.000) | 87,8 | 87,1 | 67,3 | 86,8 | sí |
| Emoción (dair-ai, 1.000) | 49,7 | 45,8 | 34,7 | 53,3 | sí, supera al profesor (p = 0,004) |
| Tipo de pregunta (TREC, 500) | 78,2 | 79,4 | 69,2 | 77,8 | sí |
| Memoria | 15,6 GB | 5,7 GB | 1,1 GB | 1,1 GB | |
| Tiempo por respuesta (T4) | 183 ms | 200 ms | 22 ms | 22 ms | |

Resultados adicionales de la parte 2 (habilidades más difíciles, no incluidas en este modelo, mismo profesor y receta):

| Test | Profesor (Qwen3-8B) | Este modelo (0.6B destilado) | ¿Retenido? |
|---|---|---|---|
| Lógica (MNLI) | 81,2 | 77,7 | no |
| Sentido común (CommonsenseQA) | 81,0 | 56,3 | no |
| Lectura (BoolQ) | 86,0 | 78,5 | no |

En la parte 2 no se retuvo ninguna de las tres habilidades, aunque hubo mejoras notables frente al 0.6B sin entrenar (por ejemplo, +23 puntos en lógica).

## Requisitos de hardware

- VRAM estimada: 1,1 GB en inferencia según la model card (bfloat16).
- GPU utilizadas en el entrenamiento: 2× T4 (Kaggle, gratuitas).
- Cabe en GPUs de consumo: sí, con 1,1 GB de memoria cabe en cualquier GPU consumer moderna (RTX 3060, 4060, 4090) e incluso en iGPUs con suficiente memoria compartida.
- Despliegue: la model card solo documenta uso con `transformers` (`AutoModelForCausalLM` en bfloat16). No se mencionan vLLM, llama.cpp, Ollama ni TGI; dado que la clasificación se lee de logits y no de generación, estos motores no son directamente aplicables sin adaptación.
- Latencia: 22 ms por respuesta en T4, idéntica al 0.6B sin entrenar.
- Throughput: no disponible de forma explícita; con 22 ms por consulta en T4 se puede estimar un orden de decenas de consultas por segundo por GPU, pero no se ha publicado una cifra oficial.

## Comparativa con modelos similares

| Modelo | Parámetros | Memoria | Latencia (T4) | Sentimiento (SST-2) | Tema (AG News) | Emoción | Tipo pregunta (TREC) | Licencia |
|---|---|---|---|---|---|---|---|---|
| Este modelo (0.6B destilado) | 596 M | 1,1 GB | 22 ms | 90,0 | 86,8 | 53,3 | 77,8 | Apache-2.0 |
| Qwen3-8B (profesor) | 8 B | 15,6 GB | 183 ms | 94,0 | 87,8 | 49,7 | 78,2 | Apache-2.0 |
| Qwen3-8B en 4-bit | 8 B | 5,7 GB | 200 ms | 93,1 | 87,1 | 45,8 | 79,4 | Apache-2.0 |
| Qwen3-0.6B sin destilar | 596 M | 1,1 GB | 22 ms | 88,2 | 67,3 | 34,7 | 69,2 | Apache-2.0 |

La comparativa se limita a las variantes del propio ecosistema Qwen3 porque la model card no ofrece referencias a otros modelos de clasificación. Frente al 0.6B sin entrenar, la destilación aporta mejoras de 19,5 puntos en tema, 18,6 en emoción y 8,6 en tipo de pregunta, a coste de memoria y latencia idénticos.

## Limitaciones y advertencias

- Es destilación de tareas, no una compresión general del modelo: solo ha aprendido cuatro habilidades concretas y con los prompts exactos de `prompts.json`. Fuera de ese formato, el rendimiento no está garantizado.
- La habilidad de sentimiento no se retuvo: cae 4 puntos respecto al profesor (90,0 frente a 94,0) y no cumple el criterio de retención fijado.
- La detección de emoción es intrínsecamente difícil en este dominio: incluso el profesor acierta solo un 50 %, por lo que el 53,3 del estudiante debe interpretarse con cautela.
- No transfiere razonamiento ni conocimiento almacenado: en lógica, sentido común y lectura no retuvo ninguna habilidad (parte 2 del benchmark), aunque mejoró sobre el 0.6B base.
- No es un modelo generativo: no debe usarse para generar texto, código ni para tareas de agente o tool calling.
- Idiomas soportados no especificados; los conjuntos de evaluación son en inglés, por lo que el comportamiento en castellano es desconocido.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Sesgos: no se documentan análisis de sesgo en la model card; al entrenarse sobre textos de SST-2, AG News, dair-ai/emotion y TREC, hereda los sesgos de esos corpus.
- Licencia Apache-2.0, igual que Qwen3, lo que permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los términos de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (creado en diciembre de 2026) sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MAIN-Lab/qwen3-0.6b-distill-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio MAIN Lab (código y notebook en `shrink/`): no disponible como URL directa en la información proporcionada
- Paper: no disponible
- Demo: no disponible
