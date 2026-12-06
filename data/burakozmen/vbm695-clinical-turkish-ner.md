# burakozmen/vbm695-clinical-turkish-ner

## Resumen

VBM695 clinical turkish NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en texto clinico y de psicoterapia en turco. Lo desarrolla burakozmen en el marco de un proyecto de fin de master del Instituto de Informatica de la Universidad de Hacettepe (turco: Hacettepe Universitesi Bilisim Enstitusu), dentro de la asignatura VBM695 de Ingenieria de Datos y del Conocimiento. Se trata de un fine-tuning de `dbmdz/bert-base-turkish-cased`, un BERT base en turco con casing, adaptado a la tarea de token classification con etiquetas BIO.

El modelo resuelve un problema concreto: detectar y enmascarar informacion personal identificable (PII) en transcripciones de sesiones de psicoterapia en turco, de modo que el texto pueda compartirse o procesarse sin exponer datos sensibles de pacientes. Con 110 millones de parametros y una licencia MIT, es un modelo ligero, desplegable en CPU y GPU de consumo, pensado para integrarse en pipelines de anonimizacion previos a analisis o publicacion de corpus clinicos.

La version v2 se ha reentrenado sobre un corpus propio con cero solapamiento de plantillas, entidades disjuntas generadas con `Faker('tr_TR')` y cobertura de las 10 categorias clinicas, combinado con el dataset publico WikiANN-TR. El autor reporta un F1 de entidad del 99,58 % sobre su conjunto de validacion con un umbral de decision de 0,25, seleccionado programaticamente para maximizar F2 con recall superior al 95 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (fine-tuning de `dbmdz/bert-base-turkish-cased`) |
| Parametros totales | 110.032.135 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del BERT base original es 512 tokens; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER, etiquetas BIO) |
| Modelo base | `dbmdz/bert-base-turkish-cased` |
| Tamano del repositorio | 0,9 GB |
| Descargas | 98 |
| Fecha de creacion | 2026-11-10 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo es un BERT base con casing especifico para turco, reentrenado como clasificador de tokens con esquema BIO. La arquitectura es un transformer encoder bidireccional estandar, sin innovaciones de atencion ni decodificacion; la aportacion tecnica esta en el corpus y en el procedimiento de seleccion del umbral de decision.

El entrenamiento combina dos fuentes: el corpus propio `burakozmen/vbm695-clinical-turkish-corpus` (version 2, con cero solapamiento de plantillas, entidades disjuntas generadas con `Faker('tr_TR')` y cobertura de las 10 categorias clinicas) y el dataset publico `unimelb-nlp/wikiann` en su variante turca. El conjunto de validacion `val_ner_bio.jsonl` contiene 50 sesiones y 3.600 turnos de conversacion. El autor selecciono el umbral de decision de forma programatica: maximizar F2 sujeto a recall de entidad mayor o igual al 95 %, con desempate por F1 mas alto y despues por el umbral mas conservador. El resultado es tau* = 0,25. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo encoder de clasificacion).

## Capacidades

- Reconocimiento de entidades nombradas en texto clinico y de psicoterapia en turco, con etiquetado BIO.
- Deteccion de informacion personal identificable (PII) para tareas de enmascaramiento y anonimizacion.
- Cobertura de 10 grupos clinicos segun la model card.
- Clasificacion a nivel de token, adecuada para extraccion de entidades y postprocesado con reglas.
- No soporta tool calling ni function calling: es un modelo encoder de clasificacion, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al turco.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anonimizacion de transcripciones de psicoterapia: el modelo etiqueta nombres, lugares, fechas y otros identificadores para sustituirlos antes de compartir el corpus con investigadores o publicarlo en abierto.
- Cumplimiento de proteccion de datos en clinicas: integrado como paso previo al almacenamiento o al envio de notas clinicas a sistemas externos, permite enmascarar PII de forma automatica con una latencia de 0,73 ms por turno en GPU.
- Preprocesado de corpus para investigacion en salud mental: al eliminar identificadores, facilita la construccion de datasets reutilizables y la replicabilidad de estudios.
- Extraccion de entidades clinicas para estructuracion de historiales: permite poblar bases de datos con entidades detectadas en texto libre de sesiones.
- Filtrado y control de calidad de datos: detectar fugas de PII en conjuntos de datos antes de entrenar otros modelos o de publicarlos.
- Despliegue en entornos con recursos limitados: con 110 millones de parametros y licencia MIT, puede ejecutarse en CPU o en GPU de consumo dentro de un servicio de anonimizacion en tiempo real.
- Pipeline de seudonimizacion en produccion: combinado con reglas de reemplazo, sirve para mantener un mapa de sustituciones reversible y auditable.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion `val_ner_bio.jsonl` (50 sesiones, 3.600 turnos), segun la model card:

| Umbral (tau) | Precision de entidad | Recall de entidad | F1 de entidad | F2 sesgado a recall | FN de entidad | FN de token |
|---|---|---|---|---|---|---|
| 0,20 | 99,58 % | 99,45 % | 99,52 % | 99,48 % | 26 | 12 |
| 0,25 (tau* seleccionado) | 99,64 % | 99,52 % | 99,58 % | 99,54 % | 23 | 12 |
| 0,30 | 99,64 % | 99,52 % | 99,58 % | 99,54 % | 23 | 12 |
| 0,35 | 99,64 % | 99,52 % | 99,58 % | 99,54 % | 23 | 12 |
| 0,40 | 99,64 % | 99,52 % | 99,58 % | 99,54 % | 23 | 12 |
| 0,45 | 99,64 % | 99,52 % | 99,58 % | 99,54 % | 23 | 12 |
| 0,50 | 99,64 % | 99,52 % | 99,58 % | 99,54 % | 23 | 12 |
| 0,60 | 99,64 % | 99,47 % | 99,56 % | 99,51 % | 25 | 14 |

Latencia de inferencia en CUDA: 0,73 ms por turno de conversacion y 52,76 ms por sesion. No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden al conjunto de validacion propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (110 millones de parametros), mas activaciones y overhead; en la practica cabe en cualquier GPU con 2 GB o mas.
- En fp16 o bf16, los pesos ocupan unos 0,22 GB; la cuantizacion a int8 reduciria aun mas el consumo, aunque no se documentan cuantizaciones especificas para este modelo.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe holgadamente en GPU de consumo y tambien en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, ONNX Runtime, TorchScript o servicios de inferencia compatibles con modelos BERT. No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia reportada por el autor: 0,73 ms por turno y 52,76 ms por sesion en CUDA; el throughput no se especifica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks publicos comparables para este modelo en la informacion proporcionada. Como alternativas de la misma categoria (NER en turco basadas en BERT) pueden considerarse:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vbm695-clinical-turkish-ner | 110 M | no disponible | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased (modelo base, sin fine-tuning NER) | 110 M | 512 tokens (BERT base) | MIT | Hugging Face |
| Modelos NER turcos genericos derivados de BERT | no disponible | no disponible | variable | Hugging Face |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible; el autor solo reporta metricas sobre su propio conjunto de validacion.

## Limitaciones y advertencias

- Las metricas del 99,58 % de F1 proceden de un conjunto de validacion propio generado con `Faker('tr_TR')`; el rendimiento en texto clinico real puede ser inferior y no esta validado externamente.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la deteccion de entidades; un fallo de recall implica fuga de PII.
- El modelo solo cubre turco; no debe usarse con texto en otros idiomas.
- La longitud de contexto no esta documentada en la model card; conviene verificar el truncamiento a 512 tokens propio de BERT base antes de procesar sesiones largas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre el uso en entornos regulados.
- Para produccion en salud, se recomienda validacion con datos reales anonimizados y revision humana, dado que el conjunto de validacion es sintetico.
- No es un modelo generativo: no puede resumir, responder preguntas ni mantener conversaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burakozmen/vbm695-clinical-turkish-ner
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset del corpus clinico: https://huggingface.co/datasets/burakozmen/vbm695-clinical-turkish-corpus
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
