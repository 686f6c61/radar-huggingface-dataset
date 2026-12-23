# cryptic-mortal/Hindi-ner-v2

## Resumen

Hindi-ner-v2 es un modelo de reconocimiento de entidades nombradas (NER) para transcripciones de voz en hindi, desarrollado por el usuario cryptic-mortal en el contexto del proyecto Syrinx-3B (Inter IIT Tech Meet 15.0, Sarvam). Se trata de un fine-tuning de `google/muril-base-cased`, un encoder BERT multilingüe de 237 millones de parámetros, adaptado para identificar cinco tipos de entidad (`PER`, `LOC`, `ORG`, `NUMEX`, `TIMEX`) en texto en escritura devanagari con características propias de salida ASR: sin puntuación, números escritos como palabras y disfluencias.

La relevancia del modelo radica en su enfoque específico hacia texto transcrito por sistemas de reconocimiento automático del habla, un escenario donde los modelos NER convencionales pierden precisión. El autor reporta que el F1 en texto estilo transcripción se mantiene dentro de 0,02 puntos del F1 en texto limpio, frente a caídas de hasta 0,10 puntos en IndicNER. Además, unifica los esquemas de etiquetado de HiNER, Naamapadam, IL-NER Hindi y MASSIVE hi-IN en un único estándar.

Es importante señalar que el repositorio publica únicamente el código de entrenamiento y la model card: los pesos no están disponibles públicamente en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MuRIL base, encoder transformer) |
| Parametros totales | 237 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se recomiendan fragmentos de ~35 palabras, `max_length=256` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | no disponible (los pesos no están publicados en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `google/muril-base-cased`, un encoder transformer tipo BERT preentrenado con datos de 17 idiomas indios, y se fine-tunea para la tarea de token-classification con cinco etiquetas de entidad. El entrenamiento se organiza en dos fases: una primera fase sobre datos NER convencionales y una segunda fase con datos reescritos como salida ASR (eliminación de puntuación, dígitos convertidos a palabras, inserción de muletillas y errores ortográficos simulados).

Los conjuntos de datos utilizados incluyen `cfilt/HiNER-original`, `ai4bharat/naamapadam`, `Sankalp-Bahad/NER-Dataset` y `AmazonScience/massive`, todos relabelados a un esquema unificado de cinco tipos de entidad. El autor reporta que el fine-tuning mejora el F1 entre 12 y 19 puntos respecto a un encoder MuRIL congelado con una cabeza lineal. No se especifica el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO, algo poco habitual en modelos encoder de NER.

## Capacidades

- Reconocimiento de entidades nombradas en hindi (devanagari) con cinco tipos: `PER` (personas), `LOC` (lugares), `ORG` (organizaciones), `NUMEX` (números y cantidades) y `TIMEX` (fechas, horas y duraciones).
- Procesamiento de texto estilo transcripción ASR: sin puntuación, números escritos como palabras y disfluencias.
- Etiquetado a nivel de palabra (cada palabra recibe la etiqueta de su primer sub-token).
- Evaluación en dominios no vistos (MultiCoNER II, WikiANN) y en transcripciones reales.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente discriminativo de token-classification.

## Casos de uso

- Extracción de entidades en transcripciones de voz para asistentes y sistemas de atención al cliente: el modelo está entrenado específicamente con datos ASR, por lo que puede procesar directamente la salida de un sistema de reconocimiento de habla en hindi sin necesidad de un paso previo de normalización.
- Anotación de corpus para pipelines de datos de entrenamiento de LLM: el autor lo emplea en el pipeline de datos de Syrinx-3B para etiquetar entidades en datos hindi.
- Indexación y búsqueda de entidades en archivos de audio transcritos: permite construir índices de personas, lugares y organizaciones a partir de grabaciones.
- Análisis de comandos hablados: el modelo fue evaluado en MASSIVE hi-IN (comandos hablados), lo que lo hace adecuado para extraer parámetros de entidades en sistemas de voz a texto con intención.
- Procesamiento de documentos legales o administrativos en hindi: extracción de fechas, importes y nombres propios en textos sin puntuación.
- Enriquecimiento de bases de datos de contacto o CRM con entidades extraídas de conversaciones transcritas.
- Evaluación comparativa de robustez ASR: el modelo sirve como referencia para medir cuánto degrada un sistema NER al pasar de texto limpio a transcripción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Conjunto de evaluacion | F1 estricto | Precision | Recall |
|---|---|---|---|
| HiNER test (non-templated), estilo ASR | 0,8621 | 0,8533 | 0,8711 |
| IL-NER Hindi test, estilo ASR | 0,8020 | 0,7971 | 0,8070 |
| Naamapadam Hindi test, estilo ASR | 0,8223 | 0,8145 | 0,8301 |
| MASSIVE hi-IN test (comandos hablados) | 0,8139 | 0,7869 | 0,8428 |
| MultiCoNER II Hindi test (no visto) | 0,7071 | 0,6673 | 0,7520 |
| WikiANN Hindi test (no visto) | 0,6516 | 0,6333 | 0,6710 |

Comparaciones mencionadas en la model card: F1 de 0,707 en MultiCoNER II Hindi frente a 0,629 de IndicNER; en transcripciones reales del Final-Dataset, `PER`, `LOC` y `TIMEX` alcanzan F1 de 0,85 a 0,87 con coincidencia relajada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 237 M de parámetros, la inferencia en fp32 requiere aproximadamente 1 GB de VRAM; en fp16, unos 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU con latencia aceptable para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (pipeline `token-classification`), y exportación a ONNX o TorchScript; no se mencionan integraciones específicas con vLLM, llama.cpp u Ollama (no aplicables a un encoder de clasificación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 MultiCoNER II Hindi | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Hindi-ner-v2 | 237 M | no disponible | 0,707 (autor) | cc-by-sa-4.0 | No publicados |
| IndicNER | no disponible | no disponible | 0,629 (según el autor) | no disponible | no disponible |
| MuRIL base + cabeza lineal | 237 M | no disponible | no disponible (12-19 puntos por debajo según el autor) | Apache 2.0 (MuRIL) | Sí (google/muril-base-cased) |

La comparativa se limita a los datos mencionados en la model card; no se dispone de cifras de otros modelos NER hindi comparables en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio: el código de ejemplo que carga `cryptic-mortal/Hindi-ner-v2` no funcionará sin acceso a los pesos, que el autor indica que no son públicos.
- El modelo solo cubre hindi en escritura devanagari; no soporta otros idiomas ni transliteraciones.
- El F1 cae de forma notable en dominios no vistos: 0,707 en MultiCoNER II y 0,652 en WikiANN, frente a 0,862 en HiNER.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- La licencia CC BY-SA 4.0 exige atribución y compartir igual: las obras derivadas deben publicarse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El modelo está diseñado para texto sin puntuación y con números escritos como palabras; el rendimiento en texto limpio con puntuación y cifras no está cuantificado en la información disponible.
- Al ser un modelo discriminativo de NER, no genera texto ni razona: no debe usarse para tareas generativas.
- Riesgo de sesgos en la detección de entidades según la distribución de los corpus de entrenamiento (HiNER, Naamapadam, IL-NER, MASSIVE); no se han publicado análisis de sesgo específicos más allá de las "bias probes" mencionadas sin resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cryptic-mortal/Hindi-ner-v2
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Dataset HiNER: https://huggingface.co/datasets/cfilt/HiNER-original
- Dataset Naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
- Dataset NER-Dataset: https://huggingface.co/datasets/Sankalp-Bahad/NER-Dataset
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset MultiCoNER II: https://huggingface.co/datasets/MultiCoNER/multiconer_v2
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
