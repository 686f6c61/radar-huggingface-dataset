# bohdanhapak/emotion-xlmr-en-zeroshot

## Resumen

Emotion-xlmr-en-zeroshot es un modelo de clasificación de texto desarrollado por bohdanhapak (FEI TUKE) que identifica seis emociones básicas —tristeza, alegría, amor, ira, miedo y sorpresa— en textos en inglés y eslovaco. Se construye mediante ajuste fino (fine-tuning) del encoder multilingüe FacebookAI/xlm-roberta-base sobre el conjunto de datos dair-ai/emotion, que contiene únicamente anotaciones en inglés.

El interés del modelo reside en su planteamiento de transferencia zero-shot: se entrena exclusivamente con datos en inglés y se evalúa su capacidad de generalizar a eslovaco sin ejemplos etiquetados en ese idioma. Forma parte de un proyecto de fin de grado sobre detección de toxicidad en dos niveles, donde este clasificador constituye el segundo nivel, centrado en el espectro emocional.

Con 278 millones de parámetros, arquitectura transformer encoder y licencia MIT, es un modelo ligero y desplegable en hardware modesto. No obstante, su publicación es muy reciente (diciembre de 2026), cuenta con cero descargas y carece de métricas de evaluación publicadas, por lo que debe considerarse un artefacto de investigación más que un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.048.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo estandar de XLM-RoBERTa base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | en, sk |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (6 clases de emocion) |
| Tamano del repositorio | 1,1 GB |
| Modelo base | FacebookAI/xlm-roberta-base |
| Dataset de entrenamiento | dair-ai/emotion (solo ingles) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura XLM-RoBERTa base, un transformer encoder con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado de forma multilingue sobre corpus en un centenar de idiomas. Sobre ese backbone se anade una cabeza de clasificacion para las seis etiquetas de emocion del dataset dair-ai/emotion, y se ajusta el conjunto del modelo.

El entrenamiento se realizo exclusivamente con datos en ingles, con una tasa de aprendizaje de 2e-5, tamano de lote 16, 3 epocas y semilla 42. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineacion como RLHF o DPO, algo esperable en un modelo de clasificacion de este tamano. La innovacion principal es metodologica: la evaluacion de la transferencia zero-shot del ingles al eslovaco, aprovechando el preentrenamiento multilingue de XLM-RoBERTa para transferir la tarea sin datos etiquetados en el idioma destino.

## Capacidades

- Clasificacion de texto en seis emociones: sadness, joy, love, anger, fear y surprise.
- Transferencia zero-shot del ingles al eslovaco, sin entrenamiento especifico en eslovaco.
- Procesamiento de textos de hasta 512 tokens por muestra.
- Inferencia por lotes mediante la libreria transformers.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No soporta vision, audio ni generacion de texto libre.

## Casos de uso

- Analisis de sentimiento emocional en redes sociales: clasificar publicaciones en ingles o eslovaco en una de las seis emociones para monitorizar la reaccion publica ante eventos, aprovechando la ventana de 512 tokens para capturar mensajes completos.
- Moderacion de contenido como segundo nivel de un sistema de toxicidad: tal como plantea el proyecto original, usar el modelo para caracterizar el perfil emocional de comentarios que ya han pasado un primer filtro de toxicidad.
- Investigacion en transferencia cross-lingual: emplear el modelo como referencia para estudiar hasta que punto un clasificador entrenado solo en ingles generaliza a eslovaco, comparando sus predicciones con anotaciones humanas.
- Enriquecimiento de datasets de opinion de clientes: etiquetar automaticamente resenas en ingles con la emocion dominante para segmentar el feedback por tono emocional antes de un analisis cualitativo.
- Deteccion temprana de crisis en foros: identificar mensajes con alta probabilidad de sadness o fear en comunidades en linea para derivarlos a revision humana, dado el bajo coste de inferencia del modelo.
- Prototipado rapido de pipelines de NLP: integrar el modelo via pipeline de transformers en un prototipo de analisis emocional con pocos recursos de GPU, gracias a sus 278 millones de parametros y su licencia MIT permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1 ni comparaciones con otros clasificadores, ni en ingles ni en eslovaco.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos mas overhead de activaciones; alrededor de 2 GB en total para lotes pequenos.
- VRAM estimada en fp16: aproximadamente 0,6 GB de pesos, factible en GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, endpoints de Hugging Face; la cuantizacion a GGUF para llama.cpp no esta documentada por el autor.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera un throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| bohdanhapak/emotion-xlmr-en-zeroshot | 278 M | 512 | en, sk | MIT | no |
| FacebookAI/xlm-roberta-base (base sin ajustar) | 278 M | 512 | multilingue | MIT | no aplica (no es clasificador) |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | en | MIT | no disponible en esta ficha |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 | en | Apache 2.0 | no disponible en esta ficha |

La comparativa con alternativas populares de clasificacion emocional se basa en caracteristicas generales; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de metricas de evaluacion: no hay evidencia publicada de su exactitud ni en ingles ni en eslovaco.
- Entrenamiento solo en ingles: el rendimiento en eslovaco depende de la transferencia zero-shot y puede degradarse en expresiones idiomaticas o vocabulario especifico.
- Modelo con cero descargas y cero likes: no ha sido validado por la comunidad.
- Riesgo de clasificaciones erroneas en textos ambiguos, ironicos o con emociones mixtas, comun en clasificadores de seis clases.
- El dataset dair-ai/emotion es de dominio general y puede introducir sesgos en la distribucion de emociones segun genero, edad o registro.
- No apto para diagnostico clinico ni para decisiones automatizadas de alto impacto sobre personas.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias de ningun tipo.
- Sin soporte documentado de cuantizacion GGUF ni de despliegue en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohdanhapak/emotion-xlmr-en-zeroshot
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/dair-ai/emotion
