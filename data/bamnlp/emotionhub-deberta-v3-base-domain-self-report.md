# bamnlp/emotionhub-deberta-v3-base-domain-self-report

## Resumen

El modelo `emotionhub-deberta-v3-base-domain-self-report` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto EmotionHub, accesible a traves de emotionanalysis.de. Se trata de un ajuste fino de `microsoft/deberta-v3-base` especializado en el dominio del autoinforme (self-report), es decir, textos donde el autor describe sus propias emociones o experiencias emocionales, en lugar de narrar eventos de terceros.

El modelo resuelve un problema concreto: asignar una o varias emociones de un conjunto cerrado de nueve etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) a un texto en ingles, devolviendo una probabilidad independiente por emocion mediante una sigmoide sobre los logits. Frente a clasificadores de emocion de etiqueta unica, permite combinaciones plausibles como alegria y sorpresa simultaneas.

Es relevante para investigadores y desarrolladores que necesiten analisis emocional fino en textos autobiograficos, encuestas abiertas, diarios o resenas personales. Con 184 millones de parametros, un contexto de entrada de 256 tokens y pesos en float16, es ligero y desplegable en hardware modesto, aunque su alcance esta limitado al ingles y a un dominio muy especifico. La validacion reportada alcanza un macro-F1 de 0,710.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 184.429.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length usado en el ejemplo de inferencia; limite nativo del modelo base no especificado en la model card) |
| Tipos de cuantizacion | Pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con atencion desacoplada y embeddings de posicion relativos, al que se anade una cabeza de clasificacion multi-etiqueta. La salida son logits por emocion sobre los que se aplica una sigmoide, obteniendo una probabilidad independiente para cada una de las nueve etiquetas. La inferencia aplica umbrales ajustados por etiqueta definidos en `card.json`: anger 0,75, disgust 0,55, fear 0,25, joy 0,20, sadness 0,50, surprise 0,30, shame_guilt 0,90, trust 0,60 y none 0,60. Si ninguna etiqueta supera su umbral, se devuelve la mas probable.

El entrenamiento se realizo con semilla 13 sobre tres corpus en ingles en el dominio de autoinforme (writer): enISEAR (Troiano, Pado y Klinger, 2019), crowd-enVent (Troiano, Oberlander y Klinger, 2023) y x-enVENT (Troiano, Oberlander, Wegge y Klinger, 2022), todos en el formato unificado de emotionanalysis.de. No se detalla en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador, el ajuste es supervisado sobre etiquetas de emocion.

## Capacidades

- Clasificacion de texto multi-etiqueta: devuelve una probabilidad por emocion y permite predicciones multiples simultaneas.
- Conjunto cerrado de nueve etiquetas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Umbrales ajustados por etiqueta para controlar la precision y el recall de cada emocion de forma independiente.
- Especializacion en dominio de autoinforme: optimizado para textos donde el autor expresa sus propias emociones.
- Soporte de procesamiento por lotes con padding y truncado a 256 tokens.
- Integracion con la libreria transformers y compatibilidad con text-embeddings-inference y endpoints.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de encuestas abiertas: procesar respuestas de texto libre en ingles donde los participantes describen como se sienten, aplicando los umbrales por emocion para detectar senales de malestar (fear, sadness, shame_guilt) o satisfaccion (joy, trust) a escala.
- Investigacion en psicologia y ciencias sociales: etiquetar corpus autobiograficos o diarios personales con emociones multiples, aprovechando que el modelo esta entrenado especificamente sobre datos de autoinforme como enISEAR y crowd-enVent.
- Monitorizacion de resenas y feedback de usuario: clasificar comentarios donde el cliente relata su experiencia personal, distinguiendo combinaciones como disgust y anger frente a joy y trust.
- Moderacion de comunidades: detectar mensajes con carga emocional negativa (anger, disgust, fear) en foros o chats en ingles para priorizar revision humana.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales automaticas sobre grandes volumenes de texto en ingles como paso previo a anotacion manual o para aumentar datos.
- Analisis de soporte al cliente: procesar transcripciones o correos donde el usuario describe su experiencia, identificando emociones para enrutar casos sensibles a agentes especializados.
- Investigacion en NLP emocional: servir como linea base o componente de comparacion en experimentos sobre deteccion de emociones en dominio de autoinforme, dado su macro-F1 de validacion documentado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0,710 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 M de parametros); en float32, alrededor de 0,75 GB. El repo ocupa 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias y quedan sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference, endpoints compatibles de Hugging Face; tambien es viable exportar a ONNX o usar librerias de inferencia ligera, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-domain-self-report | 184 M | 256 tokens (ejemplo) | Clasificacion multi-etiqueta de 9 emociones, dominio autoinforme, ingles | CC BY 4.0 | Hugging Face |
| Modelos GoEmotions (p. ej. ajustes de RoBERTa) | ~125 M (base) | 512 tokens tipicamente | Clasificacion multi-etiqueta de 27 emociones, ingles | Variable segun ajuste | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (nativo) | Modelo base sin cabeza de clasificacion | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre textos de autoinforme; su rendimiento puede degradarse en textos donde las emociones se atribuyen a terceros o se describen eventos sin perspectiva del autor.
- Solo ingles: no soporta otros idiomas, a pesar de que algunos corpus de origen (enISEAR) tienen equivalente aleman.
- Riesgo de alucinacion de etiquetas: al ser multi-etiqueta con umbrales ajustados, puede asignar emociones poco plausibles si las probabilidades superan umbrales bajos como joy (0,20) o fear (0,25).
- Sesgos: los corpus de entrenamiento provienen de anotacion crowdsourced, lo que puede introducir sesgos culturales y de anotador; no se documenta un analisis de sesgos en la model card.
- Contexto limitado: el ejemplo de uso trunca a 256 tokens, por lo que textos largos pierden informacion; el limite nativo del modelo base no se especifica.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero la model card exige citar los papers de los corpus de entrenamiento (enISEAR, crowd-enVent, x-enVENT).
- Pesos en float16: puede requerir conversion a float32 para ciertas operaciones, como muestra el ejemplo de la model card (`.float()`).
- Sin datos de benchmarks estandar ni de latencia/throughput, lo que dificulta la comparacion objetiva con alternativas.
- Popularidad muy baja (2 descargas, 0 likes en el momento de la consulta): no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-domain-self-report
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/
- enISEAR (Troiano, Pado, Klinger, 2019, ACL): https://aclanthology.org/P19-1391/
- crowd-enVent (Troiano, Oberlander, Klinger, 2023, Computational Linguistics): https://doi.org/10.1162/coli_a_00461
- x-enVENT (Troiano, Oberlander, Wegge, Klinger, 2022, LREC): https://aclanthology.org/2022.lrec-1.146/
