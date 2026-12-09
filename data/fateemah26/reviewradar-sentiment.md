# fateemah26/reviewradar-sentiment

## Resumen

ReviewRadar sentiment es un modelo de clasificación de sentimiento en tres clases (negativo, neutro, positivo) desarrollado por fateemah26, pensado para reseñas y comentarios de clientes que mezclan inglés y roman urdu (urdu escrito con caracteres latinos, por ejemplo "product bohat acha hai"). Se obtiene mediante fine-tuning de `cardiffnlp/twitter-xlm-roberta-base-sentiment`, un XLM-RoBERTa-base ya entrenado para sentimiento multilingüe en tuits, y resuelve el problema de clasificar texto code-mixed que los modelos monolingües o los baselines clásicos tratan con menor precisión.

El modelo tiene 278.045.955 parámetros (arquitectura transformer encoder de tipo XLM-RoBERTa-base) y una longitud de contexto de 128 tokens, fijada en el entrenamiento mediante `max_length=128`. Su relevancia actual es acotada: es un experimento académico de un autor individual, con 33 descargas y 1 like en el momento de la consulta, y su rendimiento (macro F1 de 0,677 en el conjunto de test) supera solo moderadamente a un baseline TF-IDF con regresión logística (0,637).

No es un modelo generativo ni un LLM: es un clasificador discriminativo de una sola etiqueta por texto. Por tanto, su utilidad es la de un componente ligero de análisis de sentimiento dentro de pipelines de procesamiento de feedback, no la de un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, XLM-RoBERTa-base (fine-tune de `cardiffnlp/twitter-xlm-roberta-base-sentiment`) |
| Parametros totales | 278.045.955 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; al ser safetensors, admite cuantizacion a int8/fp16 con herramientas estandar, no verificada) |
| Idiomas soportados | Ingles (en) y roman urdu (ur, urdu en alfabeto latino) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un XLM-RoBERTa-base (encoder transformer) con una cabeza de clasificacion de tres clases sobre el token especial de pooling. El punto de partida es un checkpoint ya ajustado para sentimiento en tuits multilingues, lo que aporta representaciones previas utiles para texto informal. El autor congelo la capa de embeddings de 250.000 tokens (86 millones de los 278 millones de parametros entrenables) para que el entrenamiento cupiera en 7 GB de RAM; se entrenaron, por tanto, aproximadamente 192 millones de parametros.

Los datos de entrenamiento combinan 19.435 filas del UCI Roman Urdu Data Set (ya con etiquetas positivo/negativo/neutro) y 5.998 resenas de Amazon en ingles muestreadas de forma balanceada, con mapeo de estrellas a etiquetas (1-2 negativo, 3 neutro, 4-5 positivo). El preprocesado incluye minusculizacion, eliminacion de URL y menciones, normalizacion de variantes ortograficas del roman urdu (por ejemplo, nhi/nai a nahi, bht a bohat) y eliminacion de duplicados, textos con etiquetas contradictorias y textos de menos de 3 caracteres. El split es 80/10/10 estratificado por idioma y etiqueta.

El entrenamiento se realizo con el `Trainer` de Hugging Face sobre CPU: 2 epocas, learning rate 2e-5, batch size 32, warmup del 10 %, weight decay 0,01 y longitud maxima de 128 tokens. La seleccion de la mejor epoca se hizo por macro F1 de validacion. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica adicional; es un fine-tuning supervisado convencional.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) de resenas y comentarios de cliente.
- Manejo de texto code-mixed ingles y roman urdu dentro de la misma frase o resena.
- Clasificacion de texto corto y de longitud media (hasta 128 tokens).
- Integracion directa con el pipeline `text-classification` de transformers.
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles (segun los tags del repositorio).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No soporta urdu en alfabeto arabe ni idiomas distintos del ingles y el roman urdu.
- Asignacion de una unica etiqueta global por texto; no hace analisis por aspectos (el autor menciona una vista por aspectos en la demo que divide resenas mixtas en clausulas, pero no forma parte del modelo).

## Casos de uso

- Analisis de sentimiento masivo de resenas de producto en plataformas de comercio electronico del sur de Asia: el modelo procesa lotes de resenas en roman urdu e ingles y devuelve una etiqueta por resena, lo que permite agregar la satisfaccion por producto o categoria sin coste de LLM.
- Monitorizacion de comentarios en redes sociales: con 278 millones de parametros y contexto de 128 tokens, se puede desplegar en CPU para clasificar flujos de comentarios cortos en tiempo casi real.
- Enrutamiento de tickets de soporte: las resenas o mensajes negativos se pueden derivar automaticamente a un equipo de atencion prioritaria, usando la etiqueta como senal de triaje previa a la revision humana.
- Extraccion de senales de calidad en encuestas abiertas: las respuestas de texto libre en ingles o roman urdu se etiquetan para calcular el Net Promoter Score aproximado o la distribucion de sentimiento por segmento.
- Filtrado previo en pipelines de analitica de feedback: el clasificador reduce el volumen que llega a un LLM generativo, que solo procesaria los casos neutros o ambiguos, bajando coste y latencia.
- Investigacion sobre procesamiento de texto code-mixed: sirve como punto de comparacion reproducible frente a baselines TF-IDF y DistilBERT multilingue en el mismo split, util para estudios academicos de NLP de bajo recursos.
- Moderacion asistida de comunidades: como senal de primera pasada para marcar comentarios negativos, siempre con revision humana dado el riesgo de sesgo documentado por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre un test de 2.544 resenas, el mismo split para todos los modelos:

| Modelo | Accuracy | Macro F1 | Macro F1 (ingles) | Macro F1 (roman urdu) |
|---|---|---|---|---|
| TF-IDF + regresion logistica (baseline) | 0,637 | 0,637 | 0,625 | 0,633 |
| DistilBERT multilingue fine-tuned | 0,649 | 0,647 | 0,665 | 0,635 |
| XLM-RoBERTa twitter-sentiment fine-tuned (final) | 0,679 | 0,677 | 0,692 | 0,666 |

F1 por clase del modelo final:

| Modelo | Negativo | Neutro | Positivo |
|---|---|---|---|
| TF-IDF + regresion logistica | 0,608 | 0,629 | 0,676 |
| DistilBERT multilingue fine-tuned | 0,609 | 0,660 | 0,673 |
| XLM-RoBERTa twitter-sentiment fine-tuned (final) | 0,644 | 0,681 | 0,707 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es un clasificador y no aplica a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (278 millones de parametros a 4 bytes); en fp16, unos 0,56 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU (el autor entreno en CPU con 7 GB de RAM).
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con Text Embeddings Inference; para uso individual, cualquier GPU con 2 GB o mas de VRAM es suficiente.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (declarado compatible), endpoints de Hugging Face y servidores de inferencia estandar de transformers. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU y decenas de milisegundos por lote en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReviewRadar sentiment (este modelo) | 278 M | 128 tokens | 0,677 | No disponible | Hugging Face, 33 descargas |
| DistilBERT multilingue fine-tuned (comparado por el autor) | No disponible | No disponible | 0,647 | No disponible | No disponible |
| TF-IDF + regresion logistica (baseline del autor) | No aplica | No aplica | 0,637 | No disponible | Codigo del autor |
| `cardiffnlp/twitter-xlm-roberta-base-sentiment` (modelo base) | 278 M | 128 tokens (tipico) | No evaluado en este test | No disponible | Hugging Face, ampliamente usado |

No se dispone de datos para comparar con clasificadores de sentimiento comerciales o con otros modelos especificos para roman urdu; esa comparativa no esta disponible.

## Limitaciones y advertencias

- Los datos de roman urdu provienen de comentarios de redes sociales (politica, religion, deporte, entretenimiento), no de resenas de producto; el rendimiento en resenas al estilo Daraz puede ser inferior al 0,677 de test.
- La clase neutra es la mas dificil: la mayoria de errores confunden neutro con positivo o negativo, en parte por etiquetas de origen inconsistentes.
- El sarcasmo y las resenas mixtas (buena calidad pero entrega tardia) reciben una unica etiqueta global, lo que pierde matiz.
- El urdu en alfabeto arabe y otros idiomas no estaban en los datos de entrenamiento y no estan soportados.
- Las resenas de Amazon en ingles con 3 estrellas son a menudo genuinamente mixtas, por lo que el mapeo a "neutro" es ruidoso.
- Riesgo de sesgo: las etiquetas de roman urdu proceden de un unico dataset con anotacion tipo crowdsourcing, con ruido y temas que pueden sesgar predicciones hacia ciertos nombres, lugares o grupos.
- Diferencias de ortografia, dialecto y jerga entre regiones degradan las predicciones para usuarios que escriben de forma distinta a los datos de entrenamiento.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial es posible; hay que contactar con el autor antes de usarlo en produccion.
- Riesgo de alucinacion no aplica (no genera texto), pero si de falsos positivos y negativos en la clasificacion.
- No debe usarse de forma autonoma para decisiones sobre personas (moderacion, bloqueo de clientes); el autor recomienda usarlo para resumir volumenes grandes de feedback con revision humana de los casos importantes.
- El modelo es un experimento de un autor individual con muy poca adopcion (33 descargas); no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fateemah26/reviewradar-sentiment
- Demo en Streamlit: https://reviewradar-sentiment.streamlit.app
- Codigo del proyecto en GitHub: https://github.com/khatabfatima26/Week-5-ReviewRadar
- Script de preprocesado: https://github.com/khatabfatima26/Week-5-ReviewRadar/blob/main/src/preprocess.py
- Modelo base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- Dataset UCI Roman Urdu: https://archive.ics.uci.edu/dataset/458/roman+urdu+data+set
- Dataset Amazon reviews multi (ingles): https://huggingface.co/datasets/SetFit/amazon_reviews_multi_en
