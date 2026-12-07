# JuanSebastian6174/beto-ner-prostata-32

## Resumen

beto-ner-prostata-32 es un modelo de reconocimiento de entidades nombradas (NER) especializado en el dominio clinico de cancer de prostata, desarrollado por JuanSebastian6174 como proyecto final de un taller de procesamiento de lenguaje natural. Se construye mediante fine-tuning del modelo base dccuchile/bert-base-spanish-wwm-cased (BETO), un transformer encoder de tipo BERT entrenado con whole word masking sobre corpus en castellano. El resultado es un modelo de token-classification que identifica 10 tipos de entidades clinicas en textos medicos en espanol.

El modelo resuelve la tarea de extraccion estructurada de informacion desde informes clinicos y notas medicas relacionadas con prostata: biomarcadores, diagnosticos de cancer, cirugias, dosis, edades, fechas, puntuaciones Gleason, medicamentos, clasificaciones TNM y tratamientos. Con 109.276.437 parametros (aproximadamente 109M, coherente con la arquitectura BERT-base) y un repositorio de 0,4 GB en safetensors, es un modelo ligero que puede desplegarse en hardware modesto.

Es relevante por su caracter de dominio especifico: los modelos NER genericos rinden peor sobre jerga clinica y codigos TNM, mientras que un fine-tuning sobre 10 etiquetas especializadas alcanza un F1 de entidad de 0,9629 en el conjunto de test segun la model card. No obstante, se trata de un modelo de bajo perfil (0 descargas, 0 likes en el momento de la consulta) sin licencia declarada, lo que limita su uso en produccion sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERT-base, whole word masking) |
| Parametros totales | 109.276.437 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BETO, tipicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | es (espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Tarea | token-classification (NER) |
| Etiquetas | O, B/I-BIOMARCADOR, B/I-CANCER, B/I-CIRUGIA, B/I-DOSIS, B/I-EDAD, B/I-FECHA, B/I-GLEASON, B/I-MEDICAMENTO, B/I-TNM, B/I-TRATAMIENTO |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT en su variante base, heredada de BETO (dccuchile/bert-base-spanish-wwm-cased), que emplea whole word masking y fue preentrenado sobre un corpus en espanol. Sobre esta base se anade una cabeza de clasificacion token a token para las 21 etiquetas BIO del esquema (O mas 10 entidades con prefijos B- e I-). El modelo tiene 109.276.437 parametros, consistentes con la configuracion BERT-base.

El fine-tuning se realizo con lote de tamano 32, tasa de aprendizaje 3e-05, 8 epocas maximas con parada temprana de paciencia 3, warmup del 10 por ciento y weight decay de 0,01. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, mas alla de que se trata de un corpus clinico de prostata en espanol. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un ajuste supervisado clasico de NER.

## Capacidades

- Reconocimiento de entidades nombradas en textos clinicos en espanol sobre 10 categorias: biomarcador, cancer, cirugia, dosis, edad, fecha, Gleason, medicamento, TNM y tratamiento.
- Clasificacion token a token con esquema BIO, adecuada para extraccion estructurada de informacion.
- Procesamiento de vocabulario clinico especializado (puntuaciones Gleason, estadiaje TNM, farmacos oncologicos).
- Capacidad multilingue limitada al espanol; no se declaran otros idiomas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- No dispone de modo thinking, vision ni audio.
- Compatible con el pipeline token-classification de transformers y con endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Extraccion de entidades en informes de anatomia patologica: el modelo etiqueta puntuaciones Gleason y estadiajes TNM en el texto libre, permitiendo poblar bases de datos estructuradas de registros de cancer de prostata.
- Estructuracion de historiales clinicos: a partir de notas medicas, extrae dosis, medicamentos y tratamientos para alimentar sistemas de historia clinica electronica.
- Investigacion epidemiologica: procesamiento por lotes de corpus de informes para cuantificar frecuencias de biomarcadores y tratamientos en cohortes de pacientes.
- Apoyo a codificacion clinica: identificacion automatica de cirugias y fechas para asistir en la codificacion de procedimientos y episodios asistenciales.
- Preprocesamiento para pipelines de NLP clinico: el modelo sirve como primer paso de anonimizacion o enriquecimiento antes de tareas posteriores de resumen o busqueda semantica.
- Sistemas de alerta y revision: deteccion de menciones de cancer o biomarcadores en textos para priorizar revision humana en flujos de triaje documental.
- Extraccion de rangos de edad y fechas en estudios retrospectivos, gracias a las etiquetas EDAD y FECHA entrenadas de forma explicita.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| Precision | 0,9602 |
| Recall | 0,9656 |
| F1 (seqeval, entidad) | 0,9629 |

No se han publicado resultados comparativos con otros modelos ni desglose por entidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos (109M parametros x 4 bytes), mas activaciones; en la practica, menos de 2 GB.
- VRAM estimada en fp16: aproximadamente 0,25 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, T4, A100 o H100 son mas que suficientes. Tambien es viable en CPU para inferencia por lotes de baja latencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (TGI no aplica para token-classification), ONNX Runtime, o exportacion a llama.cpp no disponible al no haber GGUF publicado.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-ner-prostata-32 | 109M | no disponible | NER clinico es | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | ~110M | 512 | MLM/generico es | no disponible en la informacion | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es | no disponible | no disponible | NER clinico es | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre textos de prostata; el rendimiento fuera de ese dominio no esta caracterizado.
- Sin licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Modelo de bajo perfil (0 descargas, 0 likes) sin validacion externa ni replicacion independiente de las metricas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la extraccion de entidades, con impacto potencial en contextos clinicos.
- No se documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos demograficos ni de composicion del corpus.
- Limitado al espanol; no cubre otros idiomas ni variantes dialectales no representadas en el corpus.
- Longitud de contexto no confirmada en la model card; se asume la de BETO (512 tokens), lo que puede truncar informes clinicos largos.
- No apto para decisiones clinicas autonomas: debe usarse como herramienta de apoyo con revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuanSebastian6174/beto-ner-prostata-32
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio BETO (GitHub): https://github.com/dccuchile/beto
- Paper BETO: https://arxiv.org/abs/2307.02179
