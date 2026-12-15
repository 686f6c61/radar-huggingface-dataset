# ExclusiveMoviesOfficial/bert-base-arabic-camelbert-da

## Resumen

CAMeLBERT-DA (`bert-base-arabic-camelbert-da`) es un modelo BERT base preentrenado exclusivamente con texto en arabe dialectal (DA) por el CAMeL Lab (Nueva York University Abu Dhabi). Forma parte de la coleccion CAMeLBERT, que cubre arabe estandar moderno (MSA), arabe clasico (CA), dialectal (DA) y una mezcla de los tres, con el objetivo de ofrecer representaciones linguisticas adaptadas a cada variante del arabe.

El modelo sigue la arquitectura BERT base original (encoder transformer bidireccional de 12 capas) y se entrena con objetivos de masked language modeling y next sentence prediction. Con 5.800 millones de palabras de texto dialectal (54 GB), esta pensado para ajuste fino (fine-tuning) en tareas de procesamiento del lenguaje natural en arabe: reconocimiento de entidades nombradas, etiquetado morfosintactico, analisis de sentimiento, identificacion de dialecto y clasificacion de poesia.

Su relevancia radica en que el arabe dialectal esta infrarepresentado en los modelos multilingues genericos, y CAMeLBERT-DA proporciona una base especifica para dominios donde predominan variedades dialectales (redes sociales, conversacion informal, medios regionales). La ficha corresponde a un repositorio espejo alojado bajo el usuario `ExclusiveMoviesOfficial`, con la misma licencia Apache 2.0 que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer bidireccional, 12 capas) |
| Parametros totales | no disponible en la informacion proporcionada (arquitectura BERT base estandar) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (entrenado con secuencias de 128 y 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (variante dialectal, DA) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (compatible con TensorFlow y JAX segun tags) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BERT original de Google, un encoder transformer bidireccional entrenado con masked language modeling y next sentence prediction. Se preentreno con la implementacion original de BERT siguiendo los hiperparametros del BERT base en ingles, salvo las especificaciones propias del corpus arabe.

El entrenamiento se realizo sobre 54 GB de texto en arabe dialectal (5.800 millones de palabras), con un tokenizador WordPiece de vocabulario 30.000 entrenado sobre el corpus completo de 167 GB de CAMeLBERT. El preprocesamiento incluye eliminacion de caracteres invalidos, normalizacion de espacios, retirada de lineas sin caracteres arabes, eliminacion de diacriticos y kashida con CAMeL Tools, y segmentacion en frases. No se pasa a minusculas ni se eliminan acentos. Se entreno en una TPU v3-8 durante un millon de pasos, con batch de 1.024 en los primeros 90.000 pasos y de 256 en el resto, longitud de secuencia 128 en el 90% de los pasos y 512 en el 10%, whole word masking con factor de duplicado 10, probabilidad de mascara 0,15, optimizador Adam con learning rate 1e-4, warmup de 10.000 pasos y decaimiento lineal.

## Capacidades

- Generacion de representaciones contextuales de texto en arabe dialectal (features para tareas posteriores).
- Masked language modeling (relleno de tokens enmascarados).
- Next sentence prediction.
- Base para ajuste fino en tareas de clasificacion y etiquetado secuencial.
- Soporte multilingue limitado: solo arabe (variante dialectal).
- No dispone de tool calling, function calling ni modo de razonamiento explicito.
- No dispone de capacidades de vision, audio ni generacion autoregresiva de texto largo.

## Casos de uso

- Reconocimiento de entidades nombradas (NER) en textos dialectales: ajuste fino con un cabezal de clasificacion token a token para extraer personas, lugares y organizaciones de publicaciones en redes sociales en dialecto arabe, donde los modelos MSA rinden peor.
- Analisis de sentimiento en redes sociales: clasificacion de opiniones en dialectos arabes (egipcio, levantino, golfo) tras fine-tuning con un cabezal de secuencia, aprovechando que el modelo se entreno especificamente con 5.800 millones de palabras dialectales.
- Identificacion de dialecto arabe: clasificacion de un texto segun su variedad regional, util para enrutar contenidos o adaptar respuestas en plataformas de atencion al cliente.
- Etiquetado morfosintactico (POS tagging): extraccion de categorias gramaticales en corpus dialectales para pipelines de analisis linguistico o construccion de datasets anotados.
- Clasificacion de poesia arabe: categorizacion de genero o tematica en poemas, uno de los dominios evaluados en el paper original de CAMeLBERT.
- Extraccion de caracteristicas para sistemas de recuperacion de informacion: generacion de embeddings contextuales de frases dialectales para busqueda semantica o clustering de documentos.
- Base para modelos especificos de dominio: punto de partida para fine-tuning en tareas como moderacion de contenido o clasificacion de intenciones en asistentes conversacionales en arabe dialectal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se evaluo el modelo en cinco tareas (NER, POS tagging, analisis de sentimiento, identificacion de dialecto y clasificacion de poesia) sobre 12 datasets, pero la seccion de resultados aparece truncada en la informacion proporcionada y no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP32: aproximadamente 440 MB de pesos (BERT base, ~110 millones de parametros), mas overhead de activaciones; en la practica, menos de 2 GB para inferencia por lotes pequenos.
- VRAM estimada en FP16: aproximadamente 220 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: Hugging Face Transformers (PyTorch, TensorFlow, JAX), ONNX Runtime, TorchScript; tambien es posible exportar a formatos ligeros para inferencia en CPU.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Variante | Palabras de entrenamiento | Contexto | Licencia |
|---|---|---|---|---|
| CAMeLBERT-DA | Dialectal (DA) | 5.800 M | 512 | Apache 2.0 |
| CAMeLBERT-MSA | Arabe estandar moderno | 12.600 M | 512 | Apache 2.0 |
| CAMeLBERT-CA | Arabe clasico | 847 M | 512 | Apache 2.0 |
| CAMeLBERT-Mix | CA + DA + MSA | 17.300 M | 512 | Apache 2.0 |

Dentro de la propia familia CAMeLBERT, el modelo DA se especializa en dialecto con 54 GB de corpus, mientras que MSA y Mix cubren registros mas formales o mixtos con mayor volumen de datos. Para tareas sobre texto dialectal, CAMeLBERT-DA es la variante indicada; para texto formal o mixto, CAMeLBERT-MSA o CAMeLBERT-Mix son mas adecuados. No se dispone de datos comparativos de rendimiento frente a otros modelos arabes (como AraBERT o MARBERT) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta preentrenado solo para arabe dialectal; su rendimiento en arabe estandar moderno o clasico puede ser inferior al de las variantes especificas.
- No es un modelo generativo: no produce texto libre, solo representaciones y predicciones de tokens enmascarados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las predicciones de masked language modeling pueden ser linguisticamente incorrectas o sesgadas segun el corpus.
- El corpus de entrenamiento proviene de fuentes web y redes sociales, por lo que puede arrastrar sesgos de dominio, registro informal y contenido ruidoso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor del repositorio espejo (`ExclusiveMoviesOfficial`) no es el desarrollador original (CAMeL Lab); se recomienda verificar la procedencia antes de uso en produccion.
- La longitud de contexto maxima es de 512 tokens, insuficiente para documentos largos sin estrategias de chunking.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un espejo no oficial; para uso en produccion conviene referenciar el repositorio original de CAMeL-Lab.

## Enlaces

- Hugging Face (repositorio espejo): https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-da
- Repositorio original en Hugging Face: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da
- Paper CAMeLBERT: https://arxiv.org/abs/2103.06678
- Codigo de fine-tuning: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Implementacion original de BERT: https://github.com/google-research/bert
