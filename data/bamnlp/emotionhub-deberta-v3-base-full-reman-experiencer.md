# bamnlp/emotionhub-deberta-v3-base-full-reman-experiencer

## Resumen

REMAN (experiencer) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning de microsoft/deberta-v3-base sobre el corpus REMAN, anotado con roles semanticos de emociones (quien siente que y por que) segun el trabajo de Kim y Klinger (2018). El modelo resuelve la tarea de asignar, a un texto dado, una o varias etiquetas emocionales con probabilidad independiente por etiqueta.

La relevancia practica esta en su enfoque multi-etiqueta calibrado por umbrales: en lugar de forzar una unica clase, aplica una sigmoide sobre los logits y predice cada emocion si supera un umbral ajustado por etiqueta (por ejemplo, anger 0.25, trust 0.15, disgust 0.60). Esto permite capturar emociones coexistentes, algo habitual en textos reales. El conjunto de etiquetas cubre las emociones compartidas del ecosistema emotionanalysis.de mas las etiquetas propias del corpus: anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation y other emotion.

El modelo es pequeno (184.429.834 parametros, 0,4 GB en el repositorio) y esta pensado para inferencia ligera en ingles. Su macro-F1 de validacion es 0.438, un dato que conviene tener presente: es un modelo de investigacion orientado a anotacion asistida y analisis exploratorio, no un clasificador de produccion de alta precision. Los pesos se distribuyen en float16 bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, deberta-v2 en transformers) |
| Parametros totales | 184.429.834 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-etiqueta (text-classification) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation, other emotion |
| Umbrales ajustados | anger 0.25, disgust 0.60, fear 0.50, joy 0.40, sadness 0.50, surprise 0.30, trust 0.15, none 0.15, anticipation 0.55, other emotion 0.45 |
| Macro-F1 (validacion) | 0.438 |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un encoder transformer con atencion desenredada (disentangled attention) que separa las representaciones de contenido y posicion, y con una variante mejorada de embedding posicional relativo. Sobre esa base se anade una cabeza de clasificacion de secuencia con una salida por etiqueta, tratada de forma multi-etiqueta: la funcion de perdida es de tipo sigmoide binaria por clase, de modo que cada emocion se evalua de forma independiente en lugar de competir en un softmax.

El entrenamiento se realizo sobre el corpus REMAN (Kim y Klinger, 2018), centrado en roles semanticos de emociones en textos literarios, con semilla 13. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste adicional como RLHF o DPO; esos datos figuran como no disponibles. La innovacion operativa mas destacable es el uso de umbrales por etiqueta ajustados sobre validacion, que compensan el desbalance entre emociones frecuentes e infrecuentes y permiten controlar el compromiso entre precision y cobertura por clase.

## Capacidades

- Clasificacion de texto multi-etiqueta: devuelve una probabilidad independiente por cada una de las diez etiquetas emocionales.
- Deteccion de emociones coexistentes: varias etiquetas pueden activarse simultaneamente si superan su umbral.
- Etiqueta de absteccion: la clase "none" permite marcar textos sin emocion clara.
- Etiqueta residual: "other emotion" recoge emociones del corpus sin equivalente en el conjunto compartido.
- Umbrales configurables: el archivo card.json expone etiquetas y umbrales, lo que permite recalibrar en funcion del dominio.
- Analisis a nivel de fragmento: el ejemplo de uso trunca a 256 tokens, adecuado para frases, parrafos cortos y resenas.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No tiene capacidades de vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de resenas de producto: clasificar comentarios de clientes en ingles para detectar emociones negativas (anger, disgust, sadness) y priorizar la atencion al cliente; el modelo es lo bastante pequeno para procesar lotes grandes en CPU.
- Monitorizacion de redes sociales: etiquetar publicaciones con emociones coexistentes (por ejemplo, surprise y joy) para estudios de opinion o deteccion temprana de crisis reputacionales.
- Investigacion en humanidades digitales: anotacion asistida de corpus literarios con roles emocionales, siguiendo la estirpe del corpus REMAN, con revision humana posterior dada la macro-F1 moderada.
- Moderacion de comunidades: senalar mensajes con carga de anger o disgust como candidatos a revision manual, usando los umbrales ajustados para controlar falsos positivos.
- Analisis de encuestas abiertas: procesar respuestas de texto libre en ingles y agregar el perfil emocional por segmento de usuarios.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales debiles sobre grandes volumenes de texto como paso previo a un modelo mayor o a un etiquetado humano.
- Sistemas de recomendacion sensibles al tono: ajustar la presentacion de contenidos segun la emocion detectada en la interaccion previa del usuario.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (validacion) | 0.438 | Conjunto de validacion del corpus REMAN |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la macro-F1 de validacion de 0.438, que debe interpretarse con cautela: es una tarea multi-etiqueta con clases desbalanceadas y umbrales ajustados, por lo que la comparacion directa con clasificadores de una sola etiqueta no es apropiada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en float16; en torno a 0,8-1 GB en float32. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes moderados. En GPU, cualquier tarjeta con 2 GB o mas es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, e incluso en hardware integrado para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el modelo esta marcado como compatible con endpoints), y exportacion a ONNX o cuantizacion dinamica para CPU.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo, se espera un throughput alto en GPU y aceptable en CPU para lotes de decenas de textos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-reman-experiencer | 184,4 M | no disponible | Multi-etiqueta con umbrales por clase, 10 emociones | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (variantes del proyecto) | ~184 M | no disponible | Multi-etiqueta sobre emociones compartidas | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base sin fine-tuning para clasificacion | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificacion de una etiqueta (7 emociones) | MIT | Hugging Face |

La comparativa se limita a modelos del mismo orden de magnitud o de la misma tarea; no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa con estas alternativas.

## Limitaciones y advertencias

- Rendimiento moderado: la macro-F1 de validacion de 0.438 indica que el modelo comete errores frecuentes, especialmente en clases minoritarias; no es adecuado para decisiones automatizadas sin revision humana.
- Dominio de entrenamiento acotado: el corpus REMAN es literario, por lo que el comportamiento en otros generos (redes sociales, soporte tecnico, texto juridico) puede degradarse.
- Solo ingles: no soporta castellano ni otros idiomas; usarlo con texto en espanol produce resultados no fiables.
- Riesgo de alucinacion de etiquetas: al ser multi-etiqueta con umbrales bajos en algunas clases (trust 0.15, none 0.15), puede activar emociones espurias en textos ambiguos.
- Sesgos del corpus: las anotaciones provienen de un corpus literario concreto; pueden reflejar sesgos culturales y de genero de la fuente original.
- Longitud de entrada limitada: el ejemplo de uso trunca a 256 tokens; textos mas largos pierden informacion si no se segmentan.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento (Kim y Klinger, 2018) y respetar las condiciones de la licencia.
- Pesos en float16: requiere convertir a float32 para inferencia en CPU con PyTorch, tal como muestra el ejemplo oficial.
- Modelo de investigacion: con solo 4 descargas y sin likes en el momento de la consulta, no hay evidencia de validacion independiente en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-reman-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus REMAN: Kim, Klinger (2018), "Who Feels What and Why? Annotation of a Literature Corpus with Semantic Roles of Emotions", COLING.
