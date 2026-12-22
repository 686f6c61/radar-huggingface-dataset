# irasalsabila/indodialect-naive-bayes

## Resumen

IndoDialect Naive Bayes es un clasificador de texto serializado que combina una vectorizacion TF-IDF con un modelo Multinomial Naive Bayes, ambos de la libreria scikit-learn, para la identificacion de 12 dialectos del indonesio en dialogos del corpus IndoDialect de tipo talkshow. No se trata de un modelo generativo basado en transformers, sino de un pipeline clasico de aprendizaje automatico supervisado, empaquetado en formato joblib, con un tamano de repositorio de 0,0 GB y una licencia Apache 2.0. El modelo reporta un macro-F1 de 0,9615 en el conjunto de test y de 0,9618 en validacion, lo que indica una alta consistencia en la tarea de clasificacion de 12 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (n-gramas de palabras 1-2) + Multinomial Naive Bayes (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de palabras, sin ventana definida) |
| Tipos de cuantizacion | no aplica (formato joblib) |
| Idiomas soportados | indonesio (id) |
| Licencia | apache-2.0 |
| Formato de pesos | joblib (serializacion de Python) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn que transforma el texto de entrada mediante TF-IDF con n-gramas de palabras de orden 1 y 2, y alimenta el vector resultante a un clasificador Multinomial Naive Bayes con parametro de suavizado `alpha=0.1`. El pipeline se entreno sobre las particiones de train y dev del dataset `irasalsabila/IndoDialect`, compuesto por dialogos de talkshow etiquetados con 12 dialectos. No se emplearon tecnicas de RLHF, DPO ni decodificacion especulativa, al no ser un modelo de lenguaje generativo.

La innovacion principal es la propia tarea: clasificacion de 12 variantes dialectales del indonesio en un dominio acotado (dialogos de talkshow), con un rendimiento de 0,9615 de macro-F1 en test. No se dispone de informacion sobre el numero exacto de muestras de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Clasificacion de texto en 12 clases de dialecto indonesio.
- Procesamiento de dialogos de talkshow del corpus IndoDialect.
- Extraccion de caracteristicas mediante TF-IDF con n-gramas de palabras 1-2.
- Inferencia rapida y ligera en CPU, sin necesidad de GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues mas alla del indonesio.
- No dispone de modo de razonamiento ni de etiquetas think.
- No es un modelo de chat ni de generacion de texto libre.

## Casos de uso

- Moderacion de comentarios en plataformas indonesias: el clasificador puede etiquetar el dialecto de cada comentario para segmentar audiencias o aplicar politicas de moderacion por variante regional, con inferencia en CPU y sin coste de GPU.
- Analisis de audiencias en medios: procesar transcripciones de programas de talkshow en indonesio para identificar el perfil dialectal de los participantes, aprovechando que el modelo se entreno especificamente sobre ese dominio.
- Enrutamiento de atencion al cliente: clasificar mensajes entrantes por dialecto y derivarlos al agente o al sistema de respuesta adecuado, con una precision reportada de macro-F1 0,9615 sobre el conjunto de test.
- Investigacion sociolinguistica: automatizar el etiquetado de corpus de dialogos para estudios de variacion dialectal, usando la API de joblib para procesar lotes de textos.
- Preprocesamiento en pipelines de NLP: usar la etiqueta de dialecto como variable adicional en tareas posteriores (traduccion, analisis de sentimiento) para sistemas que operan en indonesio.
- Clasificacion por lotes en entornos sin GPU: al ser un modelo de scikit-learn serializado en joblib, puede ejecutarse en servidores de CPU modestos, con un coste de inferencia bajo y sin dependencias de aceleradores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validacion | 0,9618 |
| Macro-F1 en test | 0,9615 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un pipeline de scikit-learn serializado en joblib y se ejecuta en CPU.
- GPU recomendadas: no aplica; no se necesita GPU.
- Cabe en cualquier equipo con CPU y Python con scikit-learn y joblib instalados.
- Opciones de despliegue: carga directa con `joblib.load("model.joblib")` en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se han publicado mediciones de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IndoDialect Naive Bayes | TF-IDF + Naive Bayes | no disponible | no disponible | macro-F1 0,9615 (test) | apache-2.0 | Hugging Face |
| Modelos de clasificacion de dialectos basados en transformers | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Clasificadores Naive Bayes de texto en indonesio | Naive Bayes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta restringido a la clasificacion de 12 dialectos y no genera texto; no puede usarse para tareas generativas.
- El dominio de entrenamiento es acotado (dialogos de talkshow del corpus IndoDialect), por lo que el rendimiento en otros registros o generos textuales no esta garantizado.
- No se dispone de informacion sobre sesgos del modelo ni sobre el equilibrio de las 12 clases en el dataset.
- No hay datos sobre el numero de muestras de entrenamiento, por lo que no se puede evaluar la robustez frente a entradas fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero la precision reportada se limita al conjunto de test del dominio de talkshow.
- El modelo no soporta tool calling ni integracion con APIs de agentes; su integracion requiere escribir codigo alrededor de la llamada a `predict`.
- No se dispone de informacion sobre la lista de etiquetas de los 12 dialectos; solo se indica que estan en `metadata.json`.

## Enlaces

- Hugging Face: https://huggingface.co/irasalsabila/indodialect-naive-bayes
- Dataset IndoDialect: no disponible en la informacion proporcionada (la model card referencia `irasalsabila/IndoDialect`, sin URL explicita)
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: no disponible
