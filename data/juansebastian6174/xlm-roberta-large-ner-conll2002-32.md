# JuanSebastian6174/xlm-roberta-large-ner-conll2002-32

## Resumen

xlm-roberta-large-ner-conll2002-32 es un ajuste fino del modelo multilingue XLM-RoBERTa-large de Facebook AI, especializado en reconocimiento de entidades nombradas (NER) sobre texto en castellano. Lo publica el usuario JuanSebastian6174 como trabajo final de un taller de procesamiento de lenguaje natural, y resuelve la tarea de etiquetado a nivel de token sobre el corpus CoNLL-2002 en su variante espanola, con cuatro tipos de entidad: persona (PER), organizacion (ORG), localizacion (LOC) y miscelanea (MISC).

El modelo parte de la arquitectura transformer encoder de XLM-RoBERTa-large, con 558.850.057 parametros, y anade una cabeza de clasificacion token a token con el esquema BIO de nueve etiquetas. Se distribuye en formato safetensors a traves de la libreria transformers, con un repositorio de 2,3 GB que corresponde a los pesos en precision completa (fp32).

Su relevancia es acotada: se trata de un artefacto docente con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin documentacion sobre sesgos, datos de entrenamiento o limitaciones. Resulta util como referencia de un ajuste fino estandar sobre CoNLL-2002 con un F1 de entidad de 0,8850 en test, pero no como componente listo para produccion sin una evaluacion adicional por parte de quien lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificacion de tokens |
| Parametros totales | 558.850.057 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa soporta hasta 512 tokens de entrada, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan versiones GGUF, ONNX ni int8) |
| Idiomas soportados | es (castellano); el modelo base es multilingue con 100 idiomas, pero el ajuste fino se realizo solo sobre castellano |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de FacebookAI/xlm-roberta-large, un transformer encoder de tipo BERT con 24 capas, 1024 dimensiones ocultas y 16 cabezas de atencion, preentrenado de forma multilingue con enmascaramiento de tokens sobre 100 idiomas. Sobre esa base se anade una capa lineal de clasificacion token a token con nueve etiquetas bajo el esquema BIO: O, B-LOC, I-LOC, B-MISC, I-MISC, B-ORG, I-ORG, B-PER e I-PER.

El ajuste se realizo sobre el corpus CoNLL-2002 en su split espanol, con lote de 32, tasa de aprendizaje 2e-05, 8 epocas maximas con parada temprana de paciencia 3, warmup del 10 % y weight decay de 0,01. La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de regularizacion adicionales, aumento de datos o busqueda de hiperparametros. Tampoco se menciona ninguna innovacion arquitectonica: es un fine-tuning convencional de clasificacion de secuencias.

## Capacidades

- Reconocimiento de entidades nombradas en castellano con cuatro categorias: PER, ORG, LOC y MISC.
- Etiquetado a nivel de token con esquema BIO, apto para extraccion de entidades en pipelines de NLP.
- Clasificacion de secuencias cortas y medias, limitada por la ventana de entrada del encoder (512 tokens como maximo en la arquitectura base, aunque no se confirma en la model card).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo de clasificacion, no generativo.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada al castellano por el ajuste fino, aunque los embeddings subyacentes son multilingues.

## Casos de uso

- Extraccion de entidades en articulos de prensa: el modelo identifica personas, organizaciones y localizaciones en textos periodisticos en castellano, lo que permite construir indices de entidades y grafos de relaciones a partir de hemerotecas digitales.
- Enriquecimiento de bases de datos CRM: dado un campo de texto libre con notas de clientes o correos, el modelo etiqueta organizaciones y personas para normalizar y deduplicar registros de contactos.
- Anonimizacion y seudonimizacion de documentos: al detectar nombres de persona y organizaciones, se puede usar como primer paso en pipelines de cumplimiento de proteccion de datos (RGPD) antes de la revision manual.
- Analisis de documentos legales y administrativos: extraccion de partes intervinientes (personas y organismos) en contratos, resoluciones o expedientes, siempre con validacion humana posterior dada la ausencia de garantias de calidad del ajuste.
- Procesamiento de reseñas y redes sociales: identificacion de marcas, lugares y personas mencionadas en opiniones de usuarios para analisis de reputacion o segmentacion geografica.
- Preetiquetado para anotacion humana: el modelo puede generar etiquetas iniciales sobre corpus nuevos que despues se corrigen manualmente, reduciendo el coste de anotacion en proyectos de NLP en castellano.
- Filtrado y clasificacion de noticias por entidad: alimentar un motor de recomendacion o un sistema de alertas que dispare avisos cuando aparece una organizacion o persona concreta en el flujo de noticias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de CoNLL-2002 (castellano), con metrica seqeval a nivel de entidad:

| Metrica | Valor |
|---|---|
| Precision | 0,8788 |
| Recall | 0,8912 |
| F1 (seqeval, entidad) | 0,8850 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones estandarizadas adicionales, ya que la tarea del modelo no corresponde a esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, mas activaciones y memoria del tokenizador; en la practica, entre 3 y 4 GB para lotes pequenos.
- VRAM estimada en fp16: alrededor de 1,1 GB para pesos, con un total practico de 2 a 3 GB.
- VRAM estimada en int8: aproximadamente 0,6 GB para pesos, con un total practico inferior a 2 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Para lotes grandes o alto throughput, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos ocho anos, e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: transformers con PyTorch, pipeline de token-classification, ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (vLLM soporta modelos encoder, aunque el soporte para clasificacion de tokens puede requerir configuracion adicional). No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no estan disponibles de forma directa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Para un encoder de 558 M de parametros se puede esperar un throughput del orden de cientos a miles de secuencias por segundo en una GPU moderna con lotes de 32, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 CoNLL-2002 es | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-large-ner-conll2002-32 | 558,9 M | no disponible (max. arquitectura 512) | 0,8850 | no disponible | Hugging Face, 0 descargas |
| FacebookAI/xlm-roberta-large | 558,9 M | 512 | no aplica (modelo base sin ajuste NER) | MIT | Hugging Face, ampliamente usado |
| Modelos NER espanoles de la comunidad (p. ej. ajustes sobre RoBERTa-BNE o BETO) | variable | 512 | no disponible en esta consulta | variable | Hugging Face |

La comparativa con alternativas especificas de NER en castellano no esta disponible en la informacion proporcionada. El modelo base XLM-RoBERTa-large se distribuye bajo licencia MIT, lo que no implica necesariamente que este ajuste fino herede esa licencia, ya que el autor no la declara.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Cero descargas y cero likes: no hay evidencia de uso real ni de validacion independiente de los resultados declarados.
- Origen docente: el modelo se publica como trabajo de un taller, sin documentacion sobre sesgos, composicion del dataset ni procesos de evaluacion mas alla del test de CoNLL-2002.
- Riesgo de sobreajuste al dominio de CoNLL-2002: el corpus es de noticias de agencia de finales de los anos 90, por lo que el rendimiento puede degradarse en textos informales, redes sociales, jerga tecnica o variantes dialectales.
- Cobertura de entidades limitada a cuatro tipos (PER, ORG, LOC, MISC); no detecta fechas, cantidades, productos ni otros tipos frecuentes en aplicaciones reales.
- Ventana de entrada limitada a 512 tokens por la arquitectura base, lo que obliga a trocear documentos largos y puede romper entidades a caballo entre fragmentos.
- Riesgo de alucinacion bajo en sentido generativo (no genera texto), pero riesgo de falsos positivos y falsos negativos en la etiquetacion, especialmente en entidades ambiguas o anidadas.
- Sin cuantizaciones publicadas: desplegar en CPU o en entornos con llama.cpp requiere conversion manual y validacion de la perdida de precision.
- Fecha de creacion futura (2026-12-07) en los metadatos de Hugging Face, lo que sugiere un repositorio de prueba o un error de marcado; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuanSebastian6174/xlm-roberta-large-ner-conll2002-32
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa (Unsupervised Cross-lingual Representation Learning at Scale): https://arxiv.org/abs/1911.02116
- Dataset CoNLL-2002: https://www.clips.uantwerpen.be/conll2002/ner/
- Documentacion de seqeval: https://github.com/chakki-works/seqeval
