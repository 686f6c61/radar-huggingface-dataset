# ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner

## Resumen

CAMeLBERT-Mix NER es un modelo de reconocimiento de entidades nombradas (NER) para arabe, construido mediante el ajuste fino del modelo preentrenado CAMeLBERT Mix sobre el corpus ANERcorp. Lo desarrolla el CAMeL Lab de la Universidad de Nueva York en Abu Dabi, y se publica bajo licencia Apache 2.0. El repositorio aqui descrito es una republicacion de los pesos originales por parte de ExclusiveMoviesOfficial, byte a byte identica a la fuente segun su propia model card.

El modelo resuelve la tarea de etiquetado de secuencias para extraer entidades (personas, localizaciones, organizaciones, miscelanea) en texto arabe, cubriendo tanto arabe estandar moderno como variantes dialectales y clasicas, ya que el preentrenamiento se hizo sobre una mezcla de las tres. Es relevante para pipelines de procesamiento de lenguaje natural en arabe donde se necesita extraccion estructurada de informacion con un modelo compacto tipo BERT base.

Arquitectonicamente es un transformer encoder BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) con una cabeza de clasificacion token-level para NER. El contexto maximo es de 512 tokens, propio de la familia BERT. No es un modelo generativo ni dispone de capacidades de razonamiento, codigo o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT base con cabeza de clasificacion NER (token classification) |
| Parametros totales | No disponible (familia BERT base, aproximadamente 110 M, no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de la familia BERT; no explicitado en la model card) |
| Tipos de cuantizacion | No disponible (pesos PyTorch/TensorFlow en precision original) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (tags pytorch, tf); tamano del repo 0.9 GB |

## Arquitectura y entrenamiento

El modelo parte de CAMeLBERT Mix, un BERT base preentrenado sobre una mezcla de corpus de arabe estandar moderno, dialectal y clasico. Sobre esa base se realizo un ajuste fino supervisado para NER utilizando el dataset ANERcorp, con los hiperparametros descritos en el paper "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models" (Inoue et al., 2021). El codigo de ajuste fino esta disponible en el repositorio de CAMeL Lab.

La innovacion principal del trabajo subyacente no esta en la arquitectura (BERT estandar) sino en el estudio del efecto de la variante linguistica y el tamano de los datos de preentrenamiento: los autores concluyen que la proximidad de la variante del preentrenamiento a la del ajuste fino importa mas que el volumen de datos. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable al tratarse de un encoder discriminativo.

## Capacidades

- Reconocimiento de entidades nombradas en arabe con etiquetas tipo B-LOC, I-LOC, B-PER, B-ORG, B-MISC (esquema BIO).
- Etiquetado a nivel de token con puntuaciones de confianza por entidad.
- Cobertura de arabe estandar moderno, dialectal y clasico gracias al preentrenamiento mixto.
- Integracion con la libreria CAMeL Tools mediante el componente NERecognizer.
- Uso directo con el pipeline `ner` de Hugging Face Transformers.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Extraccion de entidades en noticias arabes: procesar articulos y extraer localizaciones, personas y organizaciones para alimentar indices de busqueda o bases de datos editoriales; el modelo esta ajustado sobre ANERcorp, representativo de este dominio.
- Enriquecimiento de corpus academicos en arabe clasico: etiquetar textos historicos para proyectos de humanidades digitales, aprovechando la componente clasica del preentrenamiento mixto.
- Preprocesamiento para sistemas de informacion geografica: detectar toponimos en documentos arabes y georreferenciarlos en pipelines GIS.
- Anonimizacion de datos personales: identificar entidades de tipo persona en textos arabes antes de almacenar o compartir datasets, como paso previo a la seudonimizacion.
- Analisis de redes de entidades en medios: construir grafos de relaciones entre organizaciones y personas mencionadas en corpus periodisticos arabes.
- Moderacion y clasificacion de contenido: detectar menciones a entidades sensibles en flujos de texto arabe para revision humana posterior.
- Integracion en pipelines de CAMeL Tools: usar el componente NER dentro de una cadena mas amplia de analisis morfologico y sintactico del arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card hace referencia al paper de Inoue et al. (2021) para los detalles de evaluacion, pero no reproduce cifras concretas de F1 en ANERcorp ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precision FP32 para un BERT base; aproximadamente 0.4-0.5 GB en FP16. El tamano del repositorio (0.9 GB) incluye pesos en PyTorch y TensorFlow.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, T4, A100 o H100 funcionan sin problema. Tambien es viable en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer, incluso en GPUs integradas o en CPU para inferencia por lotes moderados.
- Opciones de despliegue: Hugging Face Transformers, CAMeL Tools, ONNX Runtime, TorchScript; tambien es posible exportarlo a otros runtimes de inferencia de encoders. No se documenta soporte nativo en vLLM ni llama.cpp (orientados a modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-Mix NER (este repo) | BERT base (~110 M, no confirmado) | 512 | NER en arabe | Apache 2.0 | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix-ner (fuente original) | BERT base (~110 M, no confirmado) | 512 | NER en arabe | Apache 2.0 | Hugging Face |
| CAMeLBERT variantes (MSA, dialectal, clasico) | BERT base | 512 | Preentrenamiento / ajuste a multiples tareas | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros modelos NER arabes (por ejemplo, AraBERT o MARBERT ajustados a NER), por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en NER; no genera texto ni responde preguntas.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos sin fragmentacion previa.
- Solo soporta arabe; no es multilingue.
- Puede heredar sesgos presentes en ANERcorp y en los corpus de preentrenamiento de CAMeLBERT.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede producir etiquetas erroneas o spans mal delimitados en textos fuera de dominio o con ortografia no estandar.
- Este repositorio concreto es una republicacion no oficial: el mantenimiento, posibles actualizaciones y soporte corresponden al autor original (CAMeL Lab), no a ExclusiveMoviesOfficial.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de ajuste fino (ANERcorp) si se redistribuye el modelo o se usa en productos derivados.
- No se documentan garantias de calidad ni evaluaciones independientes en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner
- Modelo fuente original: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-ner
- Modelo base CAMeLBERT Mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix/
- Paper: https://arxiv.org/abs/2103.06678
- Codigo de ajuste fino: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Dataset ANERcorp: https://camel.abudhabi.nyu.edu/anercorp/
- Ficha de procedencia del republicador: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
