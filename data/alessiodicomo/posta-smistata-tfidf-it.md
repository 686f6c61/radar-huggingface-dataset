# alessiodicomo/posta-smistata-tfidf-it

## Resumen

`posta-smistata-tfidf-it` es un clasificador de texto en italiano para correo electrónico, publicado por el usuario alessiodicomo dentro del proyecto posta-smistata. No es un modelo de lenguaje neuronal: se trata de un pipeline clásico de scikit-learn que combina vectorización TF-IDF sobre palabras (n-gramas de 1 a 2) y caracteres (n-gramas de 3 a 5) con una regresión logística. El artefacto se distribuye en formato skops y se carga con la librería `skops.io`, no con `transformers`.

Su relevancia es metodológica más que de escala: el autor lo presenta como la línea base de un conjunto de experimentos de clasificación de correo y afirma que supera a un DistilBERT ajustado sobre el mismo conjunto de prueba (86 % de exactitud y F1 macro 0,86 frente a un 74,7 % medio). El entrenamiento se realizó en CPU en segundos sobre 3.100 correos, de los cuales 2.400 son sintéticos, 300 de validación y 400 generados localmente con Qwen2.5-3B. El modelo está pensado como punto de partida reproducible, no como solución lista para producción.

El alcance es deliberadamente limitado: un único idioma (italiano), una única tarea (clasificación de correo) y un conjunto de evaluación de solo 50 correos escritos a mano que nunca se vieron durante el entrenamiento. No hay pesos neuronales, ni tokenizador subword, ni ventana de contexto en el sentido habitual de los transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF (palabras 1-2 gramos + caracteres 3-5 gramos) + regresion logistica |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende del vocabulario y de las clases, no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TF-IDF no tiene ventana fija; el modelo ve el documento completo como bolsa de n-gramas) |
| Tipos de cuantizacion | no aplica (no hay pesos float que cuantizar; el artefacto skops es serializacion directa del pipeline) |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | skops (`.skops`), cargable con `skops.io` |
| Libreria | scikit-learn / skops |
| Pipeline HF | text-classification |
| Dataset de entrenamiento | alessiodicomo/posta-pmi-it |
| Tamano del repo | 0.0 GB (artefacto de pocos MB) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal clásico, sin redes neuronales. La entrada de texto se transforma en dos representaciones dispersas de TF-IDF que se concatenan: n-gramas de palabras de 1 a 2 y n-gramas de caracteres de 3 a 5. Sobre esa matriz dispersa se ajusta una regresión logística. Este diseño captura tanto vocabulario discriminativo (palabras y bigramas) como morfología y variantes ortográficas del italiano (gracias a los n-gramas de caracteres), lo que resulta útil en correos con errores tipográficos o formatos heterogéneos.

El conjunto de entrenamiento consta de 3.100 correos: 2.400 sintéticos, 300 de validación y 400 escritos por Qwen2.5-3B ejecutado en local. No se documenta el número de tokens, la composición temática del corpus ni si hubo ajuste de hiperparámetros más allá de la elección de los rangos de n-gramas. No hay RLHF, DPO ni ninguna fase de alineación, al no tratarse de un modelo generativo. El entrenamiento completo se ejecuta en CPU en pocos segundos, lo que hace el pipeline trivialmente reproducible.

La innovación destacable no es arquitectónica sino de ingeniería: el autor demuestra que una línea base TF-IDF + regresión logística puede superar a un transformer destilado ajustado con pocos datos en esta tarea concreta, lo que refuerza la conveniencia de establecer baselines baratos antes de invertir en fine-tuning neuronal.

## Capacidades

- Clasificación de texto de correo electrónico en italiano mediante `predict` sobre cadenas o listas de cadenas.
- Detección de categorías o etiquetas definidas en el entrenamiento (el conjunto de clases no se detalla en la información disponible).
- Manejo razonable de variaciones ortográficas y morfológicas del italiano gracias a los n-gramas de caracteres de 3 a 5.
- Entrada de documentos de longitud variable sin truncamiento explícito (bolsa de n-gramas sobre el texto completo).
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No tiene modo thinking, visión, audio ni capacidades multimodales.
- No es multilingüe: solo italiano.
- No soporta agentes ni planificación.

## Casos de uso

- Triaje de buzón de entrada: clasificar correos entrantes en categorías operativas (consulta, incidencia, facturación, spam) antes de enrutarlos a un equipo humano. Adecuado por su latencia mínima y su coste de inferencia casi nulo en CPU.
- Enrutamiento automático en atención al cliente: etiquetar correos por departamento (comercial, soporte técnico, administración) para reducir el tiempo de primera respuesta. El modelo procesa el texto completo sin truncar, útil en correos largos con historial citado.
- Filtrado de solicitudes de presupuesto: detectar correos que piden cotización a partir de expresiones como "preventivo" o "quanto costa", como muestra el ejemplo de la model card.
- Etiquetado de datasets: usar el clasificador para preanotar grandes volúmenes de correo y reducir el trabajo manual de revisión, dado su bajo coste por documento.
- Línea base en experimentos de NLP: establecer un punto de comparación barato antes de invertir en fine-tuning de transformers, tal como hace el propio autor frente a DistilBERT.
- Moderación o priorización de colas: separar correo legítimo de no deseado o de baja prioridad en pipelines internos donde no se justifica un modelo neuronal.
- Prototipado rápido en entornos sin GPU: al entrenar en CPU en segundos, permite iterar sobre nuevas categorías con datos propios de la empresa.

## Benchmarks y rendimiento

| Modelo | Exactitud | F1 macro | Conjunto de prueba |
|---|---|---|---|
| posta-smistata-tfidf-it | 86 % | 0,86 | 50 correos escritos a mano |
| posta-smistata-distilbert-it | 74,7 % (media) | no disponible | mismos 50 correos |

Los datos proceden de la model card del autor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible, y no procede aplicarlos a un clasificador lineal de esta naturaleza.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline se ejecuta íntegramente en CPU.
- Memoria RAM: del orden de cientos de MB para cargar scikit-learn, skops y la matriz TF-IDF; el artefacto ocupa una fracción de GB.
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente; el entrenamiento original se completó en segundos.
- Cabe en cualquier portátil consumer sin GPU dedicada.
- Despliegue: carga directa con `skops.io` en Python; puede servirse detrás de FastAPI, Flask o un job batch. No es compatible con vLLM, TGI, llama.cpp ni Ollama, que esperan pesos de transformers o GGUF.
- Latencia y throughput: no publicados; por la naturaleza del modelo (TF-IDF disperso + regresión logística) se espera latencia de milisegundos por documento en CPU de un solo núcleo, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Exactitud en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| posta-smistata-tfidf-it | TF-IDF + regresion logistica | no disponible (lineal) | no aplica | 86 % | Apache 2.0 | Hugging Face (skops) |
| posta-smistata-distilbert-it | Transformer destilado ajustado | no disponible en la informacion | no disponible | 74,7 % (media) | no disponible en la informacion | Hugging Face |
| Clasificador TF-IDF + SVM generico | Lineal | no disponible | no aplica | no disponible | depende de la implementacion | Ampliamente disponible en scikit-learn |

La comparación se limita a los dos modelos del mismo proyecto, ya que no se han identificado alternativas públicas equivalentes para clasificación de correo en italiano en la información proporcionada.

## Limitaciones y advertencias

- Entrenado mayoritariamente con datos sintéticos (2.400 de 3.100 correos): el autor advierte explícitamente que para uso real debe reentrenarse con el correo de la empresa.
- Evaluación sobre solo 50 correos escritos a mano: la métrica del 86 % tiene un intervalo de confianza amplio y no debe extrapolarse sin validación adicional.
- No es un modelo generativo: no responde preguntas ni redacta texto, solo asigna etiquetas.
- Solo italiano; no se ha validado su comportamiento en otros idiomas ni en correos con mezcla de lenguas.
- Riesgo de sesgo heredado del corpus sintético y de los 400 correos generados por Qwen2.5-3B, que pueden reproducir distribuciones poco realistas.
- El conjunto de etiquetas no se documenta en la información disponible, lo que impide conocer su taxonomía exacta.
- La carga con `skops.io` requiere revisar la lista de tipos no confiables antes de ejecutar `load`; el propio autor lo advierte en el ejemplo de código. Cargar artefactos skops de origen desconocido sin inspección es un riesgo de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor; conviene verificar las dependencias de scikit-learn y skops.
- Sin soporte de tool calling, agentes ni contexto conversacional: no es adecuado para asistentes multi-turno.
- No hay métricas de calibración ni matrices de confusión publicadas, por lo que no se puede evaluar el riesgo de falsos positivos por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/posta-smistata-tfidf-it
- Dataset de entrenamiento: https://huggingface.co/datasets/alessiodicomo/posta-pmi-it
- Modelo DistilBERT del mismo proyecto: https://huggingface.co/alessiodicomo/posta-smistata-distilbert-it
- Repositorio del proyecto: https://github.com/alessiodicomo/posta-smistata
- Librería skops: https://skops.readthedocs.io/
- scikit-learn: https://scikit-learn.org/
