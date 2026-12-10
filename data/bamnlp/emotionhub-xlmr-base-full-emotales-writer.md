# bamnlp/emotionhub-xlmr-base-full-emotales-writer

## Resumen

EmoTales (writer) es un clasificador de emociones multi-etiqueta obtenido por ajuste fino de FacebookAI/xlm-roberta-base. Lo desarrolla BamNLP, el grupo de procesamiento de lenguaje natural de la Universidad de Bamberg, en el marco del portal emotionanalysis.de. El modelo resuelve la deteccion de emociones en textos narrativos en ingles: asigna una probabilidad independiente a cada una de las nueve etiquetas del corpus EmoTales (anger, disgust, fear, joy, sadness, surprise, none, affection y bravery) y predice aquellas que superan un umbral ajustado por etiqueta.

La relevancia del modelo es acotada y muy especifica: no es un modelo generativo ni un asistente, sino una cabeza de clasificacion de 278 millones de parametros (el encoder XLM-R base completo mas una capa lineal de clasificacion) pensada para investigacion en analisis emocional de relatos populares. Su interes practico esta en que forma parte de una familia homogenea de clasificadores EmotionHub entrenados sobre el mismo formato unificado, lo que permite comparar corpus y dominios con la misma arquitectura y el mismo esquema de inferencia.

El modelo se distribuye en float16, con licencia CC BY 4.0, y solo declara soporte para ingles. Su macro-F1 de validacion es 0.300, un valor bajo que refleja la dificultad del corpus y la granularidad de nueve etiquetas, y que debe tenerse en cuenta antes de plantear cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-R base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder XLM-RoBERTa base (12 capas, 768 dimensiones ocultas, atencion multi-cabeza) sobre el que se anade una capa lineal de clasificacion con una salida por etiqueta. La funcion de activacion en inferencia es sigmoide, no softmax: cada emocion recibe una probabilidad independiente, lo que convierte el problema en clasificacion multi-etiqueta en lugar de clasificacion exclusiva. El modelo se ha ajustado a partir de FacebookAI/xlm-roberta-base con semilla 13 sobre el corpus EmoTales (writer) de Francisco, Hervas, Peinado y Gervas (2012), un corpus de cuentos populares con anotaciones emocionales, en el formato unificado del portal emotionanalysis.de.

Las etiquetas combinan el conjunto compartido de emociones de emotionanalysis.de con las etiquetas propias del corpus que no tienen equivalente en ese conjunto. Los umbrales de decision estan ajustados por etiqueta y se publican en el fichero card.json del repositorio: anger 0.40, disgust 0.50, fear 0.30, joy 0.35, sadness 0.30, surprise 0.15, none 0.30, affection 0.30 y bravery 0.45. La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un clasificador de este tipo lo habitual es un ajuste supervisado con entropia cruzada binaria por etiqueta, pero ese detalle no se explicita.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles, con nueve categorias: anger, disgust, fear, joy, sadness, surprise, none, affection y bravery.
- Salida de una probabilidad independiente por etiqueta mediante sigmoide sobre los logits, lo que permite detectar emociones simultaneas en un mismo fragmento.
- Umbrales de decision ajustados por etiqueta, publicados en card.json y recuperables en tiempo de inferencia.
- Regla de respaldo: si ninguna etiqueta alcanza su umbral, se devuelve la mas probable.
- Procesamiento por lotes con padding y truncamiento mediante el tokenizer de XLM-R.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidad multilingue limitada: aunque el modelo base XLM-R es multilingue, el ajuste fino y la evaluacion se han realizado solo en ingles.

## Casos de uso

- Analisis de corpus narrativos: clasificar pasajes de cuentos populares o ficcion para estudiar la distribucion de emociones a lo largo de una narracion, aprovechando que el modelo esta entrenado especificamente sobre EmoTales (writer).
- Investigacion en psicologia y humanidades digitales: etiquetar automaticamente textos narrativos con emociones multiples para estudios comparativos entre corpus, ya que la familia EmotionHub comparte formato y esquema de etiquetas.
- Etiquetado asistido de datos: preanotar fragmentos con probabilidades por emocion y umbrales ajustados, para que anotadores humanos revisen y corrijan, reduciendo el coste de construir nuevos corpus emocionales.
- Deteccion de emociones simultaneas en resenas o testimonios: al ser multi-etiqueta, permite registrar combinaciones como sadness y affection en un mismo texto, algo que un clasificador softmax no captura.
- Moderacion o analisis de contenido narrativo: identificar presencia de fear, anger o disgust en relatos enviados por usuarios como senal de triaje, siempre con revision humana dado el bajo macro-F1.
- Linea base en experimentos de NLP: servir como referencia reproducible (semilla 13, pesos publicados) frente a modelos mas grandes o ajustados a otros corpus dentro del mismo benchmark EmotionHub.
- Extraccion de caracteristicas: usar las probabilidades por emocion como vector de rasgos de entrada para un clasificador posterior de genero narrativo, autor o epoca.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 de validacion | 0.300 | EmoTales (writer), semilla 13 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. El unico dato de rendimiento documentado es el macro-F1 de validacion indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 para los pesos (278 M de parametros), mas el overhead de activaciones segun el tamano de lote y la longitud de secuencia; en la practica cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo es demasiado pequeno para aprovechar GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el repo incluye el tag text-embeddings-inference y endpoints_compatible), y servidores de inferencia compatibles con la API de transformers. No se documentan pesos GGUF ni soporte especifico de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-emotales-writer | 278 M | 512 tokens | Clasificacion multi-etiqueta de 9 emociones (EmoTales writer) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue, sin cabeza de clasificacion | MIT | Hugging Face |
| Otros clasificadores EmotionHub de BamNLP | no disponible | no disponible | Clasificacion emocional sobre otros corpus del portal | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (clasificadores de emocion multi-etiqueta) no esta disponible en la informacion proporcionada; no se han facilitado resultados de benchmarks de terceros ni especificaciones de modelos competidores.

## Limitaciones y advertencias

- Rendimiento bajo: un macro-F1 de validacion de 0.300 indica que la clasificacion es poco fiable, especialmente en etiquetas minoritarias; no es adecuado como unico criterio en decisiones automatizadas.
- Dominio restringido: entrenado sobre cuentos populares (EmoTales writer); su comportamiento en otros generos (redes sociales, texto clinico, prensa) es incierto y no esta evaluado.
- Solo ingles: aunque el modelo base es multilingue, el ajuste fino y la evaluacion se limitan al ingles; el uso en castellano no esta validado.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si hay riesgo de falsos positivos y negativos por el desajuste de umbrales y la ambiguedad de las etiquetas.
- Sesgos: no se documentan analisis de sesgo; al derivar de un corpus literario concreto, puede reflejar los sesgos culturales y de genero de esos relatos.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero la model card exige citar los papers de los corpus de entrenamiento; conviene revisar tambien las condiciones del corpus EmoTales original.
- Longitud de contexto: el ejemplo de uso trunca a 256 tokens y el maximo del encoder es 512; textos mas largos requieren fragmentacion.
- Fecha de creacion futura en los metadatos del repositorio (2026), lo que puede indicar un artefacto de publicacion; conviene verificar la version de los pesos antes de usarlos.
- Sin senal de adopcion: 16 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-emotales-writer
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset EmoTales (writer) en formato unificado: https://www.emotionanalysis.de/datasets/#emotales@writer
- Paper del corpus EmoTales: Francisco, Hervas, Peinado, Gervas (2012), Language Resources and Evaluation 46(3), https://doi.org/10.1007/s10579-011-9140-5
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
