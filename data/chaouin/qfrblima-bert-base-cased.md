# chaouin/qfrblima-bert-base-cased

## Resumen

QFrBLiMa — BERT-base-cased es un clasificador supervisado de variedades regionales del frances, desarrollado por el autor chaouin y obtenido mediante fine-tuning de google-bert/bert-base-cased. Su tarea es distinguir entre frances metropolitano (MFr) y frances de Quebec (QFr) a partir de texto, con fines de investigacion linguistica. Forma parte de un conjunto de cinco clasificadores evaluados sobre QFrBLiMa, un benchmark contrastivo de marcadores linguisticos regionales.

El modelo resuelve un problema acotado pero tecnicamente interesante: la identificacion de marcadores lexicos y morfosintacticos que diferencian dos variedades del frances que comparten practicamente toda su gramatica y ortografia. No es un modelo generativo ni un asistente conversacional, sino un clasificador binario de secuencias (text-classification) con dos etiquetas: clase 0 para MFr y clase 1 para QFr.

Con 108.311.810 parametros, arquitectura BERT base y una ventana de 128 tokens durante el entrenamiento, el modelo esta pensado exclusivamente para investigacion sobre reconocimiento linguistico regional. Su relevancia actual radica en que proporciona una linea base reproducible y con intervalos de confianza bootstrap para una tarea de clasificacion dialectal poco cubierta por modelos multilingues generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) para clasificacion de secuencias |
| Parametros totales | 108.311.810 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | frances (fr), con foco en frances metropolitano y frances de Quebec |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base-cased (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) con una cabeza de clasificacion de secuencias de dos clases anadida sobre el token [CLS]. Parte de los pesos preentrenados de google-bert/bert-base-cased y se ajusta de forma supervisada. El fine-tuning se realizo sobre un corpus supervisado separado de 938.484 ejemplos (751.288 de entrenamiento, 93.768 de validacion y 93.428 de test), equilibrado por variedad dentro de cada uno de seis generos y de cada particion. Se entrenaron tres epocas con tamano de lote efectivo 32, tasa de aprendizaje 2e-5, longitud maxima de secuencia 128 y semilla 42; el checkpoint de la epoca 3 se selecciono por macro-F1 de validacion.

El benchmark QFrBLiMa se uso exclusivamente para evaluacion externa, nunca para fine-tuning ni para seleccion de checkpoint, lo que evita fuga de datos en la evaluacion contrastiva. Siguiendo a Khan et al. (2026), el corpus supervisado y sus particiones no se redistribuyen publicamente. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un clasificador discriminativo. La innovacion metodologica principal es la evaluacion contrastiva por pares: se considera correcta una pareja cuando la frase QFr obtiene una puntuacion estrictamente mayor en la clase 1 que su contraparte MFr, contando los empates como incorrectos.

## Capacidades

- Clasificacion binaria de secuencias de texto en frances metropolitano (clase 0) frente a frances de Quebec (clase 1).
- Puntuacion por softmax sin calibrar: las salidas son comparables entre si pero no representan probabilidades calibradas.
- Evaluacion contrastiva por pares de frases que difieren en un marcador linguistico regional.
- Procesamiento por lotes con padding y truncation mediante el tokenizer fast de BERT.
- Integracion directa con transformers y con text-embeddings-inference (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al frances; el preentrenamiento de BERT base-cased es multilingue en origen, pero el fine-tuning esta especializado en dos variedades del frances.

## Casos de uso

- Investigacion en linguistica de corpus: medir la presencia de marcadores de frances de Quebec en un corpus escrito y comparar su distribucion entre generos o registros, usando la puntuacion de clase 1 como indicador continuo.
- Construccion de datasets dialectales: filtrar o etiquetar automaticamente frases candidatas a QFr o MFr antes de una revision manual, reduciendo el coste de anotacion en corpus grandes.
- Evaluacion de benchmarks contrastivos: servir como uno de los cinco clasificadores de referencia en la replicacion de resultados de QFrBLiMa, con intervalos de confianza bootstrap agrupados por marcador linguistico.
- Analisis de variacion en medios digitales: procesar comentarios o publicaciones de foros quebecoises y metropolitanas para estudiar prestamos lexicos y elecciones de variante en contextos informales.
- Docencia en procesamiento del lenguaje natural: ejemplo compacto y reproducible de fine-tuning de BERT para una tarea de clasificacion especializada, con particiones equilibradas y metrica macro-F1.
- Estudios de normalizacion editorial: detectar usos marcados regionalmente en textos traducidos o adaptados para decidir si conviene una localizacion hacia una u otra variedad.
- Linea base para modelos mas grandes: comparar el rendimiento de clasificadores encoder frente a modelos generativos con prompting en la misma tarea contrastiva.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Macro-F1 en test interno | 95,45 % |
| Precision por frase en QFrBLiMa | 53,78 % |
| Macro-F1 por frase en QFrBLiMa | 52,44 % |
| Precision estricta por pares en QFrBLiMa | 58,01 % |
| Intervalo de confianza al 95 % (pares) | 52,78 %–63,07 % |

La evaluacion externa cubre 1.205 pares contrastivos, 241 marcadores y cinco contextos por marcador. La clasificacion por frase usa umbral 0,5. El intervalo se calcula con 20.000 replicas bootstrap agrupadas por marcador linguistico. La brecha entre el 95,45 % interno y el 52,44 % de macro-F1 externo es el dato mas relevante: el modelo aprende bien el corpus supervisado pero generaliza de forma limitada al benchmark contrastivo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos (108 millones de parametros a 4 bytes), mas activaciones y overhead del runtime; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en fp16: aproximadamente 0,22 GB de pesos, con margen amplio en GPUs de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo y solo se justifican por volumen de lote o throughput agregado.
- Cabe en GPU consumer y tambien en CPU para lotes pequenos; el modelo de 0,4 GB de repositorio se ejecuta sin problema en portatiles.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (segun el tag endpoints_compatible), ONNX Runtime si se exporta, y servicios de inferencia gestionados compatibles con transformers.
- Latencia y throughput: no se publican cifras en la informacion disponible; por tamano y longitud de secuencia (128 tokens) se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chaouin/qfrblima-bert-base-cased | 108,3 M | 128 tokens | Clasificacion MFr/QFr | Apache 2.0 | Hugging Face |
| google-bert/bert-base-cased | 108,3 M | 512 tokens | Representaciones generales; requiere cabeza propia | Apache 2.0 | Hugging Face |
| Modelos de identificacion de idioma multilingues (p. ej. fastText lid, GlotLID) | variable, desde unos pocos MB | variable | Identificacion de idioma, no de variedad regional | variable (MIT, Apache 2.0) | Hugging Face, repositorios propios |
| Los otros cuatro clasificadores evaluados en QFrBLiMa | no disponible en la informacion proporcionada | no disponible | Clasificacion MFr/QFr | no disponible | GitHub del proyecto |

La comparacion directa con otros clasificadores de variedad regional del frances no esta disponible en la informacion proporcionada; la referencia mas cercana es la familia de detectores de idioma, que no resuelven la distincion MFr/QFr porque ambas variedades comparten codigo ISO.

## Limitaciones y advertencias

- El modelo esta destinado a investigacion sobre reconocimiento linguistico regional; no debe usarse para inferir el origen o la identidad de una persona.
- Las etiquetas del corpus de entrenamiento se basan en la fuente y son proxies imperfectos del uso linguistico real; ninguna de las dos variedades implica un uso geografico exclusivo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos: la precision por frase en el benchmark externo ronda el 53 %, apenas por encima del azar.
- La alta puntuacion interna (95,45 % macro-F1) no garantiza reconocimiento contrastivo ni generalizacion a otros dominios; la caida a 52,44 % en QFrBLiMa es una advertencia clara para produccion.
- Las puntuaciones softmax no estan calibradas; no deben interpretarse como probabilidades.
- Ventana de contexto limitada a 128 tokens, insuficiente para documentos largos sin troceado.
- El corpus supervisado no se redistribuye y su reconstruccion exacta no esta verificada, lo que dificulta la replicacion completa del entrenamiento.
- Licencia Apache 2.0, compatible con uso comercial, pero el uso previsto declarado es la investigacion; un uso comercial orientado a perfilado de usuarios seria contrario a las advertencias del autor y podria plantear problemas legales y eticos.
- Solo cubre frances metropolitano y frances de Quebec; no distingue otras variedades del frances ni funciona de forma fiable en textos multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaouin/qfrblima-bert-base-cased
- Dataset QFrBLiMa: https://huggingface.co/datasets/chaouin/qfrblima
- Repositorio GitHub del proyecto: https://github.com/chaouin/QFrBLiMa
- Resultados de clasificadores encoder: https://github.com/chaouin/QFrBLiMa/tree/main/results/encoders
- Documentacion del corpus de entrenamiento: https://github.com/chaouin/QFrBLiMa/tree/main/data/training_corpus
- Paper en arXiv: https://arxiv.org/abs/2611.41884
- Referencia Khan et al. (2026), LREC: https://aclanthology.org/2026.lrec-1.840/
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
