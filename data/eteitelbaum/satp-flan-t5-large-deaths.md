# eteitelbaum/satp-flan-t5-large-deaths

## Resumen

`eteitelbaum/satp-flan-t5-large-deaths` es un modelo de generacion de texto basado en `google/flan-t5-large` y ajustado por Emmanuel Teitelbaum para una tarea muy concreta: extraer el numero de victimas mortales de informes de ataques armados o atentados con bomba en el conflicto maoista de la India. El modelo responde a la pregunta "How many people were killed?" con un numero, a partir de resumenes de incidentes codificados manualmente por el South Asia Terrorism Portal (SATP) entre 2005 y 2016.

Se trata del modelo base (S0) del sistema descrito en el articulo "From Narratives to Numbers: Evaluating Automated Fatality Count Extraction for Conflict Event Data" y forma parte del proyecto Maoist Conflict Monitor. Con 783 millones de parametros, ventana de 512 tokens y licencia Apache 2.0, es un modelo pequeno y especializado: no compite en capacidades generales, sino que resuelve una subtarea de codificacion de eventos de conflicto con una exactitud del 95,0% en el conjunto de test (859 incidentes) y un error absoluto medio de 0,156 muertes.

Su relevancia actual radica en la automatizacion de la codificacion de datos de conflicto, un cuello de botella tradicionalmente manual en ciencia politica y estudios de paz. El modelo demuestra que un seq2seq pequeno puede sustituir a anotadores humanos en la extraccion de conteos de victimas, y sirve ademas como router en un sistema hibrido que envia los casos con conteos altos (3 o mas) a un modelo mayor como Llama-3.1-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante Flan-T5) |
| Parametros totales | 783.150.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (truncado en el pipeline de inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision completa; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/flan-t5-large`, un transformer encoder-decoder de 783 millones de parametros preentrenado con instrucciones en ingles. El ajuste se realizo sobre resumenes de incidentes codificados a mano por el SATP para el periodo 2005-2016, restringidos a aquellos cuyo primera accion codificada fue un asalto armado o un atentado con bomba (los demas tipos de incidente rara vez tienen victimas: solo el 3%, mayoritariamente secuestros que tambien incluyen un asalto).

La particion de datos fue 60/20/20 en train, validacion y test, estratificada por conteo de muertes (0, 1, 2, 3-5 y 6+) con semilla 42. El entrenamiento se prolongo hasta 10 epocas con parada temprana por perdida de validacion. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la inferencia recomendada es decodificacion greedy con entrada truncada a 512 tokens. El prompt y el parser de la respuesta deben coincidir con los del entrenamiento: la pregunta "How many people were killed? Answer with only a number." seguida del informe, y un parser que extrae digitos o palabras numericas ("two") del texto generado.

## Capacidades

- Extraccion de conteos de victimas mortales a partir de textos narrativos de incidentes de conflicto.
- Generacion de texto seq2seq en ingles, limitada a la tarea de respuesta numerica.
- Manejo de cifras escritas con palabras ("two", "three") ademas de digitos, segun el parser de entrenamiento (`extract_number`).
- Capacidad de actuar como router en un sistema hibrido: el articulo indica que sus predicciones altas (3 o mas) pueden derivarse a Llama-3.1-8B con prompt few-shot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; el modelo esta entrenado y etiquetado solo en ingles.

## Casos de uso

- Codificacion automatica de datos de conflicto: el modelo procesa resumenes de incidentes del SATP y devuelve el numero de victimas, reduciendo el trabajo manual de anotacion en proyectos de investigacion sobre violencia politica en la India.
- Pipeline de monitoreo del conflicto maoista: integrado en el Maoist Conflict Monitor, permite actualizar series de fatalidades a medida que entran nuevos informes, siempre que se respete el formato de prompt y el parser.
- Sistema hibrido con derivacion a modelo mayor: los informes en los que el modelo predice 3 o mas muertes se envian a Llama-3.1-8B con prompt few-shot, que alcanza un MAE de 0,100 y un 89,5% de exactitud en el tramo de 6 o mas victimas.
- Investigacion academica en estudios de paz: sirve como linea base (S0) reproducible para comparar metodos de extraccion de conteos en articulos y replicaciones.
- Etiquetado asistido para nuevos corpus: el modelo preanota conteos de victimas en informes historicos y los anotadores humanos revisan solo los casos dudosos, dado el 97,8% de exactitud dentro de un margen de una muerte.
- Validacion cruzada de codificaciones existentes: comparar las salidas del modelo con conteos codificados manualmente para detectar discrepancias en bases de datos de conflicto.

## Benchmarks y rendimiento

Resultados en el conjunto de test (859 incidentes):

| Muertes | Incidentes | MAE | Exactitud |
|---|---|---|---|
| 0 | 319 | 0,066 | 98,1% |
| 1 | 325 | 0,040 | 96,6% |
| 2 | 102 | 0,069 | 95,1% |
| 3-5 | 75 | 0,240 | 86,7% |
| 6+ | 38 | 1,974 | 71,1% |
| **Todos** | **859** | **0,156** | **95,0%** |

Exactitud dentro de un margen de una muerte: 97,8%. Los pesos publicados reproducen exactamente las salidas de test de la ejecucion del articulo. En el sistema hibrido, el tramo de 6 o mas victimas derivado a Llama-3.1-8B alcanza un MAE de 0,100 y un 89,5% de exactitud. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,1 GB de pesos, mas overhead de activaciones, en torno a 4-6 GB.
- En fp16/bf16 el modelo ocupa unos 1,6 GB de pesos; la cuantizacion a 8 bits o 4 bits no esta documentada por el autor, aunque es tecnicamente posible con herramientas estandar de T5.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (metodo documentado por el autor), vLLM, TGI y llama.cpp (via conversion a GGUF, no documentada oficialmente).
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eteitelbaum/satp-flan-t5-large-deaths` | 783 M | 512 tokens | Extraccion de conteos de victimas (SATP, India) | Apache 2.0 | Hugging Face |
| `google/flan-t5-large` (modelo base) | 783 M | 512 tokens | Generacion de texto e instrucciones en ingles | Apache 2.0 | Hugging Face |
| Llama-3.1-8B con prompt few-shot (sistema hibrido del articulo) | 8 B | no disponible en la informacion | Extraccion de conteos en el tramo 6+ | no disponible en la informacion | no disponible en la informacion |

La comparativa con Llama-3.1-8B solo cubre el tramo de conteos altos: el modelo pequeno es mas preciso en 0, 1 y 2 muertes (95-98% de exactitud) y el modelo mayor mejora el tramo de 6 o mas (89,5% frente a 71,1%). No se dispone de datos de otros modelos comparables de codificacion de eventos de conflicto.

## Limitaciones y advertencias

- Los conteos altos son su punto debil: 71,1% de exactitud en 6 o mas victimas, con un MAE de 1,974 en ese tramo.
- Entrenado con informes de 2005-2016; la precision en reportes posteriores no ha sido evaluada.
- Un solo conteo por informe: los informes que describen varios incidentes reciben un unico total.
- Los conteos siguen las reglas de los codificadores del SATP (por ejemplo, como contar a los perpetradores muertos), lo que puede diferir de otras convenciones.
- El prompt y el parser deben coincidir exactamente con los del entrenamiento; desviaciones en el formato degradan la salida.
- Entrada truncada a 512 tokens: informes mas largos pierden informacion.
- Solo ingles; no hay soporte multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir numeros no presentes en el texto; el parser `extract_number` mitiga el problema pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-flan-t5-large-deaths
- Modelo base: https://huggingface.co/google/flan-t5-large
- Proyecto Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Repositorio satp-death-counts: https://github.com/gw-code-satp/satp-death-counts
- Notebook de entrenamiento: https://github.com/gw-code-satp/satp-death-counts/blob/main/models/count-models/death-count-extraction-seq2seq.ipynb
- Parser de extraccion: https://github.com/gw-code-satp/satp-death-counts/blob/main/models/count-models/utils/extraction_utils.py
