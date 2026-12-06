# kuushhh/yelp-sentiment-roberta

## Resumen

yelp-sentiment-roberta es un modelo de clasificación de sentimiento binario obtenido mediante fine-tuning de FacebookAI/roberta-base sobre el conjunto UCI Sentiment Labelled Sentences, en su partición de reseñas de Yelp. Lo desarrolla el usuario kuushhh y está pensado para etiquetar frases de opinión como `negative` o `positive`, no documentos completos. Con 124,6 millones de parámetros y una arquitectura transformer encoder estándar, su interés práctico reside en el tamaño reducido (0,6 GB de repositorio) y en que incluye una exportación ONNX lista para ejecutarse en navegador con transformers.js.

El modelo es deliberadamente pequeño y especializado: se entrenó con solo 995 frases, lo que lo convierte en un clasificador ligero para tareas de análisis de opiniones a nivel de oración, filtrado de reseñas o preetiquetado en pipelines de anotación. No es un modelo generativo ni soporta conversación, tool calling ni razonamiento multi-paso; es un encoder con una cabeza de clasificación de dos clases.

Su relevancia actual es la de un baseline barato y desplegable en el edge: permite clasificar sentimiento en el cliente sin enviar texto a un servidor, con una latencia de milisegundos en CPU. La contrapartida es una cobertura limitada (solo inglés, solo dos clases, dominio de reseñas) y un volumen de entrenamiento muy pequeño que condiciona su robustez fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de clasificación de secuencia |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite de posición de RoBERTa base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (existe exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (carpeta `onnx/`) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con vocabulario BPE de 50.265 tokens y embeddings posicionales absolutos hasta 512 posiciones. Sobre ese backbone se añade una cabeza de clasificación lineal con dos etiquetas (`negative`, `positive`) y se realiza un fine-tuning supervisado de clasificación.

Los datos de entrenamiento son 995 frases del conjunto UCI Sentiment Labelled Sentences (partición Yelp), un dataset de reseñas de restaurantes etiquetadas manualmente. No se documenta en la model card el uso de RLHF, DPO ni aumentación de datos, ni el número de épocas, learning rate o composición exacta del conjunto. La validación reportada es una validación cruzada de 30 folds sobre las mismas 995 frases, además de evaluaciones de generalización sobre Amazon (982 frases) e IMDb (995 frases), ambos no vistos durante el entrenamiento.

No se describe ninguna innovación técnica adicional (atención lineal, decodificación especulativa, destilación) más allá del fine-tuning estándar y la exportación a ONNX para inferencia en navegador.

## Capacidades

- Clasificación de sentimiento binaria a nivel de oración o frase corta, con etiquetas `negative` y `positive`.
- Inferencia en navegador mediante la exportación ONNX incluida en la carpeta `onnx/` y transformers.js.
- Procesamiento de texto en inglés exclusivamente.
- Integración con la librería transformers y con text-embeddings-inference según los tags del repositorio.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think.
- No ofrece salida de probabilidades calibradas documentada más allá de la softmax de la cabeza de clasificación.

## Casos de uso

- Moderación y filtrado de reseñas en el cliente: al ejecutarse vía ONNX en el navegador, permite marcar reseñas negativas antes de enviarlas al backend, reduciendo carga de servidor y preservando la privacidad del texto del usuario.
- Preetiquetado en pipelines de anotación: sirve como primer clasificador para triar grandes volúmenes de reseñas y dirigir solo las ambiguas a anotadores humanos, gracias a su bajo coste por inferencia.
- Análisis de opiniones a nivel de frase: útil para extraer la polaridad de oraciones individuales dentro de una reseña larga y agregar después por documento.
- Monitorización de satisfacción en plataformas de restauración: clasificación por lotes de reseñas nuevas para generar métricas de sentimiento diarias con un modelo de 0,6 GB desplegable en CPU.
- Enrutado de tickets de soporte: las quejas marcadas como negativas pueden dirigirse a un flujo prioritario, usando el modelo como señal barata en lugar de un LLM generativo.
- Filtro de calidad en datasets de entrenamiento: descartar o etiquetar automáticamente ejemplos de sentimiento en corpus de reseñas antes de usarlos para entrenar modelos mayores.
- Demo educativa de despliegue edge: ejemplo reproducible de fine-tuning de RoBERTa y exportación ONNX para enseñanza de NLP aplicado.

## Benchmarks y rendimiento

| Evaluación | Frases | Accuracy | Intervalo 95 % |
|---|---|---|---|
| Yelp, validación cruzada de 30 folds | 995 | 96,1 % | ver informe (no disponible) |
| Amazon (no visto) | 982 | 93,4 % | 0,917–0,948 |
| IMDb (no visto) | 995 | 92,6 % | 0,908–0,940 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible, lo cual es esperable en un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB; en fp16, alrededor de 0,25 GB.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, e incluso en CPU sin GPU dedicada.
- GPU recomendadas para lotes grandes: A100 o H100 solo si se necesita throughput masivo; para uso normal, una RTX 4090 o una T4 son más que suficientes.
- Despliegue posible con transformers (PyTorch), ONNX Runtime, transformers.js en navegador y text-embeddings-inference según los tags del repositorio.
- No se documentan latencia ni throughput medidos; por el tamaño del modelo, se espera latencia de milisegundos por frase en CPU moderna y throughput de miles de frases por segundo en GPU para lotes grandes, aunque estas cifras no están confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yelp-sentiment-roberta | 124,6 M | 512 tokens | Clasificación de sentimiento binaria (en) | MIT | Hugging Face, ONNX |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Clasificación de sentimiento en 3 clases (en) | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Clasificación de sentimiento binaria (en) | Apache 2.0 | Hugging Face |
| finiteautomata/bertweet-base-sentiment-analysis | ~135 M | 128 tokens | Clasificación de sentimiento en 3 clases (en, redes sociales) | MIT | Hugging Face |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; no se han publicado métricas cruzadas en la model card.

## Limitaciones y advertencias

- Entrenado con solo 995 frases, por lo que la generalización fuera del dominio de reseñas de restaurantes es incierta pese a las cifras reportadas en Amazon e IMDb.
- Solo admite inglés; cualquier texto en otro idioma producirá predicciones sin garantía.
- Clasificación binaria: no distingue neutro ni intensidad del sentimiento, lo que puede forzar etiquetas en frases ambiguas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en frases con negación, ironía o sarcasmo, habituales en reseñas.
- El límite de 512 tokens implica truncamiento en reseñas largas; la clasificación es a nivel de oración, no de documento completo.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio concreto antes de producción.
- No se documentan sesgos demográficos ni de dominio; al provenir de un dataset pequeño y de un único tipo de reseña, puede heredar sesgos de ese corpus.
- La fecha de creación del repositorio (diciembre de 2026) es posterior a la fecha actual de consulta habitual; verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kuushhh/yelp-sentiment-roberta
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset UCI Sentiment Labelled Sentences: https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Repositorio de RoBERTa (paper): https://arxiv.org/abs/1907.11692
