# este0001/bert-base-spanish-wwm-uncased-ner-conll2002-32

## Resumen

`este0001/bert-base-spanish-wwm-uncased-ner-conll2002-32` es un modelo de reconocimiento de entidades nombradas (NER) en espanol, obtenido mediante fine-tuning de `dccuchile/bert-base-spanish-wwm-uncased` sobre una tarea de token classification. El autor del repositorio es el usuario `este0001`, y el modelo fue generado con la libreria `transformers` y la utilidad `Trainer` (etiqueta `generated_from_trainer`).

El modelo parte de la arquitectura BERT-base de BETO, un transformer encoder con enmascarado de palabras completas (whole word masking) y vocabulario en minusculas entrenado especificamente para espanol. El fine-tuning se ha realizado sobre el conjunto CoNLL-2002 (segun indica el nombre del modelo), un corpus de referencia para NER en espanol, con 6 epocas, tasa de aprendizaje 2e-5 y batch de 32. El resultado en evaluacion es un F1 de 0,8221, con precision de 0,8120 y recall de 0,8325.

Es relevante como ejemplo de un pipeline de ajuste fino reproducible sobre un backbone en espanol ampliamente utilizado, aunque el repositorio no incluye documentacion adicional sobre datos, licencia o limitaciones, y presenta 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso experimental o de validacion personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, whole word masking, uncased) |
| Parametros totales | 109.267.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (backbone entrenado para espanol: BETO) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Modelo base | dccuchile/bert-base-spanish-wwm-uncased |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un BERT-base con 109.267.209 parametros, derivado de `dccuchile/bert-base-spanish-wwm-uncased` (BETO). BETO es un transformer encoder de 12 capas con atencion bidireccional, entrenado con enmascarado de palabras completas sobre un corpus en espanol y con vocabulario en minusculas. Sobre esta base se ha aplicado una cabeza de clasificacion por token para NER.

El fine-tuning se realizo con los siguientes hiperparametros: learning rate 2e-5, train batch size 32, eval batch size 32, seed 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8, scheduler linear con 156 pasos de warmup, 6 epocas y precision mixta nativa (AMP). El conjunto de datos no aparece identificado en la model card (figura como "None dataset"), aunque el nombre del modelo apunta a CoNLL-2002. La evolucion del entrenamiento muestra una mejora sostenida hasta la epoca 6, con F1 pasando de 0,7660 en la epoca 1 a 0,8221 en la epoca 6, y una perdida de validacion que toca minimo en la epoca 3 (0,1142) y sube ligeramente despues (0,1352 en la epoca 6), lo que sugiere un ligero sobreajuste en las ultimas epocas.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO; se trata de un ajuste supervisado clasico.

## Capacidades

- Reconocimiento de entidades nombradas en espanol (token classification) sobre texto en minusculas, segun el backbone BETO.
- Clasificacion por token con etiquetas del esquema de CoNLL-2002 (persona, organizacion, lugar, miscelanea, segun el corpus de referencia).
- Generacion de texto: no es una capacidad de este modelo; es un encoder discriminativo.
- Razonamiento, codigo, matematicas, vision: no disponibles; el modelo no esta disenado para estas tareas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el backbone esta orientado a espanol.
- Modo thinking, vision, audio: no disponibles.

## Casos de uso

- Extraccion de entidades en textos legales o administrativos en espanol: el modelo puede etiquetar nombres de personas, organizaciones y lugares en documentos con formato estandar, aprovechando el vocabulario en minusculas de BETO para normalizar variaciones de capitalizacion.
- Anonimizacion de datos personales en pipelines de cumplimiento (RGPD): usar las etiquetas de persona y organizacion para enmascarar entidades antes de almacenar o compartir textos, con un F1 de 0,8221 como referencia de calidad.
- Enriquecimiento de noticias y contenidos editoriales: deteccion automatica de entidades para generar metadatos, etiquetas o indices de busqueda sobre articulos en espanol.
- Preprocesado para sistemas de recuperacion de informacion: extraer entidades de consultas y documentos para mejorar el filtrado o la construccion de grafos de conocimiento.
- Analisis de conversaciones de atencion al cliente: identificar nombres, empresas y ubicaciones en transcripciones para derivar tickets o clasificar incidencias.
- Etiquetado asistido en anotacion humana: usar el modelo como preanotador en herramientas de etiquetado, reduciendo el esfuerzo manual antes de la revision humana.
- Base para experimentos academicos de NER en espanol: punto de partida reproducible (seed 42, hiperparametros documentados) para comparar variantes de fine-tuning o tecnicas de dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion no identificado en la informacion disponible):

| Metrica | Valor |
|---|---|
| Loss | 0,1352 |
| Precision | 0,8120 |
| Recall | 0,8325 |
| F1 | 0,8221 |
| Accuracy | 0,9689 |

Evolucion por epoca (validation):

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,1347 | 0,7697 | 0,7624 | 0,7660 | 0,9619 |
| 2 | 0,1152 | 0,8092 | 0,8118 | 0,8105 | 0,9674 |
| 3 | 0,1142 | 0,8132 | 0,8251 | 0,8191 | 0,9684 |
| 4 | 0,1241 | 0,7985 | 0,8249 | 0,8115 | 0,9683 |
| 5 | 0,1331 | 0,8096 | 0,8332 | 0,8212 | 0,9690 |
| 6 | 0,1352 | 0,8120 | 0,8325 | 0,8221 | 0,9689 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y el campo `results` del model-index esta vacio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo de pesos (109,3 M parametros), mas activaciones y overhead; en la practica, menos de 2 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB de pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. Tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria suficiente.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores de inferencia compatibles con el Hub (`endpoints_compatible`), y exportacion a ONNX o cuantizacion dinamica si se requiere. No se documentan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (BERT-base) se espera inferencia en milisegundos por secuencia en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este0001/bert-base-spanish-wwm-uncased-ner-conll2002-32 | 109,3 M | no disponible (BERT-base: 512) | NER en espanol | no disponible | Hugging Face (0 descargas) |
| dccuchile/bert-base-spanish-wwm-uncased (BETO) | ~110 M | 512 tokens | Backbone en espanol (no NER) | no disponible en esta ficha | Hugging Face |
| Modelos NER en espanol basados en BETO (p. ej. variantes con fine-tuning en CoNLL-2002) | ~110 M | 512 tokens | NER en espanol | variable segun autor | Hugging Face |

La comparativa se limita al backbone BETO y a variantes de NER en espanol; no se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa. El modelo aqui descrito declara F1 0,8221 en su conjunto de evaluacion, pero sin identificar el split ni el esquema exacto, por lo que la comparacion directa con otras variantes no es fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de un modelo entrenado sobre CoNLL-2002, hereda los sesgos de dominio y anotacion de ese corpus (noticias en espanol, esquema de etiquetas concreto).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en la deteccion de entidades, con precision 0,8120 y recall 0,8325.
- Limitaciones de contexto: no se especifica la longitud de contexto en la informacion proporcionada; BERT-base estandar esta limitado a 512 tokens, por lo que textos largos requieren fragmentacion.
- Limitaciones de idioma: el backbone esta orientado a espanol; no hay evidencia de rendimiento en otros idiomas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el repositorio del modelo base.
- El conjunto de datos de entrenamiento aparece como "None dataset" en la model card; el nombre del modelo sugiere CoNLL-2002, pero no esta confirmado en la documentacion.
- El model-index no incluye resultados y la model card esta generada automaticamente con secciones "More information needed"; la documentacion es insuficiente para produccion.
- El repositorio presenta 0 descargas y 0 likes, y no hay evidencia de validacion externa.
- Ligero sobreajuste: la perdida de validacion sube de 0,1142 (epoca 3) a 0,1352 (epoca 6), aunque el F1 sigue mejorando.
- Las versiones de framework declaradas (Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1, Tokenizers 0.23.3) son poco habituales y conviene verificar compatibilidad al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/este0001/bert-base-spanish-wwm-uncased-ner-conll2002-32
- Modelo base (BETO): https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Repositorio BETO en GitHub: https://github.com/dccuchile/beto
- Paper de BETO: https://arxiv.org/abs/1906.01714
- Corpus CoNLL-2002: https://www.clips.uantwerpen.be/conll2002/ner/
- Documentacion de `transformers` para token classification: https://huggingface.co/docs/transformers/tasks/token_classification
