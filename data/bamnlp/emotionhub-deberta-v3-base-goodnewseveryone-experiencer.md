# bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-experiencer

## Resumen

GoodNewsEveryone (experiencer) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg), distribuido a traves del proyecto emotionanalysis.de. Se trata de un ajuste fino del modelo encoder `microsoft/deberta-v3-base` sobre el corpus GoodNewsEveryone, un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector. La variante "experiencer" se centra en la perspectiva del experimentador de la emocion dentro de la anotacion.

El modelo resuelve una tarea de clasificacion de texto con 9 etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none) mediante activacion sigmoide, de modo que puede predecir varias emociones simultaneamente para un mismo texto. Cada etiqueta tiene un umbral de decision ajustado individualmente, lo que permite calibrar la sensibilidad por emocion en lugar de usar un corte uniforme de 0,5.

Es relevante para tareas de analisis de sentimiento fino y monitorizacion de contenido en ingles, aunque su rendimiento es modesto (macro-F1 de validacion de 0,439) y su alcance linguistico se limita al ingles. Con 184 millones de parametros y pesos en float16, es ligero y desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, con atencion disentangled y embedding de posicion relativa) |
| Parametros totales | 184.429.065 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DeBERTa-v3; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | pesos publicados en float16; cuantizacion adicional no documentada |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-etiqueta (9 etiquetas) |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un encoder transformer que introduce atencion disentangled (separa el contenido y la posicion relativa en el calculo de la atencion) y utiliza un vocabulario tipo BPE entrenado con SentencePiece. Sobre la cabeza de clasificacion se aplica una activacion sigmoide para obtener una probabilidad independiente por emocion, en lugar de una softmax que forzaria una unica clase.

El ajuste fino se realizo sobre el corpus GoodNewsEveryone en su variante "experiencer", con semilla 13, segun indica la model card. El corpus original (Bostan, Kim y Klinger, 2020) anota titulares de noticias con emociones, roles semanticos y percepcion del lector. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un encoder de clasificacion, estos ultimos no resultan habituales. Los umbrales por etiqueta (anger 0,30; disgust 0,55; fear 0,15; joy 0,25; sadness 0,85; surprise 0,20; shame_guilt 0,75; trust 0,60; none 0,50) se almacenan en `card.json` y constituyen el principal mecanismo de calibracion documentado.

## Capacidades

- Clasificacion de emociones multi-etiqueta en ingles con 9 categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Salida de una probabilidad independiente por emocion mediante sigmoide, permitiendo detectar emociones coexistentes.
- Prediccion con umbrales ajustados por etiqueta; si ninguna supera su umbral, se devuelve la emocion mas probable.
- Analisis orientado a titulares de noticias y textos cortos, dominio para el que fue entrenado.
- Integracion con la libreria `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatible con text-embeddings-inference y endpoints de Hugging Face segun las etiquetas del repositorio.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Monitorizacion de medios: clasificar titulares de noticias en ingles para detectar carga emocional (miedo, ira, tristeza) y construir paneles de tendencia editorial a lo largo del tiempo.
- Moderacion de contenido: aplicar el clasificador a comentarios o publicaciones cortas para marcar textos con alta probabilidad de ira o shame_guilt y derivarlos a revision humana.
- Analisis de sentimiento fino en redes sociales: sustituir un analisis positivo/negativo por un perfil emocional de multiples etiquetas sobre publicaciones breves en ingles.
- Investigacion en psicologia y comunicacion: anotar automaticamente corpus de titulares con emociones y roles para estudios de percepcion del lector, usando los umbrales ajustados como criterio reproducible.
- Enriquecimiento de pipelines de datos: generar etiquetas emocionales como caracteristica adicional en sistemas de recomendacion de noticias o de resumen.
- Clasificacion por lotes en CPU o GPU modesta: al tener 184 millones de parametros y pesos en float16, puede procesar grandes volumenes de textos cortos en infraestructura sencilla mediante `transformers` o text-embeddings-inference.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (multi-etiqueta) | 0,439 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 millones de parametros), mas memoria para activaciones segun el tamano de lote y la longitud de secuencia.
- Cabe en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU para lotes moderados.
- GPU recomendadas para alto throughput: A100, H100, L4 o T4 para despliegues por lotes; para uso individual basta una GPU de gama media.
- Opciones de despliegue: `transformers` en PyTorch, text-embeddings-inference y endpoints compatibles de Hugging Face. El uso con llama.cpp u Ollama no esta documentado para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-experiencer | 184 M | 512 | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base encoder, sin cabeza de emociones | MIT | Hugging Face |
| Modelos GoEmotions (p. ej. RoBERTa-base ajustado) | ~125 M | 512 | Clasificacion multi-etiqueta de emociones (en) | variable segun autor | Hugging Face |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es la cabeza de clasificacion y los umbrales ajustados; frente a clasificadores basados en RoBERTa, el tamaño es similar aunque la arquitectura y el corpus de entrenamiento difieren.

## Limitaciones y advertencias

- Rendimiento limitado: macro-F1 de validacion de 0,439, lo que indica una precision moderada y posibles confusiones entre emociones proximas.
- Solo ingles: no soporta otros idiomas y su uso en textos en castellano no esta validado.
- Dominio restringido: entrenado sobre titulares de noticias; el rendimiento puede degradarse en textos largos, conversacionales o de otros generos.
- Riesgo de falsos positivos y negativos por el uso de umbrales ajustados; conviene revisar la calibracion en el dominio de destino antes de produccion.
- Sesgos potenciales derivados del corpus de noticias y de la anotacion subjetiva de emociones; no se documentan analisis de sesgo en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los articulos de los corpus de entrenamiento segun indica la model card.
- No es un modelo generativo: no debe emplearse para tareas de generacion, razonamiento o agentes.
- El repositorio tiene muy pocas descargas y likes, por lo que la validacion externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset GoodNewsEveryone (formato unificado): https://www.emotionanalysis.de/datasets/#goodnewseveryone@experiencer
- Paper GoodNewsEveryone (LREC 2020): https://aclanthology.org/2020.lrec-1.194/
