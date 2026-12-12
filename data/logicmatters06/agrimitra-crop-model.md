# logicmatters06/agrimitra-crop-model

## Resumen

AgriMitra Crop Recommendation Model es un clasificador tabular basado en `RandomForestClassifier` de scikit-learn, desarrollado por el usuario logicmatters06 en el contexto del proyecto AgriMitra. Su funcion es recomendar uno de 51 cultivos a partir de siete variables agronomicas de entrada: nitrogeno (N), fosforo (P), potasio (K), temperatura, humedad, pH y precipitacion. No es un modelo de lenguaje ni una red neuronal: es un ensamblado de arboles de decision serializado con joblib, orientado a un pipeline de clasificacion tabular.

El modelo resuelve un problema acotado y bien definido dentro de la agricultura de precision: dada una caracterizacion edafoclimatica, estimar que cultivo encaja mejor. Su relevancia practica radica en la simplicidad de despliegue (un unico artefacto `.pkl` de aproximadamente 0,1 GB de repositorio) y en que expone probabilidades por clase, lo que permite ordenar recomendaciones y advertir cuando la cobertura es baja. AgriMitra solo muestra en su interfaz los 22 cultivos que tienen guia completa de 15 secciones en su base de conocimiento, aunque el clasificador predice sobre las 51 clases entrenadas.

El conjunto de datos de entrenamiento fusiona 6.596 filas: las primeras 22 clases (100 filas cada una) coinciden con el conocido dataset publico de recomendacion de cultivos de Kaggle, y las 29 clases restantes son registros adicionales de cultivos indios recopilados para el proyecto. La evaluacion declarada sobre un holdout estratificado 80/20 reporta una exactitud de 0,99697, si bien se trata de metricas no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn), ensamblado de arboles de decision |
| Parametros totales | no disponible (no aplica; modelo de arboles, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular fija de 7 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | no disponible (el modelo no procesa texto; las etiquetas de clase son nombres de cultivo) |
| Licencia | MIT (artefacto y codigo de entrenamiento) |
| Formato de pesos | joblib (`.pkl`); artefactos auxiliares `metrics.json` y `confusion-matrix.png` |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn, es decir, un ensamblado de arboles de decision entrenados sobre caracteristicas tabulares continuas. La entrada es un vector fijo de siete dimensiones (`N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall`) y la salida es una distribucion de probabilidad sobre 51 clases de cultivo. No hay componentes de atención, embeddings ni mecanismos de razonamiento multi-paso; la innovacion tecnica es minima por diseno, lo que facilita la interpretabilidad y la reproducibilidad.

El entrenamiento se realizo sobre un dataset fusionado de 6.596 filas (`crop-ml/merged_crop_dataset.csv`), con un split estratificado 80/20 y `random_state=42`. Las primeras 22 clases (100 filas cada una) provienen del dataset publico de Kaggle de recomendacion de cultivos; las 29 clases restantes son registros adicionales de cultivos indios. No se documenta el numero de arboles, la profundidad maxima ni otros hiperparametros del bosque. El artefacto se entreno y guardo con scikit-learn 1.9.1, version fijada en `requirements.txt`, para evitar `InconsistentVersionWarning` al cargar. No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion tabular multiclase: predice una de 51 etiquetas de cultivo a partir de siete variables edafoclimaticas.
- Salida de probabilidades por clase mediante `predict_proba`, lo que permite ordenar recomendaciones y calcular un valor de cobertura.
- Exposicion de la cobertura: el modelo distingue entre las 51 clases entrenadas y las 22 con guia completa en la base de conocimiento de AgriMitra; la interfaz muestra una advertencia ambar cuando la cobertura cae por debajo del 50 %.
- Integracion con pipeline Python: carga directa con `joblib.load` y prediccion sobre `pandas.DataFrame`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues en el sentido de procesamiento de lenguaje natural; las etiquetas de clase son nombres de cultivo.
- No produce dosis de pesticidas ni fertilizantes de forma intencionada.

## Casos de uso

- Recomendacion de cultivo en aplicaciones agricolas: dada una lectura de suelo y clima, el modelo devuelve las cinco clases mas probables ordenadas por probabilidad, lo que permite al agricultor comparar alternativas con un grado de confianza explicito.
- Sistemas de asesoramiento agronomico digital: integrado en una API o backend Python, el clasificador puede servir recomendaciones en tiempo real a partir de datos de sensores de suelo y estaciones meteorologicas.
- Filtrado previo en asistentes conversacionales: el modelo actua como componente determinista que aporta una recomendacion base antes de que un LLM redacte la explicacion, reduciendo el riesgo de alucinacion en la parte cuantitativa.
- Herramientas de planificacion de siembra: combinado con datos historicos de precipitacion y temperatura, el modelo puede sugerir cultivos viables por region y temporada, aunque no modela la estacion de forma explicita.
- Educacion y divulgacion agronomica: la salida de probabilidades y la matriz de confusion permiten ilustrar como varian las recomendaciones segun el pH, la humedad o el contenido de nutrientes.
- Monitorizacion de cobertura del catalogo: el valor de `coverage` permite detectar entradas que caen en clases raras o mal representadas y derivarlas a revision humana o a un asesor local.
- Prototipado rapido en entornos con recursos limitados: al ser un artefacto joblib de ~0,1 GB, se puede desplegar en CPU sin GPU, en contenedores ligeros o incluso en dispositivos edge.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, sobre el holdout estratificado 80/20 (`random_state=42`) del dataset fusionado de 51 clases. No verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| Muestras de test | 1.320 |
| Aciertos | 1.316 |
| Accuracy | 0,99697 |
| Precision macro | 0,99635 |
| Recall macro | 0,99608 |
| F1 macro | 0,99607 |
| F1 ponderado | 0,99696 |

Confusiones principales: `jute → rice` (2 casos), `blackgram → maize` (1 caso), `mothbeans → pigeonpeas` (1 caso).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en GPU consumer: no aplica, pero el artefacto (~0,1 GB de repositorio) cabe holgadamente en cualquier equipo convencional.
- Memoria RAM estimada: no disponible de forma explicita; un bosque aleatorio de este tamano suele operar en el orden de decenas a pocos cientos de MB, pero el autor no publica la cifra.
- Opciones de despliegue: carga directa con `joblib` en Python, servicio REST con FastAPI o Flask, o integracion en un backend existente. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un bosque aleatorio sobre siete caracteristicas, la inferencia por muestra es de orden sub-milisegundo a pocos milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, el dataset de origen (Kaggle Crop Recommendation) se ha usado ampliamente con clasificadores como SVM, KNN, arboles de decision y bosques aleatorios, pero no se aportan resultados de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgriMitra Crop Recommendation RandomForest | no aplica (arboles) | no aplica (7 features) | Accuracy 0,99697 (holdout propio, no verificado) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrena con rangos agronomicos tabulares, no con analisis de suelo locales reales; la recomendacion puede no reflejar la realidad de una parcela concreta.
- No tiene en cuenta la estacion, el metodo de riego, el precio de mercado ni la variedad del cultivo.
- Las clases raras tienen muy pocas muestras; la exactitud agregada del holdout esta dominada por las clases mayoritarias, por lo que el rendimiento en clases con pocos ejemplos puede ser mucho peor que el 0,99697 global.
- Las recomendaciones son sugerencias y no sustituyen el asesoramiento de un extensionista agricola local.
- El modelo no genera dosis de pesticidas ni fertilizantes de forma intencionada.
- Riesgo de sobreajuste y de fuga de datos no descartado: las metricas son declaradas por el autor y no han sido verificadas de forma independiente; ademas, el dataset fusiona fuentes con posibles solapamientos.
- La licencia MIT cubre el artefacto y el codigo de entrenamiento, pero los PDF de origen y el corpus derivado siguen sujetos a los derechos de sus autores originales; hay que verificar las licencias de los datasets originales antes de redistribuir el CSV de entrenamiento.
- Dependencia de version: el artefacto se entreno con scikit-learn 1.9.1; cargarlo con otra version puede producir avisos de inconsistencia o comportamientos inesperados.
- La cobertura efectiva en la interfaz de AgriMitra es de 22 cultivos, no de 51; el resto de etiquetas existen en el clasificador pero no tienen guia asociada.
- No procesa lenguaje natural ni datos no tabulares; no debe presentarse como un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logicmatters06/agrimitra-crop-model
- Dataset en Hugging Face: https://huggingface.co/datasets/logicmatters06/agrimitra-dataset
- Documentacion de scikit-learn (RandomForestClassifier): https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
- Documentacion de joblib: https://joblib.readthedocs.io/
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
