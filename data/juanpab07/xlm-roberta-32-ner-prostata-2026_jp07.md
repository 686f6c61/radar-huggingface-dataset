# Juanpab07/xlm-roberta-32-ner-prostata-2026_JP07

## Resumen

`Juanpab07/xlm-roberta-32-ner-prostata-2026_JP07` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `FacebookAI/xlm-roberta-large-finetuned-conll02-spanish`, que a su vez es un XLM-RoBERTa large afinado para reconocimiento de entidades nombradas (NER) en espanol sobre CoNLL-02. El autor, Juanpab07, lo publica como un fine-tuning orientado a la extraccion de entidades en el dominio de la prostata, segun indica el propio nombre del repositorio, aunque la model card no documenta el dataset de entrenamiento ("on the None dataset").

Se trata, por tanto, de un adaptador de bajo rango sobre un encoder de ~560 millones de parametros, no de un modelo generativo. Su proposito practico es la anotacion automatica de entidades (posiblemente terminos clinicos, biomarcadores, procedimientos o hallazgos) en textos medicos en espanol relacionados con cancer de prostata.

El modelo es relevante unicamente como artefacto experimental o de investigacion acotada: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y la model card esta mayoritariamente sin completar. Los unicos datos sustantivos son las metricas de validacion declaradas por el autor (F1 0,9898, precision 0,9885, recall 0,9912, accuracy 0,9964), que deben interpretarse con cautela al no conocerse el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base XLM-RoBERTa large: ~560 M; el adaptador LoRA anade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base XLM-RoBERTa soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (formato de adaptador PEFT; cuantizacion no documentada) |
| Idiomas soportados | No disponibles (el modelo base esta afinado para espanol) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA sobre PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la libreria PEFT 0.22.0 sobre `FacebookAI/xlm-roberta-large-finetuned-conll02-spanish`, un encoder XLM-RoBERTa large (~560 M de parametros, 24 capas, 1024 de dimension oculta, 16 cabezas de atencion) previamente afinado para NER en espanol. El adaptador modifica los pesos del modelo base mediante matrices de bajo rango, de modo que en inferencia hay que cargar el modelo base y aplicar el adaptador encima.

Los hiperparametros declarados son: learning rate 2e-4, batch size de entrenamiento y evaluacion de 32, seed 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-8), scheduler lineal, 6 epocas y mixed precision nativa (AMP). El autor no documenta el dataset de entrenamiento (aparece como "None" en la model card), ni la composicion de los datos, ni si hubo aumento de datos o validacion cruzada. Tampoco se detalla la configuracion LoRA (rango, alpha, modulos objetivo). No se menciona RLHF ni DPO, algo esperable en un encoder discriminativo de NER.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en espanol, heredando la capacidad del modelo base afinado en CoNLL-02.
- Especializacion declarada (por nombre del repositorio) en el dominio de la prostata, presumiblemente entidades clinicas y biomedicas.
- Salida a nivel de token con etiquetas BIO/BILUO segun la cabeza de clasificacion del modelo base.
- No es un modelo generativo: no produce texto libre, no razona de forma multi-paso y no soporta tool calling ni function calling.
- No soporta agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no documentada; el modelo base esta orientado al espanol.

## Casos de uso

- Anotacion automatica de informes de anatomia patologica de prostata: el modelo puede etiquetar entidades como Gleason, PSA, adenocarcinoma o estadio TNM, acelerando la revision manual por parte de patologos.
- Extraccion estructurada de historiales clinicos: convertir texto libre de notas urologicas en campos estructurados (biomarcadores, procedimientos, diagnosticos) para su carga en bases de datos.
- Pre-etiquetado para anotacion humana (active learning): generar etiquetas iniciales que los revisores corrigen, reduciendo el coste de construir corpus clinicos etiquetados.
- Indexacion semantica de literatura cientifica urologica: extraer entidades de resumenes y articulos para construir indices de busqueda por entidad.
- Monitorizacion de cohortes en investigacion observacional: detectar menciones de tratamientos o comorbilidades en registros electronicos de salud para estudios retrospectivos.
- Filtrado y triaje de documentos: identificar rapidamente informes que mencionan entidades de interes (por ejemplo, metastasis o recidiva bioquimica) en grandes volumenes documentales.
- Prototipado de pipelines de NLP clinico en espanol sin reentrenar un encoder desde cero, gracias al bajo coste de un adaptador LoRA.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). El autor declara en la model card las siguientes metricas sobre el conjunto de evaluacion (no documentado):

| Metrica | Valor declarado |
|---|---|
| Loss (validacion) | 0,0285 |
| Precision | 0,9885 |
| Recall | 0,9912 |
| F1 | 0,9898 |
| Accuracy | 0,9964 |

Evolucion por epoca segun la model card:

| Epoca | Step | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1 | 98 | 0,0301 | 0,9808 | 0,9887 | 0,9847 | 0,9942 |
| 2 | 196 | 0,0270 | 0,9879 | 0,9877 | 0,9878 | 0,9957 |
| 3 | 294 | 0,0284 | 0,9903 | 0,9903 | 0,9903 | 0,9966 |
| 4 | 392 | 0,0279 | 0,9899 | 0,9891 | 0,9895 | 0,9962 |
| 5 | 490 | 0,0285 | 0,9885 | 0,9912 | 0,9898 | 0,9964 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, algo esperable dado que es un encoder de NER y no un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: el modelo base XLM-RoBERTa large en fp32 ocupa aproximadamente 2,2 GB; en fp16/bf16, alrededor de 1,1 GB. El adaptador LoRA anade unos pocos MB. El consumo real depende del tamano de batch y de la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en fp16 con batches moderados. Una RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante con al menos 6 GB de VRAM).
- Opciones de despliegue: `transformers` + `peft` (cargando el modelo base y aplicando `PeftModel.from_pretrained`), `vLLM` no aplica de forma nativa a encoders de clasificacion, `llama.cpp`/`Ollama` no soportan este tipo de modelo, `TGI` no esta pensado para NER. Para produccion se recomienda `transformers` con `pipeline("token-classification")` o exportar a ONNX Runtime / TorchScript.
- Latencia y throughput: no documentados por el autor. Como referencia orientativa, un encoder de 560 M procesa decenas de secuencias por segundo en una GPU moderna con batch 32 y secuencias cortas, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juanpab07/xlm-roberta-32-ner-prostata-2026_JP07 (este) | ~560 M (base) + LoRA | No disponible (base: 512) | NER clinico espanol (prostata) | No disponible | Hugging Face, 0 descargas |
| FacebookAI/xlm-roberta-large-finetuned-conll02-spanish | ~560 M | 512 | NER general espanol (CoNLL-02) | No disponible en la info | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110 M (RoBERTa base) | 512 | NER biomedico espanol | Apache-2.0 (segun su model card publica) | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es-cantemist | ~110 M | 512 | NER de cancer en espanol (CANTEMIST) | Apache-2.0 (segun su model card publica) | Hugging Face |

La comparativa con `bsc-bio-ehr-es` y sus derivados es la mas pertinente por dominio (texto biomedico en espanol), aunque este modelo concreto no publica metricas comparables ni dataset de evaluacion, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card esta mayoritariamente sin completar: no se documenta el dataset de entrenamiento, la configuracion LoRA, la licencia ni los idiomas.
- Las metricas declaradas (F1 0,9898) no son verificables: se desconoce el conjunto de evaluacion, su tamano, su origen y si hubo fuga de datos entre entrenamiento y validacion.
- Riesgo de sobreajuste al dominio: el nombre sugiere una especializacion muy concreta (prostata) y el rendimiento fuera de ese dominio puede degradarse notablemente.
- Riesgo de alucinacion de entidades: como cualquier NER, puede etiquetar tokens incorrectamente, especialmente en textos con abreviaturas, negaciones o jerga clinica no vista en entrenamiento.
- Sesgos potenciales: al no documentarse la composicion del corpus, no se pueden evaluar sesgos demograficos, geograficos o de estilo clinico.
- Ausencia de licencia explicita: no se puede asumir uso comercial sin consultar al autor; el modelo base puede tener sus propias restricciones.
- Limitacion de contexto: el modelo base XLM-RoBERTa tiene una ventana de 512 tokens, por lo que documentos largos requieren fragmentacion (chunking) y postprocesado para consolidar entidades.
- Solo espanol (presumiblemente): no hay evidencia de capacidades multilingues en este adaptador.
- No apto para uso clinico directo sin validacion: cualquier despliegue en produccion sanitaria requeriria evaluacion independiente, auditoria de sesgos y supervision humana.
- Repositorio sin mantenimiento aparente: 0 descargas, 0 likes y creado/actualizado el mismo dia (2026-12-14), lo que sugiere un artefacto de experimento puntual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/xlm-roberta-32-ner-prostata-2026_JP07
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large-finetuned-conll02-spanish
- Paper de XLM-R (Conneau et al., 2019): https://arxiv.org/abs/1911.02116
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de Transformers para token classification: https://huggingface.co/docs/transformers/tasks/token_classification
