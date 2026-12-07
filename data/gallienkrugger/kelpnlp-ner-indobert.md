# gallienKrugger/KelpNLP-ner-indobert

## Resumen

KelpNLP-ner-indobert es un modelo de reconocimiento de entidades nombradas (NER) para indonesio, obtenido mediante fine-tuning de `indobenchmark/indobert-base-p1`. Lo publica el usuario gallienKrugger bajo licencia MIT y se distribuye en formato safetensors con 123.857.673 parametros, lo que corresponde a la configuracion base de IndoBERT (12 capas, 768 dimensiones ocultas). El pipeline declarado es `token-classification`, con salida de etiquetas BIO sobre tokens.

El modelo resuelve una tarea concreta: extraer entidades (personas, organizaciones, lugares y similares) de texto en indonesio. Es relevante para pipelines de extraccion de informacion en ese idioma, donde las alternativas multilingues genericas suelen rendir peor que un encoder especializado y ajustado. Al tratarse de un fine-tune sobre un encoder BERT, su coste de inferencia es bajo comparado con modelos generativos.

La informacion publicada es escasa: la model card solo declara licencia, idioma, metrica F1 y modelo base, sin detallar el conjunto de datos de entrenamiento, el esquema de etiquetas ni los valores de evaluacion. Cualquier uso en produccion deberia ir precedido de una evaluacion propia sobre el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (IndoBERT base) |
| Parametros totales | 123.857.673 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (IndoBERT base admite hasta 512 tokens; no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion a int8/fp16 mediante herramientas externas) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer bidireccional estilo BERT, heredada de `indobenchmark/indobert-base-p1`, el checkpoint base de IndoBERT preentrenado sobre corpus en indonesio. Sobre esa base se ha realizado un fine-tuning supervisado para token classification con cabecera NER. El modelo tiene 123,86 M de parametros, coherente con la configuracion base (12 capas, 768 de hidden size, 12 cabezas de atencion).

No se dispone de informacion sobre el dataset de entrenamiento: ni el numero de ejemplos, ni la procedencia del corpus, ni el esquema de etiquetas (si sigue BIO, BIOES o un conjunto propio de entidades). Tampoco se documenta si hubo aumentacion de datos, balanceo de clases o tecnicas de regularizacion. La metrica declarada en los metadatos es F1, pero no se publica su valor. No consta uso de RLHF ni DPO, algo esperable en un encoder discriminativo de este tipo.

## Capacidades

- Reconocimiento de entidades nombradas en texto indonesio mediante etiquetado a nivel de token (pipeline `token-classification`).
- Extraccion de entidades en documentos y frases de dominio general, segun el esquema aprendido (no documentado).
- Procesamiento por lotes de textos cortos y medios, adecuado para pipelines de ingestión documental.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder discriminativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al indonesio; no se declaran otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en noticias indonesias: el modelo etiqueta personas, organizaciones y lugares en articulos para alimentar indices de busqueda o bases de conocimiento; su tamano base permite procesar miles de articulos por GPU.
- Normalizacion de registros de clientes: deteccion de nombres de persona y organizacion en formularios y correos en indonesio antes de volcar los datos a un CRM.
- Enriquecimiento de pipelines de analisis de sentimiento: separar las entidades mencionadas para atribuir opiniones a productos, marcas o figuras publicas.
- Moderacion y anonimizacion: localizar menciones de personas en textos antes de aplicar seudonimizacion o redaccion, reduciendo el riesgo de exposicion de datos personales.
- Procesamiento de documentos legales o administrativos en indonesio: extraccion de partes implicadas y ubicaciones en contratos y expedientes, con revision humana posterior dado que el esquema de etiquetas no esta documentado.
- Preetiquetado para anotacion humana: generar etiquetas preliminares que aceleran la revision manual en proyectos de construccion de corpus NER en indonesio.
- Busqueda semantica y filtros facetados: indexar entidades detectadas para permitir consultas del tipo "documentos que mencionan a esta organizacion".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica F1 pero no incluye su valor ni el conjunto de evaluacion empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB de pesos mas overhead de activaciones; en fp16, alrededor de 0,25 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A10G, L4, A100 o H100 permiten procesar lotes grandes. Una RTX 3060 o superior es suficiente para uso individual.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con pipeline de token classification, TorchServe, Triton Inference Server, ONNX Runtime, o exportacion a GGUF para llama.cpp en CPU (aunque el soporte NER en llama.cpp es limitado). vLLM y TGI no estan orientados a encoders de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, un encoder base de 123 M procesa cientos de frases por segundo en GPU moderna con lotes de 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KelpNLP-ner-indobert | 123,86 M | no disponible | indonesio | MIT | Hugging Face |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens (segun IndoBERT) | indonesio | no disponible en la informacion | Hugging Face |
| xlm-roberta-base (fine-tune NER) | ~278 M | 512 tokens | multilingue | MIT | Hugging Face |
| mBERT (fine-tune NER) | ~178 M | 512 tokens | multilingue | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La ventaja principal de KelpNLP-ner-indobert frente a alternativas multilingues es su menor tamano y su especializacion en indonesio; la desventaja es la ausencia de documentacion sobre su calidad.

## Limitaciones y advertencias

- No se documenta el esquema de etiquetas ni el dataset de entrenamiento, lo que impide conocer que tipos de entidad detecta y con que cobertura.
- No se publica el valor de F1 ni el conjunto de evaluacion; el rendimiento real es desconocido.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos: al ser un modelo discriminativo, puede etiquetar incorrectamente tokens ambiguos o fuera de dominio.
- Sesgos potenciales heredados de IndoBERT y del corpus de fine-tuning, no evaluados por el autor.
- Limitacion de idioma: solo indonesio; su uso con texto malayo, javanes o code-mixing ingles-indonesio puede degradar el rendimiento.
- Longitud de contexto no confirmada por el autor; asumir el limite de 512 tokens de la arquitectura base.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones del modelo base IndoBERT antes de redistribuir derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Para produccion, se recomienda evaluacion propia sobre el dominio objetivo y supervision humana en tareas de alto riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gallienKrugger/KelpNLP-ner-indobert
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1
