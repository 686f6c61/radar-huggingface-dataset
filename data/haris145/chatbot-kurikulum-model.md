# haris145/chatbot-kurikulum-model

## Resumen

`haris145/chatbot-kurikulum-model` es un conjunto de pesos publicado en Hugging Face por el autor Haris Hidayat (usuario `haris145`) correspondiente a su trabajo de fin de grado (skripsi). Se trata de un modelo de clasificación de intenciones multilabel basado en IndoBERT (`indobenchmark/indobert-base-p1`) con 38 etiquetas de intent, diseñado para alimentar un chatbot de consultas sobre el currículo educativo indonesio (kurikulum). El repositorio contiene un único artefacto relevante, `model_weights.pt`, que es un `state_dict` de PyTorch de una clase personalizada denominada `FuzzyBERTModel`.

La particularidad técnica del modelo es la incorporación de una capa de lógica difusa (fuzzy logic) con tres parámetros para calcular un umbral adaptativo por etiqueta en la salida multilabel, en lugar de aplicar un umbral fijo de 0,5. El modelo está pensado para ser consumido por una aplicación Streamlit que descarga los pesos al arrancar. El repositorio ocupa aproximadamente 0,5 GB, lo que es coherente con un checkpoint completo de IndoBERT-base en precisión de 32 bits.

Su relevancia es limitada fuera de su contexto original: se trata de un modelo de nicho, con cero descargas y cero "likes" en el momento de la consulta, orientado a un dominio muy concreto (intenciones de un chatbot curricular en indonesio) y sin model card detallada sobre datos de entrenamiento, métricas o procedimiento de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (IndoBERT base, `indobenchmark/indobert-base-p1`) con cabeza de clasificacion multilabel y capa de logica difusa para umbral adaptativo |
| Parametros totales | No disponible de forma explicita; al estar basado en IndoBERT-base se estiman del orden de 124 millones (dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (IndoBERT-base soporta habitualmente 512 tokens, pero no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen como `state_dict` de PyTorch en `model_weights.pt` |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model_weights.pt`), requiere la definicion de la clase `FuzzyBERTModel` para cargarse |

## Arquitectura y entrenamiento

El modelo parte de `indobenchmark/indobert-base-p1`, un encoder BERT preentrenado en indonesio, y le añade una cabeza de clasificacion multilabel con 38 salidas correspondientes a 38 intenciones distintas de un chatbot de currículo. Sobre esas salidas se aplica un mecanismo de logica difusa con tres parametros que produce un umbral adaptativo, presumiblemente por etiqueta o por instancia, para decidir que intenciones se activan. Esta combinacion es la que da nombre a la clase `FuzzyBERTModel`.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de anotacion de las 38 intenciones, ni si hubo tecnicas de ajuste fino especificas (learning rate, epochs, funcion de perdida, etc.). Tampoco se documenta si el umbral difuso se aprendio de forma conjunta con el encoder o se calibro en una fase posterior. Toda esta informacion figura como no disponible en la model card.

## Capacidades

- Clasificacion de intenciones multilabel en indonesio: dada una frase del usuario, devuelve la probabilidad de activacion de cada una de las 38 intenciones definidas por el autor.
- Umbral adaptativo mediante logica difusa de tres parametros, en lugar de un corte fijo, para decidir las etiquetas finales.
- Integracion con una aplicacion Streamlit que descarga `model_weights.pt` al iniciar y ejecuta la inferencia.
- No se documenta soporte de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue: limitada al indonesio segun la etiqueta `language: id`.
- No se documenta soporte de streaming ni de procesamiento por lotes.

## Casos de uso

- Enrutamiento de intenciones en un chatbot curricular: el modelo recibe la consulta del usuario en indonesio y devuelve las intenciones activas, que el backend usa para seleccionar la respuesta o la accion correspondiente.
- Clasificacion de consultas academicas en un asistente educativo: permite distinguir entre preguntas sobre asignaturas, evaluacion, calendario o normativa dentro de un sistema de informacion curricular.
- Filtrado previo en un pipeline de dialogo: al ser multilabel, una misma consulta puede activar varias intenciones (por ejemplo, una pregunta que mezcla calendario y evaluacion), lo que permite lanzar varias ramas de respuesta.
- Prototipado rapido de asistentes de dominio cerrado: al estar disponible como `state_dict` y con licencia MIT, se puede cargar en un script de Python para experimentar con umbrales difusos en un conjunto de validacion propio.
- Integracion en una aplicacion Streamlit de demostracion: el propio autor indica que la app descarga los pesos al arrancar, por lo que el caso de uso natural es una demo interactiva desplegada en un servicio con acceso a Hugging Face.
- Analisis de distribucion de intenciones en logs de conversacion: al clasificar cada turno con las 38 etiquetas, se puede agregar la frecuencia de intenciones para detectar las consultas mas habituales de los usuarios.
- Calibracion de umbrales por etiqueta en un entorno de investigacion: los tres parametros de logica difusa permiten estudiar el compromiso entre precision y recall en cada una de las 38 intenciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un backbone IndoBERT-base (del orden de 124 millones de parametros) y pesos en `float32`, el checkpoint ronda los 500 MB, por lo que la inferencia en una GPU consumer requiere aproximadamente 1 a 2 GB de VRAM, incluyendo activaciones y overhead del framework. Esta cifra es una estimacion basada en el tamano del repositorio y no un dato publicado.
- GPU recomendadas: no se especifican. Por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y tambien puede ejecutarse en CPU para inferencia puntual.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se documenta.
- Opciones de despliegue: no se documentan. Al ser un `state_dict` de PyTorch con una clase personalizada (`FuzzyBERTModel`), no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin convertir los pesos a un formato estandar y reimplementar la cabeza difusa. El despliegue previsto es mediante una aplicacion Streamlit que carga el archivo con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `haris145/chatbot-kurikulum-model` | No disponible (base IndoBERT, ~124 M estimados) | No disponible | Clasificacion multilabel de 38 intenciones en indonesio | MIT | Hugging Face, 0 descargas |
| `indobenchmark/indobert-base-p1` | ~124 M | 512 tokens (habitual) | Encoder BERT preentrenado en indonesio | No disponible en la informacion proporcionada | Hugging Face, ampliamente usado |
| Modelos de clasificacion de intenciones en indonesio (p. ej. IndoBERT fine-tuned para NLU) | Variable | Variable | Clasificacion de intenciones | Variable | Hugging Face |

La comparativa se limita al backbone del que deriva, ya que no se dispone de datos de rendimiento ni de otros modelos de referencia en la informacion proporcionada. No se dispone de benchmarks que permitan comparar el modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al estar entrenado sobre un dataset propio de un trabajo de fin de grado, el modelo puede reflejar los sesgos del corpus curricular utilizado, que no se describe.
- Riesgo de alucinacion: el modelo es un clasificador multilabel, no un generador, por lo que no produce texto libre; el riesgo se traslada a falsos positivos y falsos negativos en la activacion de intenciones.
- Limitaciones de contexto o idioma: solo indonesio; no se documenta la longitud maxima de entrada ni el comportamiento con textos fuera de dominio.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion. No obstante, la licencia del backbone `indobenchmark/indobert-base-p1` no se detalla en la informacion proporcionada y conviene verificarla antes de un uso comercial.
- Caveats para produccion: el modelo se distribuye como `state_dict` de PyTorch que depende de la definicion de la clase `FuzzyBERTModel`, no incluida en el repositorio segun la informacion disponible. Sin ese codigo, los pesos no se pueden cargar directamente. Tampoco se documentan el procedimiento de tokenizacion, la configuracion de la cabeza ni los tres parametros de la logica difusa, lo que dificulta la reproducibilidad. El repositorio tiene cero descargas y cero "likes", y la model card es minima, por lo que no hay evidencia publica de validacion externa.
- El modelo no es un chatbot generativo: no produce respuestas, solo etiquetas de intencion. Cualquier uso como generador requeriria combinar este clasificador con otro componente.

## Enlaces

- Hugging Face: https://huggingface.co/haris145/chatbot-kurikulum-model
- Backbone base: https://huggingface.co/indobenchmark/indobert-base-p1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
