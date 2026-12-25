# l0c4lh0s7/Hindi-ner-v2

## Resumen

Hindi-ner-v2 es un modelo de reconocimiento de entidades nombradas (NER) en hindi, desarrollado por el usuario l0c4lh0s7 y ajustado a partir de `google/muril-base-cased` (237 millones de parámetros). Su proposito es identificar cinco tipos de entidad (`PER`, `LOC`, `ORG`, `NUMEX`, `TIMEX`) en transcripciones de voz en hindi escritas en escritura devanagari y en estilo ASR: sin puntuacion, con numeros escritos como palabras y con disfluencias propias del habla espontanea.

El modelo se construyo en el contexto del pipeline de datos de Syrinx-3B (Inter IIT Tech Meet 15.0, Sarvam). Su relevancia radica en que unifica etiquetas de HiNER, Naamapadam, IL-NER Hindi y MASSIVE hi-IN en un unico esquema, e incorpora una segunda etapa de entrenamiento con datos reescritos como salida ASR. El autor reporta que el rendimiento en texto tipo transcripcion se mantiene a menos de 0,02 puntos de F1 respecto al texto limpio, frente a caidas de hasta 0,10 en IndicNER.

Advertencia importante: el repositorio publicado contiene solo codigo y model card, no los pesos. El propio autor indica que los pesos no son publicos y que la carga requiere un repositorio privado (`cryptic-mortal/Hindi-ner-v2`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base, encoder bidireccional), derivado de google/muril-base-cased |
| Parametros totales | 237 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion; la model card recomienda fragmentos de ~35 palabras y `max_length=256` en el tokenizer |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), escritura devanagari, texto en estilo ASR |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | no disponible en el repositorio (weights no publicados); libreria transformers |

## Arquitectura y entrenamiento

El modelo es un encoder basado en BERT (`google/muril-base-cased`) con cabeza de clasificacion de tokens (`AutoModelForTokenClassification`), de 237 millones de parametros. La etiqueta de cada palabra se asigna a partir de su primer sub-token (`word_ids`), lo que permite trabajar con entradas segmentadas por espacios (`is_split_into_words=True`). El preprocesado que se documenta elimina signos como `।॥,.?!'()` y divide el texto en palabras antes de la tokenizacion.

El entrenamiento consta de dos etapas. La primera emplea datos de NER en hindi provenientes de `cfilt/HiNER-original`, `ai4bharat/naamapadam`, `Sankalp-Bahad/NER-Dataset` y `AmazonScience/massive`, relabelados a un esquema unico de cinco tipos de entidad (`PER`, `LOC`, `ORG`, `NUMEX`, `TIMEX`). La segunda etapa emplea datos reescritos como salida ASR: se elimina la puntuacion, los digitos se convierten en palabras y se simulan muletillas y errores de deletreo. La model card no detalla numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO (en un modelo encoder con cabeza NER no se menciona ningun procedimiento de este tipo).

## Capacidades

- Reconocimiento de entidades nombradas en hindi con cinco tipos: personas (`PER`), lugares (`LOC`), organizaciones (`ORG`), numeros y cantidades (`NUMEX`) y fechas, horas y duraciones (`TIMEX`).
- Trabajo directo sobre texto en estilo ASR: sin puntuacion, con numeros escritos en palabras, con muletillas y errores de deletreo.
- Robustez declarada frente a texto transcrito: el F1 en texto estilo transcripcion se mantiene a menos de 0,02 del F1 en texto limpio, mientras que IndicNER cae hasta 0,10.
- Generalizacion a dominios no vistos: se evalua en MultiCoNER II Hindi y WikiANN Hindi, no incluidos en el entrenamiento segun la model card.
- Clasificacion a nivel de palabra: cada palabra recibe la etiqueta de su primer sub-token.
- No dispone de generacion de texto, razonamiento generativo, codigo, vision, tool calling, agentes ni capacidades multilingues fuera del hindi (los tags del repositorio declaran unicamente `hi`).

## Casos de uso

- Extraccion de entidades en transcripciones de atencion al cliente: al procesar la salida de un ASR en hindi, el modelo detecta nombres de personas, ubicaciones y organizaciones sin necesidad de reconstruir puntuacion, gracias al entrenamiento con datos en estilo ASR.
- Indexado de llamadas de call center: extraer `PER`, `ORG` y `TIMEX` de conversaciones grabadas y transcritas para poblar un CRM o un motor de busqueda sobre registros de llamadas.
- Procesamiento de comandos hablados: evaluado sobre MASSIVE hi-IN (comandos hablados), es adecuado para asistentes de voz que necesitan extraer lugares o fechas de una orden dictada.
- Extraccion de fechas, horas y cifras de notas de voz: los tipos `TIMEX` y `NUMEX` cubren expresiones temporales y numericas escritas como palabras, frecuentes en dictados.
- Anonimizacion y enmascarado de datos personales en hindi: detectar `PER` en documentos o transcripciones para reemplazar nombres antes de almacenar o compartir el texto.
- Enriquecimiento de corpus para entrenamiento de modelos mayores: la model card indica que el modelo forma parte del pipeline de datos de Syrinx-3B, de modo que su uso natural es el etiquetado automatico de datos en hindi.
- Analisis de contenido en hindi para investigacion social o periodismo: deteccion de lugares, organizaciones y fechas en grandes volumenes de texto devanagari.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero). La metrica es Entity F1 con coincidencia estricta (strict).

| Dataset de test | F1 | Precision | Recall |
|---|---|---|---|
| HiNER test (non-templated), ASR-style | 0,8621 | 0,8533 | 0,8711 |
| IL-NER Hindi test, ASR-style | 0,8020 | 0,7971 | 0,8070 |
| Naamapadam Hindi test, ASR-style | 0,8223 | 0,8145 | 0,8301 |
| MASSIVE hi-IN test (spoken commands) | 0,8139 | 0,7869 | 0,8428 |
| MultiCoNER II Hindi test (unseen) | 0,7071 | 0,6673 | 0,7520 |
| WikiANN Hindi test (unseen) | 0,6516 | 0,6333 | 0,6710 |

Datos adicionales reportados en la model card (no incluidos en el model-index):

- MultiCoNER II Hindi (unseen): 0,707 de F1 frente a 0,629 de IndicNER.
- El ajuste fino mejora entre 12 y 19 puntos de F1 respecto a un encoder MuRIL congelado con cabeza lineal.
- Sobre transcripciones reales del Final-Dataset, `PER`, `LOC` y `TIMEX` alcanzan un F1 de 0,85 a 0,87 con coincidencia relajada.
- En texto estilo transcripcion, el F1 se mantiene a menos de 0,02 del obtenido en texto limpio, mientras que IndicNER cae hasta 0,10.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1 GB solo para pesos (237 M de parametros), mas el estado del tokenizer y las activaciones; con cuantizacion o fp16 seria sustancialmente menor, aunque no hay datos publicados de cuantizacion.
- Cabe en GPU de consumo: el tamano de 237 M de parametros es compatible con tarjetas de gama media y baja, asi como con ejecucion en CPU, aunque no se aportan cifras concretas de VRAM ni de latencia.
- GPU recomendadas: no disponible; por tamano, no requiere GPUs de centro de datos como A100 o H100.
- Opciones de despliegue: transformers (`AutoTokenizer`, `AutoModelForTokenClassification`); al ser un encoder BERT, es compatible en principio con frameworks de inferencia como ONNX Runtime o vLLM, aunque no se documenta ningun despliegue concreto. No hay pesos publicados, por lo que no es posible desplegarlo realmente sin acceso al repositorio privado.
- Latencia y throughput estimados: no disponible.
- Nota critica: aunque el hardware necesario seria modesto, la ausencia de pesos publicos impide ejecutar el modelo tal como se distribuye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 MultiCoNER II Hindi | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Hindi-ner-v2 | 237 M | no disponible (~35 palabras por fragmento recomendado) | 0,707 | CC-BY-SA-4.0 | No publicos (solo codigo y model card) |
| IndicNER | no disponible | no disponible | 0,629 | no disponible | no disponible en la informacion |
| MuRIL base + cabeza lineal congelada | 237 M (base) | no disponible | entre 12 y 19 puntos de F1 por debajo de Hindi-ner-v2 | no disponible | no disponible en la informacion |
| google/muril-base-cased | 237 M | no disponible | no disponible | no disponible | no disponible en la informacion |

Las unicas comparaciones cuantitativas disponibles son las declaradas por el autor: 0,707 frente a 0,629 de IndicNER en MultiCoNER II Hindi y una mejora de 12 a 19 puntos sobre MuRIL congelado con cabeza lineal. No hay datos de contexto, licencia ni disponibilidad de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio de Hugging Face: la model card indica que solo contiene codigo y documentacion y que la carga exige un repositorio privado (`cryptic-mortal/Hindi-ner-v2`). El modelo no es directamente utilizable tal como se descarga.
- El rendimiento cae de forma marcada en dominios no vistos: 0,6516 de F1 en WikiANN Hindi y 0,7071 en MultiCoNER II Hindi, frente a 0,80-0,86 en los数据集 en dominio.
- Esta limitado al hindi en escritura devanagari y en estilo ASR; no cubre otros idiomas ni otros alfabetos.
- Espera texto sin puntuacion y dividido en palabras; el preprocesado debe eliminar signos como `।॥,.?!'()` y aplicar `is_split_into_words=True` para que la etiquetacion por palabra funcione.
- La evaluacion esta declarada como no verificada (`verified: false`) en el model-index; los resultados provienen del propio autor.
- La licencia CC-BY-SA-4.0 impone atribucion y comparticion bajo la misma licencia, lo que puede condicionar el uso comercial de derivados.
- Riesgo de alucinacion y sesgos: no hay analisis publicados en la informacion disponible, si bien la model card menciona probes de sesgo en su evaluacion interna sin aportar cifras.
- No hay datos publicados sobre cuantizacion, latencia, throughput ni formato de pesos, por lo que las estimaciones de despliegue son inciertas.

## Enlaces

- https://huggingface.co/l0c4lh0s7/Hindi-ner-v2 (repositorio del modelo, solo codigo y model card)
- https://huggingface.co/google/muril-base-cased (modelo base)
- https://huggingface.co/cryptic-mortal/syrinx-3B (proyecto al que pertenece el modelo)
- https://huggingface.co/cryptic-mortal/Hindi-ner-v2 (repositorio privado indicado en la model card para cargar los pesos)
- https://huggingface.co/datasets/cfilt/HiNER-original (dataset de entrenamiento)
- https://huggingface.co/datasets/ai4bharat/naamapadam (dataset de entrenamiento)
- https://huggingface.co/datasets/Sankalp-Bahad/NER-Dataset (dataset de entrenamiento)
- https://huggingface.co/datasets/AmazonScience/massive (dataset de entrenamiento y evaluacion)
- https://huggingface.co/datasets/MultiCoNER/multiconer_v2 (benchmark no visto)
- https://huggingface.co/datasets/unimelb-nlp/wikiann (benchmark no visto)
