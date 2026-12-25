# Masha-1112/sms-spam-nb

## Resumen

`sms-spam-nb` es un clasificador binario de texto desarrollado por el usuario Masha-1112 que distingue entre mensajes SMS legítimos (*ham*) y spam. Se trata de un modelo de Naive Bayes entrenado sobre el corpus `ucirvine/sms_spam` (el clásico SMS Spam Collection de la UCI, con 5.574 mensajes en inglés recopilados en 2011) y serializado con `joblib`, no de una red neuronal ni de un transformer.

Su relevancia es acotada pero práctica: ocupa apenas unos kilobytes, se infiere en CPU en milisegundos y sirve como línea base reproducible para tareas de filtrado de spam en tuberías de procesamiento de texto. Es un ejemplo típico de modelo pequeño publicado en Hugging Face para demostrar flujos de entrenamiento clásicos (vectorización TF-IDF o bolsa de palabras más Naive Bayes) sin dependencias de GPU.

No dispone de model card extendida, licencia declarada ni métricas de benchmarks estándar; los únicos datos de rendimiento publicados son precisión 0,959 y exhaustividad 0,903 sobre el conjunto de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Naive Bayes sobre representación de texto (vectorizador no especificado en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo clásico sin ventana de contexto definida) |
| Tipos de cuantización | No aplica (pesos serializados en joblib, no cuantizables como un transformer) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | joblib (serialización de scikit-learn) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma clásico de clasificación de texto: un estimador Naive Bayes (probablemente `MultinomialNB` o `BernoulliNB` de scikit-learn, aunque la model card no lo concreta) alimentado por una representación vectorial del texto. El artefacto se distribuye como un fichero `joblib`, lo que implica que la inferencia requiere cargar el objeto serializado con `joblib.load` y, presumiblemente, aplicar el mismo vectorizador usado en entrenamiento; la model card no detalla si el pipeline completo (vectorizador más clasificador) está incluido en el artefacto o solo el clasificador.

El entrenamiento se realizó sobre el dataset `ucirvine/sms_spam`, compuesto por mensajes SMS en inglés etiquetados como spam o ham. No se documentan hiperparámetros, técnica de vectorización (TF-IDF, conteo bruto, n-gramas), proceso de validación ni si hubo ajuste de umbral. Tampoco se indica el tamaño del split de test ni la semilla empleada. La única innovación reseñable es la simplicidad: un modelo de menos de un megabyte que alcanza precisión 0,959 y recall 0,903 en la tarea, lo que lo convierte en una línea base sólida frente a la cual medir modelos más complejos.

## Capacidades

- Clasificación binaria de texto: spam frente a no spam en mensajes cortos.
- Inferencia en CPU con latencia de milisegundos y huella de memoria mínima.
- Integración directa con el ecosistema scikit-learn mediante `joblib`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada al inglés; el propio autor advierte que fallará con mensajes nuevos o en roman urdu.
- No genera texto: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de spam en pasarelas SMS: el modelo puede clasificar cada mensaje entrante en milisegundos y en CPU, integrándose en un webhook que descarte o marque como spam antes de entregar el mensaje al usuario.
- Línea base para evaluación de modelos: sirve como referencia rápida para comparar clasificadores más modernos (transformers, LLM ajustados) sobre el mismo dataset `ucirvine/sms_spam`, gracias a sus métricas publicadas de precisión y recall.
- Prototipado de tuberías de clasificación: por su formato joblib y su tamaño reducido, es útil para validar un pipeline de preprocesado de texto (limpieza, tokenización, vectorización) sin coste de GPU.
- Detección de spam en conjuntos de datos históricos: adecuado para tareas de investigación que reproduzcan experimentos sobre el SMS Spam Collection de la UCI, donde la distribución de los datos coincide con la de entrenamiento.
- Moderación de formularios o comentarios cortos en inglés: puede emplearse como primer filtro para mensajes de menos de 160 caracteres con vocabulario similar al de los SMS de 2011.
- Educación y demostración: ejemplo didáctico de extremo a extremo de publicación de un modelo de scikit-learn en Hugging Face, útil en talleres de ML clásico.
- Filtrado en dispositivos con recursos muy limitados: al no requerir GPU ni framework pesado, encaja en entornos embebidos o funciones serverless con arranque en frío crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas reportadas por el autor son:

| Métrica | Valor | Conjunto |
|---|---|---|
| Precisión (precision) | 0,959 | Test del dataset `ucirvine/sms_spam` |
| Exhaustividad (recall) | 0,903 | Test del dataset `ucirvine/sms_spam` |

No se ha publicado la exactitud (accuracy), la F1 ni la matriz de confusión, ni el tamaño exacto del conjunto de test empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El modelo es un artefacto joblib de un clasificador Naive Bayes y se ejecuta íntegramente en CPU.
- GPU recomendadas: ninguna. No requiere GPU ni la aprovecharía.
- Compatibilidad con GPU de consumo: no aplica; funciona en cualquier máquina con Python y scikit-learn.
- Opciones de despliegue: carga directa con `joblib.load` en Python, empaquetado en un servicio FastAPI o Flask, o inclusión en una función serverless. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan pesos de transformers o GGUF.
- Latencia y throughput estimados: no publicados. En la práctica, un Naive Bayes sobre vectores dispersos de textos cortos suele clasificar miles de mensajes por segundo en una sola CPU, pero no hay mediciones del autor que respalden una cifra concreta.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masha-1112/sms-spam-nb | Naive Bayes (joblib) | No aplica | Precision 0,959 / Recall 0,903 | No disponible | Hugging Face |
| clásicos de scikit-learn entrenados sobre SMS Spam Collection | Naive Bayes / SVM | No aplica | No disponible en esta ficha | BSD-3 (scikit-learn) | Librería scikit-learn |
| Filtros de spam basados en transformers ajustados (p. ej., BERT) | Transformer encoder | 512 tokens típicos | No disponible en esta ficha | Variable según checkpoint | Hugging Face |

No se dispone de información verificada sobre modelos comparables concretos publicados en Hugging Face con los que contrastar cifras; la tabla anterior es orientativa y los datos de las alternativas no están confirmados en la información disponible.

## Limitaciones y advertencias

- Entrenado sobre SMS en inglés de 2011: el autor advierte explícitamente que puede fallar con mensajes nuevos o en roman urdu, y por extensión con spam moderno que use vocabulario, enlaces o formatos distintos.
- Riesgo de alucinación no aplica como tal (es un clasificador, no generativo), pero sí existe riesgo de falsos negativos: un recall de 0,903 implica que aproximadamente uno de cada diez mensajes spam del conjunto de test no se detecta.
- Licencia no declarada: no se puede asumir uso comercial libre; conviene contactar con el autor antes de emplearlo en producción.
- La licencia del dataset de origen (`ucirvine/sms_spam`) figura como desconocida en la propia model card, lo que añade incertidumbre sobre la redistribución del modelo entrenado.
- No se documenta el pipeline de preprocesado ni si el vectorizador está incluido en el artefacto joblib, lo que puede dificultar la reproducción exacta de la inferencia.
- Sin métricas de exactitud, F1 ni tamaño de test: no es posible verificar la robustez estadística de las cifras publicadas.
- Sin versionado de dependencias: la carga con `joblib` puede fallar entre versiones de scikit-learn o de la librería que serializó el objeto.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de revisión por pares.
- No apto para spam multilingüe ni para mensajes largos o con estructura distinta a la de un SMS.

## Enlaces

- Hugging Face: https://huggingface.co/Masha-1112/sms-spam-nb
- Dataset de origen: https://huggingface.co/datasets/ucirvine/sms_spam
- SMS Spam Collection (UCI Machine Learning Repository): https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Documentación de scikit-learn: https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
