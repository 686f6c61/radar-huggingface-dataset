# hexsyro/complaint-triage-model

## Resumen

`hexsyro/complaint-triage-model` es un clasificador de texto de tipo machine learning clasico, no un modelo de lenguaje. Se trata de un `LinearSVC` calibrado mediante `CalibratedClassifierCV` sobre caracteristicas TF-IDF, entrenado para enrutar una reclamacion de consumidor hacia una de 10 categorias de producto. Lo publica el usuario hexsyro como proyecto de aprendizaje y demostracion, con el codigo fuente disponible en un repositorio de GitHub independiente.

El modelo se distribuye en dos ficheros `.joblib`: el clasificador calibrado y el vectorizador TF-IDF ajustado. La entrada es el campo `Issue` de la reclamacion, no el texto libre completo, lo que condiciona fuertemente su comportamiento en produccion. Su relevancia es limitada: no compite con modelos generativos, sino que sirve como ejemplo minimo de pipeline de clasificacion supervisada con scikit-learn y como referencia de como empaquetar y publicar artefactos de este tipo en Hugging Face.

La evaluacion reportada por el autor es alta (0,9796 de accuracy y 0,9794 de macro-F1 con el LinearSVC sin calibrar), pero el propio autor advierte de que las metricas son optimistas porque el campo `Issue` tiene pocos valores distintos y las mismas cadenas aparecen en entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LinearSVC con caracteristicas TF-IDF, envuelto en CalibratedClassifierCV |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende del vocabulario TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa un campo de texto por inferencia) |
| Tipos de cuantizacion | no disponible (artefacto joblib, no cuantizable) |
| Idiomas soportados | ingles (en) |
| Licencia | unknown (no especificada) |
| Formato de pesos | joblib (`LinearSVC_model.joblib`, `tfidf_vectorizer.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal multiclase `LinearSVC` de scikit-learn sobre una representacion TF-IDF con `stop_words='english'`. El vectorizador se ajusto unicamente sobre el conjunto de entrenamiento para evitar fuga de datos. El clasificador se envuelve en `CalibratedClassifierCV` para obtener probabilidades calibradas mediante `predict_proba`, algo que el LinearSVC original no proporciona de forma nativa.

El entrenamiento usa el dataset Consumer Complaints de Kaggle. Se tomo una muestra equilibrada de 50.000 reclamaciones, 5.000 por cada una de las 10 categorias, con particion estratificada 80/20: 40.000 reclamaciones de entrenamiento y 10.000 de test. La entrada del modelo es el campo `Issue`, no el texto completo de la queja. No se reporta uso de tecnicas de aumento de datos, regularizacion especifica ni busqueda de hiperparametros.

## Capacidades

- Clasificacion de texto en una de 10 categorias de producto a partir del campo `Issue` de una reclamacion.
- Salida de probabilidades calibradas mediante `predict_proba`, ademas de la etiqueta predicha.
- Inferencia sobre texto en ingles.
- Integracion sencilla en pipelines de Python con scikit-learn y joblib.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni etiquetas think.
- No es multilingue: solo ingles.

## Casos de uso

- Enrutado inicial de tickets de soporte: el modelo puede asignar una categoria de producto a una reclamacion entrante para dirigirla al equipo correspondiente, siempre con revision humana posterior dado que el autor lo describe como proyecto de demostracion.
- Clasificacion por lotes de reclamaciones historicas: permite etiquetar rapidamente un volumen grande de registros ya existentes en un dataset de consumo, usando la inferencia vectorizada de scikit-learn.
- Prototipado de pipelines de triaje: sirve como linea base para comparar contra modelos mas complejos antes de invertir en infraestructura de LLM.
- Filtrado previo en un sistema de analitica de reclamaciones: reduce el numero de categorias candidatas que un modelo generativo o un analista debe considerar despues.
- Material docente: ejemplo completo de entrenamiento, calibracion, empaquetado en joblib y publicacion en Hugging Face para cursos de machine learning clasico.
- Deteccion de reclamaciones de tarjetas de credito o prepago: la categoria con peor recall (0,875) es tambien una de las mas sensibles, por lo que puede usarse como senal para revision manual prioritaria.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (LinearSVC sin calibrar) | 0,9796 |
| Macro-F1 (LinearSVC sin calibrar) | 0,9794 |
| ROC-AUC (LinearSVC sin calibrar) | 0,9988 |
| Recall de la categoria "Credit card or prepaid card" | 0,875 |

Las metricas corresponden al LinearSVC sin calibrar; el modelo publicado es la version calibrada y no se reportan metricas especificas para ella. El autor advierte de que estos resultados son optimistas porque el campo `Issue` contiene pocos valores distintos y las mismas cadenas aparecen tanto en entrenamiento como en test.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un clasificador lineal sobre TF-IDF y se ejecuta en CPU.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, dado el tamano del repositorio (0,0 GB reportado).
- Opciones de despliegue: carga directa con `joblib.load` en Python, servido mediante FastAPI o Flask, o integrado en un pipeline de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, la inferencia de un LinearSVC sobre TF-IDF es del orden de microsegundos a milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hexsyro/complaint-triage-model | LinearSVC + TF-IDF | no disponible | no aplica | accuracy 0,9796 (sin calibrar) | unknown | Hugging Face |
| Modelos de clasificacion de texto de scikit-learn (p. ej. LogisticRegression + TF-IDF) | Clasificador lineal | no disponible | no aplica | depende del dataset | BSD-3 (scikit-learn) | Libreria |
| DistilBERT fine-tuned para clasificacion | Transformer encoder | ~66 M | 512 tokens | depende del dataset | Apache-2.0 (base) | Hugging Face |
| DeBERTa-v3-base fine-tuned | Transformer encoder | ~184 M | 512 tokens | depende del dataset | MIT (base) | Hugging Face |

No se dispone de comparativas publicadas por el autor frente a alternativas. La comparacion anterior es orientativa por categoria de tarea, no por resultados medidos en el mismo dataset.

## Limitaciones y advertencias

- La muestra de entrenamiento esta equilibrada entre categorias, mientras que los volumenes reales de reclamaciones no lo estan; el rendimiento puede degradarse en distribuciones reales.
- Las metricas son optimistas: el campo `Issue` tiene solo unas decenas de valores distintos y las mismas cadenas aparecen en entrenamiento y test.
- La categoria "Credit card or prepaid card" es la mas debil, con recall de 0,875.
- El modelo puede equivocarse con alta confianza ante formulaciones nuevas; no conviene fiarse solo de la puntuacion de confianza.
- Solo procesa ingles y solo el campo `Issue`, no el texto libre completo de la reclamacion.
- Es necesario aplicar el mismo preprocesado de texto que el proyecto de GitHub antes de transformar texto nuevo.
- La licencia es `unknown`, por lo que no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Los ficheros `.joblib` pueden ejecutar codigo al cargarse; solo deben cargarse ficheros de fuentes de confianza.
- El autor lo describe explicitamente como proyecto de aprendizaje y demostracion, con revision humana obligatoria antes de actuar sobre el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/hexsyro/complaint-triage-model
- Codigo fuente: https://github.com/hexsyro/complaint-triage
- Dataset de entrenamiento: https://www.kaggle.com/datasets/heemalichaudhari/consumer-complaints
