# bamnlp/emotionhub-xlmr-base-domain-self-report

## Resumen

EmotionHub XLM-R Base Domain Self-Report es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto EmotionHub, disponible en emotionanalysis.de. El modelo parte de FacebookAI/xlm-roberta-base y se ha afinado para predecir, sobre textos en ingles, la presencia simultanea de hasta nueve categorias emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.

La particularidad de esta variante es el dominio "self-report": se ha entrenado especificamente con corpus de autoinforme emocional (textos donde el autor describe sus propias emociones ante eventos), no con anotaciones de observadores externos. Esto lo hace adecuado para analisis de testimonios, encuestas abiertas o textos autobiograficos, donde la perspectiva del escritor es la que importa.

Tecnicamente es un transformer encoder de 278 millones de parametros (XLM-R base), con pesos en float16, salida multi-label mediante sigmoide y umbrales por emocion ajustados individualmente. Su licencia CC BY 4.0 permite uso comercial con atribucion, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para clasificacion de secuencias |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda max_length=256 en el ejemplo de uso; el maximo nativo de XLM-R es 512) |
| Tipos de cuantizacion | pesos publicados en float16; cuantizaciones adicionales (int8, GGUF) no disponibles en el repo |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de clasificacion sobre XLM-RoBERTa base, un transformer encoder con atencion bidireccional y 278 millones de parametros. La cabeza de clasificacion produce nueve logits, uno por emocion, sobre los que se aplica una sigmoide para obtener probabilidades independientes (multi-label), en lugar de un softmax excluyente. La prediccion final usa umbrales por etiqueta ajustados: anger 0.25, disgust 0.60, fear 0.35, joy 0.75, sadness 0.75, surprise 0.45, shame_guilt 0.40, trust 0.35 y none 0.80; si ninguna etiqueta supera su umbral, se devuelve la mas probable.

El entrenamiento se realizo con semilla 13 sobre tres corpus en ingles en formato unificado de EmotionHub, todos en la perspectiva "writer" (autoinforme): enISEAR (Troiano, Pado y Klinger, 2019), crowd-enVent (Troiano, Oberlander y Klinger, 2023) y x-enVENT (Troiano et al., 2022). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un clasificador, lo habitual seria entrenamiento supervisado con perdida de entropia cruzada binaria, pero este dato no se explicita.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles con nueve categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Prediccion de probabilidades independientes por emocion mediante sigmoide, lo que permite detectar emociones coexistentes en un mismo texto.
- Umbrales por etiqueta ajustados y almacenados en card.json, lo que facilita calibrar la sensibilidad por emocion sin reentrenar.
- Especializacion en dominio self-report: textos donde el autor expresa sus propias emociones ante eventos.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del repo, lo que permite despliegue como servicio.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un clasificador de texto.
- Capacidad multilingue limitada: aunque el modelo base XLM-R es multilingue, el fine-tune solo declara ingles.

## Casos de uso

- Analisis de encuestas abiertas: procesar respuestas de texto libre en estudios de mercado o investigacion social y obtener un vector de emociones por respuesta, aprovechando la naturaleza multi-label para capturar respuestas ambivalentes.
- Monitorizacion de testimonios y experiencias de cliente: clasificar resenas o formularios de soporte para detectar frustracion (anger, disgust) o satisfaccion (joy, trust) y enrutar casos criticos a atencion humana.
- Investigacion en psicologia y linguistica computacional: etiquetar corpus de autoinforme emocional con un modelo afinado en el mismo dominio (enISEAR, enVENT), reduciendo el coste de anotacion manual.
- Analisis de redes sociales orientado a eventos: detectar reacciones emocionales (fear, surprise, sadness) en publicaciones que describen experiencias personales ante noticias o incidentes.
- Moderacion y bienestar comunitario: identificar senales de shame_guilt o sadness en foros de apoyo para priorizar intervencion o recursos, siempre con supervision humana.
- Enriquecimiento de pipelines de datos: generar caracteristicas emocionales como entrada para modelos downstream de recomendacion, segmentacion o analisis de tendencias.
- Investigacion longitudinal: procesar diarios personales o registros de autoinforme a lo largo del tiempo y medir la evolucion de perfiles emocionales por sujeto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0.653 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, GLUE, etc.) ni comparaciones numericas con otros clasificadores de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB para pesos (278 M de parametros), mas overhead de activaciones; en la practica cabe holgadamente en 2-4 GB.
- En float32: alrededor de 1,1 GB de pesos, tambien muy contenido.
- GPU recomendadas: cualquier GPU consumer moderna sirve (RTX 3060, RTX 4060, RTX 4090); para alto throughput, A10, L4, A100 o H100.
- Cabe en GPU consumer y en CPU: la inferencia en CPU es viable para lotes pequenos, dado el tamano reducido del modelo.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference segun los tags, y endpoints compatibles; vLLM, llama.cpp u Ollama no estan orientados a clasificadores de este tipo y no se documentan para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y arquitectura, se espera un throughput alto en GPU (cientos a miles de textos por segundo en lote), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-domain-self-report | 278 M | no disponible (uso recomendado 256) | Clasificacion multi-label de 9 emociones, dominio self-report, en | CC BY 4.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion multi-clase de 7 emociones, en | MIT (segun su model card) | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Clasificacion multi-clase de 6 emociones, en | Apache 2.0 (segun su model card) | Hugging Face |

La comparativa con alternativas concretas no se ha podido verificar con datos oficiales en la informacion proporcionada; las filas de modelos alternativos reflejan caracteristicas generales conocidos de esos repositorios y deben confirmarse en sus respectivas model cards. La diferencia principal de este modelo frente a clasificadores multinomiales es su enfoque multi-label con umbrales por emocion y su especializacion en textos de autoinforme.

## Limitaciones y advertencias

- Solo soporta ingles; el multilingueismo del XLM-R base no se ha conservado en el fine-tune.
- Entrenado exclusivamente en dominio self-report (perspectiva del escritor); su rendimiento puede degradarse en textos con emociones atribuidas a terceros o en anotaciones de observador.
- Macro-F1 de validacion de 0.653, moderado; la fiabilidad por emocion puede variar y las clases menos frecuentes (por ejemplo shame_guilt) podrian tener peor rendimiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion; los umbrales estan ajustados para el dominio de entrenamiento y podrian requerir recalibracion en otros datos.
- La etiqueta "none" con umbral 0.80 implica que textos sin emocion clara pueden recibir igualmente una etiqueta si otra emocion supera su umbral; conviene revisar la salida en produccion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas, la model card pide citar los papers de los corpus de entrenamiento (enISEAR, crowd-enVent, x-enVENT).
- No es un modelo generativo ni soporta agentes, tool calling o razonamiento multi-paso; usarlo fuera de la clasificacion de emociones no es adecuado.
- El repo tiene muy pocas descargas y likes en el momento de la consulta, por lo que la validacion externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-domain-self-report
- Proyecto EmotionHub: https://www.emotionanalysis.de/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/
- enISEAR (Troiano, Pado, Klinger, 2019, ACL): https://aclanthology.org/P19-1391/
- crowd-enVent (Troiano, Oberlander, Klinger, 2023, Computational Linguistics): https://doi.org/10.1162/coli_a_00461
- x-enVENT (Troiano et al., 2022, LREC): https://aclanthology.org/2022.lrec-1.146/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
