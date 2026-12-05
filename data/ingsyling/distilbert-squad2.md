# Ingsyling/distilbert-squad2

## Resumen

distilbert-squad2 es un modelo de respuesta extractiva de preguntas (extractive question answering) publicado por el usuario Ingsyling en Hugging Face. Se trata de un ajuste fino de `distilbert-base-uncased`, la variante destilada de DistilBERT con 66,4 millones de parametros, sobre el conjunto de datos SQuAD 2.0. Dado un pasaje y una pregunta, el modelo senala el fragmento continuo del pasaje que responde a la pregunta, o indica que el pasaje no contiene respuesta. Fue desarrollado como proyecto de curso para la asignatura CSCI 390 (Natural Language Processing and Applications) por David Faleye y Kosisochukwu Ogbuanya.

El modelo es relevante por su perfil de eficiencia: con solo 66 millones de parametros y un repositorio de 0,3 GB, ofrece una latencia de unos 31 ms por pregunta en CPU (mediana sobre 200 preguntas en un portatil Apple M2), lo que lo hace apto para despliegues con recursos muy limitados o para tareas de extraccion de respuestas a gran escala donde el coste por inferencia es critico. No obstante, sus resultados estan muy por debajo de alternativas como `deepset/roberta-base-squad2` (F1 de 82,91 frente a 67,38).

La arquitectura es un transformer encoder de tipo DistilBERT, con 6 capas y 66 millones de parametros, entrenado sobre parrafos de Wikipedia en ingles. El modelo solo soporta ingles y su licencia es Apache 2.0. Es importante subrayar que se trata de un modelo extractivo puro: no genera texto libre ni razona, sino que copia un fragmento del contexto proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.364.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens por ventana, con 128 tokens de solapamiento entre ventanas |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones especificas; al ser un modelo de 66 M de parametros, la cuantizacion a int8 es viable con herramientas estandar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base. Sobre esa base se anade una cabeza de respuesta extractiva que predice las posiciones de inicio y fin del fragmento que responde a la pregunta dentro del contexto, con la posicion `[CLS]` reservada para indicar que no hay respuesta.

El ajuste fino se realizo sobre el conjunto de entrenamiento de SQuAD 2.0, con 130.319 preguntas que generan 131.754 ventanas de 384 tokens con 128 tokens de solapamiento. Se entrenaron 2 epocas (16.470 pasos) con tamano de lote 16, tasa de aprendizaje 3e-5 con calentamiento lineal durante el 10% inicial de los pasos y decaimiento lineal posterior, weight decay de 0,01, precision mixta fp16 y semilla 42. El entrenamiento completo se ejecuto en una unica Tesla T4 (Google Colab) en 44 minutos, y la perdida de entrenamiento descendio de 5,81 a aproximadamente 0,9. Las preguntas sin respuesta y las ventanas que no contienen la respuesta completa se etiquetan con la posicion `[CLS]`, mecanismo que permite al modelo aprender a abstenerse.

## Capacidades

- Respuesta extractiva de preguntas: dado un pasaje y una pregunta, devuelve el fragmento continuo del pasaje que contiene la respuesta.
- Deteccion de preguntas sin respuesta: mediante `handle_impossible_answer=True` en el pipeline de transformers, el modelo puede devolver una cadena vacia cuando el pasaje no contiene la respuesta.
- Extraccion de candidatos: el codigo del proyecto (`src/predict.py`) devuelve las mejores candidatas y la puntuacion de no-respuesta, lo que permite umbralizar manualmente.
- Procesamiento de documentos largos mediante ventanas solapadas de 384 tokens con 128 de solapamiento.
- Inferencia en CPU con latencia baja (31 ms por pregunta en Apple M2), lo que permite despliegues sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre. Es exclusivamente extractivo y monolingue (ingles).

## Casos de uso

- Extraccion de respuestas en bases documentales de gran volumen: el modelo puede procesar miles de pasajes de Wikipedia o documentacion tecnica en CPU con un coste por inferencia minimo, devolviendo el fragmento exacto que responde a cada consulta. Es adecuado cuando se prioriza el throughput y el coste sobre la precision maxima.
- Sistemas de busqueda con resaltado de respuestas: integrado en un motor de busqueda documental, permite mostrar el fragmento concreto del documento que responde a la consulta del usuario, en lugar de solo enlazar al documento completo.
- Preprocesamiento para pipelines RAG de bajo coste: puede actuar como extractor barato de pasajes candidatos antes de un modelo generativo mas caro, reduciendo el contexto que se envia al modelo grande.
- Clasificacion de preguntas sin respuesta: la puntuacion de no-respuesta permite filtrar consultas que un corpus no puede responder, derivandolas a atencion humana o a otra fuente.
- Procesamiento por lotes en entornos sin GPU: al requerir solo 0,3 GB de disco y ejecutarse en CPU a 31 ms por pregunta, es viable en servidores modestos, contenedores ligeros o dispositivos de borde.
- Prototipado academico y docencia: sirve como referencia didactica de un pipeline completo de QA extractivo (entrenamiento, evaluacion con la metrica oficial `squad_v2`, analisis de errores), con codigo y cuaderno publicos.
- Extraccion de campos en formularios o documentos estructurados: dado un texto y una pregunta plantilla ("cual es el importe total"), devuelve el fragmento correspondiente, siempre que la respuesta aparezca literalmente en el texto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion de SQuAD 2.0 (11.873 preguntas), con la metrica oficial `squad_v2` y el umbral de no-respuesta por defecto:

| Subconjunto | Exact Match | F1 | Preguntas |
|---|---|---|---|
| Total | 64,14 | 67,38 | 11.873 |
| Con respuesta | 65,69 | 72,17 | 5.928 |
| Sin respuesta | 62,59 | 62,59 | 5.945 |

Comparativa medida con el mismo codigo por el autor:

| Modelo | Exact Match | F1 | Parametros | Tiempo CPU por pregunta |
|---|---|---|---|---|
| Este modelo | 64,14 | 67,38 | 66 M | 31 ms |
| `deepset/roberta-base-squad2` | 79,90 | 82,91 | 124 M | 57 ms |
| `distilbert-base-uncased` sin ajuste (primeras 1.000 preguntas) | 1,2 | 4,6 | 66 M | no disponible |

El ajuste del umbral de no-respuesta eleva el F1 de este modelo hasta 68,08 (validacion cruzada sobre los articulos de dev). El autor indica que el F1 es de 59 para preguntas de tipo "why" y de 51 para respuestas de diez o mas palabras, frente a 85 para preguntas de tipo "how many".

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66 M de parametros); en la practica el modelo cabe en cualquier GPU consumer, incluso en tarjetas con 4 GB.
- GPU recomendadas: no requiere GPU. Funciona en CPU a 31 ms por pregunta (Apple M2, mediana sobre 200 preguntas). Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) acelera la inferencia, pero el cuello de botella no es el computo.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM.
- Opciones de despliegue: pipeline `question-answering` de `transformers` 4.x (la version 5 elimino ese pipeline), inferencia directa con `AutoModelForQuestionAnswering`, y exportacion a ONNX para optimizacion en CPU. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: 31 ms por pregunta en CPU (Apple M2, mediana sobre 200 preguntas). El throughput en GPU no esta documentado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 SQuAD 2.0 | Exact Match | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ingsyling/distilbert-squad2 | 66 M | 384 tokens por ventana | 67,38 | 64,14 | Apache 2.0 | Hugging Face |
| deepset/roberta-base-squad2 | 124 M | 512 tokens | 82,91 | 79,90 | no disponible en la informacion proporcionada | Hugging Face |
| distilbert-base-uncased (sin ajuste) | 66 M | 512 tokens | 4,6 | 1,2 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos medidos por el autor con el mismo codigo. `deepset/roberta-base-squad2` obtiene 15,53 puntos mas de F1 a costa de casi el doble de parametros y 26 ms mas por pregunta en CPU. El modelo sin ajuste confirma que la practica totalidad de la capacidad de respuesta procede del ajuste fino sobre SQuAD 2.0.

## Limitaciones y advertencias

- El modelo copia, no razona: la respuesta es siempre un fragmento continuo del pasaje. Las preguntas cuya respuesta exige combinar varias frases y la mayoria de las preguntas de tipo "why" quedan fuera de su alcance.
- Es demasiado propenso a responder: el 52% de sus errores en el conjunto de validacion son respuestas a preguntas que no tienen respuesta en el pasaje, tipicamente preguntas que reutilizan el enunciado del pasaje y cambian un detalle o invierten el significado.
- Rendimiento debil en preguntas de tipo "why" (F1 de 59) y en respuestas de diez o mas palabras (F1 de 51), frente a F1 de 85 en preguntas de tipo "how many".
- Documentos largos requieren cuidado: leer un articulo completo en ventanas solapadas reduce el F1 entre 16 y 23 puntos con la configuracion por defecto, principalmente porque el modelo deja de abstenerse.
- Entrenado exclusivamente con parrafos de Wikipedia en ingles, sin distincion de mayusculas; no se ha probado con otros tipos de texto ni con otros idiomas.
- No debe usarse en contextos donde una respuesta erronea tenga consecuencias (medico, legal, financiero) sin verificacion humana.
- La licencia Apache 2.0 permite uso comercial, pero el conjunto de datos SQuAD 2.0 se distribuye bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion sobre derivados del dataset.
- El pipeline `question-answering` de `transformers` fue eliminado en la version 5; el modelo requiere `transformers` 4.x o inferencia directa con las clases `AutoModelForQuestionAnswering` y `AutoTokenizer`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ingsyling/distilbert-squad2
- Repositorio del proyecto (codigo, cuaderno de entrenamiento, evaluacion y analisis de errores): https://github.com/Davidfaleye360/AI-Question-Answering-System
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Conjunto de datos SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Modelo de comparacion `deepset/roberta-base-squad2`: https://huggingface.co/deepset/roberta-base-squad2
