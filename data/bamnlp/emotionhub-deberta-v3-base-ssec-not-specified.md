# bamnlp/emotionhub-deberta-v3-base-ssec-not-specified

## Resumen

EmotionHub DeBERTa-v3-base SSEC (not-specified) es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP, el grupo de investigacion en procesamiento del lenguaje natural de la Universidad de Bamberg. Se construye mediante fine-tuning del modelo base microsoft/deberta-v3-base (184 millones de parametros) sobre el corpus SSEC en su variante "not-specified", un conjunto de datos anotado con emociones de grano fino derivado del trabajo de Schuff et al. (2017) sobre deteccion de postura y sentimiento.

El modelo resuelve una tarea de clasificacion multi-label: para cada texto de entrada devuelve una probabilidad independiente por cada una de ocho etiquetas (anger, disgust, fear, joy, sadness, surprise, trust y none), aplicando umbrales ajustados por clase para decidir que emociones se predicen. Esta formulacion permite que un mismo texto active varias emociones simultaneamente, algo habitual en discurso real (por ejemplo, sorpresa y alegria, o miedo y tristeza).

Es relevante como pieza dentro del ecosistema EmotionHub de BamNLP, que unifica multiples corpus de emociones bajo un formato comun y publica clasificadores comparables entre si. Su tamano contenido, su licencia permisiva CC BY 4.0 y su compatibilidad con la libreria transformers lo hacen desplegable en infraestructura modesta, aunque su rendimiento medido (macro-F1 de validacion de 0,584) y su alcance limitado al ingles lo sitúan como una herramienta de investigacion mas que como solucion de produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multi-label |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (contexto nativo de DeBERTa-v3-base); la model card usa truncamiento a 256 tokens en el ejemplo de uso |
| Tipos de cuantizacion | Pesos publicados en float16; admite cuantizacion estandar de transformers (int8, int4) mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un transformer encoder con atencion desenredada (disentangled attention) que separa las representaciones de contenido y de posicion, y que incorpora una capa de embeddings de tipo BERT/RoBERTa con vocabulario SentencePiece. Sobre este backbone se anade una cabeza de clasificacion con activacion sigmoide para producir una probabilidad independiente por cada una de las ocho etiquetas, en lugar de una softmax sobre clases mutuamente excluyentes.

El fine-tuning se realizo sobre el corpus SSEC en su variante "not-specified", con semilla 13, segun indica la model card. No se detalla en la informacion disponible el numero de ejemplos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion adicionales. La innovacion practica principal es el uso de umbrales ajustados por etiqueta (anger 0,75; disgust 0,15; fear 0,35; joy 0,65; sadness 0,80; surprise 0,90; trust 0,55; none 0,15), que corrigen el desequilibrio entre clases y permiten calibrar la sensibilidad del modelo por emocion. Los pesos se distribuyen en float16.

## Capacidades

- Clasificacion de emociones multietiqueta en ingles con ocho categorias: anger, disgust, fear, joy, sadness, surprise, trust y none.
- Asignacion de probabilidad independiente por emocion mediante sigmoide sobre los logits, con umbrales por clase ajustados.
- Deteccion de multiples emociones simultaneas en un mismo texto, incluyendo la etiqueta "none" para ausencia de emocion.
- Procesamiento de textos cortos y medios (hasta el limite de contexto del backbone; el ejemplo de la model card trunca a 256 tokens).
- Integracion nativa con la libreria transformers (AutoModelForSequenceClassification, AutoTokenizer).
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Analisis de sentimiento emocional en redes sociales: el modelo permite etiquetar publicaciones con varias emociones a la vez, util para monitorizar reacciones ante campanas o eventos y detectar picos de miedo, ira o sorpresa.
- Investigacion en linguistica computacional: sirve como linea base reproducible para estudios sobre anotacion de emociones de grano fino, dado que el corpus SSEC y los umbrales estan documentados y el modelo es de acceso abierto.
- Moderacion de comunidades: deteccion de textos con alta probabilidad de ira o disgusto para priorizar revision humana, usando los umbrales bajos de disgust (0,15) y fear (0,35) como senal temprana.
- Analisis de opiniones de clientes: clasificacion de resenas o tickets de soporte en ingles para enrutar segun la emocion dominante (por ejemplo, sadness o anger hacia atencion prioritaria).
- Monitorizacion de reputacion de marca: procesamiento por lotes de menciones en ingles para construir series temporales de emociones asociadas a un producto o entidad.
- Anotacion asistida de datasets: preetiquetado de grandes volumenes de texto en ingles que luego se revisan manualmente, reduciendo el coste de anotacion en proyectos de investigacion.
- Filtrado de contenido en pipelines de datos: descarte o marcado de documentos con carga emocional elevada antes de entrenar otros modelos, usando la probabilidad de "none" como criterio de neutralidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (SSEC not-specified) | 0,584 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion de 0,584 sobre el corpus de entrenamiento, sin comparacion directa con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB para los pesos, mas overhead de activaciones y tokenizador; en la practica cabe en menos de 1 GB.
- VRAM estimada en float32: aproximadamente 0,75 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; tambien es posible exportar a ONNX o cuantizar a int8/int4 con herramientas estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-ssec-not-specified | 184 M | 512 tokens | Clasificacion multi-label de emociones (8 etiquetas) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub (otras variantes del mismo autor) | ~184 M (base DeBERTa-v3) | 512 tokens | Clasificacion de emociones sobre otros corpus | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base sin fine-tuning para clasificacion | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificacion de emociones (7 clases, softmax) | MIT | Hugging Face |

La comparativa se limita a alternativas del mismo orden de magnitud; no se dispone de resultados de benchmarks comparativos publicados en la informacion proporcionada para establecer diferencias cuantitativas de rendimiento entre estos modelos. La diferencia principal frente a alternativas como emotion-english-distilroberta-base es la formulacion multi-label con umbrales ajustados por clase y la inclusion de la etiqueta "trust", frente a la clasificacion softmax de clase unica.

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validacion de 0,584 indica que la tarea es dificil y que las predicciones deben tratarse con cautela, especialmente en clases minoritarias.
- Solo ingles: no soporta otros idiomas, por lo que su uso en textos en castellano u otras lenguas producira resultados no fiables.
- Riesgo de alucinacion y falsos positivos: al ser un clasificador multi-label con umbrales bajos en algunas clases (disgust 0,15, none 0,15), puede activar emociones espurias en textos neutrales.
- Sesgos del corpus: el modelo hereda los sesgos de anotacion y dominio del corpus SSEC, que proviene de un contexto especifico (deteccion de postura y sentimiento) y puede no generalizar a otros generos textuales.
- Limitacion de contexto: el backbone tiene 512 tokens y el ejemplo oficial trunca a 256; textos largos pierden informacion.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero obliga a citar los papers de los corpus de entrenamiento (Schuff et al., 2017) y a indicar la procedencia del modelo.
- Sin garantias de produccion: la model card no documenta evaluacion en dominios externos, calibracion fuera del conjunto de validacion ni pruebas de robustez ante texto adversarial.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en un proyecto a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-ssec-not-specified
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets EmotionHub (incluye SSEC not-specified): https://www.emotionanalysis.de/datasets/#ssec@not-specified
- Paper de referencia del corpus SSEC (Schuff et al., 2017, WASSA): https://aclanthology.org/W17-5203/
