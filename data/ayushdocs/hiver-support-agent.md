# AyushDocs/hiver-support-agent

## Resumen

Hiver-support-agent es un conjunto de artefactos de clasificación de intenciones orientado a un agente de atención al cliente, publicado por el usuario AyushDocs en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un pipeline clásico de aprendizaje automático supervisado: un vectorizador TF-IDF con n-gramas de caracteres combinado con una regresión logística, serializado con joblib y pensado para ejecutarse dentro de una aplicación Streamlit que clasifica tuits de clientes y compone borradores de respuesta a partir de respuestas históricas recuperadas.

El sistema asociado, denominado Hiver AmazonHelp Support Agent, recibe un tuit de un cliente, clasifica su intención, recupera una respuesta histórica fundamentada, redacta un borrador listo para enviar y lo enruta a modo automático o asistido con una justificación. Según la model card, la inferencia no requiere ningún LLM. El repositorio incluye además un segundo motor basado en word2vec más regresión logística, con peor rendimiento y comportamiento no determinista entre reentrenamientos.

La relevancia de este artefacto es limitada y de nicho: sirve como ejemplo didáctico de un agente de soporte ligero y determinista, no como modelo reutilizable de propósito general. La model card no declara licencia, idiomas ni detalles del conjunto de entrenamiento, y las métricas publicadas muestran una brecha considerable entre la evaluación derivada del pipeline y la evaluación con anotación humana independiente, lo que conviene tener en cuenta antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (n-gramas de caracteres) + regresión logística; alternativa word2vec + regresión logística |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de texto, no generativo) |
| Tipos de cuantizacion | no disponible (artefactos joblib, no cuantizables) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib (`.joblib`) y `.npz` para los vectores word2vec |

## Arquitectura y entrenamiento

El motor por defecto es un pipeline de dos etapas: un `TfidfVectorizer` configurado con n-gramas de caracteres y un clasificador de regresión logística, acompañados de un `LabelEncoder` para las etiquetas de intención. El resultado es determinista: con los mismos pesos y la misma entrada se obtiene siempre la misma predicción, lo que facilita la reproducibilidad y la auditoría frente a alternativas generativas. El segundo motor sustituye la vectorización TF-IDF por embeddings word2vec precalculados (`w2v_vectors.npz`) y mantiene la regresión logística como cabeza de clasificación; la model card advierte que este motor no es determinista entre reentrenamientos.

No se especifican en la información disponible el número de ejemplos de entrenamiento, la composición del corpus, el origen de los tuits ni si se aplicó algún tipo de aumento de datos o validación cruzada. Tampoco se documenta ningún proceso de RLHF, DPO ni ajuste fino adicional, algo esperable en un clasificador supervisado clásico. La innovación técnica reseñable no está en el modelo en sí, sino en el diseño del agente que lo envuelve: clasificación de intención, recuperación de respuestas históricas, composición de borrador y enrutamiento con justificación, todo sin LLM en la ruta de inferencia.

## Capacidades

- Clasificación de intención de texto corto (tuits de clientes) en categorías predefinidas mediante TF-IDF y regresión logística.
- Recuperación de respuestas históricas fundamentadas como base para la composición del borrador.
- Composición de borradores de respuesta listos para enviar dentro del agente Hiver AmazonHelp.
- Enrutamiento binario (`auto` o `assist`) con una razón asociada a cada decisión.
- Ejecución determinista con el motor TF-IDF por defecto, reproducible entre ejecuciones.
- Integración con Streamlit para demostración interactiva y con un script CLI (`agent.py`).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto libre.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.

## Casos de uso

- Triaje de tuits de soporte: el clasificador asigna una intención a cada mensaje entrante y permite enrutarlo al equipo adecuado; su naturaleza determinista y su bajo coste computacional lo hacen adecuado para volúmenes altos.
- Generación de borradores de respuesta: combinado con la recuperación de respuestas históricas del agente, produce un borrador listo para revisión humana, reduciendo el tiempo de primera respuesta.
- Enrutamiento automático frente a asistido: la etiqueta `auto` o `assist` con justificación permite decidir qué casos se resuelven sin intervención y cuáles requieren un agente humano.
- Demostración educativa de pipelines de clasificación: sirve como ejemplo reproducible de TF-IDF más regresión logística aplicado a un dominio real de atención al cliente.
- Evaluación de la calidad de datos sintéticos: las métricas publicadas (0,935 en gold derivado frente a 0,604 en anotación humana) ilustran el riesgo de evaluar con etiquetas generadas por el propio pipeline.
- Prototipado rápido de un agente de soporte sin LLM: útil en entornos con restricciones de coste, latencia o privacidad donde no se quiere depender de un modelo generativo.
- Base para experimentos de comparación de motores: el repositorio incluye dos motores (TF-IDF y word2vec) que permiten contrastar determinismo y precisión en el mismo conjunto de datos.

## Benchmarks y rendimiento

| Motor | Precisión de intención (gold automático, N=200) | Precisión de intención (etiquetado humano, N=50) |
|---|---:|---:|
| TF-IDF (por defecto) | 0,935 | 0,604 |
| word2vec | 0,775 | 0,583 |

La model card advierte que el gold automático se deriva del propio pipeline y constituye una cota superior, no una medida independiente. El conjunto de 50 ejemplos etiquetados por humanos es la única verdad de referencia independiente; la concordancia entre silver y humano es de 0,52. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los artefactos joblib se ejecutan en CPU y su huella en memoria es reducida (vectorizador TF-IDF y coeficientes de regresión logística).
- GPU recomendadas: ninguna; no se requiere aceleración por GPU.
- Cabe en cualquier equipo consumer: portátil convencional, contenedor pequeño o instancia de bajo coste.
- Opciones de despliegue: script CLI (`agent.py`), aplicación Streamlit y carga directa con joblib desde Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del pipeline, se espera baja latencia por petición en CPU, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyushDocs/hiver-support-agent | TF-IDF + regresión logística | no disponible | no aplica | no disponible | Hugging Face (joblib) |
| Alternativas de clasificación de intenciones con transformers (p. ej., DistilBERT fine-tuned) | Transformer encoder | del orden de decenas de millones (no especificado) | 512 tokens típicos | variable según modelo base | Hugging Face |
| Clasificadores clásicos tipo scikit-learn (TF-IDF + SVM/Naive Bayes) | Lineales | no disponible | no aplica | variable | scikit-learn, Hugging Face |

No se dispone de datos comparativos de rendimiento entre este artefacto y las alternativas citadas en la información proporcionada; la comparación se limita a categoría, formato y disponibilidad.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- No se documentan los idiomas soportados ni la composición del conjunto de entrenamiento, por lo que se desconoce su cobertura lingüística y su posible sesgo de dominio.
- La brecha entre la precisión en gold automático (0,935) y en anotación humana (0,604) sugiere que las métricas publicadas sobreestiman el rendimiento real; la concordancia silver-humano de 0,52 es baja.
- El motor word2vec no es determinista entre reentrenamientos, lo que complica la reproducibilidad y la auditoría.
- No es un modelo generativo: no puede redactar respuestas nuevas por sí mismo, solo clasificar y apoyarse en respuestas históricas recuperadas.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de recuperación de respuestas históricas inadecuadas o desactualizadas.
- El conjunto de evaluación humana es muy pequeño (N=50), lo que limita la fiabilidad estadística de las cifras.
- No se han publicado resultados en benchmarks estándar, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AyushDocs/hiver-support-agent
- Repositorio GitHub: https://github.com/AyushDocs/hiver-support-agent
- Demo Streamlit: https://hiver-support-agent.streamlit.app/
