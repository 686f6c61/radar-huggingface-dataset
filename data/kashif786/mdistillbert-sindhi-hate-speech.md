# Kashif786/Mdistillbert-Sindhi-Hate-Speech

## Resumen

Mdistillbert-Sindhi-Hate-Speech es un encoder de 6 capas derivado de DistilBERT, adaptado al sindhi en escritura perso-arabe mediante extension de vocabulario y preentrenamiento continuado (CPT), y afinado despues para deteccion de discurso de odio y resolucion de la entidad objetivo. Lo desarrolla el autor independiente Kashif786 y se distribuye bajo licencia Apache 2.0. El problema que aborda es la escasez de herramientas de moderacion de contenido especificas para sindhi, un idioma de bajos recursos con morfologia aglutinante y una ortografia que penaliza los tokenizadores multilingues genericos.

El modelo se entrena sobre SiHSOLD-5K, un corpus balanceado de 5.000 muestras de redes sociales y comentarios en sindhi perso-arabe (3.500 de entrenamiento, 750 de validacion y 750 de prueba). Su innovacion principal es una arquitectura jerarquica de dos cabezas sobre un encoder compartido: una cabeza binaria de deteccion (normal frente a toxico) y una segunda cabeza de seis clases que solo se activa cuando la primera predice toxicidad, resolviendo la entidad objetivo del ataque.

Con 147,8 millones de parametros y un vocabulario extendido de 136.521 tokens WordPiece (16.974 anadidos especificos del sindhi, con 0 % de tokens desconocidos), el modelo logra una F1 macro de deteccion del 95,47 % y una F1 macro de objetivo del 87,81 %, con una fertilidad de 1,2504 tokens por palabra. Es relevante ahora porque demuestra que un encoder ligero de 6 capas, con un vocabulario bien adaptado, puede acercarse a XLM-RoBERTa Base (12 capas) en esta tarea con una fraccion del coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT de 6 capas (768 ocultas, 12 cabezas de atencion) con dos cabezas de clasificacion en cascada |
| Parametros totales | 147.776.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en fp32/fp16; no se publican GGUF ni ONNX) |
| Idiomas soportados | sindhi (sd) en escritura perso-arabe, ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + modeling_sihsold.py para carga de cabezas personalizadas |
| Vocabulario | 136.521 tokens WordPiece (16.974 tokens perso-arabes anadidos, 0 % UNK) |
| Tamano del repositorio | 0,6 GB |
| Modelo base | Kashif786/distillmbert-sindhi-extended-Reduced-learning-rate |
| Tarea 1 (det_head) | Clasificacion binaria: 0 = normal, 1 = toxico/odio |
| Tarea 2 (tgt_head) | 6 clases condicionadas: INDIVIDUAL, ORGANIZATION_INSTITUTION, POLITICAL_FIGURE_PARTY, PUBLIC_CREATOR_ATHLETE, REGION_ORIGIN, UNTARGETED |
| Fertilidad (test) | 1,2504 tokens/palabra (21,56 % de palabras divididas) |

## Arquitectura y entrenamiento

El backbone es un DistilBERT de 6 capas con 768 dimensiones ocultas y 12 cabezas de atencion, inicializado desde el checkpoint Kashif786/distillmbert-sindhi-extended-Reduced-learning-rate. Ese checkpoint intermedio incorpora un vocabulario WordPiece ampliado a 136.521 tokens (16.974 anadidos para perso-arabe sindhi) y fue sometido a preentrenamiento continuado sobre texto sindhi, lo que reduce la fertilidad de 1,77 tokens por palabra (mBERT/DistilmBERT base) a 1,25 y elimina practicamente los tokens desconocidos.

Sobre ese encoder se anade una representacion enmascarada con mean-pooling y dos cabezas: det_head (2 clases) y tgt_head (6 clases). La segunda cabeza se entrena con ignore_index=-100 en las filas benignas, de modo que solo aprende de ejemplos toxicos. En inferencia hay un gating determinista: si det_head predice 0, la salida de objetivo es "NONE" sin consultar tgt_head. El afinado usa max_length=128, batch_size=16, learning rate 2e-5 con AdamW, 5 epocas, lambda_tgt=0,7 y semilla 42. No se documenta uso de RLHF ni DPO; es un ajuste supervisado clasico con perdida combinada ponderada.

## Capacidades

- Deteccion binaria de toxicidad y discurso de odio en comentarios y publicaciones en sindhi perso-arabe.
- Clasificacion jerarquica del objetivo del ataque en seis categorias (individuo, organizacion/institucion, figura politica o partido, creador publico o deportista, region u origen, y toxicidad no dirigida).
- Gating determinista que evita clasificar objetivo en contenido benigno, reduciendo falsos positivos estructurales.
- Manejo de texto corto de redes sociales con fertilidad baja (1,25 tokens por palabra) gracias al vocabulario extendido.
- Robustez relativizada frente a negativos dificiles: 1,45 % de falsos positivos en criticas duras y 0 % en respuestas benignas cortas.
- Capacidad de reconocer contra-discurso y apoyo sincero con tasas de falsos positivos del 2,86 %.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene vision, audio ni modo thinking.
- Soporte multilingue limitado a sindhi e ingles; el entrenamiento es fundamentalmente en sindhi.

## Casos de uso

- Moderacion de comentarios en plataformas de noticias y redes sociales en sindhi: el modelo clasifica cada comentario en normal o toxico y, si es toxico, indica si el ataque va dirigido a una persona, institucion, partido, creador publico, region o es no dirigido, permitiendo enrutar a revision humana o a accion automatica segun la categoria.
- Priorizacion de colas de revision humana: al separar toxicidad dirigida a figuras politicas o instituciones de la toxicidad no dirigida, los equipos de confianza y seguridad pueden ordenar la cola por riesgo reputacional o legal con un coste de inferencia bajo (encoder de 6 capas, contexto de 128 tokens).
- Filtrado previo en foros y secciones de comentarios con requisitos de latencia estrictos: al ser un DistilBERT, cabe en CPU y en GPU consumer, y su throughput permite procesar lotes grandes por segundo en comparacion con XLM-RoBERTa Base.
- Investigacion sobre discurso de odio en idiomas de bajos recursos: sirve como linea base reproducible (semilla 42, hiperparametros documentados, dataset SiHSOLD-5K publico) para comparar tecnicas de extension de vocabulario y CPT frente a modelos multilingues genericos.
- Monitorizacion de campanas de hostilidad regional o politica: la clase REGION_ORIGIN alcanza una F1 del 99,16 % y la de figura politica del 82,35 %, lo que permite agregar senales por region o partido en paneles de analisis social.
- Deteccion de acoso y bullying en comunidades educativas o juveniles en sindhi: las clases Demotivation_Bullying (recall 90,00 %) y Direct_Insult (recall 97,37 %) permiten disparar alertas tempranas sobre conversaciones de riesgo.
- Anotacion asistida de corpus: el modelo puede preetiquetar grandes volumenes de texto sindhi con deteccion y objetivo, reduciendo el coste de anotacion humana en la construccion de nuevos datasets.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba gold de SiHSOLD-5K (750 muestras), semilla 42 y resumen multi-semilla:

| Metrica | Semilla 42 | Multi-semilla |
|---|---|---|
| Exactitud de deteccion | 96,00 % | no disponible |
| F1 macro de deteccion | 96,00 % | 95,47 ± 0,57 % |
| F1 macro de objetivo (filas toxicas) | 86,10 % | 87,81 ± 1,23 % |
| Exact-match conjunto (etiqueta + objetivo) | 89,33 % | 89,69 ± 0,60 % |

Comparativa cruzada en el mismo split de prueba:

| Modelo | Det Macro-F1 | Target Macro-F1 | Joint Exact-Match | Fertilidad |
|---|---|---|---|---|
| mBERT Base (12L, 119K) | 87,15 ± 0,60 % | 70,57 ± 3,07 % | 74,89 ± 1,59 % | 1,77 |
| DistilmBERT Base (6L, 119K) | 87,20 % | 68,58 % | 72,93 % | 1,77 |
| XLM-RoBERTa Base (12L, 250K) | 96,14 ± 0,38 % | 88,37 ± 0,04 % | 90,76 ± 0,52 % | 1,49 |
| Mdistillbert-Sindhi-Hate-Speech (6L, 136K CPT) | 95,47 ± 0,57 % | 87,81 ± 1,23 % | 89,69 ± 0,60 % | 1,25 |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech (12L, 136K CPT) | 95,42 ± 0,27 % | 90,06 ± 0,26 % | 90,71 ± 0,23 % | 1,25 |

Rendimiento por categoria de objetivo (semilla 42, 375 filas toxicas):

| Categoria | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| INDIVIDUAL | 77,92 % | 76,92 % | 77,42 % | 78 |
| ORGANIZATION_INSTITUTION | 87,10 % | 90,00 % | 88,52 % | 60 |
| POLITICAL_FIGURE_PARTY | 83,05 % | 81,67 % | 82,35 % | 60 |
| PUBLIC_CREATOR_ATHLETE | 75,71 % | 88,33 % | 81,54 % | 60 |
| REGION_ORIGIN | 100,00 % | 98,33 % | 99,16 % | 60 |
| UNTARGETED | 95,83 % | 80,70 % | 87,62 % | 57 |

Diagnosticos por subtipo (semilla 42): falsos positivos del 3,57 % en benigno general, 2,86 % en contra-discurso, 2,86 % en apoyo, 1,45 % en critica dura y 0 % en respuestas benignas cortas; recall del 100 % en burla regional, 98,25 % en toxicidad no dirigida, 97,37 % en insulto directo, 94,34 % en hostilidad institucional, 93,44 % en hostilidad politica, 90,91 % en abuso directo y 75,00 % en sarcasmo implicito.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 600 MB de pesos, aproximadamente 1,2-1,5 GB con activaciones y tokenizador en lotes pequenos.
- VRAM estimada en fp16: en torno a 300 MB de pesos, aproximadamente 0,8-1,0 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. En A100/H100 el cuello de botella es el ancho de banda, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Despliegue en CPU: viable con PyTorch en CPU u ONNX Runtime; el modelo es un encoder de 6 capas y 148 M de parametros.
- Opciones de despliegue: transformers con el helper modeling_sihsold.py incluido; vLLM no aplica (no es generativo); TGI no aplica; llama.cpp y Ollama no soportan este modelo sin conversion a GGUF, que no se publica; ONNX Runtime es una alternativa razonable si se exporta manualmente.
- Latencia y throughput: no se publican mediciones oficiales. Por tamano y arquitectura, se espera un throughput muy superior al de XLM-RoBERTa Base en el mismo hardware, aunque no hay cifras verificables en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Det F1 | Target F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Mdistillbert-Sindhi-Hate-Speech | 147,8 M | 6 | 128 | 95,47 % | 87,81 % | Apache 2.0 | Hugging Face |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech | no disponible (12L, 136K) | 12 | 128 | 95,42 % | 90,06 % | no disponible | Hugging Face |
| XLM-RoBERTa Base | 278 M aprox. | 12 | 512 | 96,14 % | 88,37 % | MIT | Hugging Face |
| DistilmBERT Base | 135 M aprox. | 6 | 512 | 87,20 % | 68,58 % | Apache 2.0 | Hugging Face |

El modelo se situa en la misma banda de rendimiento que XLM-RoBERTa Base y que la variante Sindhi-mBERT de 12 capas, con la mitad de profundidad y una fertilidad inferior (1,25 frente a 1,49 y 1,77). Frente a DistilmBERT Base sin adaptacion al sindhi, la mejora es de mas de 8 puntos en deteccion y de casi 20 puntos en resolucion de objetivo.

## Limitaciones y advertencias

- Contexto maximo de 128 tokens: comentarios mas largos se truncan, lo que puede perder la entidad objetivo si aparece al final del texto.
- Dataset de solo 5.000 muestras: el rendimiento en dominios distintos (prensa formal, literatura, transcripciones orales) no esta validado.
- El sarcasmo implicito es el punto debil: recall del 75,00 % con solo 8 ejemplos de prueba, una muestra demasiado pequena para conclusiones firmes.
- La clase INDIVIDUAL tiene la F1 mas baja (77,42 %) y PUBLIC_CREATOR_ATHLETE una precision del 75,71 %, con riesgo de confusiones entre categorias de objetivo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos; los falsos positivos en texto benigno general (3,57 %) y en elogios sinceros (4,00 %) pueden penalizar a usuarios legitimos si se usa sin revision humana.
- Sesgos conocidos: no se documenta analisis de sesgo por genero, etnia o dialecto dentro del sindhi; el corpus procede de redes sociales y puede sobrerrepresentar ciertos registros.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del checkpoint base y del dataset SiHSOLD-5K por separado.
- Requiere cargar modeling_sihsold.py desde el repositorio: no funciona con AutoModelForSequenceClassification estandar, lo que complica el despliegue en plataformas que solo aceptan arquitecturas registradas.
- No es un modelo generativo: no puede explicar sus decisiones ni generar justificaciones; para auditar casos hay que recurrir a tecnicas externas de interpretabilidad.
- Idiomas limitados a sindhi e ingles; el rendimiento en otros idiomas perso-arabes (urdu, arabe) no esta medido y no deberia asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kashif786/Mdistillbert-Sindhi-Hate-Speech
- Modelo base: https://huggingface.co/Kashif786/distillmbert-sindhi-extended-Reduced-learning-rate
- Repositorio GitHub con dataset, pipeline y codigo de entrenamiento: https://github.com/kashifaliturk/SiHSOLD-3K-Sindhi-Hate-Speech
- Paper: no disponible
- Blog o demo: no disponible
