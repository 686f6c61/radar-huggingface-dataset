# ibrahima2222/mmbert-adverse-drug-event-base

## Resumen

`mmbert-adverse-drug-event-base` es un modelo de clasificación de texto biomédico desarrollado por el usuario ibrahima2222 sobre la base de `jhu-clsp/mmBERT-base`, con aproximadamente 307,5 millones de parámetros y una ventana de contexto de 8.192 tokens. Su tarea concreta es determinar si un fragmento de literatura biomédica, nota clínica o informe de seguridad del paciente describe un evento adverso a fármacos (`ADVERSE_DRUG_EVENT`) o texto médico sin evento adverso asociado (`NO_ADE`). Resuelve el problema de la triaje automatizado en farmacovigilancia y minería de literatura médica, un paso previo al análisis detallado de relaciones fármaco-evento.

Es relevante porque ofrece una alternativa de código abierto bajo licencia Apache 2.0 entrenada exclusivamente sobre el corpus público ADE-Corpus-v2 (sin registros clínicos restringidos como MIMIC), con exportaciones verificadas a ONNX en FP32 y QUInt8 para despliegue en CPU y entornos web. La arquitectura ModernBERT heredada de mmBERT proporciona codificación bidireccional con atención de contexto largo, lo que permite clasificar párrafos completos de artículos o fichas clínicas sin fragmentación agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer bi-direccional) sobre mmBERT |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, QUInt8 (ONNX) |
| Idiomas soportados | inglés y multilingüe (según metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y cuantizado) |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-base`, un encoder tipo ModernBERT que incorpora atención con ventana deslizante y atención global para manejar secuencias largas de hasta 8.192 tokens. Es un transformer bidireccional de codificación pura, sin cabeza generativa: se acopla una cabeza de clasificación binaria sobre el token de pooling o el embedding de `[CLS]` ajustada específicamente a la tarea de detección de eventos adversos.

El ajuste fino se realizó sobre el corpus público ADE-Corpus-v2 (`SetFit/ade_corpus_v2_classification` y `ade-benchmark-corpus/ade_corpus_v2`), con particiones oficiales de entrenamiento, validación y test (5.879 frases en el conjunto de test reservado). El autor reporta que se emplearon los mismos hiperparámetros y particiones que el baseline BiomedBERT/PubMedBERT para garantizar comparabilidad. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del corpus ni si se emplearon técnicas de RLHF o DPO, que serían atípicas en una tarea de clasificación supervisada.

## Capacidades

- Clasificación binaria de texto biomédico: distingue `ADVERSE_DRUG_EVENT` frente a `NO_ADE`.
- Procesamiento de contexto largo (8.192 tokens), adecuado para párrafos extensos de artículos, resúmenes de historiales o informes de farmacovigilancia.
- Soporte multiidioma declarado en los metadatos del modelo, aunque el entrenamiento principal se realizó sobre un corpus en inglés.
- Exportación ONNX (FP32 y QUInt8) con paridad del 100 % frente a PyTorch, lo que permite ejecución en entornos sin GPU y en el navegador mediante `transformers.js`.
- Integración nativa con `transformers` (pipeline `text-classification`) y con Text Embeddings Inference.
- No dispone de modo thinking, generación de texto, tool calling ni capacidades multimodales (visión o audio).

## Casos de uso

- Triaje automatizado de farmacovigilancia: clasificar notificaciones espontáneas de pacientes o profesionales sanitarios para priorizar las que describan un posible evento adverso, permitiendo derivar rápidamente los casos `ADVERSE_DRUG_EVENT` a revisión humana cualificada.
- Minería de literatura biomédica: procesar resúmenes y párrafos de PubMed para filtrar artículos que describan reacciones adversas a fármacos, alimentando un corpus posterior de extracción de relaciones fármaco-reacción.
- Enriquecimiento de pipelines de extracción de spans: usar el modelo como filtro previo para decidir qué documentos deben pasar al extractor de spans hermano `mmbert-ade-extractor-base`.
- Monitorización de secciones de seguridad en fichas técnicas de medicamentos (RCP/SPC): clasificar automáticamente párrafos que describan eventos adversos durante la actualización de documentación regulatoria.
- Análisis de informes de ensayos clínicos: detectar en la sección de eventos adversos cuáles describen reacciones adversas confirmadas frente a eventos no relacionados con el fármaco evaluado.
- Inferencia en el navegador o en dispositivos sin GPU: gracias a la exportación QUInt8 (309,3 MB) es viable clasificar identificadores de informes clínicos en un entorno con `transformers.js` para privacidad diferencial en el cliente.
- Servicio de texto con Text Embeddings Inference: desplegar un clasificador de triaje en una API HTTP ligera con latencia de centenas de milisegundos por solicitud.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado oficial de `SetFit/ade_corpus_v2_classification` (5.879 frases), según la model card del autor:

| Modelo | F1 test | Precisión | Recall | ROC-AUC | Exactitud |
|---|---:|---:|---:|---:|---:|
| `mmbert-adverse-drug-event-small` (141 M, 8k ctx) | 0,8693 | 0,9083 | 0,8335 | 0,9775 | 0,9286 |
| `mmbert-adverse-drug-event-base` (307 M, 8k ctx) | 0,8833 | 0,9075 | 0,8604 | 0,9803 | 0,9352 |
| BiomedBERT / PubMedBERT (110 M, 512 ctx) | 0,8890 | 0,8801 | 0,8980 | 0,9792 | 0,9360 |

Rendimiento de las exportaciones ONNX:

| Artefacto | Tamaño | Paridad vs PyTorch | Latencia CPU (128 tokens, 4 hilos) |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 1230,7 MB | 100,00 % | 123,33 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 309,3 MB | 100,00 % | 107,0 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (tamaño del modelo más activaciones para secuencias de 512 tokens); en torno a 0,4 GB con cuantización QUInt8 en ONNX Runtime.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; en la práctica RTX 3050, RTX 3060, RTX 4090, A10G, A100, H100. No requiere GPU de centro de datos.
- Cabe en GPU de consumo y también en CPU: con 4 hilos, la variante QUInt8 clasifica 128 tokens en ~107 ms por solicitud.
- Opciones de despliegue: `transformers` (pipeline), ONNX Runtime, `transformers.js` en el navegador, Text Embeddings Inference (metadatos `endpoints_compatible`), y otros servidores compatibles con modelos Hugging Face (TGI con soporte de clasificación).
- Latencia y throughput: los únicos datos disponibles son los de la tabla ONNX anterior; no se publican medidas de throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 test | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `mbbert-adverse-drug-event-base` (este) | 307,5 M | 8.192 | 0,8833 | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| `mmbert-adverse-drug-event-small` | 141 M | 8.192 | 0,8693 | Apache 2.0 | Hugging Face |
| BiomedBERT / PubMedBERT base | 110 M | 512 | 0,8890 | Apache 2.0 (según autor original) | Hugging Face |
| `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` | ~110 M | 512 | 0,8890 | Apache 2.0 (según autor original) | Hugging Face |

El modelo de este artículo sacrifica aproximadamente 0,6 puntos de F1 frente a PubMedBERT en el test, a cambio de una ventana de 16 veces mayor, exportaciones ONNX cuantizadas y soporte multilingüe declarado.

## Limitaciones y advertencias

- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí hay riesgo de clasificación errónea en frases ambiguas, negaciones ("no se observaron eventos adversos") o textos muy cortos.
- Sesgos: entrenado exclusivamente sobre ADE-Corpus-v2 en inglés; el rendimiento fuera de dominio (informes clínicos reales, jerga local, otros idiomas) no está evaluado y puede degradarse.
- La etiqueta multilingüe declarada en los metadatos no está respaldada por benchmarks públicos en otros idiomas.
- El modelo distingue ADE vs. no-ADE a nivel de fragmento; no identifica el fármaco, la reacción ni la relación causal, tareas reservadas a modelos como `mmbert-ade-extractor-base`.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de copyright y licencia.
- Advertencia del propio autor: destinado a investigación, triaje en farmacovigilancia y minería de literatura; no sustituye el juicio clínico de un profesional licenciado ni constituye dispositivo médico regulado.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no existe validación independiente de la comunidad.
- No se dispone de información sobre la composición exacta ni el número de tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano pequeño: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-small
- Extractor de spans: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Repositorio de código reproducible: https://github.com/ibusnowden/cookbook
- Dataset de clasificación: https://huggingface.co/datasets/SetFit/ade_corpus_v2_classification
- Corpus ADE benchmark: https://huggingface.co/datasets/ade-benchmark-corpus/ade_corpus_v2
