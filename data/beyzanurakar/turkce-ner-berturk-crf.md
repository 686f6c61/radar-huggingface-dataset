# beyzanurakar/turkce-ner-berturk-crf

## Resumen

`beyzanurakar/turkce-ner-berturk-crf` es un modelo de reconocimiento de entidades nombradas (NER) para turco que combina el encoder BERTurk (`dbmdz/bert-base-turkish-128k-cased`, vocabulario de 128.000 tokens) con una capa lineal y una capa CRF de decodificacion de secuencias. Identifica entidades de tipo persona (PER), organizacion (ORG) y localizacion (LOC) en texto turco y se distribuye con pesos en PyTorch. Surge de un proyecto de curso universitario de procesamiento de lenguaje natural en el que se comparo esta arquitectura frente a modelos clasicos, RNN y otros transformers bajo las mismas condiciones experimentales.

El modelo se entreno sobre la particion de entrenamiento de WikiANN en turco y reporta un F1 a nivel de entidad de 94,03 en la validacion de WikiANN y de 93,93 ± 0,12 en el test (media de 3 semillas). La relevancia practica esta en que el turco es un idioma morfologicamente rico y de recursos moderados, y los modelos NER especificos para esta lengua con CRF siguen siendo escasos frente a los basados solo en softmax. El modelo se acompaña de una demo en Spaces y de documentacion detallada de sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERTurk + capa lineal + CRF (token classification) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERTurk, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en fp16 durante el entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model.pt`), repositorio de 0,7 GB |

## Arquitectura y entrenamiento

El modelo usa como encoder `dbmdz/bert-base-turkish-128k-cased` (BERTurk, Schweter 2020), un BERT base con vocabulario de 128.000 subpalabras y distincion de mayusculas. Sobre las representaciones del encoder se aplica un dropout de 0,1, una capa lineal de proyeccion a las etiquetas y una capa CRF para modelar la coherencia entre etiquetas de la secuencia. Para cada palabra se utiliza unicamente la representacion de su primer sub-token. El esquema de etiquetado es IOB2 con siete etiquetas: O, B-PER, I-PER, B-ORG, I-ORG, B-LOC e I-LOC.

El entrenamiento se realizo sobre la particion de entrenamiento de WikiANN en turco, con una tasa de aprendizaje de 5e-5 para el encoder y de 1e-3 para la capa CRF y la capa de salida, 8 epocas y precision fp16. La version publicada corresponde a la semilla 44. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de entidades nombradas en turco en tres categorias: persona (PER), organizacion (ORG) y localizacion (LOC).
- Tokenizacion subpalabra con vocabulario de 128.000 tokens y tratamiento sensible a mayusculas.
- Decodificacion con CRF que impone transiciones validas entre etiquetas IOB2.
- Clasificacion a nivel de token mediante el pipeline `token-classification` de Transformers.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada: el modelo esta entrenado exclusivamente para turco.

## Casos de uso

- Extraccion de entidades en articulos de Wikipedia en turco: el modelo se entreno con datos de WikiANN (derivados de Wikipedia), por lo que es adecuado para poblar grafos de conocimiento o mejorar la busqueda a partir de texto enciclopedico con un F1 esperado alrededor de 94.
- Anonimizacion de documentos: deteccion de nombres de personas y organizaciones en formularios, informes y correos para sustituirlos antes de compartir datos, aprovechando las etiquetas PER y ORG.
- Analisis de noticias y seguimiento de menciones: indexar personas, empresas e instituciones en un corpus periodistico para monitorizar apariciones a lo largo del tiempo, teniendo en cuenta que el rendimiento puede caer en dominios distintos de Wikipedia.
- Enriquecimiento de registros empresariales: normalizacion y extraccion de localizaciones en direcciones o descripciones de empresa para geocodificacion y deduplicacion.
- Etiquetado asistido en proyectos de anotacion: preanotar entidades en un corpus turco para que anotadores humanos revisen y corrijan, reduciendo el tiempo de anotacion inicial.
- Deteccion de fuga de informacion en registros de soporte: identificar nombres de personas y organizaciones en tickets de cliente antes de almacenarlos en sistemas con requisitos de privacidad.
- Linea base de investigacion en NER turco: el modelo y sus resultados (incluidos los del test independiente Turkish-WikiNER) sirven como referencia para comparar modelos clasicos, RNN y transformers en idiomas de recursos moderados.

## Benchmarks y rendimiento

Resultados publicados por el autor (F1 a nivel de entidad, evaluacion con seqeval):

| Evaluacion | F1 |
|---|---|
| WikiANN-tr validation (esta version, semilla 44) | 94,03 |
| WikiANN-tr test (media de 3 semillas ± desviacion) | 93,93 ± 0,12 |
| Turkish-WikiNER, test independiente (3 semillas, estricto) | 63,89 ± 1,01 |
| Turkish-WikiNER, tolerante a diferencias de regla de etiquetado | 74,10 |

El autor atribuye la caida en el test independiente a dos causas: las reglas de etiquetado de ambos conjuntos difieren (por ejemplo, en WikiANN las nacionalidades se etiquetan como localizacion y los titulos de obras y eventos como organizacion) y a la presencia de nombres no vistos en entrenamiento. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con un BERT base y un repositorio de 0,7 GB, la inferencia en fp32 o fp16 cabe en GPU de consumo; el dato exacto no esta documentado.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con al menos 4-8 GB de VRAM es suficiente para un BERT base en fp16, aunque no se confirma en la informacion disponible.
- Cabida en GPU de consumo: previsiblemente si (tarjetas tipo RTX 3060 o superiores), aunque no hay cifras publicadas.
- Opciones de despliegue: los pesos estan en `model.pt` (state dict de PyTorch); la model card indica que el codigo para construir y ejecutar el modelo esta en el `app.py` de la Space de demo. No se documenta conversion a GGUF, ONNX ni compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER (tr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beyzanurakar/turkce-ner-berturk-crf` | no disponible (base BERTurk) | no disponible | F1 93,93 en WikiANN-tr test | MIT | Hugging Face (pesos `model.pt`) |
| `dbmdz/bert-base-turkish-128k-cased` (modelo base) | no disponible en la informacion | no disponible | no es modelo NER; requiere fine-tuning | no disponible en la informacion | Hugging Face |
| Turkish-WikiNER (Altinok, 2023) | no aplica (conjunto de evaluacion) | no aplica | usado como test independiente (F1 63,89) | CC BY-SA 4.0 | no disponible en la informacion |

No se dispone de datos de otros modelos NER turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Nombres de persona de una sola palabra se pasan por alto con frecuencia cuando en la frase aparece otro nombre: aproximadamente el 39 % en pruebas controladas. Los nombres con apellido se detectan casi siempre.
- El rendimiento baja en texto escrito integramente en mayusculas: aproximadamente el 53 % en nombres y apellidos extranjeros.
- Nombres propios que tambien son palabras comunes (deniz, umut, can) escritos en minuscula se detectan rara vez.
- Las nacionalidades (Japon, Turk) se etiquetan como localizacion por la regla del conjunto de entrenamiento, lo que puede no coincidir con las expectativas de otras taxonomias.
- Los datos de entrenamiento se generaron automaticamente a partir de Wikipedia (estandar plateado), por lo que el rendimiento puede caer en noticias, redes sociales u otros dominios.
- El modelo no debe usarse por si solo en sistemas que tomen decisiones automaticas sobre personas.
- La licencia MIT permite uso comercial, pero la model card no documenta terminos adicionales ni garantias.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y el modelo procede de un proyecto academico sin validacion externa mas alla de la reportada por el autor.
- No se documentan sesgos especificos mas alla de los derivados del sesgo de Wikipedia y de la distribucion del conjunto WikiANN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beyzanurakar/turkce-ner-berturk-crf
- Demo en Spaces: https://huggingface.co/spaces/beyzanurakar/turkce-ner-demo
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-128k-cased
- Conjunto WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
- Referencias citadas en la model card: WikiANN (Pan et al., 2017), Turkish-WikiNER (Altinok, 2023, CC BY-SA 4.0), BERTurk (Schweter, 2020).
