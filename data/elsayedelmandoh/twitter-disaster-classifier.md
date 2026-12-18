# elsayedelmandoh/twitter-disaster-classifier

## Resumen

`elsayedelmandoh/twitter-disaster-classifier` es un clasificador binario de texto desarrollado por elsayedelmandoh que determina si un tuit en ingles informa de un desastre real o emplea vocabulario de desastre en sentido figurado. Se trata de un modelo Keras secuencial muy pequeno (806.325 parametros entrenables, unos 3,1 MB) construido con una capa de embeddings de 5.000 x 64, una LSTM de 100 unidades, dropout de 0,2 y una capa densa final con activacion sigmoide.

El modelo se entrena sobre el conjunto publico de la competicion de Kaggle *Real or Not? NLP with Disaster Tweets* (7.613 tuits etiquetados y 3.263 sin etiquetar) y resuelve un problema de clasificacion de texto corto con ambiguedad semantica: distinguir usos literales de usos figurados de terminos como "fire" o "disaster". Es relevante como ejemplo reproducible y ligero de pipeline NLP clasico (preprocesado con NLTK, stemmer de Porter, lematizacion WordNet) entrenable en CPU en aproximadamente un minuto, aunque el propio autor reconoce que no supera a una linea base clasica de TF-IDF + Naive Bayes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red secuencial Keras: Embedding (5.000 x 64) + LSTM (100 unidades) + Dropout (0,2) + Flatten + Dense (1, sigmoide) |
| Parametros totales | 806.325 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 100 tokens (longitud fija de secuencia tras padding) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.keras` (formato nativo Keras) y `model.h5` (HDF5 heredado) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente secuencial de tipo LSTM sobre embeddings entrenables. El vocabulario esta limitado a 5.000 palabras y las secuencias se truncan o rellenan a 100 tokens. El preprocesado aplica minusculas, eliminacion de URLs, tokenizacion con NLTK, descarte de tokens numericos y de menos de tres caracteres, eliminacion de stopwords inglesas excepto las negaciones (`not`, `no`, `don't`, etc.), stemming de Porter y lematizacion con WordNet. La conservacion de negaciones es una decision de diseno relevante para que "not a disaster" y "a disaster" no colapsen a la misma representacion.

El entrenamiento usa 5 epocas, batch de 32, optimizador Adam, entropia cruzada binaria, semilla 42 y sin early stopping. El conjunto etiquetado (57 % no desastre, 43 % desastre) se balancea duplicando con reemplazo la clase minoritaria, se mezcla y se divide 80/20 con estratificacion y semilla fija 7, dejando 1.737 tuits de validacion. La precision de validacion alcanza su maximo de 0,8497 en las epocas 3 y 4, mientras la perdida de validacion sube de 0,4146 a 0,5225 en la epoca 5 y la precision de entrenamiento llega a 0,9545: hay sobreajuste a partir de la tercera epoca.

## Capacidades

- Clasificacion binaria de texto corto en ingles: devuelve una probabilidad de que el tuit informe de un desastre real.
- Deteccion de lenguaje figurado frente a literal en vocabulario de desastres (con limitaciones, segun el propio autor).
- Inferencia sobre secuencias de hasta 100 tokens con vocabulario fijo de 5.000 palabras.
- Entrenamiento reproducible en CPU en aproximadamente un minuto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No es multilingue: solo se entreno y evaluo en ingles.

## Casos de uso

- Clasificacion de tuits en tiempo real para monitorizacion de emergencias: el modelo asigna una probabilidad de desastre a cada tuit y permite filtrar alertas en un flujo de datos de redes sociales, con la ventaja de que la inferencia es muy barata en CPU y no requiere GPU.
- Prototipado academico de pipelines NLP: sirve como linea base reproducible de un flujo completo (limpieza NLTK, stemming, lematizacion, tokenizacion, padding) para comparar contra modelos clasicos como TF-IDF + Naive Bayes o contra transformers.
- Filtrado previo en sistemas de alerta temprana: dado su bajo coste, puede actuar como primera etapa que descarte tuits claramente no relacionados con desastres antes de pasar los candidatos a un modelo mayor o a revision humana.
- Analisis de corpus historicos de Twitter: clasificar conjuntos de tuits ya recolectados para estudios de respuesta a desastres, etiquetando automaticamente si el contenido reporta un evento real.
- Docencia y formacion en deep learning: el modelo y su notebook de Kaggle permiten ilustrar sobreajuste, balanceo de clases, preprocesado de texto y comparacion con lineas base clasicas en un entorno sin GPU.
- Demo interactiva ligera: al ocupar unos 3,1 MB, puede empaquetarse en una aplicacion web o notebook para mostrar clasificacion de texto en tiempo real sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

Resultados sobre el 20 % reservado (1.737 tuits), segun la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8463 |
| Precision | 0,8600 |
| Recall | 0,8274 |
| F1 | 0,8434 |
| Matriz de confusion `[[tn, fp], [fn, tp]]` | `[[751, 117], [150, 719]]` |

Evolucion por epoca (accuracy de entrenamiento / validacion / perdida de validacion):

| Epoca | Train acc | Val acc | Val loss |
|---|---|---|---|
| 1 | 0,7505 | 0,8140 | 0,4391 |
| 2 | 0,8844 | 0,8394 | 0,4146 |
| 3 | 0,9233 | 0,8497 | 0,4370 |
| 4 | 0,9417 | 0,8497 | 0,4827 |
| 5 | 0,9545 | 0,8463 | 0,5225 |

El autor indica que una linea base ajustada de TF-IDF + Multinomial Naive Bayes obtiene en la misma particion un F1 de aproximadamente 0,84-0,85, por lo que el LSTM iguala pero no supera al clasico. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo pesa unos 3,1 MB y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente. El entrenamiento completo se realizo en CPU en aproximadamente un minuto.
- Cabe en cualquier GPU de consumo (incluso integradas) y en entornos sin GPU.
- Opciones de despliegue: TensorFlow/Keras (`load_model("model.keras")` o `load_model("model.h5")`), con el script `preprocess.py` y el `tokenizer.json` del repositorio. No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano y la arquitectura LSTM de 100 unidades, la inferencia por lote pequeno es del orden de milisegundos en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elsayedelmandoh/twitter-disaster-classifier` (LSTM Keras) | 806.325 | 100 tokens | ~0,843 | MIT | Hugging Face + GitHub + Kaggle |
| TF-IDF + Multinomial Naive Bayes (linea base del autor) | No disponible | No aplica | ~0,84-0,85 | No disponible | Notebook de Kaggle |
| DistilBERT / BERT fine-tuned para la misma tarea | No disponible en la informacion | 512 tokens (tipico) | No disponible | No disponible | No disponible en la informacion |

La comparativa se limita a la linea base clasica reportada por el propio autor. No se dispone de datos publicados de modelos transformer ajustados a esta tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo no se entreno ni evaluo en otros idiomas.
- Conjunto de entrenamiento pequeno (7.613 tuits) y balanceo por duplicacion de la clase desastre, lo que implica que el modelo ha visto algunos tuits varias veces.
- Debilidad conocida en lenguaje figurado: el ejemplo de la model card muestra que "The latest research on forest fires is fascinating" recibe una probabilidad de desastre de 0,922, un falso positivo.
- Sobreajuste a partir de la tercera epoca: la perdida de validacion sube hasta 0,5225 en la epoca 5 mientras la precision de entrenamiento alcanza 0,9545.
- El umbral 0,5 es el valor por defecto del entrenamiento y no un punto de operacion calibrado.
- La licencia MIT cubre el modelo, pero los datos de entrenamiento pertenecen a la competicion de Kaggle y no se redistribuyen.
- No apto para generacion de texto, razonamiento, codigo ni tareas fuera de la clasificacion binaria de tuits en ingles.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, con 117 falsos positivos y 150 falsos negativos en el conjunto de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/elsayedelmandoh/twitter-disaster-classifier
- GitHub: https://github.com/elsayedelmandoh/twitter-disaster-classifier
- Notebook de Kaggle con el entrenamiento: https://www.kaggle.com/code/elsayedelmandoh/twitter-disaster-tfidf-vs-lstm
- Portfolio del autor: https://elsayedelmandoh.github.io/
- Competicion de Kaggle: *Real or Not? NLP with Disaster Tweets* (`nlp-getting-started`)
