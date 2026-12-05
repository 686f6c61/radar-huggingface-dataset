# bamnlp/emotionhub-deberta-v3-base-reman-experiencer

## Resumen

REMAN (experiencer) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP, el grupo de procesamiento de lenguaje natural de la Universidad de Bamberg, y publicado bajo el paraguas del proyecto EmotionHub en emotionanalysis.de. El modelo parte de `microsoft/deberta-v3-base` y se ha ajustado fino para asignar, a cada texto, una probabilidad independiente a ocho categorias: anger, disgust, fear, joy, sadness, surprise, trust y none.

La particularidad de esta variante es el corpus de entrenamiento: REMAN (Kim y Klinger, COLING 2018), un corpus literario anotado con roles semanticos de las emociones, de modo que el modelo aprende a distinguir quien experimenta la emocion (experiencer) frente a otros participantes del evento emocional. Esto lo diferencia de clasificadores de emocion genericos entrenados sobre tuits o resenas.

Con 184,4 millones de parametros, pesos en float16 y un repositorio de 0,4 GB, es un modelo ligero y desplegable en hardware modesto. Su macro-F1 de validacion es 0,495, una cifra moderada que refleja la dificultad intrinseca de la anotacion de emociones en texto literario y la conversion a un esquema multi-etiqueta con umbrales ajustados por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2/v3 base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3 base (arquitectura deberta-v2 en la libreria transformers) con atencion disentangled y embeddings relativos de posicion, al que se anade una cabeza de clasificacion lineal sobre el token [CLS]. La salida son ocho logits, uno por emocion, sobre los que se aplica una sigmoide para obtener probabilidades independientes; no hay softmax, de modo que varias emociones pueden activarse simultaneamente.

El ajuste fino se realizo sobre el corpus REMAN (experiencer) de Kim y Klinger (2018), con semilla 13. No se documentan en la informacion disponible el numero de ejemplos, la composicion exacta del dataset ni si hubo tecnicas de regularizacion o calibracion adicionales mas alla del ajuste de umbrales por clase. Los umbrales publicados en `card.json` son: anger 0,20, disgust 0,35, fear 0,45, joy 0,25, sadness 0,10, surprise 0,25, trust 0,15 y none 0,35. Si ninguna emocion supera su umbral, se devuelve la mas probable.

## Capacidades

- Clasificacion de emociones multi-etiqueta en ingles: asigna probabilidad independiente a anger, disgust, fear, joy, sadness, surprise y trust, mas una clase none.
- Deteccion de multiples emociones simultaneas en un mismo texto, gracias al esquema sigmoide con umbrales por clase.
- Analisis de roles semanticos de la emocion derivado del corpus REMAN, orientado a identificar al experimentador de la emocion.
- Salida calibrada como probabilidades, apta para umbrales ajustables segun el caso de uso.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento emocional en resenas y encuestas: el modelo devuelve probabilidades por emocion, lo que permite agregar metricas de emocion positiva (joy, trust) y negativa (anger, disgust, fear, sadness) en paneles de cliente.
- Moderacion de contenido en comunidades: detectar textos con alta probabilidad de anger o disgust para priorizar revision humana, usando los umbrales ajustados para reducir falsos positivos.
- Analisis literario y editorial: al estar entrenado sobre un corpus literario, es adecuado para estudiar la expresion emocional en narrativa y la atribucion de emociones a personajes.
- Investigacion en psicologia y ciencias sociales: clasificacion a escala de corpus textuales para estudios sobre emociones, con la ventaja de que el modelo distingue el experimentador de la emocion.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de una incidencia para derivarla a equipos especializados o activar protocolos de escalado.
- Etiquetado asistido de datos: preanotar corpus emocionales en ingles para su posterior revision humana, acelerando la construccion de datasets propios.
- Monitorizacion de reputacion de marca: seguimiento de la evolucion de emociones asociadas a una marca en menciones publicas en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0,495 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros clasificadores de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB de pesos, mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequenos; A100 o H100 no son necesarias.
- Cabe en GPU consumer y en CPU: el modelo es de 184 millones de parametros.
- Opciones de despliegue: transformers (referencia), Text Embeddings Inference (etiqueta text-embeddings-inference), endpoints compatibles de Hugging Face; tambien es viable exportarlo a ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-reman-experiencer | 184 M | no disponible | Clasificacion multi-etiqueta de emociones (8 clases) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base sin ajuste de emociones | MIT | Hugging Face |
| Clasificadores de emocion basados en RoBERTa (p. ej. GoEmotions) | ~125 M | 512 tokens | Clasificacion multi-etiqueta de emociones (27 clases) | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,495: el rendimiento es moderado y puede no ser suficiente para produccion sin validacion adicional sobre el dominio objetivo.
- Entrenado sobre un corpus literario: el dominio de aplicacion puede diferir del texto real (redes sociales, soporte, resenas) y degradar el rendimiento.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de sesgos: el corpus literario puede sobrerrepresentar ciertos generos, autores y epocas, introduciendo sesgos en la deteccion de emociones.
- Los umbrales por clase estan ajustados para el conjunto de validacion del autor; conviene recalibrarlos para cada caso de uso.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers del corpus de entrenamiento (Kim y Klinger, 2018).
- No es un modelo generativo: no puede explicar sus predicciones ni mantener conversaciones.
- La fecha de creacion del repositorio (2026) debe verificarse antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-reman-experiencer
- Proyecto EmotionHub: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus REMAN: Kim, S. y Klinger, R. (2018). Who Feels What and Why? Annotation of a Literature Corpus with Semantic Roles of Emotions. COLING.
