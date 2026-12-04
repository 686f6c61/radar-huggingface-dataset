# ISOM5160HKUST/web-attack-detection-distilbert

## Resumen

El modelo `ISOM5160HKUST/web-attack-detection-distilbert` es un clasificador de texto basado en la arquitectura DistilBERT, publicado en Hugging Face por el usuario ISOM5160HKUST. Por el identificador y la tarea declarada (`text-classification`), su proposito es la deteccion de ataques web, presumiblemente a partir de payloads HTTP, cadenas de consulta o registros de peticiones. Se trata de un fine-tuning de DistilBERT, un transformer encoder de 6 capas y 66.955.010 parametros, derivado por destilacion de BERT-base.

La relevancia de este modelo radica en su tamano reducido (aproximadamente 0,3 GB en el repositorio, pesos en safetensors) y en su orientacion a una tarea de seguridad aplicada, lo que lo hace candidato para filtrado en linea de bajo coste computacional. Sin embargo, la model card esta practicamente vacia: no documenta datos de entrenamiento, metricas, licencia ni idiomas, y el repositorio no registra descargas ni likes en el momento de la consulta.

Por tanto, esta ficha debe leerse como una evaluacion estructural del artefacto publicado y no como una validacion de su calidad predictiva, que no puede confirmarse con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | text-classification (deteccion de ataques web) |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas y 66,9 millones de parametros obtenido mediante destilacion de conocimiento de BERT-base (Sanh et al., 2019, arXiv:1910.09700, referenciado en los tags del repositorio). DistilBERT reduce el numero de capas a la mitad y conserva aproximadamente el 97 % del rendimiento de BERT-base en tareas de comprension del lenguaje, con una inferencia unas dos veces mas rapida. Al ser un encoder bidireccional, no genera texto: produce una representacion contextual que se pasa a una cabeza de clasificacion (tipicamente una capa lineal sobre el token `[CLS]`).

No hay informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, el regimen de entrenamiento (precision, epocas, tasa de aprendizaje) ni sobre si se aplicaron tecnicas de aumento de datos o balanceo de clases. Tampoco se documenta si el fine-tuning se realizo sobre un conjunto publico de trafico web malicioso (por ejemplo, CSIC 2010, HTTP CSIC o similares) o sobre datos propietarios. La model card es la plantilla autogenerada por Hugging Face y no contiene ningun detalle tecnico adicional.

## Capacidades

- Clasificacion de texto: asigna una etiqueta a una secuencia de entrada, orientada a distinguir peticiones web maliciosas de benignas.
- Deteccion de ataques web: por el nombre del modelo, se espera que reconozca patrones de inyeccion SQL, XSS, traversal de directorios, command injection y similares, aunque no se documenta que familias de ataque cubre.
- Inferencia rapida en CPU: al ser DistilBERT, es viable ejecutarlo sin GPU con latencias bajas para clasificacion por peticion.
- Integracion con el ecosistema transformers: pipeline `text-classification`, compatible con Text Embeddings Inference y endpoints de Hugging Face segun los tags.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido: es un encoder discriminativo, no un modelo generativo.
- Capacidades multilingues: no disponibles; no se declara ningun idioma.

## Casos de uso

- Filtrado de payloads en un WAF: el modelo puede puntuar cada peticion HTTP entrante y marcar como sospechosas aquellas con alta probabilidad de ataque, actuando como capa adicional a las reglas heuristicas de un WAF (ModSecurity, etc.). Su tamano permite desplegarlo en el mismo nodo del proxy.
- Analisis de logs historicos: clasificar en lote millones de lineas de access log para priorizar la revision manual de eventos, aprovechando la velocidad de inferencia de DistilBERT en CPU.
- Enriquecimiento de alertas SOC: asignar una etiqueta de ataque web a cada alerta para reducir falsos positivos antes de escalar al analista.
- Deteccion en el borde (edge): al ocupar ~0,3 GB y requerir poca VRAM/RAM, puede ejecutarse en dispositivos con recursos limitados o en funciones serverless para prefiltrar trafico antes de enviarlo a un modelo mayor.
- Prototipado de investigacion en seguridad: servir como linea base para comparar con clasificadores propios en experimentos de deteccion de ataques web.
- Clasificacion de cadenas de consulta en APIs: validar parametros de entrada en servicios REST antes de que lleguen a la logica de negocio, como defensa en profundidad.
- Etiquetado asistido de datasets de seguridad: usar el modelo para preetiquetar muestras y reducir el esfuerzo de anotacion manual, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y no se dispone de metricas de precision, recall, F1 ni matriz de confusion sobre ningun conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9 M parametros x 4 bytes), mas activaciones; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En fp16: aproximadamente 135 MB de pesos; cuantizacion dinamica int8 reduce el uso a ~70 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en CPU. Si se usa GPU, cualquier modelo desde una GTX 1650 o superior es suficiente; A100/H100 no aportan ventaja significativa para este tamano.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: pipeline de `transformers`, Text Embeddings Inference (segun tags), ONNX Runtime, y exportacion a GGUF para llama.cpp/Ollama si se convierte manualmente (no se proporciona conversion oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada; por la arquitectura DistilBERT se espera un throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISOM5160HKUST/web-attack-detection-distilbert | 66,9 M | no disponible | Deteccion de ataques web | no disponible | Hugging Face (0 descargas) |
| distilbert-base-uncased | 66,9 M | 512 tokens | Clasificacion general (base para fine-tuning) | Apache 2.0 | Hugging Face (muy usado) |
| bert-base-uncased | 110 M | 512 tokens | Clasificacion general | Apache 2.0 | Hugging Face |
| Modelos especificos de deteccion de ataques web | no disponible | no disponible | Deteccion de ataques web | variable | no disponible |

La comparacion con `distilbert-base-uncased` es la mas directa en cuanto a arquitectura y tamano, ya que este modelo es presumiblemente un fine-tuning del mismo. No se dispone de datos para comparar rendimiento en la tarea de deteccion de ataques web con alternativas especializadas.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluacion; no es posible conocer su comportamiento en dominios no vistos.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos no cuantificados.
- No se declara licencia, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- No se declaran idiomas soportados; se desconoce si el modelo esta entrenado solo en ingles o en varios idiomas.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- El repositorio se creo y actualizo en fechas de 2026 segun los metadatos, lo que puede indicar un artefacto reciente o de procedencia incierta; conviene verificar la integridad antes de usarlo.
- Al ser un encoder con limite tipico de 512 tokens, no puede procesar peticiones o logs muy largos sin truncado.
- No debe usarse como unico mecanismo de defensa: un clasificador de este tipo puede ser evadido con ofuscacion de payloads.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ISOM5160HKUST/web-attack-detection-distilbert
- Paper de DistilBERT (referenciado en tags): https://arxiv.org/abs/1910.09700
- Documentacion de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
