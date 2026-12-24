# ehsantorabi/aitextd-models

## Resumen

AITextD es un paquete de catorce checkpoints orientados a la deteccion de texto generado por IA en persian (farsi). El repositorio, publicado por el usuario ehsantorabi, refleja uno a uno el directorio `models/` del proyecto AITextDetection, de modo que una sola descarga mediante `hf download` deja todos los artefactos de servicio en su sitio para la pila FastAPI del proyecto.

La coleccion combina cuatro familias de modelos: aprendizaje clasico sobre TF-IDF con caracteristicas estilometricas (SVM, regresion logistica, Naive Bayes, Random Forest, Gradient Boosting), redes profundas entrenadas desde cero (BiLSTM, TextCNN, Attention BiLSTM, MLP, CharCNN), transformers afinados (ParsBERT, GPT-2 en version `gpt2-fa` y Laya multimodal sobre mmBERT-base) y un cabecera de decision denominada System One. La salida final es un ensamblado ponderado que calcula en tiempo de ejecucion la pila de servicio, no un fichero de pesos.

El paquete es relevante porque cubre el idioma persian, poco atendido en las herramientas habituales de deteccion de texto IA, y ofrece una alternativa hibrida entre enfoques clasicos rapidos y modelos transformer de mayor coste. El repositorio ocupa 3,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: SVM/regresion logistica/Naive Bayes/Random Forest/Gradient Boosting sobre TF-IDF y rasgos estilometricos; BiLSTM, TextCNN, Attention BiLSTM, MLP y CharCNN; ParsBERT (BertModel con cabeza lineal sobre [CLS]); GPT-2 (GPT2ForSequenceClassification afinado completo); Laya (mmBERT-base) con cabeceras de decision tipadas |
| Parametros totales | No disponible de forma agregada; el repositorio pesa 3,3 GB e incluye catorce checkpoints, tokenizadores, vectorizador TF-IDF y un modelo de lenguaje GPT-2 en persian |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; los transformers subyacentes dependen de ParsBERT y GPT-2 en su version persistida |
| Tipos de cuantizacion | No disponible; los artefactos se distribuyen en safetensors, PyTorch (`.pt`) y joblib sin versiones cuantizadas publicadas |
| Idiomas soportados | Persina (farsi), codigo `fa` |
| Licencia | MIT (los modelos base tienen atribucion: ParsBERT de HooshvareLab, GPT-2 de HooshvareLab y Laya de convaiinnovations, este ultimo Apache-2.0) |
| Formato de pesos | Safetensors, PyTorch (`.pt`) y joblib; el modelo Laya se entrega como directorio `laya_persian` |

## Arquitectura y entrenamiento

El sistema agrupa catorce modelos registrados con pesos distintos en el ensamblado final. La familia de aprendizaje clasico se entrena sobre un vectorizador TF-IDF compartido (`tfidf_vectorizer.joblib`) enriquecido con caracteristicas estilometricas. La familia neuronal ligera emplea BiLSTM, TextCNN, MLP, CharCNN y una variante BiLSTM con pooling de atencion aditiva. La familia transformer se apoya en ParsBERT y en GPT-2 afinado completo con `GPT2ForSequenceClassification`, mas un modelo de lenguaje GPT-2 en persian usado para producir una senal de perplejidad sin entrenamiento. La pieza Laya corresponde a un mmBERT-base afinado con cabeceras tipadas de decision (choice, score y noul), ademas de una variante System One sobre ParsBERT igualmente con cabeceras tipadas.

Los pesos del ensamblado van de 0,5 a 3,0: ParsBERT y GPT-2 transformer llevan 3,0, Laya 2,0, las cinco familias clasicas 1,0 cada una, System One 0,6 y las redes ligeras (BiLSTM, TextCNN, Attention BiLSTM, MLP, CharCNN) 0,5. Los resultados medidos proceden de un split 70/20/10 sobre `processedDataset.csv`; los modelos clasicos, profundos y neuronales se reentrenaron sobre el train y se evaluaron en test, mientras que los checkpoints de LLM afinados se evaluaron sobre una submuestra de 300 documentos del mismo conjunto de test. La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de texto en persian: humano frente a generado por IA.
- Deteccion de texto generado por modelos de lenguaje, con ensamblado ponderado de catorce clasificadores.
- Analisis estilometrico mediante rasgos extraidos del texto y vectorizacion TF-IDF.
- Senales de perplejidad derivadas de un modelo de lenguaje GPT-2 en persian sin entrenamiento adicional.
- Cabeceras de decision tipadas (choice, score, noul) en las variantes System One y Laya.
- Soporte de procesamiento por lotes a traves de la pila FastAPI del proyecto.
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni habilidades de generacion abierta; es un conjunto de clasificadores supervisados.

## Casos de uso

- Moderacion de contenidos en plataformas persanohablantes: clasificar mensajes y articulos para marcar sospechas de generacion automatica antes de revision humana, apoyandose en la familia clasica para baja latencia y en ParsBERT o GPT-2 para casos ambiguos.
- Verificacion editorial y periodistica: evaluar si un texto recibido de fuentes externas presenta rasgos de generacion por IA, usando como umbral la probabilidad del ensamblado y la perplejidad del LM GPT-2 en persian.
- Filtrado de datos en corpus de entrenamiento: retirar contenido generado por IA antes de construir un corpus propio en persian, empleando el modelo de CharCNN y el vectorizador TF-IDF como primera pasada rapida.
- Evaluacion de sistemas academicos: detectar respuestas redactadas con modelos generativos en pruebas de acceso o trabajos escritos en persian, con la variante Laya (0,9993 de accuracy en test) como referencia de mayor precision.
- Integracion en APIs de clasificacion: desplegar el servidor FastAPI del proyecto (`server.py`) para servir el ensamblado como servicio interno y combinar la respuesta con los checkpoints individuales devueltos en cada peticion.
- Analisis de autoria y deteccion de contenido sintetico en foros y redes: combinar el modelo System One y los rasgos estilometricos para obtener explicabilidad sobre por que un texto se clasifica como IA.

## Benchmarks y rendimiento

Resultados del conjunto de test del split 70/20/10, segun la model card:

| Modelo | Arquitectura | Accuracy en test | F1 en test | Peso en el ensamblado |
|---|---|---|---|---|
| Laya (System One, afinado) | Laya multilingual (mmBERT-base) + cabeceras tipadas | 0,9993 | 0,9993 | 2,0 |
| ParsBERT | BertModel + cabeza lineal sobre [CLS] | 0,9983 | 0,9983 | 3,0 |
| SVM | LinearSVC | 0,9972 | 0,9971 | 1,0 |
| GPT-2 Transformer (afinado) | GPT2ForSequenceClassification | 0,9969 | 0,9969 | 3,0 |
| MLP | MLP de dos capas ocultas | 0,9969 | 0,9969 | 0,5 |
| Regresion logistica | LogisticRegression | 0,9962 | 0,9962 | 1,0 |
| CharCNN | CharCNN (TextCNN a nivel de caracter) | 0,9938 | 0,9938 | 0,5 |
| Random Forest | RandomForestClassifier | 0,9905 | 0,9905 | 1,0 |
| TextCNN | TextCNN | 0,9908 | 0,9907 | 0,5 |
| Gradient Boosting | GradientBoostingClassifier | 0,9896 | 0,9895 | 1,0 |
| System One | ParsBERT afinado + cabeceras tipadas | 0,9893 | 0,9893 | 0,6 |
| Naive Bayes | MultinomialNB | 0,9853 | 0,9852 | 1,0 |
| Attention BiLSTM | BiLSTM + pooling de atencion aditiva | 0,9834 | 0,9835 | 0,5 |
| BiLSTM | BiLSTM | 0,9791 | 0,9791 | 0,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son las unicas reportadas y proceden de un split propio del proyecto, por lo que no son comparables de forma directa con otros sistemas publicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Depende del submodelo cargado: los clasicos sobre TF-IDF (SVM, regresion logistica, Naive Bayes, Random Forest, Gradient Boosting) caben en CPU y en cualquier GPU con unos pocos cientos de MB; BiLSTM, TextCNN, MLP y CharCNN operan con un consumo moderado de GPU; ParsBERT y GPT-2 clasificador estan en el rango de modelos pequenos (<200 millones de parametros cada uno) y se ejecutan en GPUs de gama media; Laya multilingual (mmBERT-base) es el de mayor huella.
- GPU recomendadas: no disponible en la model card. La pila FastAPI del proyecto no fija un modelo de tarjeta concreto; los transformers se cargan desde PyTorch y pueden correr en GPU o CPU.
- Compatibilidad con GPU de consumo: si, siempre que se elija el submodelo adecuado; los clasicos y las redes ligeras pueden ejecutarse en CPU, y ParsBERT/GPT-2 en tarjetas de consumo con memoria suficiente para modelos de tipo BERT/GPT-2 pequenos. El repositorio completo (3,3 GB) es el principal coste de almacenamiento, no de inferencia.
- Opciones de despliegue: la pila de servicio del proyecto es FastAPI sobre PyTorch (`aitextd/` y `server.py`), con `models.json` como descriptor. Los modelos clasicos se cargan con joblib; los transformeres mediante PyTorch/Transformers. La model card no documenta soporte directo de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La eleccion de la familia clasica o de las redes ligeras seria la opcion habitual cuando se busca menor latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Criterio | AITextD (este paquete) | Detectores genericos de texto IA (p. ej. clasificadores binarios en ingles) | SOLOMON / RYS (herramientas de deteccion en persian) |
|---|---|---|---|
| Cobertura del idioma | Persina, `fa` | Principalmente ingles | Persina |
| Arquitecturas | Catorce submodelos: clasico, BiLSTM, TextCNN, MLP, CharCNN, ParsBERT, GPT-2, Laya | A menudo un unico transformer afinado | No disponible |
| Contexto | No disponible en la model card | No disponible | No disponible |
| Accuracy reportada | Hasta 0,9993 en test propio (Laya), 0,9983 con ParsBERT | No disponible | No disponible |
| Licencia | MIT | Variable (a menudo restringida) | No disponible en la informacion disponible |
| Formato de pesos | Safetensors, `.pt`, joblib | Safetensors o binarios | No disponible |
| Disponibilidad | Hugging Face + GitHub del proyecto | Repositorios de terceros | No disponible en esta ficha |

No se han identificado modelos directamente comparables en la misma categoria y el mismo idioma con cifras verificables; las columnas tercer/marca indicadas como no disponible reflejan que esta ficha no dispone de datos contrastados.

## Limitaciones y advertencias

- El rendimiento se ha medido sobre un unico conjunto de test del proyecto, con una submuestra de 300 documentos para los LLM afinados; la cifra de accuracy o F1 puede degradarse en dominios o estilos distintos a los del dataset de origen.
- Como todo detector de texto IA, puede presentar falsos positivos sobre texto humano muy regular o muy formal, y falsos negativos sobre generacion muy editada.
- No hay datos publicados sobre sesgos por genero, registro o estilo, ni sobre robustez frente a ataques adversariales (parafraseo, cambios de longitud).
- Los modelos base imponen atribuciones: ParsBERT y GPT-2 provienen de HooshvareLab y Laya de convaiinnovations (Apache-2.0); el conjunto se ofrece bajo MIT, pero el uso comercial debe respetar tambien las licencias de los modelos preentrenados.
- La distribucion exige descargar todo el repositorio (3,3 GB) aunque solo se use un submodelo; no hay versiones cuantizadas publicadas.
- Los checkpoints no se consumen con una sola llamada `pipeline(...)`: la model card indica que los emplea la pila FastAPI del proyecto y que el ensamblado se calcula en produccion.
- La model card no documenta vida util, mantenimiento ni datos posteriores de reevaluacion; el autor y el proyecto no indican un plan de actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ehsantorabi/aitextd-models
- Repositorio GitHub del proyecto: https://github.com/ehsan-torabi/AITextDetection
- Modelo base ParsBERT: https://huggingface.co/HooshvareLab/bert-fa-base-uncased
- Modelo base GPT-2 en persian: https://huggingface.co/HooshvareLab/gpt2-fa
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- DOI del proyecto: 10.57967/hf/11624
