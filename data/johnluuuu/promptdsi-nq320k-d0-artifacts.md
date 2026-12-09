# JohnLuuuu/promptdsi-nq320k-d0-artifacts

## Resumen

PromptDSI NQ320k build artifacts es un repositorio de artefactos de construccion (no un modelo entrenado para uso general) publicado por el usuario JohnLuuuu. Contiene dos productos fijos generados para una tarea de indexacion continua sin reentrenamiento (rehearsal-free continual indexing) sobre una redivision privada del conjunto publico IncDSI NQ320k. El primero es un checkpoint DSI (Differentiable Search Index) basado en BERT-base, entrenado sobre un corpus inicial de 40.000 documentos, y el segundo es un conjunto de 80 claves de prompt derivadas de topicos neuronales extraidos con BERTopic.

El checkpoint es un modelo BERT-base con una cabeza clasificadora de 40.000 columnas que mapea consultas directamente a identificadores de documento (docids), siguiendo el paradigma DSI en el que la recuperacion se formula como una tarea de generacion/clasificacion sobre el propio modelo. Se entreno durante 7 epocas con batch 128, learning rate 1e-4 y 15 pseudo-consultas por documento, ademas de las consultas de entrenamiento de D0 no reservadas para evaluacion.

La relevancia de este repositorio es acotada: no es un modelo listo para produccion ni para uso general, sino material reproducible de un experimento de investigacion sobre indexacion continua. El espacio de etiquetas docid es una permutacion privada y los artefactos no contienen consultas ni etiquetas reservadas (held-out), por lo que su utilidad fuera del contexto experimental del autor es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base con cabeza clasificadora DSI (Differentiable Search Index) de 40.000 columnas |
| Parametros totales | no disponible (BERT-base, aproximadamente 110 M en el encoder; la cabeza de 40.000 clases anade ~30,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene `ckpt/nq320k_bert/base_model_epoch20` y `bertopic/bert_old_topic_embeddings_80.pt` en float32) |

## Arquitectura y entrenamiento

El componente principal es un checkpoint DSI construido sobre BERT-base. En el paradigma DSI, el modelo aprende a mapear una consulta de texto a un identificador de documento mediante una cabeza de clasificacion; en este caso la cabeza tiene 40.000 columnas, una por cada documento del corpus inicial D0. El entrenamiento se realizo durante 7 epocas, con batch de 128 y learning rate 1e-4, sobre 15 pseudo-consultas generadas por documento mas las consultas de entrenamiento de D0 que no se reservaron para evaluacion.

El segundo artefacto son 80 claves de prompt de topicos neuronales (`bert_old_topic_embeddings_80.pt`, float32, dimension 80 x 768) minadas con BERTopic sobre los embeddings de documentos D0 extraidos de ese mismo checkpoint. Estas claves sirven como representaciones de topico para guiar la indexacion continua sin reentrenamiento. No se detalla en la model card la composicion exacta del dataset de pseudo-consultas, ni si hubo fases de RLHF o DPO (no aplicables en este tipo de modelo), ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Recuperacion de documentos por identificador (docid) sobre el corpus D0 de 40.000 documentos para el que fue entrenado.
- Clasificacion consulta-documento mediante la cabeza de 40.000 clases.
- Representacion de documentos en el espacio de embeddings de BERT-base (768 dimensiones).
- Extraccion de topicos neuronales mediante las 80 claves de prompt BERTopic incluidas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Reproduccion de experimentos de indexacion continua: el checkpoint y las claves de topico permiten replicar la tarea de rehearsal-free continual indexing sobre la redivision privada de NQ320k descrita por el autor.
- Investigacion en paradigmas DSI: sirve como punto de partida para estudiar como un BERT-base con cabeza de 40.000 clases mapea consultas a docids y como se degrada al anadir documentos nuevos.
- Estudio de claves de prompt con BERTopic: las 80 representaciones de topico permiten analizar como guiar la indexacion de documentos nuevos sin reentrenar el modelo base.
- Comparacion de estrategias de pseudo-consultas: el entrenamiento con 15 pseudo-consultas por documento facilita evaluar el efecto de esta aumentacion en la calidad de recuperacion.
- Analisis de espacios de etiquetas permutados: util para estudiar la sensibilidad del modelo a la permutacion privada de docids y su impacto en la transferibilidad.
- Base para experimentos de continual learning en recuperacion: el checkpoint D0 puede actuar como modelo inicial sobre el que probar tecnicas de expansion de la cabeza clasificadora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, un BERT-base en float32 ocupa aproximadamente 440 MB de pesos, a los que se suman los ~123 MB de la cabeza de 40.000 clases (40.000 x 768 en float32), lo que situa el checkpoint completo en torno a 0,6 GB, coherente con el tamano del repo.
- GPU recomendadas: no disponibles. Por tamano, cabria en cualquier GPU consumer con al menos 2 GB de VRAM para inferencia en float32.
- Cabe en GPU consumer: si, por el tamano del checkpoint, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint BERT con cabeza de clasificacion, el despliegue habitual seria via PyTorch/Transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PromptDSI NQ320k build artifacts (este) | ~110 M (BERT-base) + cabeza 40.000 clases | no disponible | DSI sobre 40.000 documentos | MIT | Hugging Face |
| IncDSI NQ320k (release publico) | no disponible | no disponible | Indexacion continua DSI sobre NQ320k | no disponible | Publico (referenciado por el autor) |
| DSI con T5 (paper original) | no disponible | no disponible | Recuperacion diferenciable | no disponible | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia citado es el release publico IncDSI NQ320k, del que este repositorio es una redivision privada.

## Limitaciones y advertencias

- El espacio de etiquetas docid es una permutacion privada, por lo que el checkpoint no es directamente reutilizable fuera del experimento del autor.
- Los artefactos no contienen consultas ni etiquetas reservadas (held-out), lo que impide evaluar el modelo de forma independiente con este repositorio.
- El modelo esta entrenado exclusivamente sobre el corpus D0 de 40.000 documentos; no generaliza a otros corpus sin reentrenamiento de la cabeza clasificadora.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue; al ser un modelo de recuperacion/clasificacion, el riesgo de alucinacion se manifiesta como asignacion erronea de docids.
- La licencia MIT permite uso comercial segun los terminos de dicha licencia, pero la utilidad practica del checkpoint fuera del contexto experimental es muy limitada.
- No se documentan requisitos de hardware, formatos de pesos ni procesos de despliegue, lo que dificulta su puesta en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JohnLuuuu/promptdsi-nq320k-d0-artifacts
