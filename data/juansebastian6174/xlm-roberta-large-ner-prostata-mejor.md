# JuanSebastian6174/xlm-roberta-large-ner-prostata-mejor

## Resumen

xlm-roberta-large-ner-prostata-mejor es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante ajuste fino supervisado de FacebookAI/xlm-roberta-large sobre un corpus clinico en espanol centrado en cancer de prostata. Lo desarrolla el usuario JuanSebastian6174 en el contexto de un taller final de procesamiento de lenguaje natural, y su proposito es extraer de textos medicos entidades estructuradas como biomarcadores, diagnosticos de cancer, cirugias, dosis, edades, fechas, puntuaciones Gleason, medicamentos, estadificaciones TNM y tratamientos.

El modelo conserva la arquitectura transformer encoder-only de XLM-RoBERTa en su variante large, con 558.862.357 parametros y 24 capas, y se distribuye unicamente en formato safetensors para su uso con la libreria transformers bajo la tarea token-classification. No es un modelo generativo: no produce texto libre, sino una etiqueta BIO por token de entrada, lo que lo hace adecuado para pipelines de extraccion de informacion clinica.

Su relevancia es acotada y muy especializada: el autor reporta metricas altas en el conjunto de test (F1 de entidad 0,9737), pero el repositorio no incluye informacion sobre el dataset de entrenamiento, el esquema de anotacion, el proceso de validacion ni la licencia, y registra cero descargas y cero likes en el momento de la consulta. Debe tratarse, por tanto, como un artefacto academico reproducible mas que como un modelo listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa large, 24 capas, 16 cabezas, hidden size 1024) |
| Parametros totales | 558.862.357 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de XLM-RoBERTa; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision de entrenamiento) |
| Idiomas soportados | es (espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER, esquema BIO) |
| Etiquetas | 21 (O + 10 entidades con prefijos B- e I-) |
| Modelo base | FacebookAI/xlm-roberta-large |
| Tamano del repositorio | 2,3 GB |
| Libreria | transformers |
| Compatibilidad con endpoints | si (tag endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large, un transformer encoder-only preentrenado con enmascaramiento de tokens sobre corpus multilingues, y anade una cabeza de clasificacion token a token con 21 etiquetas en esquema BIO. El ajuste fino se realizo con los siguientes hiperparametros declarados en la model card: lote de 8, tasa de aprendizaje 2e-5, maximo de 8 epocas con parada temprana y paciencia 3, warmup del 10 % y weight decay de 0,01. No se especifica el optimizador, la longitud maxima de secuencia efectiva ni el numero de pasos.

No hay informacion sobre el volumen ni la composicion del corpus de entrenamiento, el proceso de anotacion, la division train/validation/test, ni sobre el uso de tecnicas de aumento de datos o de regularizacion adicionales. Tampoco se documenta ningun proceso de RLHF, DPO o calibracion posterior, algo esperable en un modelo discriminativo de este tipo. La unica innovacion tecnica reseñable es el propio ajuste fino sobre el dominio clinico-urologico y la definicion de un esquema de etiquetas especifico para informes de prostata.

## Capacidades

- Reconocimiento de entidades nombradas en texto clinico en espanol con 10 tipos de entidad: BIOMARCADOR, CANCER, CIRUGIA, DOSIS, EDAD, FECHA, GLEASON, MEDICAMENTO, TNM y TRATAMIENTO.
- Etiquetado BIO a nivel de token, apto para extraccion de informacion y poblado de bases de datos estructuradas.
- Procesamiento de informes medicos con terminologia urologica y oncologica en espanol.
- Integracion directa con la pipeline `token-classification` de transformers y con Inference Endpoints.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al espanol segun la model card, aunque el modelo base sea multilingue.

## Casos de uso

- Extraccion estructurada de informes de anatomia patologica: el modelo etiqueta biomarcadores (por ejemplo, PSA), puntuaciones Gleason y estadificaciones TNM, lo que permite convertir texto libre en campos de base de datos para registros de cancer.
- Poblado de registros hospitalarios de cancer de prostata: a partir de notas clinicas, se extraen diagnosticos, tratamientos y cirugias para alimentar sistemas de vigilancia epidemiologica.
- Preprocesamiento para sistemas de codificacion clinica: las entidades detectadas (medicamentos, dosis, procedimientos) pueden mapearse a terminologias como SNOMED CT o CIE-10 mediante pasos posteriores.
- Busqueda semantica sobre historiales: indexar entidades extraidas de notas de pacientes para permitir consultas del tipo "pacientes con Gleason >= 8 y tratamiento con docetaxel".
- Anonimizacion asistida y control de calidad de datos: la deteccion de edades y fechas facilita la desidentificacion parcial de textos clinicos antes de su uso en investigacion.
- Extraccion de relaciones en investigacion clinica: las entidades de medicamento, dosis y fecha sirven como base para construir lineas temporales de tratamiento en estudios retrospectivos.
- Filtrado y triaje de documentacion: clasificar informes que mencionan cancer de prostata y sus tratamientos para enrutarlos al especialista o al codificador adecuado.

## Benchmarks y rendimiento

| Metrica (test) | Valor |
|---|---|
| Precision | 0,9732 |
| Recall | 0,9742 |
| F1 (seqeval, entidad) | 0,9737 |

Los datos proceden exclusivamente de la model card del autor. No se especifica el tamano ni la composicion del conjunto de test, por lo que las cifras no son directamente comparables con las de otros modelos NER publicados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo logico dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, mas activaciones y memoria del tokenizador; en la practica, entre 3 y 4 GB para secuencias de 512 tokens.
- VRAM estimada en fp16: aproximadamente 1,1 GB para pesos, con un total practico de 2 a 3 GB.
- Cabe en cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100, L4, T4) con holgura.
- Tambien puede ejecutarse en CPU para lotes pequenos, con latencia mayor.
- Opciones de despliegue: transformers con PyTorch, pipeline `token-classification`, Text Generation Inference no aplica (modelo no generativo), vLLM no soporta encoders de clasificacion, y llama.cpp/Ollama no son adecuados porque no hay pesos GGUF publicados.
- Throughput estimado: no disponible; depende del hardware y del tamano de lote. En una RTX 4090 se espera procesar cientos de documentos por minuto en lotes, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-large-ner-prostata-mejor | 558,9 M | 512 tokens | NER clinico en espanol (10 entidades) | no disponible | Hugging Face, 0 descargas |
| FacebookAI/xlm-roberta-large | 558,9 M | 512 tokens | Modelo base multilingue | MIT | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110 M (RoBERTa base) | 512 tokens | NER biomedico en espanol (codigos CIE-10) | Apache 2.0 (segun repositorio publico) | Hugging Face, ampliamente usado |
| Recognai/bert-base-spanish-wwm-cased | ~110 M | 512 tokens | Modelo base en espanol | Apache 2.0 | Hugging Face |

La comparacion con alternativas publicas es limitada porque no se dispone de resultados de benchmark comunes ni de la licencia del modelo evaluado. Frente a los modelos biomedicos del BSC, este ajuste esta mas especializado en prostata pero carece de documentacion sobre su dataset y de licencia explicita, lo que dificulta su adopcion en entornos regulados.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que no puede confirmarse el uso comercial. Debe contactarse con el autor antes de cualquier despliegue en produccion.
- El modelo se ha ajustado sobre un unico dominio (cancer de prostata) y probablemente generaliza mal a otros dominios clinicos o a texto general en espanol.
- Riesgo de alucinacion estructural: al ser un modelo discriminativo no genera texto, pero puede etiquetar incorrectamente tokens ambiguos (fechas, dosis) y producir falsos positivos en entidades numericas.
- Las metricas reportadas (F1 0,9737) proceden de un conjunto de test no documentado; no hay validacion cruzada ni evaluacion en dominios externos, por lo que pueden estar sobreestimadas.
- Longitud de contexto limitada a 512 tokens, insuficiente para informes clinicos largos sin fragmentacion previa.
- Soporte unicamente del espanol segun la model card; el modelo base es multilingue, pero el ajuste fino puede haber degradado el rendimiento en otros idiomas.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.
- No hay informacion sobre sesgos demograficos ni sobre el tratamiento de datos personales en el corpus de entrenamiento.
- El nombre del repositorio incluye la palabra "mejor", lo que sugiere una comparacion interna no documentada con otros lotes de entrenamiento; no se aportan esos resultados.
- No se publican pesos en GGUF ni cuantizaciones, lo que limita el despliegue en entornos de CPU o de bajos recursos sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuanSebastian6174/xlm-roberta-large-ner-prostata-mejor
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa (Unsupervised Cross-lingual Representation Learning at Scale): https://arxiv.org/abs/1911.02116
- Libreria transformers: https://github.com/huggingface/transformers
- Libreria seqeval (metrica reportada): https://github.com/chakki-works/seqeval
