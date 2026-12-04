# Javier-grau/bert-ner-conll

## Resumen

bert-ner-conll es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de google-bert/bert-base-cased sobre una tarea de token classification. Lo publica el usuario Javier-grau en Hugging Face y su nombre sugiere un ajuste sobre el corpus CoNLL (probablemente CoNLL-2003, aunque la model card no lo confirma y describe el conjunto de entrenamiento como "unknown dataset"). Se trata, por tanto, de un modelo de 107,7 millones de parametros con arquitectura transformer encoder de tipo BERT, sin componentes generativos.

El modelo resuelve una tarea acotada y bien definida: etiquetar secuencias de tokens con categorias de entidades (persona, organizacion, localizacion, etc., segun el esquema de etiquetas empleado en el entrenamiento). Su relevancia practica esta en que ofrece un punto de partida ligero y rapido para pipelines de extraccion de informacion, con metricas de validacion declaradas por el autor de F1 = 0,9463 y precision = 0,9401.

Es importante subrayar que la model card es practicamente un esqueleto autogenerado por el Trainer: no documenta el dataset, los idiomas, los usos previstos ni las limitaciones. Cualquier evaluacion en produccion debe hacerse de forma independiente antes de confiar en las cifras declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) |
| Parametros totales | 107.726.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de BERT base; no declarado en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32; no se publican versiones GGUF, ONNX ni int8) |
| Idiomas soportados | no disponible (el modelo base es cased y multilingue parcial, pero el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Token classification (NER) |
| Modelo base | google-bert/bert-base-cased |
| Tamano del repo | 0,4 GB |
| Version de Transformers usada | 5.24.0 |

## Arquitectura y entrenamiento

El modelo es un BERT base estandar: 12 capas de transformer encoder, 768 dimensiones ocultas, 12 cabezas de atencion y 110 millones de parametros aproximadamente, con una cabeza de clasificacion token a token anadida para la tarea de NER. No incorpora innovaciones arquitectonicas: es el esquema clasico de fine-tuning de BERT para etiquetado de secuencias. El tokenizador es el de bert-base-cased, sensible a mayusculas, lo que suele beneficiar a la deteccion de nombres propios.

El entrenamiento se realizo con el Trainer de Hugging Face durante 3 epocas, con learning rate 2e-5, batch size de 8 en entrenamiento y evaluacion, semilla 42, optimizador AdamW (variante fused) y scheduler lineal. El conjunto de datos no se especifica en la model card ("unknown dataset"), aunque el nombre del modelo apunta a CoNLL. No se documenta el numero de tokens de entrenamiento, la composicion del corpus ni si hubo etapas de RLHF o DPO (lo cual es esperable que no las haya, al tratarse de una tarea discriminativa). El loss de validacion final fue 0,0601.

## Capacidades

- Etiquetado de entidades nombradas a nivel de token: identificacion de personas, organizaciones, localizaciones y otras categorias segun el esquema de etiquetas del corpus de entrenamiento (no documentado).
- Clasificacion de secuencias cortas y medias: al ser un encoder BERT, procesa hasta 512 tokens por pasada.
- Extraccion de informacion estructurada a partir de texto no estructurado.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo, no generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no declaradas; el modelo base es cased y entrenado originalmente en ingles y otros idiomas, pero el fine-tuning puede haberlo especializado en un unico idioma.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en documentos legales o contractuales: el modelo puede etiquetar nombres de personas, empresas y jurisdicciones en fragmentos de hasta 512 tokens, lo que permite alimentar un pipeline de revision contractual con datos estructurados.
- Enriquecimiento de bases de datos CRM: procesar correos y notas de clientes para detectar organizaciones y localizaciones y poblar campos estructurados automaticamente.
- Preprocesado para sistemas de busqueda y RAG: identificar entidades en los documentos antes de indexarlos, de modo que las consultas puedan filtrarse por entidad ademas de por similitud semantica.
- Analisis de noticias y monitorizacion de medios: detectar personas y organizaciones mencionadas en articulos para construir grafos de co-ocurrencia o alertas tematicas.
- Anonimizacion y cumplimiento de privacidad: localizar nombres de personas en textos antes de aplicar seudonimizacion, como paso previo a la redaccion de datos personales.
- Etiquetado asistido en anotacion humana: usar las predicciones del modelo como preanotacion en herramientas como Label Studio o Prodigy, reduciendo el coste de anotacion manual.
- Clasificacion de tickets de soporte: extraer productos, empresas y ubicaciones de los tickets para enrutarlos al equipo adecuado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,0601 |
| Precision | 0,9401 |
| Recall | 0,9527 |
| F1 | 0,9463 |
| Accuracy | 0,9871 |

Evolucion por epoca segun la model card:

| Epoca | Paso | Loss validacion | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1 | 1756 | 0,0717 | 0,9009 | 0,9345 | 0,9174 | 0,9803 |
| 2 | 3512 | 0,0655 | 0,9328 | 0,9467 | 0,9397 | 0,9854 |
| 3 | 5268 | 0,0601 | 0,9401 | 0,9527 | 0,9463 | 0,9871 |

No se han publicado comparaciones con otros modelos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a esta tarea; no hay resultados de CoNLL-2003 test declarados).

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,45 GB de pesos, mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM en fp16/bf16: alrededor de 0,25 GB de pesos; tambien ejecutable en CPU con latencia aceptable para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobredimensionada; el modelo funciona bien en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GTX 1650 o inferiores.
- Opciones de despliegue: transformers con pipeline de token-classification, Text Generation Inference no aplica (no es generativo), ONNX Runtime tras conversion manual, TorchScript, o servicio con FastAPI + transformers. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no estan disponibles sin conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada; en una GPU moderna se espera del orden de milisegundos por secuencia de 512 tokens, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-ner-conll | 107,7 M | 512 tokens | NER | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | ~108 M | 512 tokens | NER (CoNLL-2003, 4 clases) | Apache 2.0 | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 tokens | NER | Apache 2.0 | Hugging Face |
| flair/ner-english-ontonotes-large | ~400 M | variable | NER (18 clases) | MIT | Hugging Face |

Los modelos comparables son alternativas consolidadas con documentacion completa de dataset y evaluacion; bert-ner-conll carece de esa documentacion, lo que dificulta una comparacion rigurosa. No se dispone de datos de rendimiento cruzado en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el esquema de etiquetas, por lo que se desconoce que categorias predice exactamente y en que dominio fue ajustado.
- No se declaran los idiomas soportados; el nombre sugiere CoNLL (probablemente ingles), pero no esta confirmado.
- Las metricas declaradas no han sido verificadas de forma independiente y corresponden al conjunto de validacion del autor, no a un test publico.
- Riesgo de sobreajuste al dominio del corpus de entrenamiento; el rendimiento puede degradarse en textos de otros generos (clinico, legal, redes sociales).
- Alucinacion en sentido estricto no aplica (modelo discriminativo), pero si puede producir etiquetas erroneas con alta confianza en entidades desconocidas o fuera del esquema.
- Sesgos potenciales heredados de bert-base-cased y del corpus de ajuste: sesgos de genero, geograficos y culturales en la deteccion de nombres y organizaciones.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de bert-base-cased conviene revisar las condiciones del modelo base (tambien Apache 2.0).
- El repositorio muestra 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- No hay versiones cuantizadas ni ONNX publicadas; el despliegue en entornos sin PyTorch requiere conversion manual.
- Fecha de creacion declarada en 2026, lo que sugiere que el modelo es muy reciente y carece de rodaje en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Javier-grau/bert-ner-conll
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Documentacion de token classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
- Corpus CoNLL-2003 (referencia no confirmada por el autor): https://www.clips.uantwerpen.be/conll2003/ner/
