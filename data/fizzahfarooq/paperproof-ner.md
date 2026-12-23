# FizzahFarooq/paperproof-ner

## Resumen

PaperProof NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en texto cientifico, desarrollado por FizzahFarooq como proyecto de curso universitario. Se trata de un fine-tuning de SciBERT (`allenai/scibert_scivocab_uncased`) sobre el dataset SciER para etiquetar entidades de tipo Task, Method y Dataset en articulos de investigacion, usando esquema BIO (IOB2).

El modelo cuenta con 109.333.255 parametros, es de tipo encoder-only (BERT) y esta orientado a la extraccion de informacion estructurada de literatura cientifica. Su relevancia radica en que facilita tareas de mineria de conocimiento cientifico, como construir grafos de conocimiento o bases de datos de metodos y datasets a partir de papers.

Presenta un F1 estricto a nivel de entidad de 0,8050 en test y 0,7020 en test fuera de distribucion (seed 43), lo que indica un rendimiento solido en dominio pero con caida notable al generalizar fuera del dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, unidireccional enmascarado), base SciBERT |
| Parametros totales | 109.333.255 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por SciBERT, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Tarea | Token classification (NER, esquema BIO/IOB2) |
| Modelo base | allenai/scibert_scivocab_uncased |
| Tamano del repositorio | 0,4 GB |
| Entidades reconocidas | Task, Method, Dataset |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de SciBERT, un transformer encoder derivado de BERT y preentrenado sobre texto cientifico (vocabulario de SciBERT sin cased). La cabeza de clasificacion es de token classification, con etiquetas BIO para las tres categorias de entidad: Task, Method y Dataset.

El entrenamiento se realizo sobre el dataset SciER con los siguientes hiperparametros: learning rate 3e-05, batch size 16, hasta 5 epocas, conservando la mejor epoca segun el conjunto de desarrollo. El autor reporta F1 estricto a nivel de entidad (seqeval, IOB2) de 0,8050 en test y 0,7020 en test fuera de distribucion para el checkpoint correspondiente a la semilla 43. No se mencionan tecnicas de RLHF, DPO ni innovaciones arquitectonicas adicionales.

Detalle importante de preprocesado: SciER divide los numeros en digitos individuales y segmenta por puntuacion. El autor recomienda pre-segmentar el texto con `re.findall(r"\d|[^\W\d_]+|_|[^\w\s]", text)` y asignar a cada palabra la etiqueta de su primer subword.

## Capacidades

- Reconocimiento de entidades nombradas en texto cientifico: extrae entidades de tipo Task, Method y Dataset con etiquetas BIO/IOB2.
- Clasificacion a nivel de token sobre ingles academico y tecnico.
- Extraccion de informacion estructurada de articulos de investigacion.
- No dispone de generacion de texto, razonamiento generativo ni capacidades conversacionales: es un modelo encoder de clasificacion.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin capacidades multimodales (vision, audio) ni modo de pensamiento.
- Idiomas: unicamente ingles.

## Casos de uso

- Indexacion de literatura cientifica: procesar abstracts y secciones de articulos para identificar automaticamente que metodos, datasets y tareas se emplean, habilitando busquedas estructuradas en corpus academicos.
- Construccion de grafos de conocimiento: extraer tripletas implicitas (paper -> metodo -> dataset -> tarea) para alimentar bases de datos relacionales o grafos de conocimiento cientifico.
- Sistemas de recomendacion de papers: enriquecer metadatos con entidades detectadas para mejorar la similitud entre articulos por metodologia o dataset empleado.
- Revision sistematica asistida: automatizar el cribado inicial de estudios identificando que datasets y metodos reporta cada trabajo, reduciendo el esfuerzo manual en revisiones de literatura.
- Extraccion de datasets y benchmarks: generar catalogos de datasets usados en un area concreta a partir de un corpus de papers, util para analisis de tendencias de investigacion.
- Analisis de reproducibilidad: detectar articulos que reportan el uso de un dataset o metodo concreto para auditar la cobertura y trazabilidad de resultados reproducibles.
- Aplicaciones de mineria de texto en editoriales cientificas: pre-etiquetado de entidades para revisores y editores en flujos de gestion de manuscritos.
- Enriquecimiento de repositorios academicos: anotacion de corpus en plataformas como arXiv o bibliotecas digitales con entidades de tipo Task/Method/Dataset.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (F1 estricto a nivel de entidad, seqeval, IOB2, semilla 43):

| Conjunto | F1 estricto (entidad) |
|---|---|
| Test (en distribucion) | 0,8050 |
| Test fuera de distribucion | 0,7020 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a esta tarea) ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 109 millones de parametros, alrededor de 0,5 GB en FP32 y aproximadamente 0,2-0,4 GB en FP16/BF16; el pico puede ser algo mayor segun el tamano de batch y el overhead del framework. El repositorio ocupa 0,4 GB.
- GPU recomendadas: no requiere hardware de datacenter; funciona perfectamente en GPU consumer.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GPUs integradas con memoria suficiente) e incluso en CPU para inferencia en lotes.
- Opciones de despliegue: transformers (pipeline `token-classification`), ONNX Runtime, y despliegue con FastAPI o TorchServe. llama.cpp/Ollama/vLLM no son opciones nativas para este tipo de modelo encoder de clasificacion, aunque tecnicamente podria convertirse a ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de este tamano se espera del orden de decenas de milisegundos por frase en GPU consumer, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Datos de rendimiento reportados |
|---|---|---|---|---|---|
| FizzahFarooq/paperproof-ner | 109,3 M | NER cientifico (Task/Method/Dataset) | no disponible (SciBERT, hasta 512) | GPL-3.0 | F1 0,8050 test / 0,7020 OOD |
| allenai/scibert_scivocab_uncased | ~110 M | Modelo base preentrenado (no NER) | hasta 512 | Apache-2.0 | no aplica (es base) |
| SciER (baseline del dataset, Zhang et al. 2024) | no disponible | NER cientifico (mismo esquema) | no disponible | GPL-3.0 (dataset) | no disponible en la informacion proporcionada |
| Modelos BERT-base genericos fine-tuned para NER (p. ej., dslim/bert-base-NER) | ~110 M | NER general (PER/ORG/LOC/MISC) | hasta 512 | MIT/Apache (segun checkpoint) | no comparable (esquema distinto) |

El detalle de resultados exactos frente a otros NER cientificos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de sobre-etiquetado: el autor advierte que casi todas las frases de entrenamiento contienen al menos una entidad, por lo que el modelo puede marcar demasiadas entidades en texto ordinario o en documentos sin entidades.
- Caida de rendimiento fuera de distribucion: F1 0,7020 en OOD frente a 0,8050 en distribucion, una diferencia de mas de 10 puntos que indica menor robustez ante dominios linguisticos distintos al corpus SciER.
- Preprocesado obligatorio: requiere segmentacion especifica (digitos individuales, puntuacion separada) y usar la etiqueta del primer subword de cada palabra; un uso directo sobre texto no preprocesado puede degradar los resultados.
- Limitacion de idioma: solo ingles academico; no es apropiado para otros idiomas.
- Licencia GPL-3.0: es una licencia copyleft. Si se integra en productos comerciales o distribuidos, hay que revisar cuidadosamente las obligaciones de la GPL (distribucion de codigo fuente derivado). Puede ser restrictiva para uso comercial cerrado.
- Modelo de proyecto de curso: sin garantia de mantenimiento, con 0 descargas y 0 likes en el Hub, y sin datasets de evaluacion publicados mas alla de los F1 reportados.
- Contexto limitado: al ser SciBERT, la ventana efectiva es de hasta 512 tokens; los documentos largos deben dividirse en fragmentos y agregarse las predicciones.
- Riesgo de alucinacion en el sentido de falsos positivos: al clasificar tokens sin un componente generativo, el riesgo no es inventar texto, sino asignar entidades incorrectamente a tokens sin relevancia.

## Enlaces

- Hugging Face: https://huggingface.co/FizzahFarooq/paperproof-ner
- Dataset SciER (GitHub, Zhang et al., EMNLP 2024): https://github.com/edzq/SciER
- Modelo base SciBERT: https://huggingface.co/allenai/scibert_scivocab_uncased
- Paper SciBERT (Beltagy et al., EMNLP 2019): https://arxiv.org/abs/1903.10676 (referencia citada en la model card)
