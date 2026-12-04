# Danish0411/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificacion de texto obtenido mediante fine-tuning de distilbert-base-uncased, publicado por el usuario Danish0411 en Hugging Face. El nombre sugiere un ajuste sobre el corpus de resenas de critica cinematografica Rotten Tomatoes, aunque la model card no documenta explicitamente el dataset de entrenamiento ni la tarea concreta (probablemente analisis de sentimiento binario o clasificacion de resenas positivas/negativas).

Se trata de un modelo encoder-only de la familia DistilBERT, con 66.955.010 parametros totales y un tamano de repositorio de 1,3 GB. Al derivar de distilbert-base-uncased, hereda la arquitectura transformer de 6 capas con destilacion de conocimiento respecto a BERT-base, lo que lo hace ligero y apto para inferencia en CPU o GPUs de gama baja.

La relevancia de este modelo es limitada: cuenta con 31 descargas, 0 likes y una model card generada automaticamente por el Trainer de Hugging Face sin resultados de evaluacion, sin descripcion de datos y sin metricas declaradas. Es un artefacto de experimentacion mas que un modelo listo para produccion, aunque puede servir como ejemplo de fine-tuning de clasificadores ligeros o como base para tareas de analisis de sentimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de distilbert-base-uncased; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles, por lo que se asume ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder-only de 6 capas y 66 millones de parametros obtenido por destilacion de conocimiento a partir de BERT-base. DistilBERT reduce el numero de capas a la mitad y conserva aproximadamente el 97% del rendimiento de BERT en tareas de comprension del lenguaje, con una velocidad de inferencia un 60% superior. Al ser un modelo encoder-only, no genera texto: produce representaciones contextuales que se pasan a una cabeza de clasificacion sobre el token [CLS].

Los hiperparametros de entrenamiento documentados en la model card son: learning rate 2e-05, batch size de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 2 epocas. Se desconoce el dataset exacto (la model card indica "unknown dataset"), el numero de tokens de entrenamiento, la composicion del corpus y si hubo etapas de RLHF o DPO (improbable en un clasificador de este tamano). Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto: el modelo emite logits sobre clases de clasificacion (presumiblemente sentimiento positivo/negativo en resenas), aunque el numero exacto de etiquetas no esta documentado.
- Analisis de sentimiento en ingles: por herencia del modelo base uncased y del nombre del repositorio, se orienta a resenas de critica cinematografica.
- Extraccion de representaciones: al ser un encoder, puede usarse para obtener embeddings contextuales de frases o documentos cortos.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta agentes ni planificacion.
- No dispone de capacidades multimodales (vision, audio) ni de modo thinking.
- Capacidades multilingues: no documentadas; el modelo base es unicamente en ingles.

## Casos de uso

- Clasificacion de resenas de cine: el modelo puede etiquetar resenas de peliculas como positivas o negativas, aprovechando su ajuste sobre un corpus presumiblemente extraido de Rotten Tomatoes. Adecuado por su bajo coste computacional y su contexto de 512 tokens, suficiente para resenas cortas y medias.
- Moderacion de comentarios en plataformas de critica: filtrado rapido de resenas toxicas o fuera de tematica mediante una segunda cabeza de clasificacion o reutilizando los embeddings del encoder.
- Analisis de sentimiento en pipelines de monitorizacion de marca: procesamiento por lotes de opiniones de usuarios en ingles con latencia baja en CPU, gracias a los 66 millones de parametros.
- Etiquetado semiautomatico de datasets: uso del modelo como anotador debil para preetiquetar grandes volumenes de resenas antes de una revision humana, reduciendo el coste de anotacion.
- Baseline en experimentos academicos: punto de partida para comparar tecnicas de fine-tuning o destilacion en tareas de clasificacion binaria de sentimiento.
- Prototipado rapido de APIs de clasificacion: despliegue con Text Embeddings Inference o endpoints compatibles de Hugging Face para validar un producto de analisis de opiniones antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una lista de resultados vacia y la seccion de resultados de entrenamiento esta en blanco.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (66,9 M de parametros x 4 bytes) y unos 135 MB en fp16. El repositorio ocupa 1,3 GB, lo que sugiere que incluye pesos en multiples precisiones o checkpoints del trainer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; una T4, GTX 1650 o incluso una RTX 3060 permiten inferencia holgada con lotes grandes.
- Cabe en cualquier GPU de consumo actual e incluso en CPU: es un modelo disenado para entornos con recursos limitados.
- Opciones de despliegue: transformers (Pipeline de text-classification), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles de Hugging Face, ONNX Runtime y TorchScript. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput de miles de inferencias por segundo en GPU moderna con lotes pequenos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Danish0411/distilbert-rotten-tomatoes | 66,9 M | 512 (heredado) | Clasificacion de texto | apache-2.0 | Hugging Face, 31 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Modelo base (MLM) | apache-2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Clasificacion de sentimiento | apache-2.0 | Hugging Face, referencia estandar |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | 512 | Clasificacion de sentimiento | apache-2.0 | Hugging Face, muy usado en produccion |

Frente al modelo base, este fine-tuning anade una cabeza de clasificacion, pero carece de evaluacion publicada que permita comparar su calidad con alternativas como el clasificador SST-2 oficial de DistilBERT o los modelos de CardiffNLP. La comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Model card incompleta: no se documenta el dataset de entrenamiento, el numero de clases, las metricas de evaluacion ni los resultados, lo que impide validar su calidad.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir etiquetas incorrectas con alta confianza en dominios distintos al de entrenamiento.
- Sesgos: al derivar de distilbert-base-uncased, hereda los sesgos presentes en los corpus web en ingles utilizados para preentrenar BERT; no se ha realizado ninguna evaluacion de sesgo documentada.
- Limitacion de idioma: el modelo base es uncased en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Limitacion de contexto: la ventana de 512 tokens trunca resenas largas, lo que puede degradar la clasificacion de documentos extensos.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un uso en produccion.
- Caveat para produccion: con 31 descargas y 0 likes, el modelo no tiene validacion comunitaria; se recomienda evaluarlo contra un conjunto de test propio antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danish0411/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
