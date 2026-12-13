# jimiakiden/Scam-message-detector

## Resumen

Scam-message-detector es un clasificador binario de mensajes SMS que distingue entre mensajes fraudulentos (smishing) y mensajes legitimos. Lo desarrollan Namukwaya Vanessa y Kideni Jimia como proyecto de fin de carrera universitario centrado en el fraude por SMS y dinero movil en Africa. No es un modelo de lenguaje neuronal: es un pipeline clasico de scikit-learn que combina un `TfidfVectorizer` con una regresion logistica, empaquetado en un unico fichero joblib.

El modelo resuelve un problema acotado y bien definido: dada una cadena de texto, devuelve una probabilidad de que sea estafa. Su valor practico esta en la simplicidad de despliegue (un fichero de pocos kilobytes, sin GPU) y en la legibilidad de sus pesos, que permiten inspeccionar que palabras empujan la decision hacia "estafa" o hacia "legitimo". Fue entrenado sobre el conjunto Africa-Smishing, de 10.000 registros sinteticos, y evaluado tanto en test como en escenarios de tipos de estafa no vistos durante el entrenamiento.

Es relevante como referencia metodologica y como punto de partida docente, no como solucion de produccion. El propio autor advierte que los datos son sinteticos y basados en plantillas, que los resultados perfectos en test reflejan la facilidad de separacion de las clases y que el modelo no ha visto SMS reales de Uganda ni texto en luganda o suajili.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF (unigramas y bigramas) + regresion logistica |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende del vocabulario TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de documento completo, sin ventana definida) |
| Tipos de cuantizacion | no aplica (pesos en coma flotante dentro de joblib) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | joblib (`smishing_model.joblib`, diccionario con claves `vectorizer` y `model`) |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. Primero, un `TfidfVectorizer` con caracteristicas de palabra y de par de palabras, eliminacion de stop words en ingles y `min_df=2`; antes de vectorizar se eliminan todos los digitos del texto mediante la expresion regular `re.sub(r"\d+", "", text)`. Segundo, una `LogisticRegression` que produce una probabilidad de clase 1 (estafa) frente a clase 0 (legitimo). El artefacto se guardo con scikit-learn 1.6.1 y debe cargarse con esa misma version.

Los datos de entrenamiento proceden del dataset Africa-Smishing (`electricsheepafrica/africa-smishing`): 10.000 registros, todos marcados como sinteticos. Tras eliminar 1.547 duplicados exactos quedaron 8.453 mensajes unicos, con una proporcion aproximada de 48 % legitimos y 52 % estafas. El reparto fue 70/15/15 (5.774 de entrenamiento, 1.277 de validacion y 1.402 de test), agrupado por patron de mensaje con los digitos enmascarados para que una misma plantilla no aparezca en dos conjuntos distintos. Semilla aleatoria 42. No se menciona RLHF, DPO ni ningun proceso de ajuste por preferencias; es aprendizaje supervisado clasico sobre etiquetas binarias.

## Capacidades

- Clasificacion binaria de texto SMS en estafa (smishing) o legitimo, con probabilidad asociada.
- Salida de probabilidad calibrada de forma aproximada, util para umbrales configurables (el ejemplo de la model card usa 0,80 y 0,30).
- Interpretabilidad directa: los coeficientes del modelo lineal identifican palabras indicadoras de estafa (verify, com, claim, secure, update, fee, pin, bit ly) y de legitimidad (txn, ref, balance, disbursed, repay, payment).
- Deteccion de mensajes con pocas palabras reconocidas mediante el recuento de elementos no nulos de la matriz TF-IDF (`X.nnz`), que permite abstenerse de decidir.
- Entrenamiento y evaluacion con validacion cruzada agrupada por plantilla, lo que mide mejor la generalizacion a tipos de estafa no vistos.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento. Es exclusivamente un clasificador de texto en ingles.

## Casos de uso

- Filtro de advertencia en aplicaciones de mensajeria: el modelo puntua cada SMS entrante y muestra un aviso con nivel de confianza cuando la probabilidad supera un umbral, sin bloquear el mensaje, tal como recomienda el autor.
- Educacion y divulgacion sobre fraude: integrar el clasificador en una demo interactiva (la app Streamlit del proyecto) para mostrar a usuarios por que un mensaje concreto parece sospechoso, apoyandose en las palabras clave detectadas.
- Investigacion metodologica: servir de linea base reproducible para comparar tecnicas de deteccion de smishing, dado que el autor documenta resultados de cuatro modelos alternativos (Naive Bayes, SVM lineal, red neuronal sobre TF-IDF y red neuronal con embeddings).
- Prefiltro de bajo coste en pipelines mas grandes: al ser un modelo de kilobytes sin GPU, puede ejecutarse en el borde o en servidores modestos para descartar mensajes claramente legitimos antes de pasarlos a un modelo mas caro.
- Analisis de campañas de fraude en conjuntos historicos: procesar lotes de SMS anonimizados y agregar las puntuaciones para identificar plantillas recurrentes de estafa.
- Formacion de equipos de soporte: herramienta de apoyo para agentes de atencion al cliente que revisan reclamaciones por fraude, con la advertencia de que toda decision final debe validarla una persona.
- Prototipado rapido en entornos con scikit-learn ya desplegado: al cargarse con `joblib.load`, se integra en notebooks y servicios Python existentes sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (1.402 mensajes):

| Metrica | Valor |
|---|---|
| Accuracy | 1,00 |
| Precision | 1,00 |
| Recall | 1,00 |
| F1 | 1,00 |
| Matriz de confusion | [[716, 0], [0, 686]] |

El autor advierte que otros cuatro modelos (Naive Bayes, SVM lineal, red neuronal sobre TF-IDF y red neuronal con embeddings) tambien obtuvieron 1,00 en este test, lo que refleja la facilidad de separacion de las clases sinteticas y debe interpretarse como cota superior.

Evaluacion de generalizacion a tipos de estafa no vistos (cada tipo se excluye del entrenamiento por turnos; recall medio sobre el tipo retenido):

| Modelo | Recall medio | Recall en estafas de aprobacion de prestamos |
|---|---|---|
| Regresion logistica (este modelo) | 0,954 | 0,626 |
| SVM lineal | 0,941 | 0,495 |
| Red neuronal (TF-IDF) | 0,923 | 0,523 |
| Naive Bayes | 0,922 | 0,523 |
| Red neuronal (embeddings) | 0,628 | 0,047 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo cabe en memoria principal (fichero joblib de tamano minimo, repo de 0,0 GB).
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo de consumo, incluidos portatiles de gama baja y dispositivos con Python y scikit-learn 1.6.1.
- Opciones de despliegue: scripts Python con `joblib` y `huggingface_hub`, notebooks, servicios web ligeros (Flask, FastAPI), la app Streamlit del autor. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan pensados para modelos neuronales.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del pipeline (TF-IDF disperso y regresion logistica) la inferencia es de orden de milisegundos por mensaje en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Scam-message-detector (este) | TF-IDF + regresion logistica | no disponible (lineal) | no aplica | Recall medio 0,954 en tipos no vistos; 1,00 en test sintetico | MIT | Hugging Face |
| SVM lineal (comparado en la model card) | TF-IDF + SVM | no disponible | no aplica | Recall medio 0,941 en tipos no vistos | no disponible | no disponible como artefacto separado |
| Naive Bayes (comparado en la model card) | TF-IDF + NB | no disponible | no aplica | Recall medio 0,922 en tipos no vistos | no disponible | no disponible como artefacto separado |
| Red neuronal con embeddings (comparado en la model card) | Red neuronal | no disponible | no disponible | Recall medio 0,628 en tipos no vistos | no disponible | no disponible como artefacto separado |

Los tres modelos alternativos se evaluaron dentro del mismo proyecto capstone; no se distribuyen como artefactos independientes en la informacion disponible. No se han identificado en la busqueda otros modelos publicos comparables de deteccion de smishing en Hugging Face.

## Limitaciones y advertencias

- Datos sinteticos y basados en plantillas: el modelo aprende el vocabulario del dataset, no el comportamiento real de los estafadores, que cambian la redaccion para evitar filtros.
- Sin SMS reales de Uganda, sin luganda ni suajili, y cobertura escasa de promociones genuinas de operadores.
- Mensajes con casi ninguna palabra reconocida: la puntuacion deriva hacia aproximadamente 0,68 (estafa); las aplicaciones deben comprobar cuantas palabras se reconocieron (`X.nnz`) y abstenerse de decidir cuando sean demasiadas pocas.
- Debilidad ante estafas que imitan ofertas legitimas, como mensajes de aprobacion de prestamos con enlaces de Telegram (recall 0,626 cuando ese tipo no se vio en entrenamiento).
- Solo analiza texto: no comprueba el remitente ni el destino real de los enlaces.
- Riesgo bidireccional: un falso negativo puede costar dinero o un PIN al usuario; un falso positivo puede hacer que se ignore un mensaje legitimo del banco u operador.
- Uso previsto limitado a ayuda de advertencia con nivel de confianza; no apto para bloqueo automatico de mensajes ni para decisiones legales o financieras sin revision humana.
- Requiere validacion sobre SMS locales, consentidos y anonimizados antes de cualquier uso real.
- Dependencia estricta de scikit-learn 1.6.1 para cargar el artefacto joblib; versiones distintas pueden romper la deserializacion.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el uso recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimiakiden/Scam-message-detector
- Aplicacion en vivo (Streamlit): https://scam-sms-cheker-capstone.streamlit.app
- Codigo y notebook (GitHub): https://github.com/Jimia18/Capstone-Project
- Dataset Africa-Smishing: https://huggingface.co/datasets/electricsheepafrica/africa-smishing
