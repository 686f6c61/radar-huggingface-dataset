# iqraaaaaaaa/sms-spam-classifier

## Resumen

`sms-spam-classifier` es un clasificador binario de mensajes SMS desarrollado por el usuario de Hugging Face `iqraaaaaaaa`. No se trata de un modelo de lenguaje neuronal, sino de un pipeline clasico de procesamiento de lenguaje natural construido con scikit-learn: un `CountVectorizer` para la vectorizacion de texto y un clasificador `Multinomial Naive Bayes` para la deteccion de spam.

El modelo se entreno sobre el conjunto de datos `ucirvine/sms_spam`, compuesto por 5.574 mensajes SMS en ingles. Resuelve un problema acotado y bien definido: distinguir entre mensajes legitimos (ham) y spam. Su relevancia es practica para filtrado de mensajes en aplicaciones de mensajeria, y destaca por su ligereza extrema: el repositorio ocupa 0.0 GB y los artefactos se distribuyen en formato `joblib`, lo que permite su despliegue en entornos con recursos muy limitados.

Al ser un modelo estadistico clasico y no un transformer, no dispone de ventana de contexto, parametros neuronales ni capacidades generativas. Su rendimiento en el conjunto de prueba reportado por el autor es de 0,9589 de precision y 0,9032 de recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multinomial Naive Bayes con CountVectorizer (scikit-learn) |
| Parametros totales | no disponible (modelo estadistico, no neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica; procesa documentos completos) |
| Tipos de cuantizacion | no aplica (artefactos serializados con joblib) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | joblib (`vec.joblib`, `nb_model.joblib`) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline clasico de dos etapas. Primero, `CountVectorizer` transforma cada mensaje SMS en un vector de frecuencias de terminos (bolsa de palabras). Segundo, un clasificador `Multinomial Naive Bayes` aprende la probabilidad de cada termino condicionada a las clases ham y spam, y clasifica nuevos mensajes aplicando el teorema de Bayes con la hipotesis de independencia condicional entre terminos.

El entrenamiento se realizo sobre el dataset `ucirvine/sms_spam`, con 5.574 mensajes. La model card no detalla el numero de tokens, la composicion exacta del split de entrenamiento/prueba ni si hubo tecnicas de regularizacion, ajuste de hiperparametros o validacion cruzada. Tampoco se documenta ninguna innovacion tecnica adicional: es un enfoque estandar de clasificacion de texto con modelos lineales probabilisticos.

## Capacidades

- Clasificacion binaria de mensajes SMS en dos categorias: spam y ham (no spam).
- Procesamiento de texto en ingles mediante bolsa de palabras.
- Inferencia muy rapida y con huella de memoria minima, al no requerir GPU ni framework de deep learning.
- Integracion directa con el ecosistema scikit-learn y Python via `joblib`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No ofrece modo de razonamiento ni etiquetas think.
- Capacidad multilingue no disponible: solo ingles segun la model card.

## Casos de uso

- Filtrado de spam en pasarelas SMS: el modelo puede clasificar mensajes entrantes en tiempo real antes de entregarlos al usuario, con un coste computacional minimo y sin necesidad de GPU.
- Moderacion en aplicaciones de mensajeria: integrado como endpoint ligero que etiqueta mensajes sospechosos para revision humana, aprovechando su precision de 0,9589 para reducir falsos positivos.
- Clasificacion por lotes de historicos de mensajes: al ser un pipeline de scikit-learn, puede procesar grandes volumenes de SMS almacenados en bases de datos para auditorias o analisis de campanas de spam.
- Prototipado rapido de sistemas anti-spam: sirve como linea base (baseline) para comparar con modelos mas complejos antes de invertir en infraestructura de deep learning.
- Despliegue en dispositivos con recursos limitados: el tamano reducido del repositorio (0.0 GB) y la ausencia de dependencias de GPU permiten ejecutarlo en Raspberry Pi o contenedores pequenos.
- Educacion e investigacion: ejemplo reproducible de un pipeline completo de NLP clasico (vectorizacion + Naive Bayes) para cursos de machine learning.
- Enrutamiento de mensajes en sistemas de soporte: clasificar mensajes entrantes para derivar los sospechosos a un flujo de cuarentena y los legitimos a atencion al cliente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision | 0,9589 |
| Recall | 0,9032 |

Estos datos provienen de la model card del autor y corresponden al conjunto de prueba. No se han publicado resultados de benchmarks adicionales (F1, accuracy, AUC) ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo de CPU; no requiere GPU).
- GPU recomendadas: no aplica; el modelo se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en CPU de gama baja, incluidos dispositivos embebidos.
- Opciones de despliegue: carga directa con `joblib` en Python, integracion en APIs con Flask o FastAPI, y ejecucion dentro de pipelines de scikit-learn.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo (bolsa de palabras + Naive Bayes) se espera inferencia en el orden de milisegundos por mensaje en CPU.
- Memoria RAM necesaria: no disponible, pero el tamano del repositorio (0.0 GB) sugiere requisitos minimos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iqraaaaaaaa/sms-spam-classifier` | Multinomial Naive Bayes + CountVectorizer | no aplica | Precision 0,9589; Recall 0,9032 | no disponible | Hugging Face |
| Clasificadores de spam basados en TF-IDF + regresion logistica | Modelo lineal | no aplica | no disponible | no disponible | Ampliamente disponibles en scikit-learn |
| Modelos transformer ajustados para clasificacion (p. ej. BERT en spam) | Transformer encoder | 512 tokens tipicos | no disponible | variable | Hugging Face Hub |

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma tarea; las alternativas listadas son categorias genericas y no modelos concretos verificados.

## Limitaciones y advertencias

- Entrenado exclusivamente con mensajes SMS en ingles; el rendimiento en otros idiomas o en textos mas largos no esta garantizado.
- Sensible a la distribucion del dataset de entrenamiento: mensajes con vocabulario, formato o jerga distintos pueden degradar la precision.
- Riesgo de falsos negativos: el recall de 0,9032 implica que aproximadamente un 10 % de los mensajes spam podrian pasar sin detectar.
- La licencia no esta especificada, por lo que el uso comercial presenta incertidumbre legal; conviene contactar con el autor antes de desplegarlo en produccion.
- No es un modelo generativo ni de razonamiento: no puede explicar sus decisiones mas alla de las probabilidades de Naive Bayes.
- La model card no documenta sesgos del dataset ni la composicion de clases, lo que limita la evaluacion de equidad.
- Al ser un modelo de bolsa de palabras, pierde el orden de las palabras y el contexto semantico, lo que limita la deteccion de spam sutil u ofuscado.
- El repositorio figura con 0 descargas y 0 likes, y no hay evidencia de mantenimiento posterior a su creacion.

## Enlaces

- Hugging Face: https://huggingface.co/iqraaaaaaaa/sms-spam-classifier
- Dataset de entrenamiento: `ucirvine/sms_spam` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
