# ibrahima2222/mmbert-adverse-drug-event-small

## Resumen
`mmbert-adverse-drug-event-small` es un modelo de clasificacion de texto afinado para farmacovigilancia, desarrollado por el usuario `ibrahima2222` a partir de `jhu-clsp/mmBERT-small`. Su tarea es binaria: decidir si un fragmento de literatura biomedica, nota clinica o informe de seguridad del paciente describe un evento adverso por medicamento (`ADVERSE_DRUG_EVENT`) o texto medico sin evento adverso (`NO_ADE`).

El modelo cuenta con 140,6 millones de parametros, una ventana de contexto de 8.192 tokens y sigue una arquitectura ModernBERT multilingue, lo que lo hace adecuado para procesar documentos clinicos largos sin fragmentarlos agresivamente. Se ha entrenado exclusivamente con el corpus publico ADE-Corpus-v2 y se distribuye bajo licencia Apache-2.0, con exportaciones ONNX en FP32 y QUInt8 verificadas.

Su relevancia actual radica en que ofrece una alternativa ligera y de codigo abierto para tareas de triaje farmacovigilante y mineria de literatura, con versiones que caben en CPU y en GPUs de consumo, y con soporte para transformers.js y text-embeddings-inference.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (familia mmBERT, basada en jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, QUInt8 (ONNX) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y cuantizado) |

## Arquitectura y entrenamiento
Se trata de un modelo de clasificacion secuencial construido sobre un encoder tipo transformer de la familia ModernBERT, concretamente `jhu-clsp/mmBERT-small`, con capacidad de atender contextos de hasta 8.192 tokens. El ajuste fino se realizo sobre la tarea de clasificacion binaria de eventos adversos farmacologicos.

Los datos de entrenamiento provienen del benchmark publico ADE-Corpus-v2 (`SetFit/ade_corpus_v2_classification` y `ade-benchmark-corpus/ade_corpus_v2`), sin registros clinicos restringidos tipo MIMIC. El autor indica que el entrenamiento y la evaluacion se realizaron con splits e hiperparametros identicos a los usados en la linea base `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` (PubMedBERT), lo que permite comparar de forma directa. No se indica en la informacion disponible el numero exacto de tokens de entrenamiento ni la existencia de etapas de RLHF o DPO, algo esperable en un encoder de clasificacion.

## Capacidades
- Clasificacion binaria de texto: deteccion de eventos adversos por medicamento (`ADVERSE_DRUG_EVENT`) frente a texto clinico sin evento adverso (`NO_ADE`).
- Procesamiento de textos largos gracias a la ventana de 8.192 tokens, adecuada para notas clinicas extensas o resumenes de articulos.
- Soporte multilingue declarado en las etiquetas del modelo, aunque la evaluacion publicada se centra en ingles.
- Exportacion a ONNX (FP32 y QUInt8) con paridad del 100,00 % frente a PyTorch.
- Compatibilidad con librerias y entornos: transformers, transformers.js y text-embeddings-inference.
- Uso como componente en pipelines de mineria de literatura y triaje farmacovigilante.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso
- **Triaje de notificaciones de sospecha de reacciones adversas**: puntuar automaticamente informes de farmacovigilancia y priorizar aquellos con alta probabilidad de `ADVERSE_DRUG_EVENT`, gracias a la clasificacion calibrada (ROC-AUC de 0,9775 en el test publicado).
- **Mineria de literatura biomedica**: filtrar resumenes o parrafos de PubMed para identificar menciones de eventos adversos antes de un proceso de revision manual con anotadores expertos.
- **Analisis de notas clinicas en investigacion**: procesar documentos de hasta 8.192 tokens sin dividirlos, facilitando la deteccion de eventos adversos en corpus con autorizacion etica o datos publicos.
- **Pipeline de preprocesado para extraccion de spans**: usar el clasificador como filtro previo a un modelo extractor de fragmentos, como el sibling `mmbert-ade-extractor-base`, para reducir el volumen de texto a procesar.
- **Inferencia en CPU o en servidor sin GPU**: desplegar la version ONNX QUInt8 (142 MB, 66,68 ms para 128 tokens con 4 hilos) en servicios con recursos limitados.
- **Aplicaciones en el navegador con transformers.js**: incorporar el modelo cuantizado a una interfaz web para clasificacion local de textos sin enviar contenido clinico a servicios externos.
- **Monitorizacion de resenas y registros internos de seguridad**: clasificar de forma automatica informes internos agregados para alertar de posibles menciones de reacciones adversas, siempre como senal inicial no vinculante.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre el test oficial retenido de `SetFit/ade_corpus_v2_classification` (5.879 frases):

| Modelo | F1 test | Precision | Recall | ROC-AUC | Accuracy |
|---|---:|---:|---:|---:|---:|
| `mmbert-adverse-drug-event-small` (141M, 8k ctx, multilingual) | 0,8693 | 0,9083 | 0,8335 | 0,9775 | 0,9286 |
| `mmbert-adverse-drug-event-base` (307M, 8k ctx, multilingual) | 0,8833 | 0,9075 | 0,8604 | 0,9803 | 0,9352 |
| `BiomedBERT / PubMedBERT` baseline (110M, 512 ctx, English-only) | 0,8890 | 0,8801 | 0,8980 | 0,9792 | 0,9360 |

Rendimiento de las exportaciones ONNX (latencia en CPU, 128 tokens, 4 hilos):

| Artefacto | Tamano | Paridad vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | 100,00 % | 97,0 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 142,0 MB | 100,00 % | 66,68 ms |

## Requisitos de hardware
- **VRAM estimada en inferencia**: el modelo tiene 140,6 millones de parametros; en FP16 rondaria los 280 MB y en FP32 aproximadamente 560 MB, sin contar activaciones.
- **GPU recomendadas**: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; en la practica, GPUs de consumo como RTX 3060, RTX 4060 o superiores sobran para lotes moderados. Para cargas de produccion con mucho volumen se pueden usar A10G, L4, A100 o H100, aunque el cuello de botella no sera el modelo.
- **Consumer GPU**: si, cabe en GPUs de consumo basicas y en portatiles con GPU integrada moderna, dado que el peso en QUInt8 es de 142 MB.
- **CPU**: viable; con 4 hilos y 128 tokens, la version cuantizada tarda 66,68 ms por inferencia.
- **Opciones de despliegue**: transformers (PyTorch), ONNX Runtime, transformers.js, text-embeddings-inference y servidores compatibles con la API de endpoints de Hugging Face. En la informacion disponible no se mencionan configuraciones para vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de clasificacion, TGI y vLLM no son los entornos tipicos.
- **Latencia y throughput**: se reportan 97,0 ms (FP32) y 66,68 ms (QUInt8) por secuencia de 128 tokens con 4 hilos en CPU; el throughput para lotes mayores no esta disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | F1 test (ADE-Corpus-v2) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `mmbert-adverse-drug-event-small` | 140,6M | 8.192 | 0,8693 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| `mmbert-adverse-drug-event-base` | 307M | 8.192 | 0,8833 | no indicada en la informacion disponible | Hugging Face |
| `BiomedBERT / PubMedBERT` baseline | 110M | 512 | 0,8890 | no indicada en la informacion disponible | Hugging Face |

La comparativa directa muestra que el modelo small tiene un F1 ligeramente inferior al de PubMedBERT (0,8693 frente a 0,8890) en el mismo test, pero con ventajas claras de contexto (16 veces mayor) y soporte multilingue declarado, ademas de exportaciones ONNX listas para CPU y navegador. El modelo base del mismo autor mejora el F1 a 0,8833 a costa de mas del doble de parametros.

## Limitaciones y advertencias
- **Sesgos**: los datos provienen solo de ADE-Corpus-v2, principalmente literatura biomedica en ingles; el rendimiento en notas clinicas reales o en otros idiomas no esta evaluado en la informacion disponible.
- **Alucinacion / error de clasificacion**: el recall es de 0,8335, por lo que un 16,65 % de eventos adversos reales en el test quedaron sin detectar; en triaje farmacovigilante no debe usarse como unico criterio.
- **Dependencia del dominio**: textos fuera del ambito farmacologico pueden generar falsos positivos; el umbral de decision debe calibrarse por caso de uso.
- **Contexto e idioma**: aunque el modelo declara soporte multilingue y 8.192 tokens, no hay datos publicados que confirmen el rendimiento en idiomas distintos del ingles ni en contextos realmente cercanos al limite de la ventana.
- **Licencia**: Apache-2.0 permite uso comercial y modificaciones, con la obligacion de conservar avisos de licencia y copyright.
- **Uso clinico**: el propio autor advierte de que el modelo es para investigacion, triaje farmacovigilante y mineria de literatura; no sustituye el juicio clinico profesional ni cuenta con certificacion como dispositivo medico.
- **Datos sensibles**: al ser un modelo de clasificacion en texto clinico, su despliegue debe respetar normativa de proteccion de datos y anonimizacion cuando se procesen registros reales de pacientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Extractor de spans relacionado: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Codigo reproducible: https://github.com/ibusnowden/cookbook
- Dataset de clasificacion: https://huggingface.co/datasets/SetFit/ade_corpus_v2_classification
- Dataset de evaluacion: https://huggingface.co/datasets/ade-benchmark-corpus/ade_corpus_v2
