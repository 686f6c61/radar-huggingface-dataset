# azzan03/distilbert-rotten-tomatoes

## Resumen

`azzan03/distilbert-rotten-tomatoes` es un modelo de clasificacion de texto basado en DistilBERT, afinado por el usuario azzan03 sobre el dataset `cornell-movie-review-data/rotten_tomatoes` para predecir el sentimiento (positivo o negativo) de resenas de cine en ingles. El modelo parte del checkpoint `distilbert/distilbert-base-uncased` y se distribuye en formato safetensors con la libreria `transformers`, con un total de 66.955.010 parametros de pesos completos.

Se trata de un afinado ligero: 8.530 ejemplos de entrenamiento durante dos epocas, con batch de 8 por dispositivo y tasa de aprendizaje 2e-5. Su relevancia es acotada pero practica: es un ejemplo minimo y reproducible de clasificacion binaria de sentimiento con un encoder compacto, util como linea base en tareas de analisis de opinion en dominio cinematografico y como referencia de bajo coste computacional.

Al ser un modelo derivado de DistilBERT y publicar licencia Apache 2.0, puede desplegarse sin restricciones de uso comercial conocidas, aunque su dominio de aplicacion esta explicitamente limitado a resenas de cine en ingles y el autor advierte de que el rendimiento en otros dominios no se ha evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, sin sesgo de embeddings) |
| Parametros totales | 66.955.010 (pesos completos segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (configuracion estandar de DistilBERT; no explicitada en la model card) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en FP32) |
| Idiomas soportados | ingles (segun la model card; el campo `language` del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Dataset de afinado | cornell-movie-review-data/rotten_tomatoes |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamano del repo | 1,6 GB |
| Descargas / likes | 52 descargas / 0 likes |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder derivado por destilacion de BERT-base: conserva 6 de las 12 capas, emplea embeddings sin sesgo y reduce el numero de parametros alrededor de un 40 % respecto a BERT-base manteniendo aproximadamente el 97 % de su rendimiento en tareas de comprension. El modelo hereda el vocabulario `uncased` (en minusculas) y produce una representacion contextual de la secuencia de entrada que, tras la capa de pooling, alimenta una cabeza de clasificacion.

El afinado se realizo sobre el conjunto de entrenamiento de `rotten_tomatoes` (8.530 ejemplos) durante 2 epocas, con batch de 8 por dispositivo y tasa de aprendizaje de 2e-5. La tarea es de clasificacion binaria: la etiqueta 0 corresponde a sentimiento negativo y la 1 a sentimiento positivo. La model card no documenta tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal; tampoco se indica la composicion exacta del dataset mas alla del corpus de resenas de cine del que procede.

## Capacidades

- Clasificacion binaria de sentimiento (negativo / positivo) en resenas de cine en ingles.
- Inferencia sobre secuencias de entrada en minusculas propias del tokenizador `uncased` de DistilBERT.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con `text-embeddings-inference` (tag del Hub) y con endpoints compatibles (tag `endpoints_compatible`), lo que permite desplegarlo como servicio gestionado o autogestionado.
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento extendido, vision ni audio.
- Capacidad multilingue: limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Clasificacion de resenas de cine en un catalogo o base de datos de critica: el modelo puede puntuar automaticamente miles de resenas como positivas o negativas y agregar el resultado en puntuaciones de sentimiento por pelicula.
- Analisis de opinion para estudios de mercado en el sector audiovisual: procesar criticas de espectadores y detectar la polaridad dominante tras un estreno, usando un encoder de 66,9 M de parametros que cabe en CPU.
- Filtrado previo en pipelines de moderacion o curacion: descartar o priorizar resenas negativas de forma automatica antes de que un equipo humano revise las criticas de una plataforma.
- Linea base para investigacion academica de NLP: comparar tecnicas de afinado, prompt-based learning o modelos mas grandes frente a un baseline simple y reproducible sobre `rotten_tomatoes`.
- Clasificacion de resenas de productos o servicios en un dominio cercano, con la cautela de que el autor no ha evaluado el rendimiento fuera del dominio cinematografico.
- Inferencia de bajo coste en entornos edge o CPU-only: con 66,9 M de parametros y formato safetensors, el modelo puede ejecutarse en servidores sin GPU para tareas de clasificacion en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de exactitud, F1 ni evaluaciones sobre `rotten_tomatoes` (test), y no se dispone de comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 66,9 M de parametros en FP32, el modelo ocupa del orden de 268 MB en memoria (safetensors de ~268 MB); el repositorio total es de 1,6 GB por incluir los pesos del estado junto con el optimizador y otros artefactos de entrenamiento.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090), GPU de datacenter (A100, H100) o incluso CPU; el modelo es lo suficientemente pequeno para inferencia en CPU.
- Cabe en cualquier GPU consumer incluso en FP32; no requiere cuantizacion.
- Opciones de despliegue: `transformers` con `pipeline`, `text-embeddings-inference` (soportado segun los tags del Hub) y endpoints compatibles. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `azzan03/distilbert-rotten-tomatoes` | 66,9 M | 512 tokens (estandar DistilBERT) | Clasificacion binaria de sentimiento en resenas de cine | Ingles | Apache 2.0 | Hugging Face Hub |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | Clasificacion de sentimiento general en ingles | Ingles | Apache 2.0 | Hugging Face Hub |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 tokens | Clasificacion de sentimiento en tres clases | Multicultural (ingles principal) | MIT | Hugging Face Hub |
| `lxyuan/distilbert-base-multilingual-cased-sentiments-stsentiment` | ~135 M | 512 tokens | Clasificacion de sentimiento multilingue | Multiples idiomas | Apache 2.0 | Hugging Face Hub |

Nota: no se dispone de datos de benchmarks para `azzan03/distilbert-rotten-tomatoes`, por lo que la comparacion se limita a parametros, contexto, tarea, licencia y disponibilidad; no se puede afirmar rendimiento relativo.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el rendimiento en dominios distintos de las resenas de cine no se ha evaluado.
- Entrenado unicamente en ingles; no se garantiza un comportamiento correcto con textos en castellano u otros idiomas.
- Clasificacion binaria (positivo / negativo): no distingue neutralidad ni intensidad del sentimiento.
- Sesgos conocidos: no documentados en la model card; al derivar de BERT-base-uncased, puede heredar sesgos de genero, raza y estilo presentes en el corpus original.
- Riesgo de alucinacion: no aplica a la tarea de clasificacion, pero si puede haber errores de etiqueta en casos ambiguos, ironicos o mixtos.
- El repositorio de 1,6 GB sugiere que se almacenan artefactos de entrenamiento ademas de los pesos; verificar el contenido antes de desplegar en produccion.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero se recomienda revisar las condiciones de atribucion.
- Solo 52 descargas y 0 likes a la fecha de la ficha; el modelo no tiene validacion comunitaria extensa.
- No se documenta el rendimiento en el conjunto de test de `rotten_tomatoes`, por lo que no debe asumirse una calidad concreta sin evaluacion propia.

## Enlaces

- [Hugging Face: azzan03/distilbert-rotten-tomatoes](https://huggingface.co/azzan03/distilbert-rotten-tomatoes)
- [Modelo base: distilbert/distilbert-base-uncased](https://huggingface.co/distilbert/distilbert-base-uncased)
- [Dataset: cornell-movie-review-data/rotten_tomatoes](https://huggingface.co/datasets/cornell-movie-review-data/rotten_tomatoes)
- Paper de DistilBERT (no enlazado en la informacion disponible): no disponible
- Repositorio, blog o demo adicionales: no disponibles
