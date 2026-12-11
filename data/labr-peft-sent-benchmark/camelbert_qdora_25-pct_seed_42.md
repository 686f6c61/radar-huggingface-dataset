# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-pct_seed_42

## Resumen

CAMeLBERT_qdora_25-pct_seed_42 es un adaptador PEFT (LoRA, con variante QDoRA segun el nombre) entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT en arabe desarrollado por el CAMeL Lab de la Universidad de Nueva York en Abu Dhabi. El repositorio pertenece a la organizacion LABR-PEFT-Sent-Benchmark, cuyo nombre sugiere un benchmark de analisis de sentimiento (sentiment) sobre el corpus LABR (Arabic Book Reviews). El adaptador se publica como un experimento de ajuste fino parametrizado eficiente, no como un modelo generativo.

El modelo base es un transformer encoder de tipo BERT con aproximadamente 110 millones de parametros, preentrenado en arabe con una mezcla de datos (MSA, dialectal y clasico). El adaptador anade un pequeno conjunto de pesos entrenables sobre ese encoder para una tarea de clasificacion, con un porcentaje del 25 por ciento indicado en el nombre (probablemente el porcentaje de modulos o rangos adaptados) y una semilla fija (seed 42) para reproducibilidad.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes, sin model card completada, sin licencia declarada y sin resultados publicados. Resulta util como referencia para quien quiera reproducir experimentos de PEFT sobre BERT arabe, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (modelo base CAMeL-BERT mix) con adaptador PEFT LoRA/QDoRA |
| Parametros totales | No disponible (el base ronda los 110 M; el adaptador no declara su tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base BERT trabaja tipicamente con 512 tokens, no confirmado en la card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la card; el modelo base esta orientado a arabe |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el base en formato transformers |
| Libreria | peft 0.22.0, transformers |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-mix |
| Tamano del repositorio | 0.0 GB (no se ha subido contenido sustancial) |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo subyacente es CAMeL-BERT mix, un encoder BERT de 12 capas y 768 dimensiones ocultas (configuracion estandar de bert-base) preentrenado en arabe con una mezcla de corpus de arabe moderno estandar, dialectal y clasico. Sobre esa base, este repositorio aplica un adaptador PEFT de bajo rango. El nombre qdora sugiere el uso de QDoRA (Quantized Weight-Decomposed Low-Rank Adaptation), una variante de DoRA que descompone los pesos en magnitud y direccion y aplica cuantizacion al adaptador; sin embargo, la model card no confirma la tecnica exacta ni el rango, el alpha o los modulos objetivo.

No hay informacion sobre el dataset de ajuste fino, el numero de tokens, la composicion de los datos, la funcion de perdida ni si se aplico alguna fase de alineacion. El sufijo 25-pct podria indicar que solo se adapta el 25 por ciento de los modulos o capas, y seed_42 fija la semilla para reproducibilidad. La card es la plantilla por defecto de Hugging Face sin rellenar, por lo que todos los detalles de entrenamiento figuran como no disponibles. El tag arxiv:1910.09700 corresponde al paper de Lacoste et al. sobre impacto ambiental, citado en la plantilla, no a un paper del modelo.

## Capacidades

- Clasificacion de texto: por el nombre del repositorio (Sent-Benchmark) y el corpus LABR, el uso previsto es el analisis de sentimiento en resenas de libros en arabe.
- Extraccion de representaciones: al derivar de un encoder BERT, puede emplearse para obtener embeddings contextuales de texto arabe.
- Ajuste fino adicional: al ser un adaptador PEFT, puede combinarse con otros adaptadores o seguir entrenandose.
- No es un modelo generativo: no soporta generacion de texto libre, razonamiento, codigo ni matematicas.
- No hay evidencia de soporte de tool calling, function calling ni agentes.
- Capacidades multilingues: no declaradas; el base esta orientado al arabe.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de sentimiento en resenas de libros en arabe: el adaptador se aplicaria sobre CAMeL-BERT mix para clasificar resenas del corpus LABR en positivas o negativas, aprovechando el ajuste especifico de la tarea.
- Reproduccion de experimentos PEFT: sirve como punto de partida para comparar configuraciones de LoRA/QDoRA con distintas semillas y porcentajes de adaptacion sobre un mismo encoder arabe.
- Clasificacion de resenas de producto en arabe: con un ajuste adicional sobre un dataset propio, el encoder adaptado puede etiquetar opinion en dominios de comercio electronico.
- Moderacion de comentarios en plataformas arabohablantes: un clasificador derivado podria detectar tono negativo o abusivo, aunque requeriria validacion y datos etiquetados propios.
- Investigacion sobre eficiencia de adaptadores: el prefijo 25-pct y la semilla fija permiten estudiar el compromiso entre numero de parametros entrenables y calidad en tareas de clasificacion.
- Extraccion de embeddings para busqueda semantica en arabe: el encoder adaptado puede alimentar un indice vectorial para recuperacion de documentos, previa evaluacion de la calidad de las representaciones.
- Linea base en benchmarks de PNL arabe: util para comparar contra otros adaptadores del mismo grupo LABR-PEFT-Sent-Benchmark en tareas de sentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye la seccion de evaluacion completada ni metricas de ningun tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: un encoder BERT base en fp32 ocupa aproximadamente 440 MB de pesos; en fp16 unos 220 MB. El adaptador anade un consumo marginal no cuantificado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB o superior permite lotes grandes. Para entrenamiento, una RTX 4090 o una A100 aceleran el ajuste, aunque el modelo es pequeno.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con la libreria peft para cargar el adaptador; exportacion a ONNX para inferencia en produccion; no se recomienda llama.cpp ni Ollama porque no es un modelo generativo en formato GGUF.
- Latencia y throughput: no disponibles; al ser un encoder de 110 M de parametros, la inferencia por muestra es del orden de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_qdora_25-pct_seed_42 (este) | Base ~110 M + adaptador | No disponible | Clasificacion de sentimiento en arabe | No disponible | Repositorio publico, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | Tipicamente 512 | Encoder arabe general | No disponible en la informacion | Ampliamente usado |
| aubmindlab/bert-base-arabertv02 | ~135 M | Tipicamente 512 | Encoder arabe general | Licencia del autor (no verificada aqui) | Muy popular |
| UBC-NLP/MARBERT | ~163 M | Tipicamente 512 | Encoder arabe multigenero | Licencia del autor (no verificada aqui) | Popular en PNL arabe |

La comparativa se limita a encoders arabes de la misma familia; no se dispone de datos de rendimiento del adaptador para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Model card practicamente vacia: todos los campos de detalles, datos de entrenamiento y evaluacion estan sin rellenar.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor o consultar la licencia del modelo base.
- Sin resultados de evaluacion: no hay evidencia publicada de que el adaptador funcione mejor que el base en la tarea objetivo.
- Cero descargas y cero likes: no hay validacion por parte de la comunidad.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de etiquetado erroneo y sesgos heredados del corpus de entrenamiento.
- Sesgos desconocidos: el corpus LABR y los datos del base pueden introducir sesgos de dominio, dialecto o genero no documentados.
- Limitacion idiomatica: orientado al arabe; su uso en otros idiomas no esta respaldado.
- El repositorio figura con 0.0 GB, lo que sugiere que los pesos del adaptador podrian no estar subidos o ser de tamano despreciable; conviene verificar la integridad antes de usarlo.
- No apto para produccion sin una evaluacion propia y sin aclarar la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-pct_seed_42
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de referencia citado en la plantilla (impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Corpus LABR (referencia del nombre del grupo): https://www.mohamed-bin-zayed.net/labr/
