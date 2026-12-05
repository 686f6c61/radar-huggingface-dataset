# bamnlp/emotionhub-deberta-v3-base-emotales-writer

## Resumen

EmoTales (writer) es un clasificador multi-etiqueta de emociones en ingles desarrollado por BamNLP, el grupo de investigacion en procesamiento del lenguaje natural de la Universidad de Bamberg, y distribuido a traves de emotionanalysis.de. El modelo parte de `microsoft/deberta-v3-base` y se ha ajustado fino sobre el corpus EmoTales, un conjunto de cuentos populares anotados emocionalmente por Francisco, Hervas, Peinado y Gervas (2012). Su funcion es asignar a un texto una o varias de siete categorias (anger, disgust, fear, joy, sadness, surprise y none) mediante una cabeza de clasificacion con activacion sigmoide, en lugar de una softmax excluyente.

El interes tecnico del modelo reside en su esquema de decision por umbrales calibrados por clase (por ejemplo, anger 0.10 frente a joy 0.60), recuperables desde el fichero `card.json` del repositorio. Este diseno permite ajustar el compromiso entre precision y exhaustividad por emocion, algo relevante en dominios donde las clases estan fuertemente desbalanceadas. Con 184 millones de parametros y pesos en float16, es un modelo compacto y desplegable en hardware modesto.

La relevancia practica es acotada pero clara: se trata de un clasificador de dominio especifico (narrativa y cuentos populares) con un macro-F1 de validacion de 0.401, orientado a tareas de analisis emocional en textos narrativos en ingles. No es un modelo generativo ni un asistente conversacional, sino un componente de anotacion dentro de pipelines de analisis de sentimiento y emociones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 184.427.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | Pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, none |
| Umbrales por clase | anger 0.10, disgust 0.50, fear 0.45, joy 0.60, sadness 0.50, surprise 0.35, none 0.20 |
| Macro-F1 de validacion | 0.401 |
| Tamano del repositorio | 0.4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `microsoft/deberta-v3-base`, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, sobre el que se anade una cabeza de clasificacion lineal con siete salidas. La funcion de activacion aplicada a los logits es una sigmoide independiente por clase, lo que convierte el problema en clasificacion multi-etiqueta: un mismo texto puede activar varias emociones simultaneamente. La inferencia aplica los umbrales sintonizados por clase almacenados en `card.json`; si ninguna probabilidad alcanza su umbral, se devuelve la clase mas probable.

El entrenamiento se realizo con semilla 13 sobre el corpus EmoTales (writer), descrito en Francisco et al. (2012), una coleccion de cuentos populares con anotaciones emocionales. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se documenta ninguna innovacion arquitectonica adicional mas alla del esquema de umbrales calibrados por clase, que constituye la aportacion practica principal del ajuste.

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos en ingles con siete categorias: anger, disgust, fear, joy, sadness, surprise y none.
- Asignacion de probabilidades independientes por emocion mediante sigmoide, permitiendo deteccion simultanea de emociones coexistentes.
- Decision por umbrales calibrados por clase, ajustables segun el compromiso precision/exhaustividad deseado.
- Fallback a la clase mas probable cuando ninguna supera su umbral, garantizando siempre una etiqueta de salida.
- Procesamiento por lotes con truncado configurable (el ejemplo oficial usa `max_length=256`).
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Analisis emocional de narrativa y literatura: el modelo esta entrenado sobre cuentos populares, por lo que es adecuado para anotar corpus narrativos y estudiar la evolucion emocional de personajes a lo largo de un relato.
- Anotacion asistida de datasets: puede pre-etiquetar grandes volumenes de texto en ingles para su posterior revision humana, reduciendo el coste de construccion de corpus emocionales.
- Moderacion de contenido con matiz emocional: la deteccion de anger o disgust con umbrales bajos (0.10 y 0.50) permite marcar mensajes potencialmente hostiles para revision, aunque su dominio de entrenamiento limita la fiabilidad fuera de narrativa.
- Investigacion en psicologia y humanidades digitales: cuantificacion de la distribucion emocional en colecciones de textos, con la ventaja de que el esquema multi-etiqueta captura emociones mixtas.
- Enriquecimiento de metadatos editoriales: clasificacion de relatos y ficciones por tono emocional para sistemas de recomendacion o catalogacion.
- Componente en pipelines de analisis de sentimiento mas amplios: como senal auxiliar junto a clasificadores de polaridad, aprovechando su bajo coste computacional (184 M de parametros) para procesar lotes grandes en CPU o GPU modesta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0.401 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB en float16 para los pesos; con activaciones y lotes pequenos, menos de 1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es tan pequeno que la GPU no es imprescindible.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes con latencias aceptables.
- Opciones de despliegue: transformers (referencia oficial), text-embeddings-inference y endpoints compatibles segun los tags; tambien es viable exportarlo a ONNX para inferencia optimizada.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-emotales-writer | 184 M | no disponible | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (variantes del mismo hub) | ~184 M | no disponible | Clasificacion de emociones (en) | no disponible | Hugging Face |
| microsoft/deberta-v3-base (modelo base) | ~184 M | 512 tokens (tipico en DeBERTa-v3) | Encoder generico, requiere ajuste | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre cuentos populares (EmoTales), por lo que su rendimiento puede degradarse en generos como texto tecnico, conversacional o redes sociales.
- Macro-F1 de validacion de 0.401, moderado; no debe usarse como unico criterio en decisiones sensibles sin supervision humana.
- Solo ingles: no soporta otros idiomas.
- Riesgo de falsos positivos y negativos derivado de los umbrales calibrados; el umbral bajo de anger (0.10) puede disparar detecciones en textos no hostiles.
- Riesgo de sesgo heredado del corpus de cuentos populares, que puede reflejar estereotipos culturales o de genero presentes en la narrativa tradicional.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas, la model card solicita citar los papers de los corpus de entrenamiento.
- No es un modelo generativo: no debe emplearse para tareas de generacion, razonamiento o dialogo.
- La longitud maxima de contexto no esta documentada; el ejemplo oficial trunca a 256 tokens, por lo que textos mas largos pierden informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-emotales-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Sitio del proyecto: https://www.emotionanalysis.de/
- Paper del corpus EmoTales: Francisco, V., Hervas, R., Peinado, F., Gervas, P. (2012). EmoTales: Creating a Corpus of Folk Tales with Emotional Annotations. Language Resources and Evaluation 46(3).
