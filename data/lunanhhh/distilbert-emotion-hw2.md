# lunanhhh/distilbert-emotion-hw2

## Resumen

`lunanhhh/distilbert-emotion-hw2` es un checkpoint de DistilBERT base uncased ajustado para clasificacion de emociones en seis categorias (tristeza, alegria, amor, ira, miedo y sorpresa) sobre textos cortos en ingles. Lo publica el usuario `lunanhhh` como trabajo de un curso (el sufijo `hw2` y la referencia a un "course-provided Emotion split" apuntan a una tarea academica), con licencia Apache 2.0.

El modelo parte de DistilBERT base uncased, un transformer encoder destilado de BERT con 66.958.086 parametros, y anade una cabeza de clasificacion de seis clases. Se entreno durante dos epochs sobre 16.000 textos cortos en ingles con batch size 8, learning rate inicial 2e-5 y weight decay 0.01. El checkpoint incluye el tokenizador correspondiente y exporta las etiquetas con los indices numericos originales (`LABEL_0` a `LABEL_5`).

Su relevancia es limitada pero practica: es un clasificador ligero (repo de 0,3 GB, inferencia en CPU viable) que reporta 92,90 % de accuracy y 88,51 % de macro F1 en test, util como linea base o para prototipos de analisis de sentimiento emocional en ingles. No es un modelo generativo ni soporta tool calling, agentes ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT base uncased (transformer encoder destilado de BERT) con cabeza de clasificacion de 6 clases |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base usa habitualmente 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (`language: en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |
| Descargas / likes | 26 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia DistilBERT, es decir, una version destilada de BERT base uncased con aproximadamente la mitad de capas que BERT base y 66,96 M de parametros. Sobre la representacion del token `[CLS]` se anade una cabeza lineal de clasificacion que produce logits para seis clases: `LABEL_0` = sadness, `LABEL_1` = joy, `LABEL_2` = love, `LABEL_3` = anger, `LABEL_4` = fear y `LABEL_5` = surprise.

El ajuste fino se realizo sobre 16.000 textos cortos en ingles procedentes de un split de emociones proporcionado por el curso, con batch size 8, learning rate inicial 2e-5, weight decay 0.01 y dos epochs. La model card no documenta el uso de RLHF, DPO ni tecnicas de aumentacion de datos, ni detalla la composicion exacta del dataset mas alla del numero de ejemplos. Tampoco se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; se trata de un fine-tuning estandar de clasificacion.

## Capacidades

- Clasificacion de texto en seis emociones discretas (sadness, joy, love, anger, fear, surprise) para frases cortas en ingles.
- Devuelve una unica etiqueta dominante con su puntuacion de confianza por defecto.
- Integracion directa con el pipeline `text-classification` de `transformers`.
- Compatible con text-embeddings-inference y endpoints del Hub segun los tags del repositorio.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Moderacion de comentarios en foros o redes: el clasificador puede etiquetar rapidamente mensajes cortos en ingles como ira, miedo o tristeza para priorizar revision humana, gracias a su baja huella de memoria y su capacidad de ejecutarse en CPU.
- Analisis de encuestas de satisfaccion: procesar respuestas abiertas breves en ingles y agregar la distribucion de emociones por producto o campana, usando el pipeline de `transformers` en un script batch.
- Enrutamiento de tickets de soporte: asignar tickets cortos a colas especializadas (por ejemplo, quejas con ira frente a consultas neutras) como primera capa de triaje antes de un modelo mayor.
- Monitorizacion de redes sociales: clasificar menciones de marca en ingles en tiempo casi real con un modelo de 67 M de parametros desplegable en contenedores ligeros.
- Linea base academica y benchmarking: servir como referencia reproducible para comparar clasificadores de emociones en trabajos de investigacion o asignaturas, dado que la model card documenta hiperparametros y metricas de validacion y test.
- Filtrado previo en pipelines de datos: descartar o etiquetar fragmentos con carga emocional fuerte antes de alimentar un modelo generativo, reduciendo coste computacional al usar un encoder pequeno.
- Analisis de resenas cortas de aplicaciones o productos: extraer la emocion dominante de titulos y resenas breves en ingles para dashboards de experiencia de usuario.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Split | Ejemplos | Accuracy | Weighted F1 | Macro F1 |
|---|---:|---:|---:|---:|
| Validacion | 2000 | 93,70 % | 93,70 % | 91,33 % |
| Test | 2000 | 92,90 % | 92,87 % | 88,51 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. La diferencia entre weighted F1 (92,87 %) y macro F1 (88,51 %) en test sugiere un rendimiento desigual entre clases, probablemente con clases minoritarias como surprise o love peor representadas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en precision completa (fp32) para los 67 M de parametros, mas overhead de activaciones; en la practica cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) sin problemas de memoria.
- Cabe en GPU consumer: si, en todas las gamas actuales y en la mayoria de equipos sin GPU.
- Opciones de despliegue: pipeline de `transformers`, text-embeddings-inference (segun tags del Hub), endpoints de Hugging Face; no se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo es esperable inferencia de milisegundos por frase en CPU moderna, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lunanhhh/distilbert-emotion-hw2 | 66,96 M | no disponible | Clasificacion de 6 emociones (en) | Apache 2.0 | Hugging Face, 26 descargas |
| DistilBERT base uncased (original) | 66,96 M | 512 tokens (estandar, no confirmado aqui) | Representaciones generales; requiere fine-tuning | Apache 2.0 | Hugging Face, ampliamente usado |
| BERT base uncased | 110 M | 512 tokens | Representaciones generales; requiere fine-tuning | Apache 2.0 | Hugging Face |
| RoBERTa base | 125 M | 512 tokens | Representaciones generales; requiere fine-tuning | MIT | Hugging Face |

No se dispone de comparativas de rendimiento frente a otros clasificadores de emociones especificos en la informacion proporcionada. Frente al DistilBERT original, este checkpoint anade la cabeza de clasificacion y los pesos ajustados, pero no mejora la arquitectura base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un split academico de 16.000 textos, es probable que herede los sesgos de ese corpus y de DistilBERT base uncased.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar con alta confianza una etiqueta incorrecta en sarcasmo o miedo implicito, tal como advierte la propia model card.
- Una frase puede expresar mas de una emocion; el clasificador devuelve solo una etiqueta dominante por defecto, lo que pierde informacion en textos ambiguos o mixtos.
- Limitacion de idioma: entrenado y documentado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Limitacion de longitud: no se documenta la longitud de contexto efectiva; al estar orientado a textos cortos, el rendimiento en documentos largos es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Caveat de produccion: el modelo tiene 0 likes y 26 descargas, y procede de un trabajo de curso sin mantenimiento declarado; conviene validarlo en el dominio objetivo antes de desplegarlo.
- Las metricas de test (92,90 % accuracy) proceden de un split academico de 2.000 ejemplos; no hay evaluacion independiente en dominios externos.

## Enlaces

- Hugging Face: https://huggingface.co/lunanhhh/distilbert-emotion-hw2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
