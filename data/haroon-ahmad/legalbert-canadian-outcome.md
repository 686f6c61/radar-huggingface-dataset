# haroon-ahmad/legalbert-canadian-outcome

## Resumen

Legal-BERT Canadian Outcome es un clasificador binario de texto especializado en derecho canadiense, desarrollado por Haroon Ahmad. Su tarea es predecir, a partir de la seccion de hechos de una resolucion judicial, si un recurso de apelacion o una solicitud de revision judicial fue estimado (allowed) o desestimado (dismissed). El modelo es un fine-tune de `nlpaueb/legal-bert-base-uncased`, el Legal-BERT base sin cased publicado por el grupo NLPAUEB de la Universidad de Atenas, y forma parte del trabajo de investigacion *Validity-Aware Temporal Graph Retrieval for Case Law* (Ahmad, 2026).

Se trata de un artefacto de investigacion, no de un producto. Con 109,5 millones de parametros y una arquitectura BERT base estandar (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion), el modelo opera sobre ventanas de 510 tokens y agrega la prediccion mediante la media de las probabilidades de hasta 6 ventanas por documento. Su relevancia actual radica en que aborda una tarea de prediccion de resultados legales con un enfoque metodologicamente cuidadoso: el pipeline de extraccion de hechos elimina explicitamente las frases que revelan el desenlace, evitando la fuga de informacion que invalida muchos estudios de este tipo.

El modelo se entreno sobre 34.087 decisiones del corpus A2AJ (Acceso a la Justicia de Canadá) y se evalua en un conjunto de test limpio de 913 casos, con resultados moderados (accuracy 0,726, AUC 0,730) que superan el baseline mayoritario pero quedan lejos de un rendimiento util para produccion sin supervision humana. La licencia CC BY-SA 4.0 y el origen de los datos (corpus A2AJ con licencias upstream por tribunal) condicionan su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional), fine-tune de `nlpaueb/legal-bert-base-uncased` |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (ventanas de 510 tokens con paso de 446, maximo 6 ventanas por documento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion binaria de texto (text-classification) |
| Etiquetas | allowed / dismissed |
| Umbral de decision | 0,5 (documentado) |
| Tamano del repo | 0,4 GB |
| Dataset de entrenamiento | a2aj/canadian-case-law, haroon-ahmad/canadian-precedent-validity |
| SHA-256 del dataset | 9750a6a913a308490e0ea78652c76a75b3530bd75f53ec4ab768244dbffc74ea |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BERT base estandar: 12 capas de transformer encoder, 768 dimensiones ocultas, 12 cabezas de atencion y aproximadamente 110 millones de parametros. Se inicializa desde `nlpaueb/legal-bert-base-uncased`, que a su vez se preentreno sobre legislacion y jurisprudencia en ingles (corpus legal europeo e ingles), y se fine-tunea para clasificacion binaria de secuencia con una cabeza de clasificacion sobre el token `[CLS]`.

El entrenamiento se realizo sobre 34.087 decisiones canadienses del corpus A2AJ, con 2 epocas, learning rate 2e-5, batch size de 16 por GPU en 2 GPUs T4 y semilla 42. Se excluyeron los casos vinculados a objetivos de test y aquellos que comparten nombres de parte raros con ellos, para mitigar la fuga de informacion. El pipeline de datos (`pipeline/facts_extract.py`) extrae la seccion de hechos omitiendo encabezados de decision o resumen, deteniendose en el analisis y eliminando frases que enuncian el desenlace. Las entradas largas se dividen en ventanas de 510 tokens con paso de 446 y se envuelven como `[CLS] ... [SEP]`; la probabilidad final es la media de las probabilidades de las ventanas (maximo 6). El autor advierte que las ventanas deben construirse manualmente, ya que el comportamiento del overflow de `tokenizers` cambio tras la version 0.22.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador BERT. La innovacion metodologica principal no esta en la arquitectura sino en el diseno del pipeline de extraccion de hechos y en la validacion temporal del grafo de precedentes del trabajo que lo enmarca.

## Capacidades

- Clasificacion binaria de resultados de apelaciones y revisiones judiciales canadienses (allowed frente a dismissed).
- Procesamiento de textos legales largos mediante ventanas solapadas de 510 tokens y agregacion por media.
- Extraccion de senal predictiva a partir de la seccion de hechos, sin acceso al desenlace.
- Manejo de vocabulario legal canadiense adquirido mediante el preentrenamiento de Legal-BERT y el fine-tune sobre el corpus A2AJ.
- Capacidad de combinacion con un juez LLM (SubQ Snap) mediante combinacion en log-odds, documentada en `combiner_lb_snap.json`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion academica en prediccion de resultados legales: el modelo sirve como baseline reproducible para estudiar la predictibilidad de resoluciones judiciales canadienses, con pipeline de datos y SHA-256 documentados.
- Analisis de jurisprudencia a escala: clasificar grandes volumenes de decisiones del corpus A2AJ para estudiar tendencias de estimacion o desestimacion por tribunal y tipo de caso.
- Sistemas de alerta temprana para despachos: priorizar expedientes con alta probabilidad de estimacion segun los hechos, para asignar recursos de preparacion.
- Evaluacion de estrategia procesal: estimar la probabilidad de exito de un recurso a partir de los hechos redactados, como senal auxiliar en la fase de decision de interponer apelacion.
- Construccion de datasets etiquetados: usar el clasificador para preetiquetar decisiones y reducir el coste de anotacion manual en la construccion de corpus legales.
- Componente en pipelines de retrieval aumentado: integrarse como clasificador de salida en sistemas de recuperacion de precedentes, tal como se describe en el trabajo que lo enmarca.
- Analisis de sesgo judicial: estudiar diferencias de tasa de estimacion entre tribunales y tipos de caso, dado que el propio autor senala que la mayor parte de la senal proviene del tribunal y el tipo de caso.

## Benchmarks y rendimiento

Resultados a umbral de decision 0,5, segun la model card:

| Split | n | Accuracy | Balanced acc. | AUC | Baseline mayoritario |
|---|---|---|---|---|---|
| Validacion | 1.794 | 0,761 | 0,668 | 0,789 | 0,690 |
| Calibracion | 2.000 | 0,755 | 0,665 | 0,783 | 0,681 |
| Test (limpio, 913 del paper) | 913 | 0,726 | 0,644 | 0,730 | 0,658 |
| Federal Court of Appeal (fuera de distribucion) | 1.168 | 0,725 | 0,591 | 0,722 | 0,703 |

El modelo infravalora la clase allowed: etiqueta como estimado aproximadamente el 20% de los casos de test, frente a una tasa real del 34%. La combinacion con un juez LLM (SubQ Snap) en log-odds alcanza 0,770 de accuracy y 0,824 de AUC sobre los mismos 913 casos, pero requiere acceso a la API de Snap.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,5 GB en fp16 y alrededor de 0,25 GB en int8; el modelo completo en fp32 ocupa unos 0,44 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; T4, RTX 3060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe holgadamente en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1650 en adelante).
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForSequenceClassification`, ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque vLLM esta optimizado para generacion, no para clasificacion). Para CPU, exportacion a ONNX o quantizacion dinamica.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en decenas de milisegundos por ventana en GPU y en el orden de cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haroon-ahmad/legalbert-canadian-outcome | 109,5 M | 512 tokens por ventana | Clasificacion de resultado de apelaciones canadienses | CC BY-SA 4.0 | Hugging Face |
| nlpaueb/legal-bert-base-uncased | 109,5 M | 512 tokens | Modelo base legal, sin fine-tune para esta tarea | Apache 2.0 (segun modelo original) | Hugging Face |
| Legal-BERT (otros fine-tunes de clasificacion legal) | ~110 M | 512 tokens | Clasificacion legal generica | Variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento en la misma tarea.

## Limitaciones y advertencias

- Las etiquetas provienen de reglas aplicadas al texto de la parte dispositiva; los resultados mixtos o parciales se excluyeron o se forzaron a una de las dos clases.
- El modelo se entreno con tribunales de apelacion y tribunales administrativos canadienses del corpus A2AJ; no se ha evaluado en tribunales de primera instancia ni en otras jurisdicciones.
- La mayor parte de la senal predictiva proviene del tribunal y del tipo de caso; en el paper, anadir precedentes recuperados no mejoro significativamente la prediccion.
- El modelo no se ha evaluado con texto crudo de sentencias, que suele revelar el desenlace; usarlo con texto sin el pipeline de extraccion de hechos produce resultados no validos.
- Infravalora sistematicamente la clase allowed (aproximadamente 20% de predicciones frente a una tasa real del 34%), lo que sesga cualquier uso que dependa de la tasa base.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de calibracion incorrecta y falsos positivos o negativos con consecuencias legales.
- Restricciones de licencia: CC BY-SA 4.0 implica obligacion de compartir bajo la misma licencia las obras derivadas; ademas, el texto de entrenamiento proviene del corpus A2AJ, donde cada decision lleva la licencia upstream de su tribunal, lo que puede imponer condiciones adicionales.
- Es un artefacto de investigacion: no constituye asesoramiento legal y no debe usarse como unica base para decisiones juridicas.
- Solo soporta ingles; no procesa textos en frances, a pesar de la relevancia del frances en el sistema legal canadiense.
- La combinacion con el juez LLM requiere acceso a la API de Snap, lo que limita la reproducibilidad del mejor resultado reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haroon-ahmad/legalbert-canadian-outcome
- Modelo base: https://huggingface.co/nlpaueb/legal-bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/haroon-ahmad/canadian-precedent-validity
- Dataset A2AJ: https://huggingface.co/datasets/a2aj/canadian-case-law
- Repositorio de codigo: https://github.com/haroonahmaddata/canadian-precedent-validity
- Paper: Ahmad, 2026, *Validity-Aware Temporal Graph Retrieval for Case Law*, arXiv:XXXX.XXXXX (identificador no disponible en la informacion proporcionada)
