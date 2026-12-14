# eteitelbaum/satp-flan-t5-large-deaths

## Resumen

SATP death counts (Flan-T5-Large) es un modelo de ajuste fino de `google/flan-t5-large` desarrollado por Emmanuel Teitelbaum para extraer recuentos de fallecidos a partir de resumenes de incidentes de violencia politica en la India. Concretamente, lee un informe de un asalto armado o un atentado con bomba en el contexto de la insurgencia maoista india y responde cuantos fallecieron. El modelo constituye el sistema base (S0) del articulo "From Narratives to Numbers: Evaluating Automated Fatality Count Extraction for Conflict Event Data" y es el componente de recuento de muertes del proyecto Maoist Conflict Monitor.

La relevancia del modelo es acotada pero clara: automatiza una tarea de codificacion de eventos de conflicto que tradicionalmente se realiza a mano, con un rendimiento de 95,0% de exactitud exacta en el conjunto de test de 859 incidentes y un error absoluto medio (MAE) de 0,156. No es un modelo de proposito general, sino un extractor especializado de seq2seq con 783 millones de parametros, entrenado sobre datos codificados manualmente del South Asia Terrorism Portal (SATP) entre 2005 y 2016.

El modelo se publica con licencia Apache 2.0, en formato safetensors, con un tamano de repositorio de 3,1 GB y solo soporte para ingles. En el momento de la consulta no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), variante Flan-T5 |
| Parametros totales | 783.150.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (truncamiento en entrenamiento e inferencia); salida limitada a 16 tokens en generacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-large`, un transformer encoder-decoder de la familia T5 con 783 millones de parametros, preentrenado y posteriormente ajustado con instrucciones (Flan). Sobre esa base, el autor realiza un ajuste fino supervisado de seq2seq para una unica tarea: dado un informe de incidente precedido del prompt "How many people were killed? Answer with only a number.", generar un numero.

Los datos de entrenamiento son resumenes de incidentes codificados a mano del South Asia Terrorism Portal (SATP) entre 2005 y 2016, restringidos a incidentes cuya primera accion fue codificada como asalto armado o atentado con bomba (otros tipos rara vez registran muertes: solo el 3% de ellos, mayoritariamente secuestros que tambien listan un asalto). El split es 60/20/20 en entrenamiento, validacion y test, estratificado por recuento de muertes (0, 1, 2, 3-5, 6+) con semilla 42. El entrenamiento se ejecuta hasta 10 epocas con parada temprana sobre la perdida de validacion. El autor indica que los pesos publicados reproducen exactamente las salidas de test de la ejecucion del articulo.

No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La inferencia se realiza con decodificacion voraz (greedy) y el parseo de la respuesta extrae el primer numero del texto generado, admitiendo tambien numeros escritos con palabras ("two") en el parser de entrenamiento.

## Capacidades

- Extraccion de recuentos de fallecidos a partir de texto narrativo de incidentes de violencia politica (asalto armado o atentado con bomba).
- Generacion de texto seq2seq limitada a respuestas numericas cortas bajo el prompt de entrenamiento.
- Manejo de recuentos en cifras y en palabras gracias al parser asociado (`extract_number`).
- Capacidad de enrutamiento: dado que rara vez confunde un recuento grande con uno pequeno, su propia prediccion puede usarse para derivar informes con 3 o mas muertes a un modelo mayor (Llama-3.1-8B con prompt few-shot) en un sistema hibrido.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: unicamente ingles.

## Casos de uso

- Codificacion automatizada de eventos de conflicto: el modelo procesa resumenes de incidentes del SATP y devuelve el recuento de fallecidos, reduciendo el trabajo manual de codificacion en proyectos de datos de violencia politica.
- Construccion de series temporales de fatalidades: integrado en un pipeline que recorre informes 2005-2016, permite generar recuentos agregados por distrito, actor o periodo para analisis cuantitativo.
- Enrutamiento dentro de un sistema hibrido: como clasificador previo, los informes con prediccion de 3 o mas muertes se derivan a Llama-3.1-8B con prompt few-shot (MAE 0,100 y 89,5% de exactitud en 6+ en test), reservando el modelo pequeno para los casos sencillos.
- Monitorizacion de la insurgencia maoista: el modelo es el componente de recuento del Maoist Conflict Monitor, util para actualizar indicadores de violencia en tiempo casi real a partir de fuentes textuales.
- Investigacion academica en ciencias politicas: permite replicar y escalar la codificacion de eventos de conflicto en estudios comparados, con resultados reproducibles documentados en el articulo asociado.
- Validacion de codificaciones manuales: al comparar la prediccion del modelo con recuentos codificados a mano se pueden detectar discrepancias y revisar casos dudosos, especialmente en el tramo de 6 o mas muertes donde la exactitud baja al 71,1%.
- Extraccion de caracteristicas para modelos downstream: los recuentos generados pueden alimentar modelos de riesgo, regresiones o analisis de series temporales sobre violencia politica.

## Benchmarks y rendimiento

Resultados en el conjunto de test de 859 incidentes (extraidos de la model card):

| Muertes reales | Incidentes | MAE | Exactitud exacta |
|---|---|---|---|
| 0 | 319 | 0,066 | 98,1% |
| 1 | 325 | 0,040 | 96,6% |
| 2 | 102 | 0,069 | 95,1% |
| 3-5 | 75 | 0,240 | 86,7% |
| 6+ | 38 | 1,974 | 71,1% |
| **Todos** | **859** | **0,156** | **95,0%** |

Dentro de un margen de un fallecido: 97,8%. El autor senala que los pesos publicados reproducen exactamente las salidas de test de la ejecucion del articulo. No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en precision completa (fp32, coherente con el tamano del repositorio de 3,1 GB); en fp16 en torno a 1,6 GB; en cuantizaciones de 8 bits o 4 bits, por debajo de 1 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo en fp16 sin problemas. Para lotes grandes o despliegue en servidor, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (metodo documentado en la model card); al ser un modelo T5 estandar, es compatible con TGI y con llama.cpp/GGUF si se convierte, aunque no se documenta conversion oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al generar como maximo 16 tokens con decodificacion voraz, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SATP death counts (Flan-T5-Large) | 783 M | 512 tokens | Extraccion de recuentos de fallecidos | Apache 2.0 | Hugging Face |
| google/flan-t5-large (base) | 783 M | 512 tokens | Generacion condicionada general | Apache 2.0 | Hugging Face |
| Llama-3.1-8B con prompt few-shot (sistema hibrido del articulo) | 8 B | no disponible | Recuento de fallecidos con few-shot | Licencia Llama 3.1 | Hugging Face |

El sistema hibrido del articulo (modelo pequeno para enrutar, Llama-3.1-8B few-shot para informes con 3 o mas muertes) alcanza un MAE de 0,100 y un 89,5% de exactitud exacta en el tramo de 6+ en test, frente al 71,1% del modelo especializado. No se dispone de comparaciones con otros modelos especializados en codificacion de eventos de conflicto en la informacion proporcionada.

## Limitaciones y advertencias

- Los recuentos grandes son su punto debil: 71,1% de exactitud exacta con 6 o mas muertes, con un MAE de 1,974 en ese tramo. Rara vez confunde un recuento grande con uno pequeno, pero el error absoluto crece.
- Entrenado sobre informes de 2005-2016; la precision sobre reportes posteriores no se ha probado.
- Un unico recuento por informe: los informes que describen varios incidentes reciben un total agregado.
- Los recuentos siguen las reglas de los codificadores del SATP (por ejemplo, como contar a los perpetradores fallecidos), por lo que no son directamente comparables con otras definiciones.
- El prompt y el parseo de la respuesta deben coincidir exactamente con los del entrenamiento; un prompt distinto puede degradar la salida.
- Solo soporta ingles y esta disenado para un dominio muy especifico (violencia politica en la India); no es un modelo de proposito general.
- Riesgo de alucinacion: al ser un seq2seq generativo, puede producir numeros no presentes en el informe; el sistema debe validar la salida con el parser y, idealmente, con revision humana en casos de recuentos altos.
- Sesgos conocidos: no documentados en la informacion disponible, pero la dependencia de las reglas de codificacion del SATP implica sesgos de fuente y de definicion.
- Licencia Apache 2.0: permite uso comercial, pero el autor solicita citar el articulo asociado.
- En el momento de la consulta el modelo no registra descargas ni likes, por lo que no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-flan-t5-large-deaths
- Modelo base: https://huggingface.co/google/flan-t5-large
- Repositorio del proyecto Maoist Conflict Monitor: https://github.com/eteitelbaum/maoist-conflict-monitor
- Codigo y datos del articulo: https://github.com/eteitelbaum/code-satp
- Notebook de entrenamiento: https://github.com/eteitelbaum/code-satp/blob/main/models/count-models/death-count-extraction-seq2seq.ipynb
- Parser de extraccion de numeros: https://github.com/eteitelbaum/code-satp/blob/main/models/count-models/utils/extraction_utils.py
- Articulo citado: Teitelbaum, Emmanuel. "From Narratives to Numbers: Evaluating Automated Fatality Count Extraction for Conflict Event Data". APSA Virtual Research Meeting, abril de 2026 (no publicado).
