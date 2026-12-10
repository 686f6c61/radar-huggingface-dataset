# bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-reader

## Resumen

GoodNewsEveryone (reader) es un clasificador multi-etiqueta de emociones en ingles desarrollado por BamNLP, el grupo de investigacion en procesamiento del lenguaje natural de la Universidad de Bamberg, y publicado en el marco del proyecto EmotionHub de emotionanalysis.de. El modelo parte de microsoft/deberta-v3-base y se ha ajustado fino sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector. Su funcion es asignar, a un texto corto, una probabilidad independiente por cada una de ocho emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust) mas una clase none, de modo que un mismo titular puede activar varias emociones a la vez.

El modelo es pequeno y ligero: 184.429.065 parametros en formato float16, con un repositorio de aproximadamente 0,7 GB, lo que lo hace apto para inferencia en CPU o en GPU de consumo. No es un modelo generativo ni conversacional: es un encoder DeBERTa-v2 especializado en clasificacion de secuencias, disenado para integrarse como componente de analisis en pipelines de monitorizacion de medios, investigacion en psicologia computacional o analisis de opinion.

Su relevancia actual radica en su caracter abierto (licencia CC BY 4.0), su integracion con la infraestructura de Hugging Face (compatible con text-embeddings-inference y endpoints) y su enfoque multi-etiqueta con umbrales calibrados por clase, una practica poco frecuente en clasificadores de emociones publicados. Conviene senalar que el macro-F1 de validacion reportado es de 0,249, un valor bajo que refleja la dificultad intrinseca de la tarea y que debe tenerse en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (base_model: microsoft/deberta-v3-base) |
| Parametros totales | 184.429.065 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de uso trunca a max_length=256 |
| Tipos de cuantizacion | pesos en float16; no se documentan otras cuantizaciones (posible conversion a int8/GGUF no verificada) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-etiqueta (text-classification) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales ajustados | anger 0.25, disgust 0.15, fear 0.15, joy 0.15, sadness 0.30, surprise 0.10, shame_guilt 0.50, trust 0.50, none 0.55 |
| Macro-F1 de validacion | 0.249 |
| Semilla de entrenamiento | 13 |
| Tamano del repositorio | 0,7 GB |
| Descargas | 13 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de microsoft/deberta-v3-base, un encoder transformer de la familia DeBERTa-v2 que incorpora attention disentangled (separacion de los vectores de contenido y de posicion en el calculo de la atencion) y un mecanismo de posiciones relativas mejorado. Sobre esa base se anade una cabeza de clasificacion con una salida por etiqueta y activacion sigmoide, lo que configura un problema multi-etiqueta en lugar de una softmax mutuamente excluyente: cada emocion recibe una probabilidad independiente y el modelo puede predecir varias a la vez.

El entrenamiento se realizo sobre el corpus GoodNewsEveryone en su variante reader (percepcion del lector), con semilla 13. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un encoder de clasificacion). La innovacion tecnica destacable es el uso de umbrales por clase ajustados y almacenados en card.json, que permiten calibrar la decision de cada emocion de forma separada en lugar de aplicar un corte uniforme de 0,5; el ejemplo de la model card indica que, si ninguna etiqueta supera su umbral, se devuelve la mas probable. Los pesos se distribuyen en float16.

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos cortos en ingles, con una probabilidad independiente por etiqueta.
- Deteccion simultanea de varias emociones en un mismo texto (por ejemplo, joy y trust, o anger y disgust).
- Clase none para textos sin carga emocional relevante, con umbral propio de 0,55.
- Salida calibrada mediante umbrales especificos por emocion, consultables en card.json.
- Integracion con la libreria transformers mediante AutoModelForSequenceClassification y AutoTokenizer.
- Compatibilidad con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de medios y titulares: el modelo esta entrenado especificamente sobre titulares de noticias (GoodNewsEveryone), por lo que encaja en el analisis de la carga emocional de portadas y feeds informativos, etiquetando cada titular con las emociones activadas.
- Analisis de opinion y reputacion de marca: procesar resenas o menciones en redes sociales para detectar no solo polaridad positiva o negativa, sino emociones concretas como anger, disgust o trust, lo que permite segmentar la respuesta de comunicacion.
- Investigacion en psicologia computacional: usar el modelo como anotador automatico de corpus en estudios sobre percepcion emocional del lector, dado que la variante reader del corpus original fue anotada precisamente desde esa perspectiva.
- Moderacion de contenido asistida: identificar textos con alta probabilidad de anger o disgust como senal de alarma para revision humana, sin sustituir al moderador.
- Enriquecimiento de datasets para entrenamiento: etiquetar grandes volumenes de texto en ingles con emociones para construir conjuntos de datos posteriores, aprovechando el bajo coste de inferencia de un encoder de 184 millones de parametros.
- Analisis de atencion al cliente: clasificar tickets o mensajes de soporte por emocion para priorizar casos con sadness o anger y derivarlos a agentes especializados.
- Investigacion academica reproducible: al ser un modelo abierto con licencia CC BY 4.0 y umbrales publicados, permite replicar experimentos y comparar resultados con otros clasificadores de emociones.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 (validacion) | 0.249 | Unico dato publicado en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador y no de un modelo generativo. Tampoco se ofrecen comparaciones con otros clasificadores de emociones en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB solo para pesos; con activaciones y batch pequeno, alrededor de 1-2 GB.
- En CPU es viable para inferencia en lote: 184 millones de parametros permiten procesar cientos de textos por minuto en un servidor moderno.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para alto throughput, A10G, L4 o A100 con batches grandes.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (soportado segun los tags), endpoints de Hugging Face, y potencialmente ONNX Runtime u otras herramientas de optimizacion (no documentadas oficialmente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por texto en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-reader | 184,4 M | no disponible (ejemplo a 256 tokens) | Clasificacion multi-etiqueta de emociones (9 etiquetas) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M (aprox.) | 512 tokens | Modelo base encoder, sin cabeza de clasificacion | MIT | Hugging Face |
| Clasificadores GoEmotions (p. ej. variantes RoBERTa) | variable, tipicamente 125-355 M | 512 tokens | Clasificacion multi-etiqueta de emociones (27 etiquetas en GoEmotions) | variable segun autor | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento entre estos modelos; la comparativa se limita a parametros, contexto, licencia y disponibilidad. El modelo aqui descrito se distingue por su esquema de nueve etiquetas con umbrales calibrados y por estar entrenado sobre el corpus GoodNewsEveryone, mientras que las alternativas basadas en GoEmotions cubren un espacio emocional mas amplio pero con otro esquema de anotacion.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,249: el rendimiento es bajo y el modelo puede fallar con frecuencia en la deteccion correcta de emociones; no debe usarse como unica fuente de decision en aplicaciones sensibles.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre titulares de noticias en ingles, puede heredar sesgos del corpus y del dominio periodistico.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente con textos fuera del dominio de titulares.
- Limitacion de idioma: solo ingles; su uso con textos en castellano u otros idiomas no esta validado.
- Limitacion de contexto: el ejemplo de uso trunca a 256 tokens; textos largos pueden perder informacion relevante.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; ademas, la model card solicita citar los papers de los corpus de entrenamiento.
- Caveat para produccion: los umbrales por clase estan ajustados sobre el conjunto de validacion y pueden no transferirse bien a otros dominios; conviene recalibrarlos con datos propios.
- El modelo tiene muy pocas descargas (13) y ningun like, lo que sugiere escasa validacion por parte de la comunidad; no hay evidencia externa de robustez.
- No es un modelo generativo: no puede mantener conversaciones, razonar en varios pasos ni ejecutar herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets del proyecto (GoodNewsEveryone reader en formato unificado): https://www.emotionanalysis.de/datasets/#goodnewseveryone@reader
- Paper del corpus GoodNewsEveryone (Bostan, Kim, Klinger, 2020, LREC): https://aclanthology.org/2020.lrec-1.194/
