# NadezdaKir/imdb-sentiment-distilbert

## Resumen

NadezdaKir/imdb-sentiment-distilbert es un modelo de clasificación de texto publicado en Hugging Face por la usuaria NadezdaKir. Por su identificador y por los metadatos del Hub, se trata de un ajuste fino de DistilBERT (referencia arXiv:1910.09700, la arquitectura destilada de BERT presentada por Sanh et al.) orientado a análisis de sentimiento sobre el corpus IMDb, el conjunto de referencia de reseñas de películas en inglés.

El modelo tiene 66.955.010 parámetros totales y un tamaño de repositorio de 0,3 GB, lo que encaja con la huella habitual de un DistilBERT base (unos 66 millones de parámetros) en formato safetensors. La pipeline declarada es text-classification y el Hub lo marca como compatible con text-embeddings-inference y endpoints_compatible, lo que indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.

La relevancia de esta ficha es limitada pero real: se trata de un checkpoint pequeño, ligero y desplegable en CPU, útil como línea base de clasificación binaria de sentimiento. Sin embargo, la model card está generada automáticamente y no contiene información sobre datos de entrenamiento, hiperparámetros, métricas ni licencia, por lo que muchos apartados de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), segun el tag `distilbert` y la referencia arXiv:1910.09700 |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT soporta como maximo 512 tokens de entrada, pero la model card no lo confirma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a int8/fp16 posible con herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible (el dataset IMDb es en ingles, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido por destilación de conocimiento a partir de BERT-base, con aproximadamente la mitad de parámetros que este y una velocidad de inferencia superior. El objetivo declarado por la pipeline es clasificación de texto, presumiblemente binaria (positivo/negativo) dado el nombre del modelo y el corpus IMDb.

No hay información en la model card sobre el procedimiento de entrenamiento: ni número de tokens, ni composición del dataset, ni si se aplicó ajuste fino supervisado sobre IMDb, ni hiperparámetros, ni si hubo técnicas de regularización o destilación adicional tras el ajuste. Todos estos datos figuran como no disponibles.

## Capacidades

- Clasificación de texto: la pipeline declarada es text-classification, orientada a etiquetar fragmentos de texto.
- Análisis de sentimiento: el identificador del modelo sugiere clasificación binaria de polaridad sobre reseñas de estilo IMDb.
- Codificación de texto: al ser un encoder transformer, puede extraer representaciones contextuales reutilizables para otras tareas.
- Soporte de tool calling / function calling: no disponible (no es una capacidad propia de este tipo de modelo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el autor no declara idiomas y el corpus IMDb es en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas: el modelo puede clasificar polaridad en fragmentos de texto cortos, aprovechando su ajuste sobre IMDb como línea base para dominios similares.
- Moderación de comentarios: clasificación rápida de opiniones negativas o positivas en foros y secciones de comentarios, con bajo coste de cómputo al ser un modelo de 66 millones de parámetros.
- Enrutamiento de tickets de soporte: etiquetar automáticamente la tonalidad de mensajes entrantes para priorizar casos con sentimiento negativo.
- Extracción de señal en pipelines de analítica: procesamiento por lotes de grandes volúmenes de texto en CPU para agregar métricas de sentimiento a dashboards.
- Filtrado previo en sistemas de recomendación: usar la polaridad como característica adicional para ordenar reseñas o contenidos.
- Prototipado y evaluación de pipelines de NLP: servir como baseline ligero antes de invertir en modelos mayores, gracias a su reducido tamaño y a la compatibilidad con text-embeddings-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,27 GB solo para pesos (66,9 M de parámetros × 4 bytes); en fp16, unos 0,13 GB. El consumo real incluye activaciones y es del orden de unos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo con holgura. En entornos de servidor, una T4 o una A10 son más que suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre; también funciona en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (el Hub lo marca como compatible), endpoints de Hugging Face, y exportación a ONNX o cuantización con herramientas externas. No se documenta soporte nativo de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NadezdaKir/imdb-sentiment-distilbert | 66,9 M | no disponible | Clasificacion de sentimiento | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Clasificacion de sentimiento | Apache 2.0 | Hugging Face |
| roberta-base (ajustado a sentimiento, p. ej. variantes SST-2) | ~125 M | 512 tokens | Clasificacion de sentimiento | MIT (base) | Hugging Face |
| bert-base-uncased (ajustado a sentimiento) | ~110 M | 512 tokens | Clasificacion de sentimiento | Apache 2.0 | Hugging Face |

La comparativa se basa en modelos de la misma familia y tarea; no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card está generada automáticamente y no aporta información sobre sesgos, datos de entrenamiento ni evaluación; no es posible verificar la calidad del ajuste.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas fuera del dominio IMDb.
- El modelo no declara idiomas soportados; el corpus IMDb es en inglés, por lo que el rendimiento en castellano es incierto.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- Sin descargas ni likes en el Hub, lo que sugiere que no ha sido validado por la comunidad.
- Fecha de creación futura (2026-12-14) en los metadatos, lo que puede indicar un artefacto de sincronización del Hub.
- Longitud de contexto no documentada; aunque DistilBERT admite hasta 512 tokens, el autor no lo confirma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NadezdaKir/imdb-sentiment-distilbert
- Paper de DistilBERT: https://arxiv.org/abs/1910.09700
