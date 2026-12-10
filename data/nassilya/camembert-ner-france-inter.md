# Nassilya/camembert-ner-france-inter

## Resumen

Camembert-ner-france-inter es un modelo de reconocimiento de entidades nombradas (NER) publicado en Hugging Face por el usuario Nassilya. Se trata de un ajuste fino de CamemBERT, el modelo de lenguaje enmascarado para frances derivado de la arquitectura RoBERTa y entrenado por Inria y Facebook AI Research. El identificador del repositorio sugiere que el ajuste se ha orientado a la extraccion de entidades en transcripciones o contenidos de France Inter, la emisora publica de radio francesa.

El modelo se distribuye en formato safetensors con 110.032.898 parametros, lo que coincide con el tamano del checkpoint base de CamemBERT (aproximadamente 110 millones de parametros). La tarea declarada en el pipeline es token-classification, es decir, clasificacion a nivel de token para etiquetar secuencias de texto con categorias de entidades como personas, organizaciones o localizaciones.

La relevancia de este modelo es acotada: cuenta con 10 descargas y ningun "like", y su model card es la plantilla autogenerada de Hugging Face sin informacion cumplimentada sobre datos de entrenamiento, licencia, idiomas o evaluacion. Cualquier uso en produccion requiere una validacion previa por parte del integrador, dado que no hay documentacion tecnica publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT, basado en RoBERTa) |
| Parametros totales | 110.032.898 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CamemBERT base soporta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es de frances) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Pipeline | token-classification |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es CamemBERT, un transformer encoder de tipo RoBERTa adaptado al frances, con vocabulario SentencePiece entrenado sobre el corpus OSCAR. El checkpoint publicado tiene 110.032.898 parametros, coherente con la configuracion base del modelo original. Al ser un modelo de clasificacion de tokens, la cabeza de salida es una capa lineal que proyecta la representacion contextual de cada token a las etiquetas de entidad del esquema BIO o BIOES correspondiente.

No hay informacion publicada sobre el procedimiento de ajuste fino: ni el dataset utilizado, ni el numero de epocas, ni los hiperparametros, ni si se aplicaron tecnicas de regularizacion o aumentacion de datos. Tampoco se documenta el esquema de etiquetas ni el numero de clases de entidad. El nombre del repositorio apunta a un corpus vinculado a France Inter, pero esta inferencia no esta confirmada por el autor.

## Capacidades

- Reconocimiento de entidades nombradas en texto: clasificacion de tokens en categorias de entidad, presumiblemente en frances.
- Extraccion de informacion estructurada a partir de texto no estructurado (nombres, organizaciones, lugares, segun el esquema de etiquetas no documentado).
- Procesamiento de documentos de hasta 512 tokens por pasada, limite habitual de CamemBERT.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No tiene capacidades de vision, audio ni generacion de texto.
- Capacidades multilingues: no documentadas; el modelo base es monolingue en frances.

## Casos de uso

- Extraccion de entidades en archivos de radio: procesar transcripciones de programas de France Inter para identificar personas entrevistadas, organizaciones mencionadas y localizaciones, facilitando la indexacion y busqueda semantica del archivo sonoro.
- Enriquecimiento de bases de datos periodisticas: etiquetar articulos o notas de prensa con entidades nombradas para construir grafos de conocimiento y permitir consultas por entidad.
- Anonimizacion de documentos: detectar nombres de personas en textos antes de su publicacion o comparticion, como paso previo a la sustitucion por seudonimos.
- Analisis de menciones mediaticas: medir la frecuencia y el contexto de aparicion de organizaciones o figuras publicas en un corpus de noticias francesas.
- Preprocesamiento para sistemas de respuesta a preguntas: identificar entidades en el contexto para restringir el espacio de busqueda de respuestas extractivas.
- Monitorizacion de contenidos: clasificar flujos de texto en tiempo casi real para detectar menciones a entidades de interes, con la salvedad de que el rendimiento real no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos, mas activaciones y memoria del tokenizador; en la practica, menos de 2 GB para lotes pequenos.
- VRAM estimada en fp16: alrededor de 0,22 GB para pesos; en cuantizacion int8, en torno a 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite procesar lotes grandes con holgura. Tambien funciona en CPU para volumenes moderados.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, dado su tamano reducido.
- Opciones de despliegue: transformers con pipeline de token-classification, ONNX Runtime, TorchScript, o servidores de inferencia como TGI o vLLM (aunque para un encoder de este tamano el beneficio de vLLM es limitado).
- Latencia y throughput: no disponibles; en CPU se espera un rendimiento del orden de decenas de documentos por segundo para secuencias cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nassilya/camembert-ner-france-inter | 110 M | 512 tokens (base) | NER | no disponible | Hugging Face |
| Jean-Baptiste/camembert-ner | 110 M | 512 tokens | NER | no disponible | Hugging Face |
| flair/ner-french | no disponible | no disponible | NER | no disponible | Hugging Face |
| dslim/bert-base-NER | 110 M | 512 tokens | NER (ingles) | MIT | Hugging Face |

La comparacion con alternativas es aproximada: no hay datos de evaluacion del modelo de Nassilya que permitan contrastar su calidad frente a otros ajustes de NER en frances. Los modelos citados comparten arquitectura y tamano similares, pero sus esquemas de etiquetas y dominios de entrenamiento pueden diferir sustancialmente.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluacion; no es posible determinar la calidad ni la equidad del modelo.
- Riesgo de alucinacion de entidades: como todo modelo discriminativo, puede etiquetar tokens incorrectamente, especialmente en textos con ruido, abreviaturas o nombres poco frecuentes.
- Esquema de etiquetas desconocido: sin documentacion, el integrador debe inspeccionar la configuracion del modelo para conocer las clases de entidad disponibles.
- Limitacion de contexto a 512 tokens, lo que obliga a segmentar documentos largos y puede perder entidades en los limites de fragmento.
- Idioma presumiblemente limitado al frances; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no declarada: no se puede asumir permiso para uso comercial sin consultar al autor.
- Popularidad muy baja (10 descargas, 0 likes): no hay evidencia de uso en produccion ni comunidad que valide el modelo.
- Fecha de creacion futura en los metadatos del repositorio (2026), lo que sugiere que los datos de la ficha pueden estar incompletos o mal registrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nassilya/camembert-ner-france-inter
- Paper de CamemBERT: https://arxiv.org/abs/1911.03894
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al.): https://arxiv.org/abs/1910.09700
