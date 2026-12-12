# Juanpab07/beto-16-ner-prostata-2026_JP07

## Resumen

beto-16-ner-prostata-2026_JP07 es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de dccuchile/bert-base-spanish-wwm-uncased, el checkpoint BERT en castellano conocido como BETO entrenado con whole word masking sobre un corpus de gran volumen en espanol. El autor del modelo es el usuario de Hugging Face Juanpab07 y el artefacto se publico en diciembre de 2026. El modelo resuelve una tarea de clasificacion de tokens (token-classification), orientada por el nombre del repositorio a la extraccion de entidades en el dominio de la prostata, aunque la model card no explicita la taxonomia de etiquetas utilizada.

Tecnicamente se trata de un transformer encoder de tipo BERT con 109.276.437 parametros totales, lo que corresponde a la configuracion base de BETO (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) mas una cabeza de clasificacion token a token. La longitud de contexto heredada del modelo base es de 512 tokens, limite estandar de la familia BERT. El repositorio ocupa 0,4 GB y los pesos se distribuyen en formato safetensors, compatible con la libreria transformers.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de dominio muy especifico, con metricas de evaluacion declaradas altas (F1 de 0,9801 y exactitud de 0,9921 sobre el conjunto de validacion), pero sin documentacion sobre el dataset, el esquema de etiquetas ni la licencia. Es util como punto de partida para tareas de extraccion de informacion biomedica en castellano, siempre que se valide su comportamiento en el corpus objetivo antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: dccuchile/bert-base-spanish-wwm-uncased) |
| Parametros totales | 109.276.437 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (heredada del modelo base BETO) |
| Tipos de cuantizacion | no disponible (no se documentan en la model card; al ser BERT es compatible con cuantizacion dinamica int8 en PyTorch y con exportacion a ONNX) |
| Idiomas soportados | no disponible de forma explicita; el modelo base BETO esta entrenado en castellano |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BETO, un BERT base entrenado con whole word masking sobre un corpus en castellano de aproximadamente 3.000 millones de palabras. Sobre ese encoder se anade una cabeza de clasificacion de tokens para la tarea NER. El fine-tuning se realizo con el Trainer de transformers y los hiperparametros documentados son: learning rate 2e-5, batch size de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8 en su variante fused, scheduler lineal, 6 epocas y precision mixta nativa (AMP). El numero total de pasos de entrenamiento registrado es de 1170, lo que implica 195 pasos por epoca y, por tanto, un conjunto de entrenamiento de aproximadamente 3120 ejemplos (195 x 16).

No se documenta la composicion del dataset de entrenamiento, el esquema de etiquetas, el numero de tokens vistos ni si se aplicaron tecnicas de aumento de datos o validacion cruzada. Tampoco se indica si hubo una fase de ajuste adicional mas alla del fine-tuning supervisado estandar. La model card es la generada automaticamente por el Trainer y conserva los avisos de "More information needed" en las secciones de descripcion, usos previstos y datos, lo que limita considerablemente la trazabilidad del entrenamiento.

## Capacidades

- Clasificacion de tokens para reconocimiento de entidades nombradas en castellano, con una cabeza de etiquetado secuencial sobre el encoder BETO.
- Extraccion de entidades en el dominio indicado por el nombre del repositorio (prostata), presumiblemente terminos clinicos, anatomopatologicos o urologicos, aunque la taxonomia exacta no esta documentada.
- Procesamiento de secuencias de hasta 512 tokens, adecuado para parrafos, informes clinicos breves o fragmentos de historia clinica.
- Comprension contextual bidireccional en castellano gracias al preentrenamiento con whole word masking de BETO.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo exclusivamente discriminativo para etiquetado.
- No se documentan capacidades multilingues; el preentrenamiento del modelo base es monolingue en castellano.

## Casos de uso

- Extraccion de entidades clinicas en informes de urologia: el modelo puede etiquetar terminos anatomicos, patologias, procedimientos y valores analiticos en textos de informe de prostata, aprovechando el fine-tuning de dominio y la ventana de 512 tokens.
- Anonimizacion y pseudonimizacion de historiales: combinado con un esquema de etiquetas que incluya personas y localizaciones, puede usarse como primer paso para detectar datos identificativos en documentacion clinica en castellano antes de su comparticion.
- Estructuracion de notas medicas para investigacion: extraccion de menciones de Gleason, PSA, estadiaje TNM u otros campos si el esquema de etiquetas los contempla, para poblar bases de datos de estudio retrospectivo.
- Indexacion semantica de literatura biomedica en espanol: etiquetado de entidades en resumenes y articulos para construir indices de busqueda por entidad con Elasticsearch u OpenSearch.
- Preprocesamiento en pipelines de NLP clinico: como componente de un pipeline mayor que alimente un modulo de normalizacion a ontologias (SNOMED CT, UMLS) o un sistema de codificacion CIE-10.
- Filtrado y clasificacion de documentos: deteccion de menciones relevantes en grandes volumenes de texto para priorizar revision manual por parte de especialistas.
- Baseline para experimentos academicos: al ser un BETO afinado con metricas de validacion documentadas, sirve como referencia para comparar esquemas de etiquetado o estrategias de aumento de datos en NER biomedico en castellano.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en la model card, medidos sobre el conjunto de evaluacion (no identificado). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo discriminativo de NER. La tabla siguiente reproduce la evolucion por epoca registrada por el Trainer:

| Epoca | Paso | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1 | 195 | 0,1432 | 0,8891 | 0,8714 | 0,8802 | 0,9613 |
| 2 | 390 | 0,0699 | 0,9536 | 0,9442 | 0,9489 | 0,9824 |
| 3 | 585 | 0,0481 | 0,9776 | 0,9615 | 0,9695 | 0,9889 |
| 4 | 780 | 0,0441 | 0,9752 | 0,9714 | 0,9733 | 0,9904 |
| 5 | 975 | 0,0400 | 0,9812 | 0,9714 | 0,9763 | 0,9910 |
| 6 | 1170 | 0,0381 | 0,9842 | 0,9760 | 0,9801 | 0,9921 |

El mejor checkpoint segun estos datos es el de la epoca 6, con F1 de 0,9801, precision de 0,9842, recall de 0,9760 y exactitud de 0,9921. La exactitud a nivel de token esta inflada por el desbalance natural de las tareas NER (la mayoria de tokens son clase "O"), por lo que la metrica relevante es el F1. No se dispone de comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,3 M de parametros x 4 bytes), mas activaciones; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- VRAM estimada en fp16: alrededor de 0,22 GB para pesos; en int8 dinamico, unos 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); para despliegue en servidor, T4, L4, A10G, A100 o H100 estan sobredimensionadas para este modelo y se usarian solo por agregacion de carga.
- Cabe en GPU consumer y tambien en CPU: el modelo es pequeno y puede ejecutarse en CPU con latencias aceptables para procesamiento por lotes.
- Opciones de despliegue: transformers con pipeline de token-classification, ONNX Runtime, TorchScript, Text Embeddings Inference no aplica (es NER), y servicios gestionados de Hugging Face Inference Endpoints (el tag endpoints_compatible esta presente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, en una GPU moderna se espera procesamiento de cientos a miles de secuencias por segundo en batch, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-16-ner-prostata-2026_JP07 | 109,3 M | 512 | NER de dominio (prostata) | no disponible | Hugging Face, 0 descargas |
| dccuchile/bert-base-spanish-wwm-uncased (BETO) | 109,3 M | 512 | Modelo base (MLM) | no disponible en la informacion | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-bio-ehr-es | no disponible en la informacion | no disponible | NER biomedico en castellano | no disponible en la informacion | Hugging Face |
| Recognai/bert-base-spanish-wwm-cased-xnli | no disponible en la informacion | no disponible | NLI / clasificacion | no disponible en la informacion | Hugging Face |

La comparacion con alternativas de NER biomedico en castellano es limitada porque la model card no documenta el esquema de etiquetas ni el dataset, lo que impide una comparacion justa de rendimiento. BETO es el referente directo como modelo base; los modelos de la familia bsc-bio-ehr-es son la alternativa natural para NER clinico en espanol, aunque sus cifras no se han verificado en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de BETO, hereda los sesgos del corpus de preentrenamiento (fuentes web y enciclopedicas en castellano), que pueden afectar a la deteccion de entidades en subdominios poco representados.
- Riesgo de alucinacion: bajo en sentido estricto (no genera texto), pero puede producir etiquetas incorrectas en tokens ambiguos o en entidades fuera del dominio de entrenamiento, con especial riesgo de falsos positivos en textos no clinicos.
- Limitacion de contexto: 512 tokens; documentos mas largos requieren segmentacion con ventana deslizante, lo que puede romper entidades a caballo entre fragmentos.
- Limitacion de idioma: el modelo base es monolingue en castellano; el rendimiento en otros idiomas no esta garantizado y no se ha evaluado.
- Restricciones de licencia: la licencia no esta disponible en la model card, por lo que no se puede confirmar el uso comercial. Es imprescindible contactar con el autor o verificar la licencia del modelo base antes de un despliegue en produccion.
- Caveat de evaluacion: las metricas declaradas (F1 0,9801) proceden de un conjunto de validacion no identificado y de un dataset no documentado; no deben extrapolarse sin una evaluacion independiente sobre el corpus objetivo.
- Caveat de mantenimiento: el repositorio tiene 0 descargas y 0 likes, y la model card conserva los avisos automaticos del Trainer, lo que sugiere un proyecto sin validacion por parte de la comunidad.
- Caveat de reproducibilidad: no se documenta el esquema de etiquetas, por lo que integrar el modelo requiere inspeccionar la configuracion (id2label) del checkpoint antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-16-ner-prostata-2026_JP07
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Paper de BETO (Canation et al.): no disponible en los resultados de busqueda proporcionados
- Repositorio del autor: no disponible
- Demo o space asociado: no disponible
