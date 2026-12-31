# Beagledata/Elips-Emo

## Resumen

Elips-Emo es un modelo de reconocimiento de expresiones faciales obtenido mediante ajuste fino de Qwen3-VL-8B sobre una tarea de clasificación de etiqueta única con ocho clases de emocion: Anger, Contempt, Disgust, Fear, Happiness, Neutral, Sadness y Surprise. Lo desarrolla el usuario Beagledata y se publica en Hugging Face como un modelo de vision-lenguaje especializado en emociones faciales.

El modelo recibe una imagen de un rostro como entrada y predice una de las ocho etiquetas. Existe tambien una variante de menor tamano, Elips-Emo-4B, ajustada a partir de Qwen3-VL-4B. La propuesta resulta relevante porque demuestra como un modelo generalista de vision-lenguaje puede especializarse en una tarea acotada de analisis afectivo y competir en metrica macro-F1 con modelos generales de mayor tamano, segun los datos publicados por el autor.

La informacion disponible es limitada: el repositorio aparece con 0.0 GB de tamano, sin licencia declarada, sin idiomas indicados y sin pipeline asignado, por lo que muchos detalles de despliegue y entrenamiento no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 8B en Elips-Emo (variante principal); 4B en Elips-Emo-4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

Elips-Emo parte de Qwen3-VL-8B y se ajusta para una tarea de clasificacion de ocho clases sobre imagenes faciales. La variante Elips-Emo-4B parte de Qwen3-VL-4B. El flujo descrito por el autor consiste en tomar imagenes faciales etiquetadas, ajustar cada modelo base para la clasificacion de ocho clases y evaluar comparando las predicciones del modelo ajustado y de su base correspondiente frente a las etiquetas de referencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros concretos; indica explicitamente que los hiperparametros y configuraciones de entrenamiento deben seguir el setup experimental real. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los resultados presentados se describen como obtenidos con datos simulados y reconstruidos, lo que conviene tener en cuenta al interpretar las cifras.

## Capacidades

- Clasificacion de expresiones faciales en ocho clases: Anger, Contempt, Disgust, Fear, Happiness, Neutral, Sadness y Surprise.
- Entrada multimodal: imagen facial como entrada y etiqueta de emocion como salida.
- Clasificacion de etiqueta unica: cada imagen recibe exactamente una etiqueta predicha.
- Capacidad de vision-lenguaje heredada de Qwen3-VL, aunque la model card no documenta usos fuera de la tarea de emociones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Analisis de experiencia de cliente en comercio electronico: procesar imagenes enviadas por usuarios en encuestas o resenas para estimar la emocion dominante y agregar los resultados por producto o campana.
- Investigacion en psicologia y ciencias del comportamiento: etiquetar automaticamente conjuntos de imagenes faciales de estudios para reducir el trabajo manual de codificacion, validando antes los resultados frente a anotadores humanos.
- Moderacion de contenido en plataformas sociales: detectar expresiones asociadas a emociones negativas en imagenes publicadas para priorizar revisiones humanas en casos de riesgo.
- Analisis de audiencia en eventos y retransmisiones: clasificar capturas de video de asistentes para obtener distribuciones de emociones a lo largo de una sesion.
- Sistemas de interaccion humano-computador: usar la emocion detectada como senal auxiliar para adaptar respuestas de un asistente o ajustar la interfaz en tiempo real.
- Evaluacion de materiales audiovisuales: analizar caras de actores o participantes en pruebas de usuario para medir reacciones emocionales ante anuncios o prototipos.
- Automatizacion de etiquetado en pipelines de datos: preanotar grandes volumenes de imagenes faciales para entrenar modelos propios, con revision humana posterior.

## Benchmarks y rendimiento

El autor publica metricas de precision, recall y F1 sobre un conjunto de test equilibrado de 800 imagenes (100 por clase) extraido de `test.zip`. Los valores mostrados corresponden a datos simulados y reconstruidos segun la propia model card.

### F1 por clase

| Emotion | GPT6.2 | DeepSeek-V4.1-Flash | Qwen4 35B A3B | Qwen3-VL-8B | Elips-Emo | Qwen3-VL-4B | Elips-Emo-4B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Anger | 0.5641 | 0.3757 | 0.2892 | 0.2038 | 0.4638 | 0.1604 | 0.2949 |
| Contempt | 0.5266 | 0.3544 | 0.2692 | 0.1692 | 0.4697 | 0.1429 | 0.3893 |
| Disgust | 0.4503 | 0.2989 | 0.2410 | 0.2166 | 0.3656 | 0.1975 | 0.3246 |
| Fear | 0.4762 | 0.3731 | 0.2000 | 0.0748 | 0.5595 | 0.0556 | 0.4767 |
| Happiness | 1.0000 | 0.9901 | 0.9259 | 0.8688 | 0.9849 | 0.6756 | 0.7059 |
| Neutral | 0.6203 | 0.5595 | 0.4785 | 0.4242 | 0.7018 | 0.3342 | 0.4918 |
| Sadness | 0.5063 | 0.4959 | 0.4700 | 0.4478 | 0.5938 | 0.2687 | 0.3797 |
| Surprise | 0.8519 | 0.6834 | 0.7363 | 0.6047 | 0.8426 | 0.2178 | 0.3750 |
| Macro Average | 0.6244 | 0.5164 | 0.4513 | 0.3762 | 0.6227 | 0.2566 | 0.4297 |

### Precision macro promedio

| Modelo | Precision macro |
| --- | ---: |
| GPT6.2 | 0.6619 |
| Elips-Emo | 0.6643 |
| DeepSeek-V4.1-Flash | 0.5520 |
| Qwen4 35B A3B | 0.5093 |
| Elips-Emo-4B | 0.4946 |
| Qwen3-VL-8B | 0.4424 |
| Qwen3-VL-4B | 0.2901 |

### Recall macro promedio

| Modelo | Recall macro |
| --- | ---: |
| GPT6.2 | 0.6406 |
| Elips-Emo | 0.6349 |
| DeepSeek-V4.1-Flash | 0.5401 |
| Qwen4 35B A3B | 0.4901 |
| Elips-Emo-4B | 0.4439 |
| Qwen3-VL-8B | 0.4407 |
| Qwen3-VL-4B | 0.2963 |

Elips-Emo obtiene el mejor macro-F1 entre los modelos comparados (0.6227), ligeramente por delante de GPT6.2 (0.6244 en precision y 0.6406 en recall, con macro-F1 de 0.6244). Frente a su modelo base Qwen3-VL-8B, la mejora en macro-F1 es de 0.3762 a 0.6227. En la variante de 4B, Elips-Emo-4B pasa de 0.2566 a 0.4297 de macro-F1 respecto a Qwen3-VL-4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 8B en precision BF16 se suelen necesitar del orden de 16-20 GB, y para la variante de 4B del orden de 8-10 GB, pero el autor no publica requisitos.
- GPU recomendadas: no disponible. Por tamano, un modelo de 8B encaja en GPUs de 24 GB o superiores en BF16, y en GPUs de 16 GB con cuantizacion; la variante de 4B puede caber en GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en consumer GPU: probablemente si con cuantizacion, pero no hay datos confirmados por el autor.
- Opciones de despliegue: no disponible. Al estar basado en Qwen3-VL, cabria esperar compatibilidad con frameworks de inferencia multimodal habituales, pero el repositorio no documenta pesos ni formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (datos del autor) | Licencia | Disponibilidad |
| --- | --- | --- | ---: | --- | --- |
| Elips-Emo | 8B | no disponible | 0.6227 | no disponible | Hugging Face (repo Beagledata/Elips-Emo) |
| Elips-Emo-4B | 4B | no disponible | 0.4297 | no disponible | Variante citada en la model card |
| Qwen3-VL-8B | 8B | no disponible | 0.3762 | no disponible | Modelo base |
| Qwen3-VL-4B | 4B | no disponible | 0.2566 | no disponible | Modelo base |
| GPT6.2 | no disponible | no disponible | 0.6244 | no disponible | Modelo general citado por el autor |
| DeepSeek-V4.1-Flash | no disponible | no disponible | 0.5164 | no disponible | Modelo general citado por el autor |
| Qwen4 35B A3B | 35B (A3B) | no disponible | 0.4513 | no disponible | Modelo general citado por el autor |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre licencias, contexto ni disponibilidad de los modelos de referencia.

## Limitaciones y advertencias

- Los resultados publicados se describen como obtenidos con datos simulados y reconstruidos, por lo que no deben tomarse como una evaluacion independiente ni definitiva.
- El conjunto de evaluacion es pequeno (800 imagenes, 100 por clase) y procede de un unico `test.zip`; la generalizacion a otros dominios, culturas o condiciones de iluminacion no esta verificada.
- El rendimiento por clase es desigual: clases como Contempt o Disgust obtienen F1 notablemente mas bajos que Happiness o Surprise.
- El modelo realiza clasificacion de etiqueta unica, lo que impide representar emociones mixtas o ambiguas frecuentes en rostros reales.
- No hay informacion sobre sesgos demograficos, etnicos, de genero o de edad en el reconocimiento de expresiones.
- Riesgo de alucinacion y de falsos positivos en imagenes fuera de dominio no cuantificado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- El repositorio figura con 0.0 GB de tamano, por lo que no esta claro que los pesos esten efectivamente publicados en el momento de redactar esta ficha.
- No se documentan idiomas soportados ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Beagledata/Elips-Emo
- Model card y datos de evaluacion: incluidos en la pagina de Hugging Face del modelo
- Conjunto de test citado en la model card: `test.zip` (referenciado en el repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
