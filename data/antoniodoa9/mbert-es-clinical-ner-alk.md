# antoniodoa9/mbert-es-clinical-ner-alk

## Resumen

mbert-es-clinical-ner-alk es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de la expresion del biomarcador ALK en informes clinicos de cancer de pulmon en espanol. Lo desarrolla antoniodoa9 en el marco de un proyecto de la asignatura de Ingenieria de la Salud (itinerario de Bioinformatica) de la Universidad de Malaga, y parte del modelo base google-bert/bert-base-multilingual-cased (177.266.693 parametros).

El modelo resuelve un problema concreto: en los informes oncologicos en espanol, el token ALK puede indicar una alteracion positiva (candidato a terapia dirigida), un resultado negativo o una mencion no diagnostica. El modelo asigna etiquetas BIO de cinco clases (O, B-ALK-POS, I-ALK-POS, B-ALK-NEG, I-ALK-NEG) para distinguir estos casos en funcion del contexto.

Su relevancia es practica y acotada: es un fine-tuning pequeno (65 informes de entrenamiento, 138 menciones anotadas) con licencia Apache 2.0, pesos en safetensors y ONNX cuantizado q8 para inferencia en navegador con Transformers.js. Su uso previsto es de investigacion y docencia, no clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, token classification) |
| Parametros totales | 177.266.693 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max sequence length de entrenamiento) |
| Tipos de cuantizacion | ONNX q8 (model_quantized.onnx) |
| Idiomas soportados | es (espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | google-bert/bert-base-multilingual-cased |
| Tarea | token-classification (NER) |
| Etiquetas | O, B-ALK-POS, I-ALK-POS, B-ALK-NEG, I-ALK-NEG |
| Tamano del repo | 3.7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google-bert/bert-base-multilingual-cased, un encoder transformer BERT de 177.266.693 parametros, adaptado a clasificacion de tokens con cinco etiquetas BIO. No emplea arquitecturas MoE, SSM ni hibridas, y no se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

El entrenamiento se realizo sobre 65 informes clinicos espanoles de cancer de pulmon desidentificados, con 138 menciones anotadas, y se evaluo sobre un split de test reservado de 19 informes (38 menciones: 21 ALK-POS y 17 ALK-NEG). Los hiperparametros declarados son: 30 epocas, learning rate 3e-5, batch size 8, warmup lineal del 10 %, weight decay 0.01, longitud maxima de secuencia 512 y cinco semillas independientes (1 a 5). Durante el entrenamiento se enmascararon con -100 los subwords de continuacion (por ejemplo, ##K en ALK), lo que condiciona la estrategia de agregacion en inferencia. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Reconocimiento de entidades nombradas especificas del biomarcador ALK en texto clinico en espanol.
- Clasificacion contextual de menciones ALK en tres categorias: positiva (B/I-ALK-POS), negativa (B/I-ALK-NEG) y no diagnostica (O).
- Manejo de menciones mixtas en un mismo informe (por ejemplo, una determinacion positiva seguida de una prueba adicional negativa).
- Procesamiento de informes clinicos de hasta 512 tokens.
- Inferencia en navegador mediante Transformers.js con los pesos ONNX q8.
- No dispone de tool calling, capacidades de agente, vision, audio ni generacion de texto libre.

## Casos de uso

- Extraccion estructurada de biomarcadores en informes de anatomia patologica: el modelo etiqueta las menciones de ALK y su polaridad, lo que permite poblar bases de datos de investigacion con campos ALK-POS y ALK-NEG a partir de texto libre.
- Seleccion de cohortes para estudios retrospectivos: al clasificar automaticamente la expresion de ALK en informes historicos, se pueden identificar pacientes candidatos a terapia dirigida para analisis secundarios.
- Control de calidad de informes oncologicos: el modelo puede detectar informes en los que la mencion de ALK es ambigua o no diagnostica (etiqueta O) y marcarlos para revision humana.
- Prototipado de herramientas de NLP clinico en un entorno academico: su licencia Apache 2.0 y su formato ONNX permiten integrarlo en demos web sin servidor con Transformers.js.
- Preanotacion asistida para anotadores humanos: las predicciones del modelo pueden servir como borrador inicial en tareas de etiquetado de entidades ALK, reduciendo el tiempo de anotacion.
- Comparacion de estrategias de agregacion y ensembles en investigacion: el repositorio incluye cinco checkpoints por semilla (seeds/seed_1 a seed_5) que permiten reproducir el ensemble de votacion mayoritaria 3/5 y estudiar la varianza entre semillas.
- Filtrado de informes para revision manual en pipelines de investigacion: gracias a su tamano moderado y a la version cuantizada q8, puede ejecutarse en entornos con recursos limitados para descartar informes sin menciones relevantes de ALK.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) corresponden a una evaluacion estricta con coincidencia de span y etiqueta al estilo SemEval-2013, sobre un split de test reservado de 19 informes y 38 menciones:

| Configuracion | Precision | Recall | Strict F1 | Recall ALK-POS |
|---|---:|---:|---:|---:|
| Mejor checkpoint individual (seed_1) | 0.8378 | 0.8158 | 0.8267 | 15/21 (0.7143) |
| Media de 5 semillas +/- SD | no disponible | no disponible | 0.7429 +/- 0.0688 | no disponible |
| Votacion mayoritaria 5 semillas (3/5) | 0.7568 | 0.7368 | 0.7467 | 15/21 (0.7143) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos (177,3 M de parametros) mas el overhead de activaciones para secuencias de hasta 512 tokens; en la practica, entre 1 y 2 GB de VRAM.
- Version ONNX q8: el modelo cuantizado reduce el peso a aproximadamente 180 MB, apto para ejecucion en CPU y en navegador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y en CPU.
- Opciones de despliegue: transformers (pipeline token-classification), Transformers.js con ONNX q8, y potencialmente servidores de inferencia compatibles con modelos BERT (no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de uso: se recomienda aggregation_strategy="first" en lugar de "simple", porque los subwords de continuacion se enmascararon con -100 durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbert-es-clinical-ner-alk | 177,3 M | 512 tokens | NER ALK en espanol | Apache 2.0 | Hugging Face, ONNX q8 |
| distilbeto-es-clinical-ner-alk (antoniodoa9) | ~66,7 M | no disponible | NER ALK en espanol | no disponible | Hugging Face |
| google-bert/bert-base-multilingual-cased | 177,3 M | 512 tokens | Modelo base multilingue | Apache 2.0 | Hugging Face |

El autor recomienda distilbeto-es-clinical-ner-alk como alternativa mas ligera (~66,7 M de parametros frente a ~177,3 M) para un uso mas rapido y con menos recursos. No se dispone de datos comparativos de rendimiento entre ambos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo para investigacion y educacion: el modelo no es un dispositivo medico y no debe emplearse para decisiones clinicas ni atencion al paciente.
- Entrenado con un corpus academico muy pequeno (65 informes de entrenamiento y 19 de test), centrado exclusivamente en informes espanoles de cancer de pulmon; el rendimiento en otros hospitales, estilos de redaccion u otros biomarcadores no esta probado.
- Riesgo de alucinacion y de falsos negativos: el recall de ALK-POS es de 15/21 (0,7143) en el mejor caso, por lo que aproximadamente un tercio de las menciones positivas pueden no detectarse.
- La varianza entre semillas es alta (SD de 0,0688 en Strict F1), y el ensemble 3/5 obtiene un F1 inferior al mejor checkpoint individual, lo que sugiere inestabilidad en el entrenamiento.
- Los informes clinicos originales no se redistribuyen en el repositorio; los datos de evaluacion provienen de un benchmark privado-academico no verificado.
- Las etiquetas solo cubren ALK; el modelo no reconoce otros biomarcadores (EGFR, ROS1, PD-L1, etc.) aunque aparezcan en el texto.
- La estrategia de agregacion debe ser "first" para evitar truncamientos en palabras tokenizadas en subwords; usar "simple" produce resultados incorrectos.
- No se documentan sesgos especificos, pero el corpus reducido y de una unica institucion implica un riesgo alto de sobreajuste al estilo de redaccion local.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia etica del autor restringe el uso a investigacion y educacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniodoa9/mbert-es-clinical-ner-alk
- Demo en Space (inferencia en navegador): https://huggingface.co/spaces/antoniodoa9/es-clinical-ner-alk-demo
- Modelo ligero companion: https://huggingface.co/antoniodoa9/distilbeto-es-clinical-ner-alk
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
