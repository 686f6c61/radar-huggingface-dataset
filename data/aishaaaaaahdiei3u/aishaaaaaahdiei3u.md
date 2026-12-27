# Aishaaaaaahdiei3u/Aishaaaaaahdiei3u

## Resumen

El repositorio `Aishaaaaaahdiei3u/Aishaaaaaahdiei3u` no contiene un modelo de lenguaje en el sentido habitual, sino una model card de tipo portafolio publicada por una autora que se identifica como Aisha Mohammed. El espacio recopila y enlaza siete experimentos de clasificacion de sentimiento y resenas de restaurantes en arabe, desarrollados con tecnicas que van desde TF-IDF con un perceptron multicapa hasta una CNN, una LSTM, una GRU con atencion, un transformer y AraBERTv02.

El propio repositorio principal tiene un tamano de 0,0 GB, cero descargas y cero likes, y no declara pipeline, licencia ni idiomas. Las metricas que aparecen en la model card corresponden a los modelos enlazados (no al repositorio contenedor): las cuatro variantes nuevas (CNN, GRU-ATTENTION, LSTM y TRANSFORMER) se evaluan sobre el mismo conjunto de test de 4.931 ejemplos y alcanzan precisiones entre el 90,49 % y el 90,81 %, mientras que los tres experimentos previos se evaluan sobre conjuntos distintos y bajan hasta el 61,80 % (AraBERTv02) y el 66,44 % (LinearSVC).

Es relevante como ejemplo de documentacion reproducible de experimentos de NLP en arabe para un caso de uso concreto (resenas de restaurantes yemenies), con herramientas de despliegue en navegador (ONNX Runtime Web y Transformers.js) y un proyecto en desarrollo con el equipo ChickenBroster para pedidos y recogida en restaurantes de Yemen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio portafolio; enlaza modelos basados en TF-IDF + MLP, CNN, LSTM, GRU con atencion, transformer y AraBERTv02 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en la ficha del repositorio; los experimentos enlazados trabajan con arabe |
| Licencia | no disponible |
| Formato de pesos | no disponible en el repositorio principal; las herramientas citadas para los modelos enlazados incluyen Keras, JAX, scikit-learn, ONNX Runtime Web y Transformers.js |

## Arquitectura y entrenamiento

El repositorio raiz no define una arquitectura unica: es un indice documental. Los modelos a los que apunta cubren un abanico de enfoques clasicos de clasificacion de texto: TF-IDF combinado con un MLP (proyecto Thawq original, atribuido a Lilian segun ChickenBroster), un LinearSVC entrenado sobre un corpus de 100.000 resenas arabes, AraBERTv02 como modelo preentrenado ajustado, y cuatro variantes de redes neuronales entrenadas con Keras y JAX (CNN, LSTM, GRU con atencion y transformer) sobre el dataset `thawq-reviews`.

Las cuatro variantes nuevas comparten particion de test (4.931 ejemplos) y fueron entrenadas con asistencia de ChatGPT en programacion, entrenamiento, evaluacion y documentacion, segun la propia model card. El proyecto explora de forma explicita como los modelos interpretan resenas de restaurantes y como la clasificacion cambia ante la negacion y las diferencias dialectales del arabe. No se detallan volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO; no hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de sentimiento en resenas de restaurantes en arabe (positivo/negativo o categorias derivadas del dataset `thawq-reviews`).
- Clasificacion de resenas generales en arabe con LinearSVC sobre el corpus Arabic 100K.
- Analisis de sensibilidad a la negacion y a variantes dialectales del arabe, segun el objetivo declarado por la autora.
- Ejecucion en navegador mediante ONNX Runtime Web y Transformers.js, orientada a demos interactivas en Hugging Face Spaces.
- Integracion con un caso de negocio en desarrollo (pedidos y recogida en restaurantes de Yemen con ChickenBroster).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; el objeto de los modelos enlazados es puramente clasificatorio.

## Casos de uso

- Clasificacion automatica de resenas de restaurantes en arabe: las variantes CNN (90,81 %) y GRU-ATTENTION (90,75 %) sobre `thawq-reviews` sirven para etiquetar sentimiento de resenas nuevas en un panel de gestion de restaurantes, con un tamano de test de 4.931 ejemplos que da una referencia de fiabilidad.
- Monitorizacion de satisfaccion del cliente en plataformas de delivery: un pipeline puede enviar resenas a una de las variantes de Keras via API o via Transformers.js en el navegador y agregar metricas por local, con la limitacion de que la precision reportada es sobre un dataset especifico en arabe.
- Demo interactiva para validacion con usuarios: los enlaces a Spaces (thawq, thawq-cnn-demo, thawq-gru-attention-demo, thawq-lstm-demo, thawq-transformer-demo) permiten probar el clasificador sin infraestructura, usando ONNX Runtime Web.
- Investigacion sobre negacion y dialectos: el proyecto compara modelos clasicos (TF-IDF + MLP, LinearSVC) frente a modelos neuronales y a un preentrenado (AraBERTv02) para analizar como cambia la etiqueta ante frases negadas o variantes dialectales.
- Sistema de pedidos por adelantado en Yemen (en desarrollo con ChickenBroster): el clasificador puede alimentar la deteccion de opiniones o quejas en el flujo de pedido y recogida; todavia no esta en produccion segun la model card.
- Base para portafolio academico y评测 reproducible: el repositorio documenta el dataset, el modelo y el espacio de demo de cada experimento, util para estudiantes que quieran replicar una comparativa de clasificadores en arabe con particiones controladas.
- Clasificacion de resenas generales (no solo restaurantes): el LinearSVC entrenado sobre Arabic 100K (66,44 % sobre 14.997 ejemplos) puede usarse como baseline rapido para filtrar contenido en arabe antes de pasar a un modelo mas costoso.

## Benchmarks y rendimiento

| Proyecto | Modelo | Precision | Tamano de test | Dataset |
|---|---|---|---|---|
| Original Thawq | TF-IDF + MLP | 89,70 % | 7.049 | thawq-reviews |
| Sentimiento en arabe | AraBERTv02 | 61,80 % | 898 | arabic-sentiment-reviews |
| Resenas generales | LinearSVC | 66,44 % | 14.997 | Arabic 100K |
| Satisfaccion de cliente | CNN | 90,81 % | 4.931 | thawq-reviews |
| Satisfaccion de cliente | GRU-ATTENTION | 90,75 % | 4.931 | thawq-reviews |
| Satisfaccion de cliente | TRANSFORMER | 90,73 % | 4.931 | thawq-reviews |
| Satisfaccion de cliente | LSTM | 90,49 % | 4.931 | thawq-reviews |

Nota: los tres primeros resultados provienen de tests distintos, por lo que no son directamente comparables entre si; las cuatro variantes nuevas comparten la misma particion de 4.931 ejemplos.

## Requisitos de hardware

- VRAM estimada: no disponible. No se publican tamanos de los modelos enlazados, y el repositorio principal ocupa 0,0 GB.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; por el tipo de modelos clasicos de texto (TF-IDF + MLP, LinearSVC, CNN/LSTM/GRU/transformer pequenos) es esperable que funcionen en CPU y en GPU basicas, pero no se aportan datos confirmados.
- Opciones de despliegue: Keras, JAX y scikit-learn para entrenamiento; ONNX Runtime Web y Transformers.js para inferencia en navegador; despliegues accesibles a traves de Hugging Face Spaces.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Precision reportada | Tamano de test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TF-IDF + MLP (thawq-model) | Clasico | 89,70 % | 7.049 | no disponible | Hugging Face |
| AraBERTv02 (arabic-sentiment-bert) | Preentrenado ajustado | 61,80 % | 898 | no disponible | Hugging Face |
| LinearSVC (arabic-sentiment-professional-v2) | Clasico | 66,44 % | 14.997 | no disponible | Hugging Face |
| CNN (thawq-cnn) | Red neuronal | 90,81 % | 4.931 | no disponible | Hugging Face |
| GRU-ATTENTION (thawq-gru-attention) | Red neuronal | 90,75 % | 4.931 | no disponible | Hugging Face |
| TRANSFORMER (thawq-transformer) | Transformer | 90,73 % | 4.931 | no disponible | Hugging Face |
| LSTM (thawq-lstm) | Red neuronal | 90,49 % | 4.931 | no disponible | Hugging Face |

No hay informacion sobre parametros, contexto ni licencias para los modelos listados; para una comparativa con alternativas externas como AraBERT, CAMeLBERT o XLM-R sobre sentimiento en arabe no hay datos en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- El repositorio principal no es un modelo desplegable: es una model card portafolio con 0 descargas, 0 likes y 0,0 GB de contenido; las capacidades reales residen en los modelos enlazados.
- No se declara licencia en el repositorio ni en los modelos enlazados: no se puede confirmar el uso comercial.
- No se publican tamanos de modelo ni de contexto; los resultados de precision no son extrapolables fuera de los datasets `thawq-reviews`, `arabic-sentiment-reviews` y Arabic 100K.
- Los tres primeros resultados proceden de tests distintos, por lo que su comparacion directa no es metodologicamente valida; las cuatro variantes nuevas si comparten particion.
- AraBERTv02 reporta tan solo 61,80 % sobre 898 ejemplos, muy por debajo de los modelos clasicos y de las redes neuronales en este portafolio, lo que sugiere dependencia fuerte del conjunto de evaluacion.
- La autora declara que las cuatro variantes fueron entrenadas y evaluadas con asistencia de ChatGPT; conviene auditar los scripts antes de reutilizarlos en produccion.
- Riesgo de alucinacion no aplicable al tratarse de modelos de clasificacion, pero si riesgo de sesgo por el predominio de resenas de restaurantes en un contexto geografico y dialectal concreto (Yemen).
- No hay informacion sobre manejo de dialectos arabes mas alla del arabe estandar ni sobre cobertura de idiomas distintos del arabe.

## Enlaces

- Repositorio principal: https://huggingface.co/Aishaaaaaahdiei3u/Aishaaaaaahdiei3u
- Modelo TF-IDF + MLP (Thawq original): https://huggingface.co/Aishaaaaaahdiei3u/thawq-model
- Dataset thawq-reviews: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Space Thawq: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq
- Modelo AraBERTv02 (sentimiento en arabe): https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert
- Dataset arabic-sentiment-reviews: https://huggingface.co/datasets/Aishaaaaaahdiei3u/arabic-sentiment-reviews
- Space arabic-sentiment-gradio: https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-sentiment-gradio
- Modelo LinearSVC (Arabic 100K): https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2
- Datos del LinearSVC: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2/tree/main/data
- Modelo CNN: https://huggingface.co/Aishaaaaaahdiei3u/thawq-cnn
- Space CNN: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-cnn-demo
- Modelo GRU-ATTENTION: https://huggingface.co/Aishaaaaaahdiei3u/thawq-gru-attention
- Space GRU-ATTENTION: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-gru-attention-demo
- Modelo LSTM: https://huggingface.co/Aishaaaaaahdiei3u/thawq-lstm
- Space LSTM: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lstm-demo
- Modelo TRANSFORMER: https://huggingface.co/Aishaaaaaahdiei3u/thawq-transformer
- Space TRANSFORMER: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-transformer-demo
- Perfil ChickenBroster: https://huggingface.co/ChickenBroster
- Portfolio: https://huggingface.co/spaces/Aishaaaaaahdiei3u/portfolio
- Thawq Lab: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
