# Hydragon123/spanish-intensifier-tagger

## Resumen

Spanish intensifier tagger es un modelo de etiquetado de tokens (token classification) basado en `FacebookAI/xlm-roberta-large`, afinado por el usuario Hydragon123 para detectar intensificadores en espanol de Colombia, es decir, palabras o expresiones que intensifican un huesped graduable (*muy bonito*, *bien lejos*, *mas o menos*). El modelo emplea las etiquetas BIO `B-INT`, `I-INT` y `O` y forma parte de un pipeline de investigacion sociolinguistica que sigue los trabajos de Stratton (2020) y Stratton & Sundquist (2022).

Con 558.843.907 parametros y un repositorio de 4,5 GB en formato safetensors, el modelo se distribuye bajo licencia MIT y esta pensado para su uso dentro de un flujo mas amplio: el tagger solo localiza los tramos intensificadores, mientras que la identificacion del huesped, la vinculacion entre ambos, las formas ligadas (*-isimo*, *super-*) y el analisis morfosintactico se obtienen mediante un analisis de Stanza y reglas del codigo del proyecto.

Su relevancia es acotada pero clara: cubre una tarea linguistica muy especifica (deteccion de intensificacion en habla sociolinguistica colombiana) con resultados muy altos en su conjunto de prueba (F1 exacto de tramos de 0,983), lo que lo convierte en una herramienta util para corpus orales transcritos y para investigacion sociolinguistica cuantitativa, aunque no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificacion de tokens |
| Parametros totales | 558.843.907 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada de XLM-RoBERTa; el autor recomienda fragmentar en bloques de como maximo 256 subtokens en fronteras de frase |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | es (espanol, entrenado sobre espanol de Colombia) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large`, un transformer encoder de tipo RoBERTa multilingue, y le anade una cabeza de clasificacion de tokens con tres etiquetas (`B-INT`, `I-INT`, `O`). Las etiquetas se asignan al primer subtoken de cada palabra. Un tramo recibe `B-INT`/`I-INT` unicamente cuando intensifica un huesped graduable; el *mas* comparativo, el *bien* de modo y el resto de casos se etiquetan como `O`. Un intensificador doble (*muy muy bonito*) se representa como dos tramos `B-INT` independientes.

El afinado se realizo durante 6 epocas, con tamano de lote 8, tasa de aprendizaje 2e-5, warmup de 0,1, longitud maxima de 256 subtokens, semilla 13 y entropia cruzada simple sin pesos de clase. La mejor epoca segun F1 exacto de tramos en desarrollo fue la 3. El entrenamiento completo requirio unos 45 minutos en una GPU T4. Se mantuvo la misma particion 245/32/32 por fichero de hablante que en la version anterior. El corpus no es publico: se trata de entrevistas sociolinguisticas de espanol de Colombia, etiquetadas inicialmente por un pipeline de reglas y corregidas parcialmente a mano. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a esta tarea.

## Capacidades

- Deteccion de tramos intensificadores en espanol de Colombia mediante etiquetado BIO (`B-INT`, `I-INT`, `O`).
- Distincion entre intensificador y usos no intensificadores de palabras polisemicas (*mas* comparativo, *bien* de modo).
- Deteccion de intensificadores dobles como dos tramos `B-INT` separados.
- Integracion con el pipeline del proyecto: el analisis de Stanza y las reglas del codigo complementan al tagger para identificar huespedes, vincular tramos con huespedes, detectar formas ligadas (*-isimo*, *super-*), negacion, tipo de adjetivo, sustantivo, verbo y lemas.
- Uso directo con `AutoModelForTokenClassification` o con el pipeline `token-classification` de transformers (con `aggregation_strategy="first"`).
- Compatibilidad con LinguistCorpusWorkbench como modelo de variante mediante el cargador generico.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de pensamiento: es exclusivamente un clasificador de tokens.

## Casos de uso

- Investigacion sociolinguistica cuantitativa: el modelo permite medir la tasa de intensificacion y la distribucion de variantes (*muy*, *tan*, *bien*, *bastante*, *demasiado*, *super*, *mas o menos*) en entrevistas transcritas, sustituyendo el etiquetado manual en corpus de cientos de miles de palabras.
- Analisis de variacion dialectal: al estar entrenado sobre espanol de Colombia, sirve como punto de partida para estudiar intensificacion en otras variedades, comparando tasas y variantes entre hablantes y regiones.
- Procesamiento de corpus orales transcritos: el modelo encaja en pipelines que parten de transcripciones limpias (`pipeline/clean_transcripts.py`) y las fragmentan en bloques de hasta 256 subtokens en fronteras de frase, lo que permite procesar entrevistas largas sin perder coherencia de contexto.
- Anotacion asistida para linguistas: el tagger propone tramos intensificadores con F1 exacto de 0,983 en el conjunto de prueba, de modo que un anotador humano solo necesita revisar y corregir, reduciendo el coste de crear nuevos corpus etiquetados.
- Analisis de estilo y pragmatica en discurso: combinado con el analisis de Stanza y las reglas del proyecto, permite estudiar la vinculacion entre intensificador y huesped (F1 conjunto huesped/variante de 0,949 sobre oro manual) y el tipo de adjetivo intensificado.
- Integracion en LinguistCorpusWorkbench: el modelo se anade como variante en esta herramienta de trabajo con corpus, lo que facilita su uso por parte de equipos que ya gestionan anotaciones linguisticas en esa plataforma.
- Extraccion de caracteristicas para modelos posteriores: los tramos detectados y los campos derivados (intensificacion vinculada, intensificadores dobles, tipo de adjetivo) pueden alimentar analisis estadisticos o modelos sociolinguisticos aguas abajo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba reservado:

| Medida | Valor |
|---|---|
| F1 exacto de tramos (891 tramos), P / R / F1 | 0,983 / 0,983 / 0,983 |
| F1 de intensificadores libres (854) | 0,985 (version anterior: 0,977) |
| F1 de intensificadores dobles (37) | 0,930 |
| F1 conjunto huesped/variante con reglas de vinculacion (oro manual) | 0,949 (version anterior: 0,924) |
| F1 de `Int` vinculado | 0,9954 (version anterior: 0,9960) |
| F1 de doble (regla de adyacencia simple) | 0,9412 (version anterior: 0,9714) |
| Tipo de adjetivo correcto | 60 de 75 huespedes oro (version anterior: 63 de 75) |

Recall por palabra: *muy* 0,990; *tan* 1,000; *bien* 0,934; *bastante* 1,000; *demasiado* 1,000; *super* 0,923; *mas o menos* 1,000.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,3 GB solo para los pesos (558,8 M de parametros) mas el estado de activaciones y el tokenizador; en la practica, entre 3 y 4 GB con lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM. El autor entreno en una T4 (16 GB); tambien funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650 de 4 GB, RTX 3050, RTX 3060, RTX 4060). En CPU es viable para corpus pequenos, aunque mas lento.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` o `pipeline("token-classification")`; el modelo es compatible con endpoints de Hugging Face (`endpoints_compatible`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador de tokens de este tipo.
- Latencia y throughput estimados: no disponible. El autor solo indica que el entrenamiento de 6 epocas tardo unos 45 minutos en una T4.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros taggers de intensificadores en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `FacebookAI/xlm-roberta-large` (558 M de parametros, contexto de 512 tokens, licencia MIT), pero no se han publicado metricas de alternativas comparables en la misma tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydragon123/spanish-intensifier-tagger | 558.843.907 | 512 (uso recomendado en bloques de 256 subtokens) | Etiquetado de intensificadores en espanol de Colombia | MIT | Hugging Face |
| Version anterior (revision `429b8b1ba38d52a0469732111c68e9bc828d3331`) | no disponible | no disponible | Etiquetado multi-cabeza conjunto | MIT (heredada) | Hugging Face, misma cuenta |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado en una sola region dialectal (espanol de Colombia) y un solo genero de entrevista sociolinguistica; otras variedades y texto escrito no han sido probados.
- Las etiquetas de desarrollo y prueba son en parte salida de reglas mas correcciones manuales, no oro completo, por lo que las metricas pueden estar sesgadas al alza.
- El corpus de entrenamiento no es publico, lo que dificulta la reproducibilidad completa del afinado.
- El modelo solo detecta tramos intensificadores; no identifica huespedes, no vincula tramos con huespedes ni analiza formas ligadas (*-isimo*, *super-*). Todo eso depende del analisis de Stanza y de las reglas del proyecto, que no forman parte del repositorio de pesos.
- El recall es mas bajo en *bien* (0,934) y *super* (0,923) que en el resto de variantes, y los intensificadores dobles presentan un F1 de 0,930.
- Los campos derivados de la version anterior empeoran ligeramente en algunos casos (tipo de adjetivo: 60 de 75 frente a 63 de 75; F1 de doble con regla de adyacencia: 0,9412 frente a 0,9714).
- La licencia MIT permite uso comercial sin restricciones, pero el modelo no esta pensado para aplicaciones de produccion de proposito general.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y negativos en la deteccion de intensificadores, especialmente fuera del dominio de entrevistas colombianas.
- El modelo se creo en noviembre de 2026 y se actualizo en diciembre de 2026; las descargas registradas son 53 y no tiene likes, lo que indica un uso muy limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Hydragon123/spanish-intensifier-tagger
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Revision anterior: https://huggingface.co/Hydragon123/spanish-intensifier-tagger/tree/429b8b1ba38d52a0469732111c68e9bc828d3331
- Referencias citadas en la model card: Stratton (2020) y Stratton & Sundquist (2022) sobre intensificacion en espanol; no se proporcionan enlaces directos en la informacion disponible.
