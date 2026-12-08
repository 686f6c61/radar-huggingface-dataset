# JonusNattapong/thai-nlp-ner

## Resumen

Thai NER (thai-nlp) es un reconocedor de entidades nombradas (NER) para tailandés desarrollado por JonusNattapong, publicado en Hugging Face bajo licencia CC BY-SA 4.0. No se trata de un modelo neuronal de gran tamano, sino de un clasificador secuencial ligero implementado en Rust puro dentro del proyecto thai-nlp, basado en un perceptron promedio estructurado con decodificacion de Viterbi sobre etiquetas BIO. Su proposito es extraer entidades estructuradas (personas, organizaciones, localizaciones, fechas, importes, etc.) de texto tailandes con un coste computacional minimo.

El modelo reconoce 16 tipos de entidad (PERSON, ORGANIZATION, LOCATION, FACILITY, DATE, TIME, MONEY, PERCENT, LEN, AGO, LAW, PHONE, EMAIL, URL, ZIP, TEMPERATURE) y se entreno sobre el corpus ThaiNER v2.2 de PyThaiNLP, incorporando caracteristicas de clusters de palabras derivadas de embeddings de Wikipedia tailandesa. Alcanza un F1 a nivel de entidad del 85,2% en el conjunto de test de ThaiNER v2.2, superando ligeramente a un CRF clasico con caracteristicas estandar (82,6%).

Su relevancia actual radica en que ofrece una alternativa determinista, rapida y de bajisimo consumo de recursos (etiqueta 1.472 frases en unos 0,3 s en un solo nucleo de CPU) frente a modelos transformer multilingues mucho mas pesados, lo que lo hace adecuado para pipelines de extraccion de informacion en produccion donde el tailandes es el idioma principal y el presupuesto de inferencia es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron promedio estructurado con decodificacion de Viterbi sobre etiquetas BIO (implementacion en Rust puro) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (modelo no neuronal; pesos discretos propios del formato thai-nlp) |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | fichero propietario `thai-ner.model` consumido por el binario `thai-nlp` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal profunda, sino un clasificador secuencial lineal de tipo perceptron promedio estructurado. La inferencia se realiza mediante decodificacion de Viterbi sobre una secuencia de etiquetas en formato BIO, lo que garantiza coherencia global de las etiquetas predichas. La implementacion forma parte del proyecto thai-nlp escrito en Rust puro, sin dependencias de frameworks de aprendizaje profundo en tiempo de ejecucion.

El entrenamiento se realizo sobre el corpus ThaiNER v2.2 de PyThaiNLP (Wannaphong Phatthiyaphaibun et al., CC BY 3.0), utilizando la particion train + validation para el modelo publicado. La innovacion principal es la incorporacion de caracteristicas de clusters de palabras obtenidas de embeddings de Wikipedia tailandesa (modelo `thai-embed-wiki-w100` del mismo autor), que aportan informacion distributional sin necesidad de una red neuronal. El autor reporta que el uso de clusters mejora el F1 del 82,4% al 83,0% cuando se entrena solo con train, y que anadir la particion de validacion eleva el resultado final al 85,2%.

## Capacidades

- Reconocimiento de entidades nombradas en tailandes con 16 tipos: PERSON, ORGANIZATION, LOCATION, FACILITY, DATE, TIME, MONEY, PERCENT, LEN, AGO, LAW, PHONE, EMAIL, URL, ZIP y TEMPERATURE.
- Etiquetado a nivel de entidad con coincidencia exacta de span y tipo (evaluacion estricta).
- Extraccion de entidades estructuradas de texto libre: telefonos, correos, URLs, codigos postales, importes monetarios, porcentajes y temperaturas.
- Procesamiento por linea de comandos mediante el binario `thai-nlp ner`, configurable con la variable de entorno `THAI_NLP_NER_MODEL`.
- Inferencia muy rapida en CPU: 1.472 frases de test en aproximadamente 0,3 s en un solo nucleo.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking: es exclusivamente un etiquetador secuencial.
- Capacidad multilingue limitada al tailandes; no se documenta soporte para otros idiomas.

## Casos de uso

- Extraccion de entidades en noticias tailandesas: el modelo identifica personas, organizaciones y localizaciones en articulos, permitiendo construir indices de entidades para buscadores o sistemas de recomendacion de contenido. Su velocidad (miles de frases por segundo en CPU) lo hace viable para procesar corpus completos por lotes.
- Anonimizacion y enmascarado de datos personales (PII): al detectar PERSON, PHONE y EMAIL, puede integrarse en un pipeline previo al almacenamiento de textos para cumplir requisitos de privacidad, sustituyendo entidades sensibles por marcadores.
- Enriquecimiento de registros de atencion al cliente: extraer automaticamente fechas, importes y numeros de pedido (MONEY, DATE, ZIP) de transcripciones o correos en tailandes para poblar bases de datos estructuradas sin intervencion manual.
- Procesamiento de documentos financieros y administrativos: la deteccion de MONEY, PERCENT, DATE y LAW permite extraer clausulas, importes y plazos de contratos o facturas tailandesas para su validacion automatizada.
- Normalizacion de datos de contacto: extraer URLs, correos y telefonos de formularios o textos libres para deduplicar y validar registros en un CRM.
- Preprocesamiento para sistemas RAG o de busqueda: etiquetar entidades en el corpus antes de la indexacion permite filtrar y enrutar consultas por tipo de entidad (por ejemplo, restringir la busqueda a organizaciones o localizaciones).
- Analisis de redes sociales y foros: detectar menciones a personas, lugares y organizaciones en publicaciones tailandesas para monitorizacion de marca o analisis de opinion, con un coste de infraestructura minimo.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test de ThaiNER v2.2 (F1 a nivel de entidad, coincidencia exacta de span y tipo):

| Modelo | Entrenado con | F1 |
|---|---|---|
| Este modelo (publicado) | train + validation | 85,2% |
| Mismo modelo | solo train | 83,0% |
| Sin clusters | solo train | 82,4% |
| CRF (python-crfsuite, caracteristicas estandar) | solo train | 82,6% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna; no se documenta soporte para aceleracion por GPU.
- Cabe en cualquier CPU consumer: el binario Rust es ligero y el modelo se carga en memoria principal.
- Opciones de despliegue: binario `thai-nlp` (Rust) con el subcomando `ner`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo transformer.
- Latencia y throughput: aproximadamente 0,3 s para 1.472 frases en un solo nucleo de CPU, lo que equivale a unas 4.900 frases por segundo por nucleo en el hardware de referencia del autor (modelo de CPU no especificado).

## Comparativa con modelos similares

| Modelo | Tipo | Entidades | Contexto | F1 (ThaiNER v2.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thai NER (thai-nlp) | Perceptron estructurado + Viterbi (Rust) | 16 tipos | no disponible | 85,2% | CC BY-SA 4.0 | Hugging Face + GitHub |
| CRF (python-crfsuite) | CRF con caracteristicas estandar | no disponible | no disponible | 82,6% | no disponible | Referencia interna del autor |
| Modelos transformer multilingues (p. ej. XLM-R) | Transformer encoder | variable | 512 tokens tipico | no disponible en la informacion | variable | Hugging Face |

La comparacion con modelos neuronales multilingues no puede cuantificarse con los datos proporcionados; el autor solo compara contra el CRF de referencia y sus propias ablaciones. Frente a un transformer, la ventaja de este modelo es el coste de inferencia (CPU, sin GPU) y la velocidad; la desventaja es la ausencia de contexto amplio y de capacidades generativas.

## Limitaciones y advertencias

- Modelo especifico de tailandes: no procesa otros idiomas y no se documenta comportamiento en texto mixto tailandes-ingles.
- No es un modelo generativo ni conversacional; no admite instrucciones, tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion en sentido estricto bajo (es un etiquetador extractivo), pero puede producir falsos positivos y negativos en entidades ambiguas o spans solapados, especialmente en textos fuera del dominio de ThaiNER v2.2.
- El F1 del 85,2% se obtuvo entrenando con train + validation; los resultados en datos reales fuera de distribucion pueden ser inferiores.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- Requiere atribucion al corpus ThaiNER v2.2 de PyThaiNLP (CC BY 3.0) y a los embeddings de Wikipedia tailandesa (CC BY-SA) usados para los clusters.
- No se documentan sesgos especificos ni evaluaciones de robustez ante ruido, erratas o texto informal de redes sociales.
- El formato de pesos es propietario del binario `thai-nlp`; no es compatible con ecosistemas estandar de inferencia (transformers, llama.cpp, ONNX).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-ner
- Repositorio del proyecto thai-nlp (Rust): https://github.com/dek1billiontoken/thai-nlp
- Embeddings de Wikipedia tailandesa usados para los clusters: https://huggingface.co/JonusNattapong/thai-embed-wiki-w100
- Corpus ThaiNER v2.2 (PyThaiNLP): https://huggingface.co/datasets/pythainlp/thainer-corpus-v2.2
