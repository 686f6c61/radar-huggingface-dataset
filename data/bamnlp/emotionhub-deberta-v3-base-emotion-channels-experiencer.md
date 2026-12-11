# bamnlp/emotionhub-deberta-v3-base-emotion-channels-experiencer

## Resumen

EmotionHub DeBERTa-v3-base (experiencer) es un clasificador de emociones de etiqueta multiple en ingles, desarrollado por el grupo BamNLP de la Universidad de Bamberg dentro del proyecto emotionanalysis.de. Se construye sobre el modelo preentrenado microsoft/deberta-v3-base (184 millones de parametros) y se afina especificamente para detectar siete emociones (anger, disgust, fear, joy, sadness, surprise, trust) en textos narrativos de fan fiction, concretamente en el canal "experiencer", que recoge las emociones sentidas por los personajes.

El modelo resuelve un problema concreto de la literatura de procesamiento de emociones: la mayoria de clasificadores se entrenan sobre texto generico o redes sociales, mientras que este se especializa en narrativa de ficcion, donde las emociones se expresan de forma indirecta a traves de la perspectiva de los personajes. Es relevante para investigadores en analisis emocional, humanidades digitales y sistemas de recomendacion o analisis de contenido narrativo.

Tecnicamente es un transformer encoder DeBERTa-v2 afinado como clasificador multi-etiqueta con activacion sigmoide y umbrales por clase ajustados. Su contexto de entrada esta limitado a 256 tokens en el ejemplo de uso, y su rendimiento es modesto (macro-F1 de 0,374 en validacion), lo que lo situa como una herramienta de investigacion mas que como un componente de produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (base) |
| Parametros totales | 184.427.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length en el ejemplo de uso; limite nativo de DeBERTa-v3-base no confirmado en la informacion disponible) |
| Tipos de cuantizacion | pesos en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un transformer encoder con atencion desacoplada (disentangled attention) y embeddings de posicion relativos, y anade una cabeza de clasificacion de secuencias para siete etiquetas con activacion sigmoide independiente por clase. Los pesos se almacenan en float16. La prediccion multi-etiqueta permite que un mismo texto active varias emociones simultaneamente, con umbrales ajustados por clase: anger 0,15; disgust 0,20; fear 0,60; joy 0,60; sadness 0,45; surprise 0,20; trust 0,20. Si ninguna etiqueta supera su umbral, se devuelve la mas probable.

El entrenamiento se realizo con semilla 13 sobre el corpus de Kim y Klinger (2019), "An Analysis of Emotion Communication Channels in Fan-Fiction: Towards Emotional Storytelling" (Storytelling Workshop), en su variante "experiencer" del formato unificado de emotionanalysis.de. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador supervisado, lo habitual es entrenamiento supervisado con perdida de entropia cruzada binaria por etiqueta, aunque este extremo no se confirma en la informacion disponible.

## Capacidades

- Clasificacion multi-etiqueta de emociones en ingles: devuelve una probabilidad por cada una de las siete emociones (anger, disgust, fear, joy, sadness, surprise, trust).
- Deteccion de emociones en narrativa de ficcion, especialmente en el canal "experiencer" (emociones experimentadas por personajes).
- Umbrales por clase ajustados, con fallback a la emocion mas probable cuando ninguna supera su umbral.
- Entrada de texto con truncado a 256 tokens y procesamiento por lotes (padding).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de narrativa de ficcion: procesar relatos de fan fiction para extraer el perfil emocional de los personajes y estudiar como se comunican las emociones a lo largo de la historia, aprovechando su entrenamiento especifico en el canal "experiencer".
- Investigacion en humanidades digitales: analisis a escala de corpus narrativos para estudiar patrones emocionales en generos o autores, con la ventaja de disponer de umbrales calibrados por emocion.
- Sistemas de recomendacion de contenido narrativo: etiquetar relatos por tono emocional para sugerir lecturas segun el estado de animo del usuario, usando las probabilidades por emocion como vector de caracteristicas.
- Moderacion y analisis de contenido en plataformas de escritura: detectar contenido con alta carga de emociones negativas (anger, fear, sadness) para priorizar revision humana.
- Anotacion asistida en proyectos de etiquetado: preetiquetar textos con las siete emociones para acelerar la anotacion manual, revisando los casos cercanos al umbral.
- Analisis de sentimiento fino en encuestas abiertas o comentarios narrativos: sustituir clasificadores binarios positivo/negativo por un perfil de siete emociones cuando el texto tenga caracter narrativo.
- Investigacion comparativa de modelos emocionales: servir como linea base especializada en narrativa frente a clasificadores entrenados en redes sociales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,374 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en float16 (184 millones de parametros), y alrededor de 0,2-0,4 GB si se cuantiza a 8 bits; en float32 seria del orden de 0,8-1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el modelo esta marcado como compatible con endpoints), y servidores de inferencia estandar de Hugging Face. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y la arquitectura, se espera inferencia en milisegundos por lote pequeno en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-emotion-channels-experiencer | 184 M | 256 tokens (uso) | Clasificacion multi-etiqueta de 7 emociones en narrativa | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (nativo) | Modelo base de propósito general | MIT | Hugging Face |
| Clasificadores de emociones genericos (p. ej. basados en RoBERTa o BERT) | 100-350 M | 512 tokens | Clasificacion de emociones en texto generico o redes sociales | variable | Hugging Face |

La comparativa con alternativas especificas de clasificacion emocional en narrativa no esta disponible en la informacion proporcionada; los datos de rendimiento de los modelos comparables tampoco se detallan.

## Limitaciones y advertencias

- Rendimiento modesto: macro-F1 de 0,374 en validacion, lo que indica una precision limitada y un riesgo alto de falsos positivos y negativos en produccion.
- Dominio restringido: entrenado sobre fan fiction en el canal "experiencer"; su comportamiento en otros generos o en texto no narrativo no esta validado.
- Solo ingles: no soporta castellano ni otros idiomas.
- Contexto corto: el ejemplo de uso trunca a 256 tokens, por lo que textos largos pierden informacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones espurias por umbrales ajustados a un corpus concreto.
- Sesgos: no se documentan analisis de sesgos; al derivar de fan fiction, puede reflejar sesgos de genero, cultura o comunidad de esa fuente.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento (Kim y Klinger, 2019).
- Pesos en float16: conviene convertir a float32 para evaluacion, como indica el propio ejemplo de la model card.
- No apto como unico filtro en sistemas criticos: su baja F1 desaconseja usarlo sin revision humana en moderacion o decisiones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-emotion-channels-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset (formato unificado, emotion channels experiencer): https://www.emotionanalysis.de/datasets/#emotion-channels@experiencer
- Paper de Kim y Klinger (2019): https://aclanthology.org/W19-3406/
