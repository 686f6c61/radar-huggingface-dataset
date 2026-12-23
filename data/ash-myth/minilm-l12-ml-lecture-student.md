# ash-myth/minilm-l12-ml-lecture-student

## Resumen

`ash-myth/minilm-l12-ml-lecture-student` es un modelo de embeddings de frases (sentence transformer) obtenido por destilacion de `ash-myth/multilingual-e5-small-ml-lecture-rag` sobre la arquitectura de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`. El autor es el usuario de Hugging Face `ash-myth`, y el modelo esta orientado a recuperacion aumentada por generacion (RAG) sobre textos de clases de machine learning, con soporte declarado para ingles e hindi (y evaluacion adicional en hinglish).

La destilacion se realizo mediante perdidas de tipo coseno y MSE sobre el espacio de embeddings, con un corpus de 849 textos de dominio, sin necesidad de prefijos `"query: "` ni `"passage: "`. El modelo cuenta con 117.653.760 parametros, un repositorio de 0,5 GB y pesos en formato safetensors, lo que lo hace apto para inferencia en CPU.

Su relevancia es limitada y experimental: la evaluacion publicada muestra que el estudiante destilado rinde peor que su modelo base en dominio y muy mal en instructores no vistos, por lo que debe tratarse como un artefacto de investigacion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L12, 12 capas), sentence-transformers |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi (evaluado tambien en hinglish) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | no disponible |
| Tamano del repositorio | 0,5 GB |
| Modelo base | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 |
| Modelo profesor | ash-myth/multilingual-e5-small-ml-lecture-rag |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT de MiniLM-L12, heredada de `paraphrase-multilingual-MiniLM-L12-v2`, con 117,65 millones de parametros. Se entrena como sentence transformer para producir representaciones vectoriales de frases y pasajes, no para generacion de texto.

El procedimiento es una destilacion de embeddings desde el profesor `ash-myth/multilingual-e5-small-ml-lecture-rag` hacia el estudiante MiniLM-L12, usando perdidas combinadas de similitud coseno y error cuadratico medio (MSE) sobre 849 textos de dominio (apuntes o transcripciones de clases de machine learning). A diferencia del profesor, el estudiante no requiere los prefijos `"query: "` ni `"passage: "` en la entrada. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset, ni el uso de tecnicas de alineacion adicionales como RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases y pasajes para busqueda semantica y RAG.
- Recuperacion bilingue declarada para ingles e hindi, con evaluacion adicional en hinglish.
- Uso sin prefijos de tarea (`"query: "` / `"passage: "`), lo que simplifica la integracion.
- Inferencia en CPU gracias a su tamano reducido (117,65 M de parametros).
- Integracion nativa con la libreria `sentence-transformers`.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Busqueda semantica en apuntes de machine learning: indexar los 849 textos de dominio y recuperar fragmentos relevantes para una consulta en ingles o hindi; es el escenario para el que fue destilado, aunque los hit@10 en dominio son moderados (0,2857 en ingles, 0,2857 en hindi).
- Prototipado rapido de pipelines RAG en CPU: al no requerir prefijos y caber en CPU, sirve para validar la arquitectura de un sistema RAG antes de sustituir el encoder por uno mas robusto.
- Clasificacion y agrupamiento de textos cortos: usar los embeddings como features para clustering de preguntas de alumnos o deteccion de duplicados en un corpus docente.
- Filtrado de candidatos en un recuperador de dos etapas: emplearlo como primer recuperador barato sobre un indice pequeno y reordenar con un cross-encoder mas potente.
- Evaluacion comparativa de tecnicas de destilacion: el modelo publica metricas detalladas de hit@k y MRR@10 en dominio y en instructores no vistos, lo que lo convierte en una referencia para estudiar el efecto de la destilacion en recuperacion.
- Demo educativa de sentence-transformers: ejemplo minimo de carga con `SentenceTransformer` y calculo de similitud coseno entre consultas y pasajes.

## Benchmarks y rendimiento

Resultados de evaluacion held-out publicados en la model card (hit@1, hit@3, hit@10, MRR@10; n = 35 en dominio, n = 192 en instructores no vistos):

| Modelo | Conjunto | Idioma | n | hit@1 | hit@3 | hit@10 | MRR@10 |
|---|---|---|---|---|---|---|---|
| Estudiante base | En dominio | en | 35 | 0,4286 | 0,6286 | 0,9143 | 0,5641 |
| Estudiante base | En dominio | hinglish | 35 | 0,2000 | 0,5429 | 0,7429 | 0,3960 |
| Estudiante base | En dominio | hi | 35 | 0,0857 | 0,2857 | 0,4857 | 0,2101 |
| Estudiante destilado | En dominio | en | 35 | 0,0000 | 0,1429 | 0,2857 | 0,0824 |
| Estudiante destilado | En dominio | hinglish | 35 | 0,0286 | 0,0857 | 0,1143 | 0,0600 |
| Estudiante destilado | En dominio | hi | 35 | 0,0857 | 0,1143 | 0,2857 | 0,1287 |
| Estudiante destilado | Instructores no vistos | en | 192 | 0,0156 | 0,0312 | 0,0677 | 0,0269 |
| Estudiante destilado | Instructores no vistos | hinglish | 192 | 0,0156 | 0,0208 | 0,0729 | 0,0257 |
| Estudiante destilado | Instructores no vistos | hi | 192 | 0,0104 | 0,0104 | 0,0469 | 0,0163 |

La destilacion degrada de forma clara el rendimiento respecto al estudiante base en dominio (hit@1 en ingles pasa de 0,4286 a 0,0) y el rendimiento en instructores no vistos es practicamente aleatorio (hit@10 entre 0,0469 y 0,0729).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,47 GB solo de pesos (117,65 M de parametros), mas activaciones; en fp16 alrededor de 0,24 GB.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) y en CPU.
- GPU recomendadas para lotes grandes: T4, L4, A10G, A100 o H100 si se indexan corpus muy grandes.
- Opciones de despliegue: `sentence-transformers`, `transformers`, exportacion a ONNX, y servidores de embeddings compatibles con modelos BERT (por ejemplo, Hugging Face TEI o vLLM no aplica al no ser generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Rendimiento en dominio (hit@10 en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ash-myth/minilm-l12-ml-lecture-student | 117,65 M | no disponible | en, hi | 0,2857 | no disponible | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (base del estudiante) | 117,65 M | no disponible | multilingue | 0,9143 (segun evaluacion del autor) | Apache 2.0 (segun el modelo base) | Hugging Face |
| ash-myth/multilingual-e5-small-ml-lecture-rag (profesor) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El estudiante destilado no supera a su propio modelo base en ninguna de las metricas publicadas, por lo que la comparativa favorece al modelo base salvo por la ausencia de prefijos de tarea.

## Limitaciones y advertencias

- El rendimiento del estudiante destilado es inferior al del estudiante base en dominio: hit@1 en ingles cae de 0,4286 a 0,0.
- En instructores no vistos el modelo generaliza muy mal (hit@10 inferior a 0,08 en los tres idiomas evaluados), lo que indica sobreajuste al dominio de entrenamiento.
- El hindi muestra metricas bajas incluso en el estudiante base (hit@1 de 0,0857), por lo que el soporte real de ese idioma es debil.
- No se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base (Apache 2.0) y la del repositorio.
- No se documenta la longitud maxima de secuencia ni la dimension del embedding, datos necesarios para dimensionar un indice vectorial.
- Es un modelo de embeddings, no un generador: no debe usarse para responder preguntas directamente ni para tareas de generacion.
- El repositorio tiene 0 descargas y 0 likes, y el modelo es muy reciente; no hay evidencia de uso en produccion.
- Riesgo de sesgo y de alucinacion: no aplica de forma directa al no generar texto, pero los sesgos del corpus de 849 textos de dominio pueden reflejarse en los rankings de recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash-myth/minilm-l12-ml-lecture-student
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Modelo profesor: https://huggingface.co/ash-myth/multilingual-e5-small-ml-lecture-rag
