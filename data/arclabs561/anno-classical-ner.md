# arclabs561/anno-classical-ner

## Resumen

Anno classical NER es un conjunto de parametros entrenados para el reconocimiento de entidades nombradas (NER) en ingles, desarrollado por arclabs561 dentro del proyecto Anno. No se trata de un modelo neuronal profundo, sino de dos lectores clasicos de entidades: un modelo de campos aleatorios condicionales (CRF) y un modelo de Markov oculto (HMM), ambos orientados a detectar personas, organizaciones y localizaciones en texto. El repositorio de Hugging Face distribuye exclusivamente los ficheros JSON con los pesos y tablas estadisticas aprendidas, no los datos de entrenamiento ni un pipeline de inferencia empaquetado.

La relevancia de esta publicacion es acotada pero concreta: ofrece una linea base ligera y determinista de NER clasico, entrenada sobre WikiANN en ingles, util para comparaciones con modelos neuronales, para entornos con restricciones severas de computo o para estudiar el comportamiento de CRF y HMM frente a arquitecturas transformer. El CRF se entreno con 15.000 frases y el HMM con 20.000 frases del subconjunto ingles de WikiANN (PAN-X).

No hay informacion sobre arquitectura transformer, numero de parametros, ventana de contexto ni cuantizacion, ya que el modelo no es un modelo de lenguaje generativo. La licencia es doble, MIT o Apache 2.0, a eleccion del usuario, y los pesos estan en formato JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRF (conditional random field) y HMM (hidden Markov model) clasicos |
| Parametros totales | no disponible (ficheros JSON de pesos y tablas; no se publica recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos por frase, sin ventana declarada) |
| Tipos de cuantizacion | no aplica (pesos JSON, no cuantizables como redes neuronales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 o MIT, a eleccion del usuario |
| Formato de pesos | JSON (ficheros de parametros) |

## Arquitectura y entrenamiento

El modelo combina dos aproximaciones clasicas de etiquetado secuencial. El CRF emplea pesos de caracteristicas y de transicion entre etiquetas, lo que le permite modelar dependencias entre etiquetas consecutivas de forma global. El HMM usa probabilidades a priori, matrices de transicion y tablas de emision con backoff, un esquema mas simple y rapido pero con menor capacidad de modelar caracteristicas ricas del contexto. Ambos reconocen las categorias persona, organizacion y localizacion.

El CRF se entreno sobre 15.000 frases en ingles de WikiANN y el HMM sobre 20.000 frases del mismo corpus. WikiANN (PAN-X) anota texto de Wikipedia de forma automatica, por lo que las etiquetas contienen ruido derivado del proceso de anotacion automatica. El autor advierte que el comportamiento en otros dominios puede diferir del observado en Wikipedia. El repositorio incluye un fichero SHA256SUMS para verificar la integridad byte a byte de los ficheros entrenados originales, y enlaza los scripts de entrenamiento del CRF y del HMM en el repositorio de GitHub del proyecto.

## Capacidades

- Reconocimiento de entidades nombradas de tres tipos: persona, organizacion y localizacion.
- Etiquetado secuencial a nivel de frase en ingles.
- Dos implementaciones alternativas (CRF y HMM) para comparar precision y velocidad.
- Verificacion de integridad de los pesos mediante SHA256SUMS.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio.
- No genera texto: es un etiquetador, no un modelo generativo.

## Casos de uso

- Extraccion de entidades en articulos de Wikipedia en ingles: el modelo esta entrenado sobre ese mismo dominio, por lo que es el escenario mas alineado con sus datos de entrenamiento y su comportamiento esperado.
- Linea base para evaluar modelos NER neuronales: al ser un CRF y un HMM clasicos, sirve como referencia de comparacion en experimentos academicos de etiquetado secuencial.
- Preprocesado ligero en pipelines de NLP: al no requerir GPU ni framework de deep learning, puede integrarse en scripts de Python para anotar grandes volumenes de texto en CPU.
- Docencia y estudio de modelos probabilisticos: los ficheros JSON de pesos y transiciones permiten inspeccionar directamente las tablas aprendidas y entender el funcionamiento interno de CRF y HMM.
- Entornos con restricciones de recursos: despliegue en sistemas embebidos o servidores sin acelerador, donde un modelo transformer seria inviable.
- Anonimizacion preliminar de texto: la deteccion de entidades de tipo persona puede usarse como primer paso para localizar nombres propios antes de un proceso de redaccion, con revision humana posterior.
- Analisis exploratorio de corpus: extraccion rapida de menciones de organizaciones y localizaciones para construir estadisticas descriptivas de un conjunto de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos CRF y HMM se ejecutan en CPU sobre ficheros JSON de pesos.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier GPU consumer: si, aunque no es necesario usar GPU.
- Opciones de despliegue: scripts propios del proyecto Anno (Python) que carguen los ficheros JSON; no hay integracion declarada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; al ser modelos por frase y en CPU, la latencia dependera del tamano de la frase y de la implementacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anno classical NER | CRF + HMM clasicos | no disponible | no disponible | en | Apache 2.0 / MIT | Hugging Face (pesos JSON) |
| spaCy (modelos NER en ingles) | Red neuronal (CNN/transformer segun version) | no disponible | por documento | varios | MIT | pip, ampliamente desplegado |
| Stanford NER (CRFClassifier) | CRF | no disponible | por frase/documento | en y otros | GPL (segun distribucion) | Java, distribuido por Stanford NLP |
| BERT-base NER fine-tuned | Transformer encoder | ~110 M | 512 tokens | en (segun checkpoint) | Apache 2.0 (segun checkpoint) | Hugging Face |

La comparativa es orientativa: no se dispone de resultados de benchmarks de Anno classical NER que permitan contrastar su precision frente a estas alternativas. La diferencia principal es que Anno classical NER no es un modelo neuronal y solo cubre tres tipos de entidad en ingles.

## Limitaciones y advertencias

- Solo reconoce tres tipos de entidad (persona, organizacion, localizacion); no cubre fechas, cantidades, miscelanea ni otras categorias.
- Entrenado exclusivamente en ingles; no soporta otros idiomas.
- Los datos de WikiANN se anotan de forma automatica, por lo que las etiquetas contienen ruido que puede degradar la precision.
- El autor advierte que el comportamiento en dominios distintos de Wikipedia puede diferir; no hay evaluacion fuera de dominio publicada.
- No se publican metricas de precision, recall ni F1, lo que impide estimar su calidad real.
- No es un modelo generativo: no puede usarse para generacion de texto, razonamiento ni agentes.
- La licencia de los pesos es MIT o Apache 2.0, pero los datos de entrenamiento (WikiANN y texto de Wikipedia) estan bajo CC BY-SA y el dataset empaquetado no declara licencia, lo que conviene revisar antes de un uso comercial.
- No hay pipeline de inferencia empaquetado en Hugging Face; es necesario usar el codigo del repositorio de GitHub del proyecto.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arclabs561/anno-classical-ner
- Snapshot del codigo fuente de Anno: https://github.com/arclabs561/anno/tree/3a25a0abb11b6b90583a98e79ccefe1a0e9ab83a
- Script de entrenamiento del CRF: https://github.com/arclabs561/anno/blob/3a25a0abb11b6b90583a98e79ccefe1a0e9ab83a/scripts/train_crf_weights.py
- Script de entrenamiento del HMM: https://github.com/arclabs561/anno/blob/3a25a0abb11b6b90583a98e79ccefe1a0e9ab83a/scripts/train_hmm_params.py
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
- Discusion sobre la licencia de WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann/discussions/6
