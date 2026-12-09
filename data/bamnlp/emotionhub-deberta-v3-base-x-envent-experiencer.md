# bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer

## Resumen

x-enVENT (experiencer) es un clasificador de emociones multietiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg (Alemania), publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer`. El modelo se obtiene mediante ajuste fino (fine-tuning) de `microsoft/deberta-v3-base` sobre el corpus x-enVENT, un conjunto de descripciones de eventos anotadas con emociones y valoraciones (appraisals) desde la perspectiva del experimentador. Su funcion es asignar, a un texto en ingles, una probabilidad independiente a cada una de nueve categorias emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.

La relevancia del modelo reside en su enfoque multietiqueta con umbrales calibrados por clase, lo que permite detectar emociones coexistentes (por ejemplo, sorpresa y alegria simultaneas) en lugar de forzar una unica clase dominante. Con 184,4 millones de parametros y una ventana de entrada de 256 tokens, esta disenado para tareas de analisis emocional de granularidad fina en textos cortos, como resenas, mensajes o descripciones de eventos.

Se trata de un modelo de investigacion con un rendimiento moderado (macro-F1 de 0,474 en validacion) y un volumen de descargas bajo en el momento de la consulta (24 descargas, 0 likes), por lo que debe considerarse una herramienta especializada para experimentacion y no un componente listo para produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, base model `microsoft/deberta-v3-base`) con cabeza de clasificacion multietiqueta |
| Parametros totales | 184.429.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncacion indicada en el ejemplo de uso) |
| Tipos de cuantizacion | pesos en float16; no se documentan otras cuantizaciones (GGUF, int8, etc.) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 (pesos del modelo) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un transformer encoder con atencion desacoplada (disentangled attention) y embeddings de posicion relativos mejorados, al que se anade una cabeza de clasificacion lineal con activacion sigmoide para producir una probabilidad independiente por cada una de las nueve etiquetas. Los pesos se almacenan en float16 y el repositorio ocupa 1,1 GB.

El ajuste fino se realizo sobre el corpus x-enVENT (variante "experiencer"), descrito en Troiano, Oberlander, Wegge y Klinger (2022), un conjunto de descripciones de eventos con anotaciones de emociones y valoraciones especificas del experimentador, en formato unificado de emotionanalysis.de. La model card indica que el entrenamiento se ejecuto con semilla 13. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicable en un clasificador). La innovacion practica es el uso de umbrales por emocion calibrados (anger 0,25; disgust 0,50; fear 0,65; joy 0,50; sadness 0,50; surprise 0,20; shame_guilt 0,25; trust 0,50; none 0,40), almacenados en `card.json`, en lugar de un umbral global fijo.

## Capacidades

- Clasificacion de emociones multietiqueta en ingles con nueve categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Deteccion de emociones coexistentes mediante probabilidades sigmoides independientes por clase, con umbrales ajustados por emocion.
- Fallback a la emocion mas probable cuando ninguna supera su umbral, garantizando al menos una prediccion.
- Procesamiento por lotes de textos cortos (hasta 256 tokens) con tokenizer propio de DeBERTa-v3.
- Integracion con la libreria transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; es exclusivamente un clasificador de texto.

## Casos de uso

- Analisis de sentimiento emocional en resenas de producto: clasificar resenas cortas en ingles para detectar emociones como joy, anger o disgust y agregar metricas por producto; el modelo es adecuado por su naturaleza multietiqueta y su ventana de 256 tokens, suficiente para resenas tipicas.
- Moderacion de contenido en foros: identificar mensajes con carga de anger o disgust para priorizar revision humana, usando los umbrales calibrados para ajustar la sensibilidad de cada emocion segun la politica del foro.
- Investigacion en psicologia y linguistica computacional: replicar o extender los experimentos del corpus x-enVENT sobre descripciones de eventos y anotaciones de experimentador, dado que el modelo fue entrenado con esa taxonomia.
- Monitorizacion de atencion al cliente: procesar transcripciones o mensajes de soporte en ingles para detectar frustracion (anger, disgust) o satisfaccion (joy, trust) y enrutar conversaciones de forma automatica.
- Analisis de redes sociales: clasificar tuits o comentarios cortos en ingles para estudios de opinion y seguimiento de reacciones emocionales ante eventos, con procesamiento por lotes.
- Deteccion de verguenza o culpa en textos narrativos: usar la etiqueta shame_guilt para analisis de contenido en narrativa personal o testimonios, aprovechando su umbral bajo (0,25) que favorece la deteccion de esta emocion.
- Etiquetado asistido para creacion de datasets: preanotar corpus en ingles con emociones multietiqueta y revisar manualmente, reduciendo el coste de anotacion inicial.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0,474 | Validacion (x-enVENT experiencer) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos benchmarks no son aplicables a un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 M de parametros), mas overhead de activaciones y tokenizer; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequenos; para alto throughput, A10G, L4 o A100.
- Cabe en GPU consumer: si, sin problemas, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, endpoints compatibles de Hugging Face; no se documentan soportes especificos para vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por lote en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer | 184 M | 256 tokens | Clasificacion emocional multietiqueta (9 clases) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base (base) | 184 M | 512 tokens | Modelo base sin cabeza de clasificacion | MIT | Hugging Face |
| Alternativas de clasificacion emocional en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria para establecer una comparativa cuantitativa; se indica "no disponible".

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de 0,474 en validacion, lo que indica una capacidad de discriminacion limitada, especialmente en clases minoritarias.
- Solo ingles: no soporta otros idiomas; su uso en textos en castellano u otras lenguas no es fiable.
- Ventana de contexto de 256 tokens: los textos mas largos se truncan, lo que puede perder informacion emocional relevante.
- Riesgo de sesgos: al entrenarse sobre un corpus academico especifico (x-enVENT), puede reflejar los sesgos de anotacion y de dominio de dicho corpus; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y negativos en la clasificacion; los umbrales calibrados deben validarse en el dominio de destino.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es obligatorio citar los papers de los corpus de entrenamiento (Troiano et al., 2022) y respetar la atribucion.
- Caveat para produccion: el bajo numero de descargas y la ausencia de evaluacion externa sugieren que no debe desplegarse en produccion sin una validacion propia en el dominio objetivo.
- La model card indica que los pesos estan en float16; es necesario convertir a float32 (`.float()`) para obtener probabilidades estables, tal como muestra el ejemplo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper x-enVENT (Troiano et al., 2022, LREC): https://aclanthology.org/2022.lrec-1.146/
- Datasets emotionanalysis.de (x-enVENT experiencer): https://www.emotionanalysis.de/datasets/#x-envent@experiencer
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
