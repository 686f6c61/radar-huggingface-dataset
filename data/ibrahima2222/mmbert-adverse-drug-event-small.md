# ibrahima2222/mmbert-adverse-drug-event-small

## Resumen
`mmbert-adverse-drug-event-small` es un clasificador de texto biomedico fine-tuneado por el usuario de Hugging Face `ibrahima2222` sobre el modelo base `jhu-clsp/mmBERT-small`, una arquitectura encoder tipo ModernBERT de 140,6 millones de parametros y ventana de contexto de 8.192 tokens. La tarea es binaria: distinguir si un texto medico (articulos de literatura biomedica, notas clinicas o informes de farmacovigilancia) describe un evento adverso por medicamentos (`ADVERSE_DRUG_EVENT`) o si no lo hace (`NO_ADE`).

El modelo se entrena exclusivamente con el corpus publico ADE-Corpus-v2 (`SetFit/ade_corpus_v2_classification` y `ade-benchmark-corpus/ade_corpus_v2`), sin datos clinicos restringidos, y se distribuye bajo licencia Apache-2.0 con exportaciones ONNX en FP32 y QUInt8. Su relevancia actual reside en farmacovigilancia automatica y mineria de literatura clinica: un detector ligero, multilingue y de contexto largo que reduce el triaje manual de menciones de reacciones adversas en revisiones sistematicas y sistemas de notificacion de farmacovigilancia.

El modelo se publica junto a un hermano mayor (`mmbert-adverse-drug-event-base`, 307M) y un extractor de spans (`mmbert-ade-extractor-base`), formando una familia para deteccion y localizacion de eventos adversos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.642.306 (aprox. 141M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 y QUInt8 (ONNX); pesos en safetensors |
| Idiomas soportados | Ingles (`en`) y multilingue (`multilingual`, segun etiquetas del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx` FP32, `onnx/model_quantized.onnx` QUInt8); compatible con Transformers.js y text-embeddings-inference |
| Pipeline | text-classification (clasificacion binaria: `ADVERSE_DRUG_EVENT` vs `NO_ADE`) |

## Arquitectura y entrenamiento
El modelo parte de `jhu-clsp/mmBERT-small`, un encoder tipo ModernBERT (familia derivada de la arquitectura ModernBERT de Answer.AI) optimizado para texto multilingue y contexto largo. La arquitectura es un transformer encoder bidireccional que emplea rotatory position embeddings (RoPE), atencion local y global alternada y una capa de prediccion enmascarada, lo que le permite manejar secuencias de hasta 8.192 tokens con un coste de atencion subcuadratico respecto al transformer clasico.

El fine-tuning se ha realizado sobre el corpus ADE-Corpus-v2 (conjunto de entrenamiento oficial de `SetFit/ade_corpus_v2_classification`) y se evalua sobre el split de test oficial de 5.879 frases. La model card indica que se mantuvieron splits e hiperparametros identicos a la linea base PubMedBERT para permitir comparacion directa. No se reporta uso de RLHF ni DPO; el modelo es un clasificador supervisado. No se detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, mas alla de las dos fuentes de ADE-Corpus-v2 citadas.

## Capacidades
- Clasificacion binaria de texto como evento adverso por medicamento (`ADVERSE_DRUG_EVENT`) o no evento adverso (`NO_ADE`).
- Procesamiento de textos largos: hasta 8.192 tokens, adecuado para abstracts completos, notas clinicas extensas o secciones de articulos.
- Multilingue segun las etiquetas del Hub; la evaluacion de benchmark presentada es solo en ingles (ADE-Corpus-v2).
- Exportacion ONNX lista para inferencia en CPU con latencia baja (66,68 ms en QUInt8 a 128 tokens, 4 hilos).
- Compatibilidad con transformers.js y text-embeddings-inference, lo que permite despliegue en navegador y en endpoints compatibles.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso
- Triaje de farmacovigilancia: clasificar automaticamente notificaciones de reacciones adversas en un flujo de revision, separando los textos que describen un ADE de los que no. La ventana de 8.192 tokens permite analizar informes completos sin trocear.
- Mineria de literatura biomedica: procesar abstracts y secciones de resultados de PubMed para identificar menciones de eventos adversos y priorizar articulos para revision sistematica.
- Revision de notas clinicas: analizar episodios de alta o notas de evolucion de pacientes para detectar lang:es="" no eventos adversos en texto libre, con ONNX QUInt8 para inferencia en CPU en entornos sin GPU.
- Monitorizacion de redes sociales sanitarias: clasificar publicaciones de foros y redes de pacientes para detectar experiencias adversas de medicamentos a escala masiva.
- Extraccion previa a pipeline de spans: encadenar este clasificador con `mmbert-ade-extractor-base` para, primero, determinar si el documento contiene un ADE y, despues, localizar spans concretos de reaccion adversa.
- Despliegue edge o en navegador: mediante transformers.js con el export ONNX QUInt8 (142 MB) en aplicaciones de divulgacion clinica que procesan texto localmente sin enviar datos a un servidor.
- Enriquecimiento de bases de datos regulatorias: clasificar informes de farmacovigilancia antes de integrarlos en un sistema de senales.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el test hold-out oficial de `SetFit/ade_corpus_v2_classification` (5.879 frases):

| Modelo | F1 | Precision | Recall | ROC-AUC | Accuracy |
|---|---:|---:|---:|---:|---:|
| `mmbert-adverse-drug-event-small` (141M, 8k ctx, multilingue) | 0,8693 | 0,9083 | 0,8335 | 0,9775 | 0,9286 |
| `mmbert-adverse-drug-event-base` (307M, 8k ctx, multilingue) | 0,8833 | 0,9075 | 0,8604 | 0,9803 | 0,9352 |
| `BiomedBERT/PubMedBERT` base (110M, 512 ctx, solo ingles) | 0,8890 | 0,8801 | 0,8980 | 0,9792 | 0,9360 |

Paridad de exportacion ONNX y latencia CPU (128 tokens, 4 hilos):

| Artefacto | Tamano | Paridad vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` FP32 | 563,1 MB | 100,00% | 97,0 ms |
| `onnx/model_quantized.onnx` QUInt8 | 142,0 MB | 100,00% | 66,68 ms |

Segun estos datos, el modelo small queda ligeramente por debajo de PubMedBERT en F1 global (0,8693 frente a 0,8890), pero con mayor precision (0,9083 frente a 0,8801) y ventana de contexto 16 veces mayor.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 560-600 MB (pesos 140,6M en FP32 mas activaciones), por lo que cabe en cualquier GPU consumer.
- VRAM estimada en QUInt8 o en el export ONNX cuantizado: aproximadamente 150-200 MB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; en la practica funciona en RTX 3060, RTX 4090, A10, A100 y H100 sin necesidad de modelos mayores.
- Cabe en CPU: latencia documentada de 66,68 ms para 128 tokens con ONNX QUInt8 y 4 hilos, y 97,0 ms en FP32.
- Opciones de despliegue: Transformers (pipeline), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles con el formato del Hub. No se proporciona configuracion especifica para vLLM ni llama.cpp (al ser un encoder de clasificacion, vLLM no es la opcion natural).
- Throughput estimado no disponible mas alla del dato de latencia puntual por secuencia de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 ADE-Corpus-v2 | Licencia | Idiomas |
|---|---:|---:|---:|---|---|
| `mmbert-adverse-drug-event-small` | 140,6M | 8.192 | 0,8693 | Apache-2.0 | en, multilingue |
| `mmbert-adverse-drug-event-base` | 307M | 8.192 | 0,8833 | Apache-2.0 | en, multilingue |
| `BiomedBERT/PubMedBERT` base | 110M | 512 | 0,8890 | MIT (modelo base de Microsoft) | en |
| `mmbert-ade-extractor-base` | no disponible | no disponible | orientado a extraccion de spans | Apache-2.0 (segun el Hub) | no disponible |

El modelo small tradea aproximadamente 2 puntos de F1 frente a PubMedBERT y frente al hermano base, a cambio de un contexto 16 veces mayor y soporte multilingue declarado.

## Limitaciones y advertencias
- Clasificador binario: no localiza spans de reaccion adversa ni identifica el farmaco implicado; para eso se debe encadenar con `mmbert-ade-extractor-base`.
- Evaluacion solo en ingles: la etiqueta `multilingual` del Hub no esta respaldada por resultados de benchmark en idiomas distintos del ingles.
- Riesgo de alucinacion no aplica como en modelos generativos, pero si hay riesgo de falsos positivos y negativos: la precision es 0,9083 y el recall 0,8335 en el test oficial, con aproximadamente un 17% de ADEs no detectados.
- Entrenado solo sobre ADE-Corpus-v2: puede no generalizar a dominios distintos (por ejemplo, informes regulatorios, notas clinicas en otros idiomas o terminologia farmaceutica reciente).
- Licencia Apache-2.0 permisiva: permite uso comercial sin restricciones adicionales segun el modelo base y el autor; no obstante, los datos de origen son publicos y deben verificarse sus propias condiciones.
- La model card declara explicitamente que el modelo es para investigacion, triage de farmacovigilancia y mineria de literatura, y no sustituye el juicio clinico ni cuenta con certificacion reglamentaria de dispositivo medico.
- No se documenta el numero de muestras de entrenamiento ni la distribucion de clases del corpus empleado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano mayor: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Extractor de spans: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Codigo reproducible: https://github.com/ibusnowden/cookbook
- Dataset ADE-Corpus-v2 (clasificacion): https://huggingface.co/datasets/SetFit/ade_corpus_v2_classification
- Dataset ADE-Corpus-v2 (benchmark): https://huggingface.co/datasets/ade-benchmark-corpus/ade_corpus_v2
