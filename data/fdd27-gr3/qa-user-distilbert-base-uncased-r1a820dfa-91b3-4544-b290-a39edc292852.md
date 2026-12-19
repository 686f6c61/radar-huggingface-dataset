# fdd27-gr3/qa-user-distilbert-base-uncased-r1a820dfa-91b3-4544-b290-a39edc292852

## Resumen

El modelo `qa-user-distilbert-base-uncased-r1a820dfa-91b3-4544-b290-a39edc292852` es un clasificador binario de discurso de odio (hate speech) en ingles, obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased` (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`). Lo desarrolla el grupo 3 de FDD (UDC, curso 2026/2027) bajo la cuenta `fdd27-gr3`, dentro de un flujo de trabajo automatizado identificado como `qa-user` (peticion `1a820dfa-91b3-4544-b290-a39edc292852`).

El problema que aborda es la deteccion de contenido ofensivo o de odio en textos cortos en ingles: recibe una cadena de texto y devuelve una etiqueta binaria (`0` = no hate speech, `1` = hate speech). Se apoya en DistilBERT, un transformer encoder destilado de BERT con 66.955.010 parametros, lo que permite inferencia rapida y despliegue en hardware modesto.

Su relevancia actual es limitada: se trata de un artefacto academico con 0 descargas y 0 likes en el Hub, entrenado sobre solo 480 filas, y cuyas metricas en el conjunto de test muestran un F1 de 0,0000 en la clase positiva (el modelo no detecta ningun caso de hate speech). Es util como ejemplo reproducible de pipeline de fine-tuning con LoRA, pero no es apto para produccion sin reentrenamiento y evaluacion adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entradas truncadas a 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones dinamicas no documentadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased (revision 12040accade4e8a0f71eabdb258fecc2e7e948be) |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |
| Etiquetas de salida | 0 = not hate speech, 1 = hate speech |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido por destilacion de conocimiento de BERT-base. Con 66.955.010 parametros, es aproximadamente un 40 % mas ligero que BERT-base y mantiene una ventana de atencion de 256 tokens en este ajuste (las entradas se truncan a 256 tokens).

El entrenamiento consistio en un ajuste fino con LoRA sobre el modelo base, con los pesos fusionados posteriormente (weights merged). Se uso el dataset `1c89b843-98da-4ac6-be88-acb6cad5807c`, version `v2`, con 480 filas de entrenamiento. Los hiperparametros documentados son: 3 epocas, learning rate 2e-05 y un 0,8 de las filas destinadas a entrenamiento. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un clasificador encoder. La evaluacion se realizo sobre un split de test de 60 filas que no se uso ni para entrenar ni para seleccionar la mejor epoca.

## Capacidades

- Clasificacion binaria de texto en ingles: distingue entre "not hate speech" (etiqueta 0) y "hate speech" (etiqueta 1).
- Inferencia sobre textos de hasta 256 tokens; los textos mas largos se truncan.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints del Hub (tag `endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No hay soporte documentado de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue: no; solo ingles (`language: en`).

## Casos de uso

- Moderacion de comentarios en foros o secciones de noticias en ingles: el modelo recibe cada comentario y devuelve una probabilidad de hate speech; dado su bajo rendimiento en la clase positiva, solo seria utilizable como filtro preliminar combinado con revision humana.
- Filtrado previo en pipelines de recopilacion de datos: para descartar textos potencialmente ofensivos antes de alimentar un corpus de entrenamiento, siempre que se acepte una tasa de falsos negativos muy alta.
- Prototipado academico de clasificadores de toxicidad: sirve como linea base reproducible para comparar con modelos posteriores en un curso o proyecto de investigacion.
- Clasificacion por lotes en CPU: al ser DistilBERT (67 M de parametros), puede procesar grandes volumenes de textos cortos en CPU sin GPU dedicada, por ejemplo en un servidor modesto.
- Servicio de inferencia ligero con Text Embeddings Inference: el tag `text-embeddings-inference` permite desplegarlo detras de un endpoint HTTP compatible con el Hub para integrarlo en aplicaciones web.
- Analisis exploratorio de sesgo en datasets: al ser un modelo entrenado con 480 filas, puede usarse para ilustrar como un ajuste fino pequeno colapsa hacia la clase mayoritaria y estudiar estrategias de mitigacion.

## Benchmarks y rendimiento

Evaluacion sobre un split de test de 60 filas no utilizadas en entrenamiento ni en seleccion de epoca:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7000 |
| F1 (macro) | 0,4118 |
| F1 clase 1 | 0,0000 |
| Precision clase 1 | 0,0000 |
| Recall clase 1 | 0,0000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza de clasificador encoder del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en precision completa (fp32) para los 66,9 M de parametros, mas el overhead de activaciones; en fp16 o int8 baja a unos 0,15-0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en GPU de datacenter como A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer, e incluso en CPU con latencias de milisegundos por texto corto.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints del Hub (tag `endpoints_compatible`). No hay pesos GGUF publicados en la informacion disponible, por lo que llama.cpp u Ollama no estan documentados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (qa-user-distilbert-base-uncased) | 66.955.010 | 256 tokens | Clasificacion hate speech binaria (en) | apache-2.0 | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased | 66.955.010 | 512 tokens | Modelo base (MLM, embeddings) | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | ~110 M | 512 tokens | Modelo base (MLM, embeddings) | apache-2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks de modelos comparables de hate speech en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento practico nulo en la clase positiva: F1, precision y recall de la clase 1 son 0,0000 en el test, lo que indica que el modelo predice practicamente siempre la clase 0. La accuracy de 0,7000 refleja el desbalanceo del conjunto de test, no capacidad discriminativa.
- Entrenamiento con solo 480 filas y 3 epocas: riesgo alto de sobreajuste y de sesgos derivados de un dataset muy pequeno y no documentado en su composicion.
- Ventana de contexto limitada a 256 tokens: los textos mas largos se truncan, por lo que el modelo puede perder la parte relevante del contenido.
- Solo ingles: no soporta otros idiomas, incluido el castellano.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de falsos negativos y falsos positivos sistematicos por el colapso hacia la clase mayoritaria.
- Licencia apache-2.0: permite uso comercial, pero el estado del modelo (metricas nulas en la clase positiva) lo desaconseja en produccion sin reentrenamiento y evaluacion adicionales.
- Artefacto academico con 0 descargas y 0 likes: sin mantenimiento ni soporte documentado; el nombre del repositorio incluye identificadores de peticion automatica (`qa-user`, `r1a820dfa-...`), lo que sugiere un pipeline automatizado de generacion de modelos.
- No hay datos sobre sesgos demograficos, culturales o de genero en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/qa-user-distilbert-base-uncased-r1a820dfa-91b3-4544-b290-a39edc292852
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Revision del modelo base: `12040accade4e8a0f71eabdb258fecc2e7e948be`
- Dataset de entrenamiento: `1c89b843-98da-4ac6-be88-acb6cad5807c` (version `v2`), sin enlace directo disponible en la informacion proporcionada
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
